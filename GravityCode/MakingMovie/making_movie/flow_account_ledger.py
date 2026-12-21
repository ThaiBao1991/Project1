"""Multi-Edge-profile x multi-Google-account credit ledger & batch shot planner."""

from __future__ import annotations

import calendar
import re
import threading
import time
from dataclasses import dataclass, field
from datetime import datetime, timedelta, timezone
from enum import StrEnum
from pathlib import Path
from typing import Any, Self

from making_movie.models import (
    DEFAULT_DATA_ROOT,
    ShotSpec,
    ShotType,
    _coerce_bool,
    _coerce_float,
    _coerce_int,
    _coerce_str,
    atomic_write_json,
    read_json,
    utc_now_iso,
)

PROFILES_DIR_NAME = "FlowBrowserProfiles"
LEDGER_FILENAME = "accounts_ledger.json"
DEFAULT_MAX_ACCOUNTS_PER_SLOT = 10
DEFAULT_MIN_CREDIT_THRESHOLD = 4
VISIBLE_WATERMARK_WARNING = (
    "⚠️ CẢNH BÁO: Đang dùng tài khoản Free — video xuất ra sẽ có watermark hiển thị bắt buộc!"
)

_FORBIDDEN_SECRET_KEYS = frozenset(
    {
        "password",
        "passwd",
        "cookie",
        "cookies",
        "raw_token",
        "access_token",
        "refresh_token",
        "id_token",
        "session_token",
        "sid",
        "hsid",
        "ssid",
        "apisid",
        "sapisid",
        "auth_token",
        "bearer",
    }
)
_SAFE_SLOT_RE = re.compile(r"[^a-zA-Z0-9_-]+")


class FlowAccountTier(StrEnum):
    FREE = "free"
    PLUS = "plus"
    PRO = "pro"
    ULTRA = "ultra"


class FlowPoolPolicy(StrEnum):
    ULTRA_PRIORITY = "ultra_priority"
    FREE_POOL = "free_pool"
    BALANCED = "balanced"


DEFAULT_FLOW_TARIFF: dict[str, dict[str, Any]] = {
    "omni_flash": {
        "per_sec": 2,
        "min_cost": 3,
        "default_cost_5s": 10,
        "ultra_multiplier": 0.5,
    },
    "veo_fast": {
        "flat_cost": 10,
        "ultra_cost": 5,
    },
    "veo_lite": {
        "flat_cost": 10,
        "ultra_cost": 5,
    },
    "veo_quality": {
        "flat_cost": 100,
        "ultra_cost": 50,
    },
}

_TIER_DEFAULTS: dict[str, dict[str, Any]] = {
    FlowAccountTier.FREE.value: {
        "credit_ceiling": 50,
        "reset_period": "daily",
        "watermark_forced": True,
    },
    FlowAccountTier.PLUS.value: {
        "credit_ceiling": 200,
        "reset_period": "monthly",
        "watermark_forced": False,
    },
    FlowAccountTier.PRO.value: {
        "credit_ceiling": 1000,
        "reset_period": "monthly",
        "watermark_forced": False,
    },
    FlowAccountTier.ULTRA.value: {
        "credit_ceiling": 25000,
        "reset_period": "monthly",
        "watermark_forced": False,
    },
}


def _normalize_slot_id(slot_id: str | None) -> str:
    cleaned = _SAFE_SLOT_RE.sub("_", str(slot_id or "").strip()).strip("_")
    return cleaned or "slot_1"


def _normalize_tier(tier: str | None) -> str:
    val = str(tier or FlowAccountTier.FREE.value).strip().lower()
    if val in {t.value for t in FlowAccountTier}:
        return val
    return FlowAccountTier.FREE.value


def _normalize_policy(policy: str | None) -> str:
    val = str(policy or FlowPoolPolicy.ULTRA_PRIORITY.value).strip().lower()
    if val in {p.value for p in FlowPoolPolicy}:
        return val
    return FlowPoolPolicy.ULTRA_PRIORITY.value


def _normalize_reset_period(period: str | None, tier: str) -> str:
    val = str(period or "").strip().lower()
    if val in {"daily", "monthly"}:
        return val
    return str(_TIER_DEFAULTS.get(tier, _TIER_DEFAULTS[FlowAccountTier.FREE.value])["reset_period"])


def _parse_utc_iso(raw: str | None) -> datetime | None:
    text = str(raw or "").strip()
    if not text:
        return None
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(text)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def _advance_reset_timestamp(dt: datetime, period: str) -> datetime:
    if period == "monthly":
        year = dt.year
        month = dt.month + 1
        if month > 12:
            year += 1
            month = 1
        max_day = calendar.monthrange(year, month)[1]
        day = min(dt.day, max_day)
        return dt.replace(year=year, month=month, day=day)
    return dt + timedelta(days=1)


def _default_next_reset_iso(period: str, now_dt: datetime | None = None) -> str:
    cur = now_dt or datetime.now(timezone.utc)
    if cur.tzinfo is None:
        cur = cur.replace(tzinfo=timezone.utc)
    cur = cur.astimezone(timezone.utc).replace(microsecond=0)
    return _advance_reset_timestamp(cur, period).isoformat()


