import json
import os
import random
import re
import tempfile
import threading
import time

import requests

# ─────────────────────────────────────────────────────────────
# Cấu hình an toàn chuẩn (skill: gemini_api_key_handling)
# ─────────────────────────────────────────────────────────────
PACE_MIN = 3.5
PACE_MAX = 5.0
PACE_JITTER = (0.5, 1.5)          # jitter phá tần số bot
ACCOUNT_COOLDOWN = 3600           # 60 phút nghỉ cho 1 account sau batch/429
PER_ACCOUNT_MIN_GAP = 8.0         # Khoảng cách tối thiểu giữa 2 request vào cùng 1 Google account
MAX_KEYS_PER_ACCOUNT = 2          # khuyến nghị 1-2 key/account
DAILY_CALL_BUDGET = 3000          # ngân sách call/ngày toàn cục
DAILY_ACCOUNT_BUDGET = 1000       # trần an toàn mỗi account / ngày (cách xa 1500 RPD Google Free Tier)

# Danh sách model fallback đã kiểm chứng (đã gỡ bỏ model không tồn tại "gemini-3.8-flash")
MODEL_FALLBACKS = [
    "gemini-3.5-flash-lite",
    "gemini-3.5-flash",
    "gemini-3-flash-preview",
    "gemini-flash-latest",
    "gemini-flash-lite-latest",
    "gemini-3.1-flash-lite",
]

_BASE_DIR = os.path.dirname(os.path.abspath(__file__))
KEY_HEALTH_STATE_PATH = os.path.join(_BASE_DIR, "data", "state", "key_health.json")


# ─────────────────────────────────────────────────────────────
# Global Rate Limiter — mọi call Gemini đều đi qua pace()
# ─────────────────────────────────────────────────────────────
_pace_lock = threading.Lock()
_last_call_ts = 0.0


def pace():
    """Nghỉ 3.5-5.0s + jitter 0.5-1.5s kể từ lần gọi trước (thread-safe, toàn tiến trình)."""
    global _last_call_ts
    with _pace_lock:
        base = random.uniform(PACE_MIN, PACE_MAX)
        jitter = random.uniform(*PACE_JITTER)
        elapsed = time.time() - _last_call_ts
        wait = base + jitter - elapsed
        if wait > 0:
            time.sleep(wait)
        _last_call_ts = time.time()


# ─────────────────────────────────────────────────────────────
# Ngân sách call / ngày (toàn cục + theo account + theo key)
# ─────────────────────────────────────────────────────────────
_call_stats_lock = threading.Lock()
_call_date = None
_call_stats = {"total": 0}
_account_call_stats: dict[str, int] = {}
_key_call_stats: dict[str, int] = {}


def _reset_stats_if_new_day_locked(today: str) -> None:
    global _call_date
    if _call_date != today:
        _call_date = today
        _call_stats["total"] = 0
        _account_call_stats.clear()
        _key_call_stats.clear()


def _normalize_account(account: str | None) -> str:
    return (str(account or "unknown").strip().lower()) or "unknown"


def track_call(key_obj=None):
    """Tăng bộ đếm call hôm nay (global + account + key).

    - Khi truyền `key_obj` (dict): cập nhật `today_calls`, `today_account_calls`, `call_date`
      và trả về tuple `(total_calls, account_calls)`.
    - Khi `key_obj is None`: giữ tương thích ngược trả về `total_calls` (int).
    """
    today = time.strftime("%Y-%m-%d")
    with _call_stats_lock:
        _reset_stats_if_new_day_locked(today)
        _call_stats["total"] += 1
        total = _call_stats["total"]
        if key_obj is None:
            return total
        acct = _normalize_account(key_obj.get("email") if isinstance(key_obj, dict) else str(key_obj))
        raw_key = str(key_obj.get("key") or "") if isinstance(key_obj, dict) else ""
        acct_calls = _account_call_stats.get(acct, 0) + 1
        _account_call_stats[acct] = acct_calls
        if raw_key:
            key_calls = _key_call_stats.get(raw_key, 0) + 1
            _key_call_stats[raw_key] = key_calls
        else:
            key_calls = acct_calls
        if isinstance(key_obj, dict):
            key_obj["call_date"] = today
            key_obj["today_calls"] = key_calls
            key_obj["today_account_calls"] = acct_calls
        return total, acct_calls


def get_account_daily_calls(account: str) -> int:
    today = time.strftime("%Y-%m-%d")
    acct = _normalize_account(account)
    with _call_stats_lock:
        _reset_stats_if_new_day_locked(today)
        return int(_account_call_stats.get(acct, 0))