def _sanitize_label_text(value: Any, *, max_len: int = 80) -> str:
    text = _coerce_str(value, "").strip()
    if not text:
        return ""
    for bad in ("password=", "cookie=", "sapisid=", "bearer ", "aiza", "hf_"):
        if bad in text.lower():
            return "[redacted]"
    return text[:max_len]


def _assert_no_forbidden_secret_kwargs(kwargs: dict[str, Any]) -> None:
    for key in kwargs:
        if str(key or "").strip().lower() in _FORBIDDEN_SECRET_KEYS:
            raise ValueError(f"Refusing to store secret field in FlowAccountLedger: {key}")


def ledger_path(data_root: Path | str = DEFAULT_DATA_ROOT) -> Path:
    """Return <data_root>/FlowBrowserProfiles/accounts_ledger.json path."""
    return Path(data_root) / PROFILES_DIR_NAME / LEDGER_FILENAME


@dataclass
class FlowAccountRecord:
    account_id: str
    slot_id: str
    authuser_index: int = 0
    label: str = ""
    tier: str = FlowAccountTier.FREE.value
    remaining_credits: int = 50
    reset_period: str = "daily"
    reset_at_iso: str = ""
    credit_ceiling: int = 50
    watermark_forced: bool = True
    min_credit_threshold: int = DEFAULT_MIN_CREDIT_THRESHOLD
    cooldown_until: float = 0.0
    enabled: bool = True
    last_error: str = ""
    last_used_at: str = ""
    account_alias: str = ""

    def __post_init__(self) -> None:
        self.slot_id = _normalize_slot_id(self.slot_id)
        self.authuser_index = int(self.authuser_index)
        if not self.account_id:
            self.account_id = f"{self.slot_id}:u{self.authuser_index}"
        self.tier = _normalize_tier(self.tier)
        self.reset_period = _normalize_reset_period(self.reset_period, self.tier)
        defaults = _TIER_DEFAULTS[self.tier]
        if self.credit_ceiling <= 0:
            self.credit_ceiling = int(defaults["credit_ceiling"])
        self.remaining_credits = max(0, int(self.remaining_credits))
        self.min_credit_threshold = max(0, int(self.min_credit_threshold))
        self.cooldown_until = max(0.0, float(self.cooldown_until))
        self.label = _sanitize_label_text(self.label) or f"{self.slot_id} /u/{self.authuser_index}"
        self.account_alias = _sanitize_label_text(self.account_alias, max_len=64)
        self.last_error = _sanitize_label_text(self.last_error, max_len=240)
        if not self.reset_at_iso:
            self.reset_at_iso = _default_next_reset_iso(self.reset_period)

    def __repr__(self) -> str:
        return (
            f"FlowAccountRecord(account_id={self.account_id!r}, tier={self.tier!r}, "
            f"remaining_credits={self.remaining_credits}, watermark_forced={self.watermark_forced}, "
            f"enabled={self.enabled})"
        )

    def to_dict(self) -> dict[str, Any]:
        return {
            "account_id": self.account_id,
            "slot_id": self.slot_id,
            "authuser_index": int(self.authuser_index),
            "label": self.label,
            "account_alias": self.account_alias,
            "tier": self.tier,
            "remaining_credits": int(self.remaining_credits),
            "reset_period": self.reset_period,
            "reset_at_iso": self.reset_at_iso,
            "credit_ceiling": int(self.credit_ceiling),
            "watermark_forced": bool(self.watermark_forced),
            "min_credit_threshold": int(self.min_credit_threshold),
            "cooldown_until": float(self.cooldown_until),
            "enabled": bool(self.enabled),
            "last_error": self.last_error,
            "last_used_at": self.last_used_at,
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> Self:
        d = data if isinstance(data, dict) else {}
        slot_id = _normalize_slot_id(d.get("slot_id") or "slot_1")
        auth_idx = max(0, _coerce_int(d.get("authuser_index"), 0))
        tier = _normalize_tier(d.get("tier"))
        defaults = _TIER_DEFAULTS[tier]
        wm_default = bool(defaults["watermark_forced"])
        ceiling = max(1, _coerce_int(d.get("credit_ceiling"), int(defaults["credit_ceiling"])))
        rem = max(0, _coerce_int(d.get("remaining_credits"), ceiling))
        period = _normalize_reset_period(d.get("reset_period"), tier)
        return cls(
            account_id=_coerce_str(d.get("account_id"), f"{slot_id}:u{auth_idx}") or f"{slot_id}:u{auth_idx}",
            slot_id=slot_id,
            authuser_index=auth_idx,
            label=_coerce_str(d.get("label"), ""),
            account_alias=_coerce_str(d.get("account_alias"), ""),
            tier=tier,
            remaining_credits=rem,
            reset_period=period,
            reset_at_iso=_coerce_str(d.get("reset_at_iso"), ""),
            credit_ceiling=ceiling,
            watermark_forced=_coerce_bool(d.get("watermark_forced"), wm_default),
            min_credit_threshold=max(
                0, _coerce_int(d.get("min_credit_threshold"), DEFAULT_MIN_CREDIT_THRESHOLD)
            ),
            cooldown_until=max(0.0, _coerce_float(d.get("cooldown_until"), 0.0)),
            enabled=_coerce_bool(d.get("enabled"), True),
            last_error=_coerce_str(d.get("last_error"), ""),
            last_used_at=_coerce_str(d.get("last_used_at"), ""),
        )


@dataclass
class AccountSelectionResult:
    account: FlowAccountRecord | None
    warning_message: str = ""
    skipped_reasons: dict[str, str] = field(default_factory=dict)
    estimated_cost: int = 0

    def to_dict(self) -> dict[str, Any]:
        return {
            "account": self.account.to_dict() if self.account is not None else None,
            "warning_message": self.warning_message,
            "skipped_reasons": dict(self.skipped_reasons),
            "estimated_cost": int(self.estimated_cost),
        }


@dataclass
class ShotBatchAssignment:
    batch_index: int
    slot_id: str
    account_id: str
    authuser_index: int
    tier: str
    watermark_forced: bool
    shot_ids: list[str] = field(default_factory=list)
    shot_indices: list[int] = field(default_factory=list)
    first_last_chain_preserved: bool = True
    chained_from_prev_batch: bool = False
    estimated_credits: int = 0
    shots: list[ShotSpec] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "batch_index": int(self.batch_index),
            "slot_id": self.slot_id,
            "account_id": self.account_id,
            "authuser_index": int(self.authuser_index),
            "tier": self.tier,
            "watermark_forced": bool(self.watermark_forced),
            "shot_ids": list(self.shot_ids),
            "shot_indices": list(self.shot_indices),
            "first_last_chain_preserved": bool(self.first_last_chain_preserved),
            "chained_from_prev_batch": bool(self.chained_from_prev_batch),
            "estimated_credits": int(self.estimated_credits),
        }