def get_today_call_stats() -> dict:
    today = time.strftime("%Y-%m-%d")
    with _call_stats_lock:
        _reset_stats_if_new_day_locked(today)
        return {
            "date": _call_date,
            "total": int(_call_stats.get("total", 0)),
            "accounts": dict(_account_call_stats),
            "keys_used": len(_key_call_stats),
        }


def save_key_health_state(pool=None, state_path: str = KEY_HEALTH_STATE_PATH) -> None:
    """Persist daily call counts and unexpired account cooldowns atomically."""
    today = time.strftime("%Y-%m-%d")
    now = time.time()
    with _call_stats_lock:
        _reset_stats_if_new_day_locked(today)
        payload = {
            "date": today,
            "total": int(_call_stats.get("total", 0)),
            "accounts": dict(_account_call_stats),
            "cooldowns": {},
            "updated_at": int(now),
        }
    if pool is not None:
        with pool._lock:
            payload["cooldowns"] = {
                acct: float(ts)
                for acct, ts in pool._cooldown.items()
                if float(ts) > now
            }
    try:
        parent = os.path.dirname(os.path.abspath(state_path))
        os.makedirs(parent, exist_ok=True)
        fd, tmp = tempfile.mkstemp(prefix=".key_health_", suffix=".tmp", dir=parent)
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(payload, f, ensure_ascii=False, indent=2)
                f.flush()
                os.fsync(f.fileno())
            os.replace(tmp, state_path)
        except Exception:
            try:
                os.unlink(tmp)
            except OSError:
                pass
    except Exception:
        pass