@dataclass
class BatchPlanReport:
    batches: list[ShotBatchAssignment] = field(default_factory=list)
    unassigned_shots: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    total_estimated_credits: int = 0
    policy: str = FlowPoolPolicy.ULTRA_PRIORITY.value
    model_mode: str = "omni_flash"

    def to_dict(self) -> dict[str, Any]:
        return {
            "policy": self.policy,
            "model_mode": self.model_mode,
            "total_estimated_credits": int(self.total_estimated_credits),
            "unassigned_shots": list(self.unassigned_shots),
            "warnings": list(self.warnings),
            "batches": [b.to_dict() for b in self.batches],
        }


def estimated_shot_cost(
    model_mode: str = "omni_flash",
    duration_sec: float = 5.0,
    tier: str = FlowAccountTier.FREE.value,
) -> int:
    """Estimate Flow credit cost for a single shot based on model mode, duration, and account tier."""
    mode = str(model_mode or "omni_flash").strip().lower()
    norm_tier = _normalize_tier(tier)
    is_ultra = norm_tier == FlowAccountTier.ULTRA.value
    dur = max(1.0, float(duration_sec or 5.0))

    if mode in ("veo_fast", "veo_lite"):
        spec = DEFAULT_FLOW_TARIFF[mode]
        return int(spec["ultra_cost"] if is_ultra else spec["flat_cost"])
    if mode == "veo_quality":
        spec = DEFAULT_FLOW_TARIFF["veo_quality"]
        return int(spec["ultra_cost"] if is_ultra else spec["flat_cost"])

    spec = DEFAULT_FLOW_TARIFF["omni_flash"]
    base_cost = max(int(spec["min_cost"]), round(dur) * int(spec["per_sec"]))
    if is_ultra:
        return max(int(spec["min_cost"]), round(base_cost * float(spec["ultra_multiplier"])))
    return int(base_cost)


class FlowAccountLedger:
    """Thread-safe atomic JSON ledger for multi-slot x multi-account Google Flow credits."""

    def __init__(
        self,
        data_root: Path | str = DEFAULT_DATA_ROOT,
        *,
        max_accounts_per_slot: int = DEFAULT_MAX_ACCOUNTS_PER_SLOT,
    ) -> None:
        self.data_root = Path(data_root)
        self.max_accounts_per_slot = max(1, min(10, int(max_accounts_per_slot)))
        self._lock = threading.RLock()
        self._accounts: dict[str, FlowAccountRecord] = {}
        self._load()

    @property
    def path(self) -> Path:
        return ledger_path(self.data_root)

    def _load(self) -> None:
        with self._lock:
            target = self.path
            if not target.is_file():
                self._accounts = {}
                return
            try:
                raw = read_json(target)
            except Exception:
                self._accounts = {}
                return
            if not isinstance(raw, dict):
                self._accounts = {}
                return
            raw_accts = raw.get("accounts")
            loaded: dict[str, FlowAccountRecord] = {}
            if isinstance(raw_accts, dict):
                for aid, item in raw_accts.items():
                    if isinstance(item, dict):
                        cleaned = {
                            k: v
                            for k, v in item.items()
                            if str(k).lower() not in _FORBIDDEN_SECRET_KEYS
                        }
                        cleaned.setdefault("account_id", str(aid))
                        rec = FlowAccountRecord.from_dict(cleaned)
                        loaded[rec.account_id] = rec
            elif isinstance(raw_accts, list):
                for item in raw_accts:
                    if isinstance(item, dict):
                        cleaned = {
                            k: v
                            for k, v in item.items()
                            if str(k).lower() not in _FORBIDDEN_SECRET_KEYS
                        }
                        rec = FlowAccountRecord.from_dict(cleaned)
                        loaded[rec.account_id] = rec
            self._accounts = loaded

    def _save_locked(self) -> Path:
        ordered = sorted(
            self._accounts.values(),
            key=lambda a: (a.slot_id, a.authuser_index, a.account_id),
        )
        payload = {
            "version": 1,
            "updated_at": utc_now_iso(),
            "max_accounts_per_slot": self.max_accounts_per_slot,
            "accounts": {acc.account_id: acc.to_dict() for acc in ordered},
        }
        return atomic_write_json(self.path, payload)

    def reload(self) -> None:
        self._load()

    def register_account(
        self,
        slot_id: str,
        authuser_index: int = 0,
        *,
        label: str = "",
        tier: str = FlowAccountTier.FREE.value,
        remaining_credits: int | None = None,
        reset_period: str | None = None,
        reset_at_iso: str = "",
        credit_ceiling: int | None = None,
        watermark_forced: bool | None = None,
        min_credit_threshold: int = DEFAULT_MIN_CREDIT_THRESHOLD,
        enabled: bool = True,
        account_alias: str = "",
        overwrite: bool = True,
        **extra: Any,
    ) -> FlowAccountRecord:
        _assert_no_forbidden_secret_kwargs(extra)
        sid = _normalize_slot_id(slot_id)
        idx = int(authuser_index)
        if idx < 0 or idx >= self.max_accounts_per_slot:
            raise ValueError(
                f"authuser_index {idx} out of range [0, {self.max_accounts_per_slot - 1}] for {sid}"
            )
        norm_tier = _normalize_tier(tier)
        defaults = _TIER_DEFAULTS[norm_tier]
        eff_ceiling = (
            max(1, int(credit_ceiling))
            if credit_ceiling is not None
            else int(defaults["credit_ceiling"])
        )
        eff_credits = (
            max(0, int(remaining_credits))
            if remaining_credits is not None
            else eff_ceiling
        )
        eff_period = _normalize_reset_period(reset_period, norm_tier)
        eff_wm = bool(defaults["watermark_forced"]) if watermark_forced is None else bool(watermark_forced)
        account_id = f"{sid}:u{idx}"

        with self._lock:
            slot_accounts = [a for a in self._accounts.values() if a.slot_id == sid]
            if account_id not in self._accounts and len(slot_accounts) >= self.max_accounts_per_slot:
                raise ValueError(
                    f"Slot {sid} already reached max_accounts_per_slot={self.max_accounts_per_slot}"
                )
            if account_id in self._accounts and not overwrite:
                return self._accounts[account_id]

            rec = FlowAccountRecord(
                account_id=account_id,
                slot_id=sid,
                authuser_index=idx,
                label=label or f"{sid} /u/{idx}",
                account_alias=account_alias,
                tier=norm_tier,
                remaining_credits=eff_credits,
                reset_period=eff_period,
                reset_at_iso=reset_at_iso or _default_next_reset_iso(eff_period),
                credit_ceiling=eff_ceiling,
                watermark_forced=eff_wm,
                min_credit_threshold=max(0, int(min_credit_threshold)),
                cooldown_until=0.0,
                enabled=bool(enabled),
                last_error="",
            )
            self._accounts[account_id] = rec
            self._save_locked()
            return FlowAccountRecord.from_dict(rec.to_dict())

    def get_account(self, account_id: str) -> FlowAccountRecord | None:
        aid = str(account_id or "").strip()
        if not aid:
            return None
        with self._lock:
            rec = self._accounts.get(aid)
            return FlowAccountRecord.from_dict(rec.to_dict()) if rec is not None else None

    def get_account_by_slot_index(self, slot_id: str, authuser_index: int) -> FlowAccountRecord | None:
        sid = _normalize_slot_id(slot_id)
        aid = f"{sid}:u{int(authuser_index)}"
        return self.get_account(aid)

    def list_accounts(self, slot_id: str | None = None) -> list[FlowAccountRecord]:
        with self._lock:
            items = list(self._accounts.values())
            if slot_id is not None and str(slot_id).strip():
                sid = _normalize_slot_id(slot_id)
                items = [a for a in items if a.slot_id == sid]
            items.sort(key=lambda a: (a.slot_id, a.authuser_index, a.account_id))
            return [FlowAccountRecord.from_dict(a.to_dict()) for a in items]

    def remove_account(self, account_id: str) -> bool:
        aid = str(account_id or "").strip()
        with self._lock:
            if aid not in self._accounts:
                return False
            self._accounts.pop(aid, None)
            self._save_locked()
            return True

    def update_account(self, account_id: str, **updates: Any) -> FlowAccountRecord:
        _assert_no_forbidden_secret_kwargs(updates)
        aid = str(account_id or "").strip()
        with self._lock:
            if aid not in self._accounts:
                raise KeyError(f"Unknown Flow account_id: {aid}")
            rec = self._accounts[aid]
            if "label" in updates and updates["label"] is not None:
                rec.label = _sanitize_label_text(updates["label"]) or rec.label
            if "account_alias" in updates and updates["account_alias"] is not None:
                rec.account_alias = _sanitize_label_text(updates["account_alias"], max_len=64)
            if "tier" in updates and updates["tier"] is not None:
                rec.tier = _normalize_tier(updates["tier"])
            if "remaining_credits" in updates and updates["remaining_credits"] is not None:
                rec.remaining_credits = max(0, int(updates["remaining_credits"]))
            if "credit_ceiling" in updates and updates["credit_ceiling"] is not None:
                rec.credit_ceiling = max(1, int(updates["credit_ceiling"]))
            if "reset_period" in updates and updates["reset_period"] is not None:
                rec.reset_period = _normalize_reset_period(updates["reset_period"], rec.tier)
            if "reset_at_iso" in updates and updates["reset_at_iso"] is not None:
                rec.reset_at_iso = str(updates["reset_at_iso"]).strip() or rec.reset_at_iso
            if "watermark_forced" in updates and updates["watermark_forced"] is not None:
                rec.watermark_forced = bool(updates["watermark_forced"])
            if "min_credit_threshold" in updates and updates["min_credit_threshold"] is not None:
                rec.min_credit_threshold = max(0, int(updates["min_credit_threshold"]))
            if "cooldown_until" in updates and updates["cooldown_until"] is not None:
                rec.cooldown_until = max(0.0, float(updates["cooldown_until"]))
            if "enabled" in updates and updates["enabled"] is not None:
                rec.enabled = bool(updates["enabled"])
            if "last_error" in updates and updates["last_error"] is not None:
                rec.last_error = _sanitize_label_text(updates["last_error"], max_len=240)
            self._save_locked()
            return FlowAccountRecord.from_dict(rec.to_dict())

    def refresh_due_resets(self, now_utc: datetime | str | None = None) -> list[FlowAccountRecord]:
        if now_utc is None:
            now_dt = datetime.now(timezone.utc)
        elif isinstance(now_utc, str):
            now_dt = _parse_utc_iso(now_utc) or datetime.now(timezone.utc)
        else:
            now_dt = now_utc if now_utc.tzinfo is not None else now_utc.replace(tzinfo=timezone.utc)
            now_dt = now_dt.astimezone(timezone.utc)

        reset_accounts: list[FlowAccountRecord] = []
        with self._lock:
            changed = False
            for rec in self._accounts.values():
                due_dt = _parse_utc_iso(rec.reset_at_iso)
                if due_dt is None:
                    rec.reset_at_iso = _default_next_reset_iso(rec.reset_period, now_dt)
                    changed = True
                    continue
                if now_dt >= due_dt:
                    nxt = due_dt
                    guard = 0
                    while nxt <= now_dt and guard < 400:
                        nxt = _advance_reset_timestamp(nxt, rec.reset_period)
                        guard += 1
                    rec.remaining_credits = int(rec.credit_ceiling)
                    rec.reset_at_iso = nxt.replace(microsecond=0).isoformat()
                    rec.cooldown_until = 0.0
                    rec.last_error = ""
                    changed = True
                    reset_accounts.append(FlowAccountRecord.from_dict(rec.to_dict()))
            if changed:
                self._save_locked()
        return reset_accounts

    @staticmethod
    def estimated_shot_cost(
        model_mode: str = "omni_flash",
        duration_sec: float = 5.0,
        tier: str = FlowAccountTier.FREE.value,
    ) -> int:
        return estimated_shot_cost(model_mode=model_mode, duration_sec=duration_sec, tier=tier)

    def _is_account_eligible(
        self,
        acc: FlowAccountRecord,
        *,
        model_mode: str,
        duration_sec: float,
        now_epoch: float,
    ) -> tuple[bool, int, str]:
        cost = self.estimated_shot_cost(model_mode, duration_sec, acc.tier)
        if not acc.enabled:
            return False, cost, "disabled"
        if acc.cooldown_until > now_epoch:
            return False, cost, "cooldown"
        if acc.remaining_credits <= acc.min_credit_threshold:
            return False, cost, f"insufficient_credits({acc.remaining_credits}<={acc.min_credit_threshold})"
        if acc.remaining_credits < cost:
            return False, cost, f"insufficient_credits({acc.remaining_credits}<cost_{cost})"
        return True, cost, ""

    def select_account(
        self,
        policy: str = FlowPoolPolicy.ULTRA_PRIORITY.value,
        model_mode: str = "omni_flash",
        duration_sec: float = 5.0,
        *,
        allow_watermarked_free: bool = False,
        preferred_slot_id: str = "",
        now_epoch: float | None = None,
    ) -> AccountSelectionResult:
        norm_policy = _normalize_policy(policy)
        cur_epoch = time.time() if now_epoch is None else float(now_epoch)
        pref_slot = _normalize_slot_id(preferred_slot_id) if str(preferred_slot_id or "").strip() else ""

        with self._lock:
            self.refresh_due_resets()
            skipped: dict[str, str] = {}
            eligible: list[tuple[FlowAccountRecord, int]] = []
            for acc in sorted(
                self._accounts.values(),
                key=lambda a: (a.slot_id, a.authuser_index, a.account_id),
            ):
                ok, cost, reason = self._is_account_eligible(
                    acc,
                    model_mode=model_mode,
                    duration_sec=duration_sec,
                    now_epoch=cur_epoch,
                )
                if ok:
                    eligible.append((acc, cost))
                else:
                    skipped[acc.account_id] = reason

            if not eligible:
                return AccountSelectionResult(
                    account=None,
                    warning_message="Không có tài khoản Google Flow nào đủ credit hoặc đang khả dụng.",
                    skipped_reasons=skipped,
                    estimated_cost=self.estimated_shot_cost(model_mode, duration_sec, FlowAccountTier.FREE.value),
                )

            paid_clean = [
                (acc, cost)
                for acc, cost in eligible
                if not acc.watermark_forced and acc.tier != FlowAccountTier.FREE.value
            ]
            free_or_wm = [
                (acc, cost)
                for acc, cost in eligible
                if acc.watermark_forced or acc.tier == FlowAccountTier.FREE.value
            ]

            tier_rank = {
                FlowAccountTier.ULTRA.value: 0,
                FlowAccountTier.PRO.value: 1,
                FlowAccountTier.PLUS.value: 2,
                FlowAccountTier.FREE.value: 3,
            }

            if norm_policy == FlowPoolPolicy.ULTRA_PRIORITY.value:
                if paid_clean:
                    paid_clean.sort(
                        key=lambda pair: (
                            0 if (pref_slot and pair[0].slot_id == pref_slot) else 1,
                            tier_rank.get(pair[0].tier, 9),
                            -pair[0].remaining_credits,
                            pair[0].slot_id,
                            pair[0].authuser_index,
                        )
                    )
                    chosen, cost = paid_clean[0]
                    return AccountSelectionResult(
                        account=FlowAccountRecord.from_dict(chosen.to_dict()),
                        warning_message="",
                        skipped_reasons=skipped,
                        estimated_cost=cost,
                    )
                if not allow_watermarked_free:
                    for acc, _ in free_or_wm:
                        skipped[acc.account_id] = "watermarked_free_blocked"
                    return AccountSelectionResult(
                        account=None,
                        warning_message=(
                            "Không có tài khoản Ultra/Paid đủ credit; đã chặn tài khoản Free có watermark "
                            "(bật allow_watermarked_free=True để dùng Free)."
                        ),
                        skipped_reasons=skipped,
                        estimated_cost=self.estimated_shot_cost(model_mode, duration_sec, FlowAccountTier.FREE.value),
                    )
                free_or_wm.sort(
                    key=lambda pair: (
                        0 if (pref_slot and pair[0].slot_id == pref_slot) else 1,
                        pair[0].last_used_at or "",
                        pair[0].slot_id,
                        pair[0].authuser_index,
                    )
                )
                chosen, cost = free_or_wm[0]
                warn = VISIBLE_WATERMARK_WARNING if chosen.watermark_forced else ""
                return AccountSelectionResult(
                    account=FlowAccountRecord.from_dict(chosen.to_dict()),
                    warning_message=warn,
                    skipped_reasons=skipped,
                    estimated_cost=cost,
                )

            if norm_policy == FlowPoolPolicy.FREE_POOL.value:
                if not free_or_wm:
                    for acc, _ in paid_clean:
                        skipped[acc.account_id] = "skipped_by_free_pool_policy"
                    return AccountSelectionResult(
                        account=None,
                        warning_message="Không có tài khoản Free khả dụng trong free_pool.",
                        skipped_reasons=skipped,
                        estimated_cost=self.estimated_shot_cost(model_mode, duration_sec, FlowAccountTier.FREE.value),
                    )
                free_or_wm.sort(
                    key=lambda pair: (
                        0 if (pref_slot and pair[0].slot_id == pref_slot) else 1,
                        pair[0].last_used_at or "",
                        pair[0].slot_id,
                        pair[0].authuser_index,
                    )
                )
                chosen, cost = free_or_wm[0]
                warn = VISIBLE_WATERMARK_WARNING if (chosen.watermark_forced or chosen.tier == FlowAccountTier.FREE.value) else ""
                return AccountSelectionResult(
                    account=FlowAccountRecord.from_dict(chosen.to_dict()),
                    warning_message=warn,
                    skipped_reasons=skipped,
                    estimated_cost=cost,
                )

            # BALANCED policy
            candidates = list(eligible) if allow_watermarked_free else list(paid_clean)
            if not candidates:
                for acc, _ in free_or_wm:
                    skipped[acc.account_id] = "watermarked_free_blocked"
                return AccountSelectionResult(
                    account=None,
                    warning_message="Không có tài khoản không watermark khả dụng.",
                    skipped_reasons=skipped,
                    estimated_cost=self.estimated_shot_cost(model_mode, duration_sec, FlowAccountTier.FREE.value),
                )
            candidates.sort(
                key=lambda pair: (
                    0 if (pref_slot and pair[0].slot_id == pref_slot) else 1,
                    pair[0].last_used_at or "",
                    -pair[0].remaining_credits,
                    pair[0].slot_id,
                    pair[0].authuser_index,
                )
            )
            chosen, cost = candidates[0]
            warn = VISIBLE_WATERMARK_WARNING if chosen.watermark_forced else ""
            return AccountSelectionResult(
                account=FlowAccountRecord.from_dict(chosen.to_dict()),
                warning_message=warn,
                skipped_reasons=skipped,
                estimated_cost=cost,
            )

    def deduct_credits(self, account_id: str, amount: int) -> FlowAccountRecord:
        aid = str(account_id or "").strip()
        delta = max(0, int(amount))
        with self._lock:
            if aid not in self._accounts:
                raise KeyError(f"Unknown Flow account_id: {aid}")
            rec = self._accounts[aid]
            rec.remaining_credits = max(0, int(rec.remaining_credits) - delta)
            rec.last_used_at = utc_now_iso()
            self._save_locked()
            return FlowAccountRecord.from_dict(rec.to_dict())

    def refund_credits(self, account_id: str, amount: int) -> FlowAccountRecord:
        aid = str(account_id or "").strip()
        delta = max(0, int(amount))
        with self._lock:
            if aid not in self._accounts:
                raise KeyError(f"Unknown Flow account_id: {aid}")
            rec = self._accounts[aid]
            cap = max(int(rec.credit_ceiling), int(rec.remaining_credits) + delta)
            rec.remaining_credits = min(cap, int(rec.remaining_credits) + delta)
            self._save_locked()
            return FlowAccountRecord.from_dict(rec.to_dict())

    def mark_account_exhausted(
        self,
        account_id: str,
        error_msg: str = "quota_exhausted",
        *,
        cooldown_sec: float = 3600.0,
    ) -> FlowAccountRecord:
        aid = str(account_id or "").strip()
        with self._lock:
            if aid not in self._accounts:
                raise KeyError(f"Unknown Flow account_id: {aid}")
            rec = self._accounts[aid]
            rec.remaining_credits = 0
            rec.cooldown_until = time.time() + max(1.0, float(cooldown_sec))
            rec.last_error = _sanitize_label_text(error_msg or "quota_exhausted", max_len=240)
            self._save_locked()
            return FlowAccountRecord.from_dict(rec.to_dict())