def load_key_health_state(pool=None, state_path: str = KEY_HEALTH_STATE_PATH) -> bool:
    """Restore same-day call stats and unexpired account cooldowns after restart."""
    if not os.path.isfile(state_path):
        return False
    try:
        with open(state_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        if not isinstance(data, dict):
            return False
        today = time.strftime("%Y-%m-%d")
        now = time.time()
        if data.get("date") == today:
            with _call_stats_lock:
                _reset_stats_if_new_day_locked(today)
                _call_stats["total"] = max(int(_call_stats.get("total", 0)), int(data.get("total", 0)))
                for acct, cnt in (data.get("accounts") or {}).items():
                    norm = _normalize_account(acct)
                    _account_call_stats[norm] = max(_account_call_stats.get(norm, 0), int(cnt or 0))
        if pool is not None and isinstance(data.get("cooldowns"), dict):
            with pool._lock:
                for acct, ts in data["cooldowns"].items():
                    try:
                        ts_f = float(ts)
                    except (TypeError, ValueError):
                        continue
                    if ts_f > now:
                        norm = _normalize_account(acct)
                        pool._cooldown[norm] = max(pool._cooldown.get(norm, 0.0), ts_f)
        return True
    except Exception:
        return False


def account_health_report(keys):
    """Cảnh báo nếu 1 account có quá nhiều key (nguy cơ bị Google khóa)."""
    counts = {}
    for k in keys or []:
        acct = (k.get("email") or "unknown").strip() or "unknown"
        counts[acct] = counts.get(acct, 0) + 1
    issues = []
    for acct, n in counts.items():
        if n > MAX_KEYS_PER_ACCOUNT:
            issues.append(
                f"⚠ Account '{acct}' có {n} key — vượt mức khuyến nghị {MAX_KEYS_PER_ACCOUNT}/account, "
                f"dễ bị Google khóa. Nên tách sang account khác."
            )
        elif n >= 2:
            issues.append(f"ℹ Account '{acct}' có {n} key (tối đa khuyến nghị {MAX_KEYS_PER_ACCOUNT}).")
    return issues


_health_logged = set()


def warn_account_health(keys, log_fn):
    """Log cảnh báo health một lần mỗi tiến trình."""
    for issue in account_health_report(keys):
        sig = issue[:60]
        if sig not in _health_logged:
            _health_logged.add(sig)
            log_fn(issue)


# ─────────────────────────────────────────────────────────────
# Phân loại lỗi chuẩn
# ─────────────────────────────────────────────────────────────
class ErrorKind:
    OK = "ok"
    QUOTA_DAILY = "quota_daily"           # 429 PerDay → exhausted + khóa account
    QUOTA_RATE = "quota_rate"             # 429 RPM/TPM → đợi retryDelay / fallback model
    INVALID_KEY = "invalid_key"           # 401/403/400 key chết → invalid
    REQUEST_BAD = "request_bad"           # 400/404/safety/model → không vô hiệu key
    SERVER = "server"                     # 5xx/UNAVAILABLE → xoay key + backoff
    NETWORK = "network"                   # timeout/lỗi mạng → xoay key + backoff
    EMPTY = "empty"                       # 200 nhưng phản hồi rỗng
    NO_KEY = "no_key"
    ALL_BUDGET_EXHAUSTED = "all_budget_exhausted"
    STOPPED = "stopped"


def is_model_not_found(status_code: int | None, msg: str) -> bool:
    """HTTP 404 model name không tồn tại/không hỗ trợ generateContent (lỗi cấu hình model, KHÔNG khóa account)."""
    low = (msg or "").lower()
    if status_code == 404:
        return True
    markers = (
        "is not found for api version",
        "models/",
        "not supported for generatecontent",
        "no longer available to new users",
    )
    return ("not found" in low and any(m in low for m in markers)) or "not supported for generatecontent" in low


def is_model_restriction(msg: str) -> bool:
    """Lỗi 403 về quyền truy cập model của riêng project/account (KHÔNG bao gồm 404 model name sai)."""
    low = (msg or "").lower()
    markers = (
        "denied access",
        "has been denied",
        "does not have access",
        "access to the model",
        "model access",
        "permission denied on model",
    )
    return any(m in low for m in markers)


def classify_response(status_code, body):
    """Phân loại HTTP response thành ErrorKind theo chuẩn skill."""
    if isinstance(body, dict):
        err = body.get("error", {})
        if isinstance(err, dict):
            message = err.get("message", "") or ""
            status = err.get("status", "") or ""
        else:
            message = str(err)
            status = ""
    else:
        message = str(body)
        status = ""
    full = f"{message} {status}"
    low = full.lower()

    if status_code == 200:
        return ErrorKind.OK, message
    if status_code == 429:
        daily_markers = (
            "per day", "requests per day", "day per project", "daily",
            "perday", "per-day", "free_tier_requests_per_day", "quota_daily", "rpd",
        )
        if any(w in low for w in daily_markers):
            return ErrorKind.QUOTA_DAILY, message
        return ErrorKind.QUOTA_RATE, message
    if status_code == 401:
        return ErrorKind.INVALID_KEY, message

    project_key_blocked_markers = (
        "api_key_invalid",
        "invalid authentication",
        "invalid key",
        "api key not valid",
        "invalid api key",
        "key not valid",
        "api_key_deleted",
        "api key not found",
        "access_token_type_unsupported",
        "free tier is not available",
        "not available for this project",
        "set up billing",
        "billing to upgrade",
        "api has not been used in project",
        "project_invalid",
        "consumer_invalid",
        "has been suspended",
        "account is suspended",
    )

    if status_code == 403:
        # Phân biệt 403 giới hạn model riêng lẻ với 403 key/project chết
        if is_model_restriction(full) and not any(w in low for w in project_key_blocked_markers):
            return ErrorKind.REQUEST_BAD, message
        if (
            any(w in low for w in project_key_blocked_markers)
            or "deleted" in low
            or "disabled" in low
            or "service account" in low
            or "permission denied" in low
            or "caller does not have permission" in low
        ):
            return ErrorKind.INVALID_KEY, message
        return ErrorKind.REQUEST_BAD, message

    if status_code == 400:
        if any(w in low for w in project_key_blocked_markers):
            return ErrorKind.INVALID_KEY, message
        return ErrorKind.REQUEST_BAD, message

    if status_code == 404:
        return ErrorKind.REQUEST_BAD, message

    if status_code >= 500:
        return ErrorKind.SERVER, message

    return ErrorKind.REQUEST_BAD, message


def retry_delay_from(msg):
    """Parse retryDelay (vd: 'retryDelay: 4s') từ message lỗi 429."""
    m = re.search(r'retryDelay["\s:]+"?(\d+)s?"?', str(msg or ""), re.IGNORECASE)
    if m:
        return int(m.group(1)) + 5
    return 65


def compute_rpm_cooldown(msg, consecutive_429=1):
    """Tính toán thời gian nghỉ RPM có lũy tiến (Exponential Backoff): 65s -> 120s -> 300s."""
    delay = retry_delay_from(msg)
    if consecutive_429 >= 3:
        return max(delay, 300)
    if consecutive_429 == 2:
        return max(delay, 120)
    return max(delay, 65)


def extract_text(body):
    """Trích xuất văn bản phản hồi, tự động bỏ qua các part reasoning (`thought: True`)."""
    try:
        candidates = body.get("candidates", []) if isinstance(body, dict) else []
        candidate = candidates[0] if candidates and isinstance(candidates[0], dict) else {}
        parts = candidate.get("content", {}).get("parts", []) if isinstance(candidate.get("content"), dict) else []
        out = []
        for p in parts:
            if not isinstance(p, dict):
                continue
            if p.get("thought"):
                continue
            txt = p.get("text")
            if txt:
                out.append(str(txt))
        return "".join(out)
    except Exception:
        return ""


def _extract_safety_block_reason(body) -> str:
    if not isinstance(body, dict):
        return ""
    pf = body.get("promptFeedback")
    if isinstance(pf, dict) and pf.get("blockReason"):
        return f"promptFeedback.blockReason={pf.get('blockReason')}"
    cands = body.get("candidates")
    if isinstance(cands, list) and cands and isinstance(cands[0], dict):
        fr = str(cands[0].get("finishReason") or "").upper()
        if fr in ("SAFETY", "PROHIBITED_CONTENT", "RECITATION", "BLOCKLIST", "SPII"):
            return f"finishReason={fr}"
    return ""


# ─────────────────────────────────────────────────────────────
# Account-Cluster Rotation + Cooldown 1h + Daily Budget
# ─────────────────────────────────────────────────────────────
class AccountPool:
    """Gom key theo account; xoay vòng account; khóa account sau 429/batch; áp trần ngân sách ngày."""

    def __init__(self, account_daily_budget: int = DAILY_ACCOUNT_BUDGET):
        self._keys: list[dict] = []
        self._cooldown: dict[str, float] = {}           # normalized account -> unlock ts
        self._last_account: str | None = None
        self._acct_counters: dict[str, int] = {}
        self._account_last_used: dict[str, float] = {}  # normalized account -> timestamp lần gọi gần nhất
        self._account_rpm_429_count: dict[str, int] = {}
        self._session_invalid_keys: set[str] = set()
        self._account_daily_budget = int(account_daily_budget or DAILY_ACCOUNT_BUDGET)
        self._lock = threading.RLock()

    def set_account_daily_budget(self, budget: int) -> None:
        with self._lock:
            self._account_daily_budget = max(1, int(budget or DAILY_ACCOUNT_BUDGET))

    def mark_session_invalid(self, raw_key: str) -> None:
        if not raw_key:
            return
        with self._lock:
            self._session_invalid_keys.add(raw_key)

    def record_rpm_429(self, account: str) -> int:
        acct = _normalize_account(account)
        with self._lock:
            cnt = self._account_rpm_429_count.get(acct, 0) + 1
            self._account_rpm_429_count[acct] = cnt
            return cnt

    def reset_rpm_429(self, account: str) -> None:
        acct = _normalize_account(account)
        with self._lock:
            self._account_rpm_429_count[acct] = 0

    def get_last_used(self, account: str) -> float:
        acct = _normalize_account(account)
        with self._lock:
            return float(self._account_last_used.get(acct, 0.0))

    def mark_used(self, account: str, ts: float | None = None) -> None:
        acct = _normalize_account(account)
        with self._lock:
            self._account_last_used[acct] = float(ts if ts is not None else time.time())

    def snapshot_keys(self) -> list[dict]:
        with self._lock:
            return list(self._keys)

    def _is_key_live_locked(self, k: dict, now: float) -> bool:
        if not isinstance(k, dict):
            return False
        raw = k.get("key")
        if not raw or raw in self._session_invalid_keys:
            return False
        status = k.get("status", "active")
        if status == "invalid":
            return False
        if status == "exhausted":
            reset_t = float(k.get("reset_time", 0) or 0)
            nct = float(k.get("next_check_time", 0) or 0)
            if reset_t > 0 and now >= reset_t:
                return True
            if nct > 0 and now < nct:
                return False
        return True

    def all_accounts_exhausted_daily(self) -> bool:
        now = time.time()
        with self._lock:
            live_accounts = {
                self.account_of(k)
                for k in self._keys
                if self._is_key_live_locked(k, now)
            }
            if not live_accounts:
                return False
            budget = self._account_daily_budget
            return all(get_account_daily_calls(acct) >= budget for acct in live_accounts)

    def get_cooldown_status(self, exclude=None):
        """Kiểm tra trạng thái cooldown của toàn bộ pool (có xét `exclude` và `_session_invalid_keys`)."""
        exclude_set = set(exclude or [])
        now = time.time()
        with self._lock:
            live_keys = [k for k in self._keys if self._is_key_live_locked(k, now)]
            if not live_keys:
                return None, 0.0, False, 0
            usable = self._usable_keys(exclude_set)
            if usable:
                return None, 0.0, True, len(live_keys)

            candidate_keys = [k for k in live_keys if k.get("key") not in exclude_set] or live_keys
            min_wait = float("inf")
            soonest_acct = None
            for k in candidate_keys:
                acct = self.account_of(k)
                if get_account_daily_calls(acct) >= self._account_daily_budget:
                    continue
                cd = self._cooldown.get(acct, 0.0)
                wait_time = max(0.0, cd - now)
                if wait_time < min_wait:
                    min_wait = wait_time
                    soonest_acct = acct
            if min_wait == float("inf"):
                min_wait = 0.0
            return soonest_acct, min_wait, True, len(live_keys)

    def sync(self, keys):
        with self._lock:
            self._keys = list(keys or [])

    @staticmethod
    def account_of(key_obj):
        return _normalize_account(key_obj.get("email") if isinstance(key_obj, dict) else None)

    def lock_account(self, key_obj=None, account=None, duration=ACCOUNT_COOLDOWN):
        acct = _normalize_account(account) if account else (self.account_of(key_obj) if key_obj else None)
        if not acct:
            return
        with self._lock:
            self._cooldown[acct] = time.time() + float(duration)

    def unlock_account(self, key_obj=None, account=None):
        acct = _normalize_account(account) if account else (self.account_of(key_obj) if key_obj else None)
        if not acct:
            return
        with self._lock:
            self._cooldown.pop(acct, None)

    def account_locked(self, account, now=None):
        now = now or time.time()
        acct = _normalize_account(account)
        with self._lock:
            return self._cooldown.get(acct, 0.0) > now

    def _usable_keys(self, exclude):
        now = time.time()
        usable = []
        budget = self._account_daily_budget
        for k in self._keys:
            if not self._is_key_live_locked(k, now):
                continue
            raw = k.get("key")
            if raw in exclude:
                continue
            acct = self.account_of(k)
            if self._cooldown.get(acct, 0.0) > now:
                continue
            if get_account_daily_calls(acct) >= budget:
                continue
            usable.append(k)
        return usable

    def pick(self, exclude=None):
        """Chọn key: ưu tiên account kế tiếp (round-robin), luân phiên key trong account."""
        exclude_set = set(exclude or [])
        with self._lock:
            usable = self._usable_keys(exclude_set)
            if not usable:
                return None

            verified_active = [k for k in usable if k.get("status") == "active"]
            if verified_active:
                usable = verified_active

            groups: dict[str, list[dict]] = {}
            for k in usable:
                groups.setdefault(self.account_of(k), []).append(k)

            names = sorted(groups)
            if self._last_account and self._last_account in names:
                idx = (names.index(self._last_account) + 1) % len(names)
            else:
                idx = 0

            acct = names[idx]
            now = time.time()
            last_ts = self._account_last_used.get(acct, 0.0)
            if (now - last_ts) < PER_ACCOUNT_MIN_GAP and len(names) > 1:
                ready_accts = [
                    a for a in names
                    if (now - self._account_last_used.get(a, 0.0)) >= PER_ACCOUNT_MIN_GAP
                ]
                if ready_accts:
                    acct = ready_accts[0]

            self._last_account = acct
            keys = groups[acct]
            counter = self._acct_counters.get(acct, 0)
            self._acct_counters[acct] = counter + 1
            return keys[counter % len(keys)]


_pool_instance = None
_pool_init_lock = threading.Lock()


def _get_pool():
    global _pool_instance
    with _pool_init_lock:
        if _pool_instance is None:
            _pool_instance = AccountPool()
            load_key_health_state(_pool_instance)
        return _pool_instance


# ─────────────────────────────────────────────────────────────
# GeminiCoordinator — bộ điều phối gọi an toàn dùng chung
# ─────────────────────────────────────────────────────────────
class GeminiCoordinator:
    def __init__(
        self,
        models=None,
        log_fn=None,
        on_key_status=None,
        key_loader=None,
        stop_check=None,
        temperature=0.1,
        max_output_tokens=8192,
        timeout=90,
        max_transient=6,
        daily_budget=DAILY_CALL_BUDGET,
        account_budget=DAILY_ACCOUNT_BUDGET,
        lock_after_success=True,
    ):
        self._models = list(models) if models else list(MODEL_FALLBACKS)
        self._log = log_fn or (lambda msg: None)
        self._on_key_status = on_key_status
        self._key_loader = key_loader or (lambda: [])
        self._stop_check = stop_check or (lambda: False)
        self._temperature = temperature
        self._max_output_tokens = max_output_tokens
        self._timeout = timeout
        self._max_transient = max_transient
        self._daily_budget = daily_budget
        self._account_budget = int(account_budget or DAILY_ACCOUNT_BUDGET)
        self._lock_after_success = lock_after_success
        self._pool = AccountPool(account_daily_budget=self._account_budget) if account_budget != DAILY_ACCOUNT_BUDGET else _get_pool()
        try:
            warn_account_health(self._key_loader(), self._log)
        except Exception:
            pass

    def _mark(self, key_obj, status, error_msg):
        if status == "invalid" and isinstance(key_obj, dict) and key_obj.get("key"):
            self._pool.mark_session_invalid(key_obj["key"])
        if self._on_key_status:
            try:
                self._on_key_status(key_obj, status, error_msg)
            except Exception as e:
                self._log(f"⚠ Không cập nhật được trạng thái key: {e}")

    def _touch(self, key_obj):
        """Cập nhật last_check_time; khôi phục active nếu key trước đó exhausted."""
        if key_obj.get("status") == "exhausted":
            self._mark(key_obj, "active", "")
        else:
            try:
                key_obj["last_check_time"] = int(time.time())
            except Exception:
                pass

    def _maybe_lock_after_success(self, key_obj, keys):
        """Sau 1 batch thành công: khóa account 1h nếu có >=2 account và còn account khác mở."""
        pool = self._pool
        used = pool.account_of(key_obj)
        accounts = {
            pool.account_of(k)
            for k in keys
            if isinstance(k, dict) and k.get("status") in ("active", "exhausted")
        }
        if len(accounts) < 2:
            return
        now = time.time()
        has_free = any(acct != used and not pool.account_locked(acct, now) for acct in accounts)
        if has_free:
            pool.lock_account(key_obj)

    def _try_models(
        self,
        prompt_text,
        api_key,
        json_mode,
        response_schema,
        temperature,
        max_output_tokens,
        timeout,
    ):
        last = None
        last_priority_error = None  # Bảo toàn lỗi QUOTA_RATE/SERVER trước đó nếu model sau trả 404 not found

        for idx, model in enumerate(self._models):
            is_last_model = idx == len(self._models) - 1
            if self._stop_check():
                return {"kind": ErrorKind.STOPPED, "model": model}

            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
            headers = {
                "Content-Type": "application/json",
                "x-goog-api-key": api_key,
            }
            config = {"maxOutputTokens": max_output_tokens, "temperature": temperature}
            if response_schema:
                config["responseMimeType"] = "application/json"
                config["responseSchema"] = response_schema
            elif json_mode:
                config["responseMimeType"] = "application/json"

            try:
                resp = requests.post(
                    url,
                    headers=headers,
                    json={"contents": [{"parts": [{"text": prompt_text}]}], "generationConfig": config},
                    timeout=timeout,
                )
                ctype = resp.headers.get("content-type", "")
                body = resp.json() if "application/json" in ctype else {}
                status_code = resp.status_code
            except requests.exceptions.Timeout:
                return {"kind": ErrorKind.NETWORK, "message": "timeout", "model": model}
            except requests.exceptions.RequestException as exc:
                return {"kind": ErrorKind.NETWORK, "message": f"{type(exc).__name__}: {exc}", "model": model}

            kind, msg = classify_response(status_code, body)

            if kind == ErrorKind.OK:
                safety_reason = _extract_safety_block_reason(body)
                text = extract_text(body)
                if text:
                    return {"kind": ErrorKind.OK, "text": text, "model": model, "message": msg}
                if safety_reason:
                    return {
                        "kind": ErrorKind.REQUEST_BAD,
                        "message": f"Chặn an toàn nội dung ({safety_reason})",
                        "status_code": status_code,
                        "model": model,
                        "safety_blocked": True,
                    }
                kind = ErrorKind.EMPTY
                msg = "phản hồi rỗng"
                if not is_last_model:
                    self._log(f"⚠ Model '{model}' phản hồi rỗng; thử model fallback.")
                    last = {"kind": kind, "message": msg, "status_code": status_code, "model": model}
                    continue
                return last_priority_error or {"kind": kind, "message": msg, "status_code": status_code, "model": model}

            if kind == ErrorKind.REQUEST_BAD:
                model_missing = is_model_not_found(status_code, msg)
                if not is_last_model:
                    self._log(f"⚠ Model '{model}' từ chối request ({msg[:60]}); thử model fallback.")
                    if not model_missing:
                        last = {"kind": kind, "message": msg, "status_code": status_code, "model": model}
                    continue
                if model_missing and last_priority_error is not None:
                    return last_priority_error
                return {
                    "kind": kind,
                    "message": msg,
                    "status_code": status_code,
                    "model": model,
                    "model_not_found": model_missing,
                }

            raw_msg = ""
            if isinstance(body, dict):
                err = body.get("error", {})
                if isinstance(err, dict):
                    raw_msg = err.get("message", "") or ""

            if kind == ErrorKind.QUOTA_RATE:
                entry = {
                    "kind": kind,
                    "message": msg,
                    "raw_msg": raw_msg,
                    "status_code": status_code,
                    "model": model,
                }
                last = entry
                last_priority_error = entry
                if not is_last_model:
                    delay = retry_delay_from(raw_msg or msg)
                    self._log(f"⚡ Model '{model}' chạm giới hạn RPM/TPM ({delay}s); thử ngay model fallback tiếp theo.")
                    continue
                return entry

            if kind in (ErrorKind.SERVER, ErrorKind.NETWORK, ErrorKind.EMPTY):
                entry = {
                    "kind": kind,
                    "message": msg,
                    "raw_msg": raw_msg,
                    "status_code": status_code,
                    "model": model,
                }
                last = entry
                last_priority_error = entry
                if not is_last_model:
                    self._log(f"⚠ Model '{model}' lỗi {kind} ({msg[:60]}); thử model fallback.")
                    continue
                return entry

            return {
                "kind": kind,
                "message": msg,
                "raw_msg": raw_msg,
                "status_code": status_code,
                "model": model,
            }

        return last_priority_error or last or {"kind": ErrorKind.NETWORK, "message": "hết model fallback", "model": None}

    def request(
        self,
        prompt_text,
        json_mode=False,
        response_schema=None,
        temperature=None,
        max_output_tokens=None,
        timeout=None,
    ):
        """Gửi 1 prompt với pacing + account rotation + phân loại lỗi chuẩn + ngân sách ngày."""
        pool = self._pool
        exclude: set[str] = set()
        transient = 0
        temp = temperature if temperature is not None else self._temperature
        mout = max_output_tokens or self._max_output_tokens
        tout = timeout or self._timeout
        empty_passes = 0

        while True:
            if self._stop_check():
                return {"ok": False, "text": "", "error": {"kind": ErrorKind.STOPPED}}

            pool.sync(self._key_loader() or [])

            if pool.all_accounts_exhausted_daily():
                self._log(
                    f"🛑 Toàn bộ tài khoản trong pool đều đã đạt ngân sách an toàn "
                    f"({self._account_budget:,} calls/ngày/account). Dừng an toàn để bảo vệ tài khoản."
                )
                return {
                    "ok": False,
                    "text": "",
                    "error": {
                        "kind": ErrorKind.ALL_BUDGET_EXHAUSTED,
                        "message": f"Tất cả tài khoản đã đạt ngân sách an toàn ({self._account_budget}/ngày)",
                    },
                }

            key_obj = pool.pick(exclude)
            if not key_obj:
                soonest_acct, wait_sec, has_live, live_count = pool.get_cooldown_status(exclude)
                if not has_live or live_count == 0:
                    return {
                        "ok": False,
                        "text": "",
                        "error": {"kind": ErrorKind.NO_KEY, "msg": "Tất cả key đều invalid"},
                    }

                keys_snap = pool.snapshot_keys()
                live_accounts = {
                    pool.account_of(k)
                    for k in keys_snap
                    if k.get("status") != "invalid" and k.get("key") not in pool._session_invalid_keys
                }
                excluded_accounts = {pool.account_of(k) for k in keys_snap if k.get("key") in exclude}
                all_exhausted_this_round = len(excluded_accounts) >= len(live_accounts) and len(live_accounts) > 0

                if all_exhausted_this_round and wait_sec > 0:
                    enforced_wait = max(int(wait_sec), 60)
                    if enforced_wait <= 300:
                        wait_int = enforced_wait + 2
                        self._log(
                            f"⏳ Toàn bộ {len(live_accounts)} tài khoản đều chạm hạn ngạch (RPM). "
                            f"Tạm nghỉ an toàn {wait_int}s trước khi thử lại..."
                        )
                        for sec_left in range(wait_int, 0, -1):
                            if self._stop_check():
                                return {"ok": False, "text": "", "error": {"kind": ErrorKind.STOPPED}}
                            if sec_left in (wait_int, 30, 15, 5):
                                self._log(f"⏳ Còn {sec_left}s...")
                            time.sleep(1.0)
                        exclude.clear()
                        continue
                    return {
                        "ok": False,
                        "text": "",
                        "error": {
                            "kind": ErrorKind.NO_KEY,
                            "msg": f"Tất cả account hết hạn mức ngày, cần nghỉ {int(enforced_wait // 60) + 1} phút",
                        },
                    }

                if wait_sec <= 0:
                    empty_passes += 1
                    if empty_passes >= 2:
                        return {
                            "ok": False,
                            "text": "",
                            "error": {"kind": ErrorKind.NO_KEY, "msg": "Không còn key hợp lệ khả dụng trong phiên"},
                        }
                    exclude.clear()
                    time.sleep(1.0)
                    continue

                if wait_sec <= 300:
                    wait_int = int(wait_sec) + 2
                    self._log(
                        f"⏳ Tất cả tài khoản đang tạm nghỉ (cooldown). Tài khoản '{soonest_acct}' "
                        f"sẽ hồi phục sau {wait_int}s. Tự động chờ..."
                    )
                    for _ in range(wait_int):
                        if self._stop_check():
                            return {"ok": False, "text": "", "error": {"kind": ErrorKind.STOPPED}}
                        time.sleep(1.0)
                    exclude.clear()
                    continue

                return {
                    "ok": False,
                    "text": "",
                    "error": {
                        "kind": ErrorKind.NO_KEY,
                        "msg": f"Tất cả account hết hạn mức ngày, cần nghỉ {int(wait_sec // 60)} phút",
                    },
                }

            empty_passes = 0
            api_key = key_obj.get("key") or ""
            acct = pool.account_of(key_obj)
            email_display = key_obj.get("email") or acct

            pace()

            last_ts = pool.get_last_used(acct)
            elapsed = time.time() - last_ts
            if elapsed < PER_ACCOUNT_MIN_GAP:
                wait_gap = PER_ACCOUNT_MIN_GAP - elapsed
                time.sleep(wait_gap)
            pool.mark_used(acct)

            res = self._try_models(prompt_text, api_key, json_mode, response_schema, temp, mout, tout)
            kind = res.get("kind")
            msg = res.get("message", "")

            if kind == ErrorKind.OK:
                pool.reset_rpm_429(acct)
                total, acct_calls = track_call(key_obj)
                self._touch(key_obj)
                if self._lock_after_success:
                    self._maybe_lock_after_success(key_obj, pool.snapshot_keys())
                save_key_health_state(pool)
                if total > self._daily_budget:
                    self._log(
                        f"⚠ Đã gọi {total:,} lần hôm nay (ngân sách {self._daily_budget:,}/ngày); "
                        f"nên dừng để tránh bị Google khóa account."
                    )
                return {
                    "ok": True,
                    "text": res["text"],
                    "key": key_obj,
                    "model": res.get("model"),
                    "total_calls": total,
                    "account_calls": acct_calls,
                }

            if kind == ErrorKind.QUOTA_DAILY:
                self._log(f"⚠ Key {email_display} hết quota ngày (Daily). Khóa account 60 phút, chuyển key...")
                pool.lock_account(key_obj)
                self._mark(key_obj, "exhausted", f"HTTP 429 Daily: {msg[:90]}")
                save_key_health_state(pool)
                exclude.add(api_key)
                continue

            if kind == ErrorKind.QUOTA_RATE:
                cnt = pool.record_rpm_429(acct)
                delay = compute_rpm_cooldown(res.get("raw_msg") or msg, consecutive_429=cnt)
                self._log(
                    f"⏳ Account {email_display} quá tải tốc độ (RPM lần {cnt}): {msg[:60]}. "
                    f"Khóa tạm {delay}s và chuyển account..."
                )
                pool.lock_account(key_obj, duration=delay)
                save_key_health_state(pool)
                exclude.add(api_key)
                transient += 1
                continue

            if kind == ErrorKind.INVALID_KEY:
                self._mark(key_obj, "invalid", f"HTTP {res.get('status_code', '')}: {msg[:90]}")
                self._log(f"✗ Key {email_display} bị từ chối (Invalid). Chuyển key...")
                exclude.add(api_key)
                continue

            if kind == ErrorKind.REQUEST_BAD:
                if not res.get("model_not_found") and not res.get("safety_blocked") and is_model_restriction(msg):
                    self._log(f"⚠ Key {email_display} bị giới hạn quyền model ({msg[:80]}). Khóa account, xoay key...")
                    pool.lock_account(key_obj)
                    save_key_health_state(pool)
                    exclude.add(api_key)
                    continue
                return {
                    "ok": False,
                    "text": "",
                    "error": {
                        "kind": kind,
                        "message": msg[:200],
                        "status_code": res.get("status_code"),
                    },
                }

            if kind in (ErrorKind.SERVER, ErrorKind.NETWORK, ErrorKind.EMPTY):
                transient += 1
                if transient >= self._max_transient:
                    return {"ok": False, "text": "", "error": {"kind": kind, "message": msg[:200]}}
                delay = min(2 ** transient, 30)
                self._log(
                    f"⚠ {kind} key {email_display}: {msg[:80]}. Chờ {delay}s rồi thử lại "
                    f"(lần {transient}/{self._max_transient})..."
                )
                time.sleep(delay)
                continue

            return {"ok": False, "text": "", "error": {"kind": kind, "message": msg[:200]}}