class BatchShotPlanner:
    """Splits ordered episode shots into credit-aware multi-account/multi-slot batches."""

    @staticmethod
    def split_shots_into_batches(
        shots: list[ShotSpec],
        ledger: FlowAccountLedger,
        *,
        policy: str = FlowPoolPolicy.ULTRA_PRIORITY.value,
        model_mode: str = "omni_flash",
        allow_watermarked_free: bool = False,
        preferred_slot_id: str = "",
        now_epoch: float | None = None,
    ) -> BatchPlanReport:
        norm_policy = _normalize_policy(policy)
        cur_epoch = time.time() if now_epoch is None else float(now_epoch)
        ledger.refresh_due_resets()
        scene_first_pos: dict[str, int] = {}
        for pos, shot in enumerate(shots):
            sc_id = str(getattr(shot, "scene_id", "") or "")
            if sc_id not in scene_first_pos:
                scene_first_pos[sc_id] = pos
        ordered_shots = sorted(
            enumerate(shots),
            key=lambda item: (
                scene_first_pos.get(str(getattr(item[1], "scene_id", "") or ""), item[0]),
                int(getattr(item[1], "shot_index", item[0] + 1)),
                item[0],
            ),
        )

        # Simulate remaining credits in-memory so planning never mutates persisted balances.
        sim_accounts: dict[str, FlowAccountRecord] = {
            a.account_id: FlowAccountRecord.from_dict(a.to_dict())
            for a in ledger.list_accounts()
        }

        def _pick_sim_account(shot_dur: float, active_acct_id: str) -> tuple[FlowAccountRecord | None, int, str]:
            eligible: list[tuple[FlowAccountRecord, int]] = []
            for acc in sim_accounts.values():
                cost = estimated_shot_cost(model_mode, shot_dur, acc.tier)
                if not acc.enabled or acc.cooldown_until > cur_epoch:
                    continue
                if acc.remaining_credits <= acc.min_credit_threshold or acc.remaining_credits < cost:
                    continue
                eligible.append((acc, cost))
            if not eligible:
                return None, 0, "Không đủ credit trên các tài khoản Flow khả dụng."

            paid_clean = [
                (acc, cost)
                for acc, cost in eligible
                if not acc.watermark_forced and acc.tier != FlowAccountTier.FREE.value
            ]
            free_or_wm = [
                (acc, cost)
                for acc, cost in eligible
                if acc.watermark_forced or acc.tier == FlowAccountTier.FREE.value
            ]
            tier_rank = {
                FlowAccountTier.ULTRA.value: 0,
                FlowAccountTier.PRO.value: 1,
                FlowAccountTier.PLUS.value: 2,
                FlowAccountTier.FREE.value: 3,
            }

            pref = _normalize_slot_id(preferred_slot_id) if str(preferred_slot_id or "").strip() else ""
            if norm_policy == FlowPoolPolicy.ULTRA_PRIORITY.value:
                if paid_clean:
                    paid_clean.sort(
                        key=lambda p: (
                            0 if p[0].account_id == active_acct_id else 1,
                            0 if (pref and p[0].slot_id == pref) else 1,
                            tier_rank.get(p[0].tier, 9),
                            -p[0].remaining_credits,
                            p[0].slot_id,
                            p[0].authuser_index,
                        )
                    )
                    return paid_clean[0][0], paid_clean[0][1], ""
                if not allow_watermarked_free:
                    return (
                        None,
                        0,
                        "Hết credit Ultra/Paid và allow_watermarked_free=False; các shot còn lại chưa được gán.",
                    )
                free_or_wm.sort(
                    key=lambda p: (
                        0 if p[0].account_id == active_acct_id else 1,
                        0 if (pref and p[0].slot_id == pref) else 1,
                        p[0].slot_id,
                        p[0].authuser_index,
                    )
                )
                chosen, cost = free_or_wm[0]
                return chosen, cost, (VISIBLE_WATERMARK_WARNING if chosen.watermark_forced else "")

            if norm_policy == FlowPoolPolicy.FREE_POOL.value:
                if not free_or_wm:
                    return None, 0, "Hết credit Free trong free_pool."
                free_or_wm.sort(
                    key=lambda p: (
                        0 if p[0].account_id == active_acct_id else 1,
                        0 if (pref and p[0].slot_id == pref) else 1,
                        p[0].slot_id,
                        p[0].authuser_index,
                    )
                )
                chosen, cost = free_or_wm[0]
                warn = VISIBLE_WATERMARK_WARNING if (chosen.watermark_forced or chosen.tier == FlowAccountTier.FREE.value) else ""
                return chosen, cost, warn

            # BALANCED
            candidates = eligible if allow_watermarked_free else paid_clean
            if not candidates:
                return None, 0, "Không đủ credit trên tài khoản không watermark."
            candidates.sort(
                key=lambda p: (
                    0 if p[0].account_id == active_acct_id else 1,
                    0 if (pref and p[0].slot_id == pref) else 1,
                    -p[0].remaining_credits,
                    p[0].slot_id,
                    p[0].authuser_index,
                )
            )
            chosen, cost = candidates[0]
            return chosen, cost, (VISIBLE_WATERMARK_WARNING if chosen.watermark_forced else "")

        batches: list[ShotBatchAssignment] = []
        unassigned: list[str] = []
        warnings: list[str] = []
        seen_warnings: set[str] = set()
        total_credits = 0
        current_batch: ShotBatchAssignment | None = None
        active_account_id = ""

        def _add_warn(msg: str) -> None:
            if msg and msg not in seen_warnings:
                seen_warnings.add(msg)
                warnings.append(msg)

        for _, shot in ordered_shots:
            dur = max(1.0, float(getattr(shot, "duration_sec", 5.0) or 5.0))
            chosen, cost, warn = _pick_sim_account(dur, active_account_id)
            _add_warn(warn)
            if chosen is None:
                unassigned.append(str(shot.shot_id))
                continue

            chosen.remaining_credits = max(0, int(chosen.remaining_credits) - int(cost))
            total_credits += int(cost)

            is_chained = bool(
                getattr(shot, "chain_from_prev_last_frame", False)
                or str(getattr(shot, "shot_type", "")).lower() == ShotType.FIRST_LAST_CHAIN.value
            )

            if current_batch is None or current_batch.account_id != chosen.account_id:
                chained_across = bool(current_batch is not None and is_chained)
                current_batch = ShotBatchAssignment(
                    batch_index=len(batches) + 1,
                    slot_id=chosen.slot_id,
                    account_id=chosen.account_id,
                    authuser_index=chosen.authuser_index,
                    tier=chosen.tier,
                    watermark_forced=chosen.watermark_forced,
                    shot_ids=[str(shot.shot_id)],
                    shot_indices=[int(shot.shot_index)],
                    first_last_chain_preserved=True,
                    chained_from_prev_batch=chained_across,
                    estimated_credits=int(cost),
                    shots=[shot],
                )
                batches.append(current_batch)
                active_account_id = chosen.account_id
            else:
                current_batch.shot_ids.append(str(shot.shot_id))
                current_batch.shot_indices.append(int(shot.shot_index))
                current_batch.estimated_credits += int(cost)
                current_batch.shots.append(shot)

        if unassigned:
            _add_warn(
                f"Còn {len(unassigned)} shot chưa đủ credit để xếp lịch: {', '.join(unassigned[:5])}"
            )

        return BatchPlanReport(
            batches=batches,
            unassigned_shots=unassigned,
            warnings=warnings,
            total_estimated_credits=total_credits,
            policy=norm_policy,
            model_mode=str(model_mode or "omni_flash"),
        )


__all__ = [
    "AccountSelectionResult",
    "BatchPlanReport",
    "BatchShotPlanner",
    "DEFAULT_FLOW_TARIFF",
    "DEFAULT_MAX_ACCOUNTS_PER_SLOT",
    "DEFAULT_MIN_CREDIT_THRESHOLD",
    "FlowAccountLedger",
    "FlowAccountRecord",
    "FlowAccountTier",
    "FlowPoolPolicy",
    "LEDGER_FILENAME",
    "PROFILES_DIR_NAME",
    "ShotBatchAssignment",
    "VISIBLE_WATERMARK_WARNING",
    "estimated_shot_cost",
    "ledger_path",
]
