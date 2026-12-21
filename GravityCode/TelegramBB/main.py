#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""TelegramBB — Đăng ký & kiểm tra tài khoản Telegram (miễn phí, Telethon).

Các lệnh:
  python main.py register [--phone +84...] [--first ...] [--last ...]
  python main.py check
  python main.py list
"""
from __future__ import annotations

import argparse
import asyncio
import json
import sys
import time
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SESSIONS_DIR = BASE_DIR / "sessions"
CONFIG_PATH = BASE_DIR / "config.json"
PHONES_PATH = BASE_DIR / "phones.txt"
MAX_CODE_RETRY = 3
CODE_FILE_TIMEOUT = 900  # chờ mã trong file tối đa 15 phút

try:
    from telethon import TelegramClient
    from telethon.errors import (
        FloodWaitError,
        PhoneCodeExpiredError,
        PhoneCodeInvalidError,
        PhoneNumberUnoccupiedError,
        SessionPasswordNeededError,
    )
except ImportError:
    print("[!] Chưa cài telethon. Chạy: pip install -r requirements.txt")
    sys.exit(1)


# ---------------------------------------------------------------- config ----
def load_config() -> dict:
    if not CONFIG_PATH.exists():
        print("[!] Chưa có config.json. "
              "Copy config.example.json -> config.json rồi nhập api_id/api_hash.")
        sys.exit(1)
    try:
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"[!] config.json không phải JSON hợp lệ: {exc}")
        sys.exit(1)
    if not cfg.get("api_id") or not cfg.get("api_hash"):
        print("[!] Chưa nhập api_id/api_hash. "
              "Lấy miễn phí tại https://my.telegram.org -> API development tools.")
        sys.exit(1)
    return cfg


def read_phones(explicit: str | None) -> list[str]:
    if explicit:
        return [explicit]
    if not PHONES_PATH.exists():
        return []
    phones: list[str] = []
    for line in PHONES_PATH.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        phones.append(line)
    return phones


def normalize_phone(raw: str) -> str:
    """'84 901-234.567' -> '+84901234567'."""
    p = "".join(ch for ch in raw.strip() if ch.isdigit() or ch == "+")
    p = p.replace("+", "")
    if p.startswith("00"):
        p = p[2:]
    return "+" + p


# ------------------------------------------------------------ đăng ký -------
def _iter_codes(phone: str, code: str | None, code_file: Path | None):
    """Sinh mã xác nhận: --code, --code-file (chờ file), hoặc nhập tay."""
    if code:
        yield code
        return
    if code_file is not None:
        print(f"[...] {phone} - chờ mã trong file {code_file.name} "
              f"(tối đa {CODE_FILE_TIMEOUT // 60} phút)...")
        deadline = time.monotonic() + CODE_FILE_TIMEOUT
        last: str | None = None
        while time.monotonic() < deadline:
            try:
                content = code_file.read_text(encoding="utf-8").strip()
            except OSError:
                content = ""
            if content and content != last:
                last = content
                yield content
            time.sleep(2)
        return
    for attempt in range(1, MAX_CODE_RETRY + 1):
        entered = input(f"[{phone}] Nhập mã code SMS "
                        f"(lần {attempt}/{MAX_CODE_RETRY}): ").strip()
        if entered:
            yield entered


async def _login_with_code(client: TelegramClient, phone: str, cfg: dict,
                           first: str | None, last: str | None,
                           code: str | None = None,
                           code_file: Path | None = None) -> bool:
    """Nhập mã SMS -> đăng nhập hoặc đăng ký mới. Trả về True nếu thành công."""
    for entered in _iter_codes(phone, code, code_file):
        try:
            await client.sign_in(phone=phone, code=entered)
            return True
        except PhoneNumberUnoccupiedError:
            first_name = (first or cfg.get("first_name") or "").strip()
            if not first_name:
                if code_file is not None:
                    print("  [!] Số chưa có tài khoản, cần nhập họ/tên thủ công.")
                    return False
                first_name = input("  Họ/tên đệm: ").strip()
            last_name = (last if last is not None
                         else cfg.get("last_name", "")).strip()
            try:
                await client.sign_up(code=entered,
                                     first_name=first_name or "User",
                                     last_name=last_name,
                                     phone=phone)
                return True
            except Exception as exc:
                print(f"  [!] Đăng ký thất bại: {type(exc).__name__}: {exc}")
                return False
        except SessionPasswordNeededError:
            if code_file is not None:
                print("  [!] Tài khoản bật 2FA - phải nhập mật khẩu thủ công.")
                return False
            password = input("  Tài khoản bật 2FA - nhập mật khẩu: ")
            try:
                await client.sign_in(password=password)
                return True
            except Exception as exc:
                print(f"  [!] Mật khẩu 2FA sai: {type(exc).__name__}")
                return False
        except (PhoneCodeInvalidError, PhoneCodeExpiredError) as exc:
            print(f"  [!] Mã không đúng/hết hạn ({type(exc).__name__}). Thử lại...")
    return False


async def register_phones(phones: list[str], cfg: dict,
                          first: str | None, last: str | None,
                          code: str | None = None,
                          code_file: Path | None = None) -> int:
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    ok = skip = fail = 0
    for raw in phones:
        phone = normalize_phone(raw)
        session_path = SESSIONS_DIR / phone.lstrip("+")
        client = TelegramClient(str(session_path), cfg["api_id"], cfg["api_hash"])
        try:
            await client.connect()
            if await client.is_user_authorized():
                me = await client.get_me()
                print(f"[SKIP] {phone} đã có tài khoản (id={me.id})")
                skip += 1
                continue
            print(f"[...] {phone} - đang gửi mã xác minh...")
            sent = await client.send_code_request(phone)
            stype = getattr(sent, "type", None)
            channel = type(stype).__name__ if stype is not None else "không rõ"
            print(f"[...] {phone} - Telegram sẽ chuyển mã qua: {channel} "
                  "(SentCodeTypeSms = SMS, SentCodeTypeApp = app Telegram)")
            if not await _login_with_code(client, phone, cfg, first, last,
                                          code=code, code_file=code_file):
                print(f"[FAIL] {phone} - không nhập đúng mã code.")
                fail += 1
                continue
            me = await client.get_me()
            print(f"[OK] {phone} -> id={me.id}, "
                  f"tên={me.first_name} {me.last_name or ''}".rstrip())
            ok += 1
        except FloodWaitError as exc:
            print(f"[FAIL] {phone} - Telegram yêu cầu chờ {exc.seconds} giây. "
                  "Chạy lại sau.")
            fail += 1
        except Exception as exc:  # noqa: BLE001 - hiển thị mọi lỗi cho người dùng
            print(f"[FAIL] {phone} - {type(exc).__name__}: {exc}")
            fail += 1
        finally:
            try:
                await client.disconnect()
            except Exception:  # noqa: BLE001
                pass
    print(f"\nKết quả: {ok} thành công, {skip} bỏ qua, {fail} thất bại.")
    return 0 if fail == 0 else 1


# ------------------------------------------------------------ kiểm tra ------
async def check_sessions(cfg: dict) -> int:
    sessions = sorted(SESSIONS_DIR.glob("*.session"))
    if not sessions:
        print("Chưa có session nào. Chạy: python main.py register")
        return 1
    ok = bad = 0
    for sp in sessions:
        client = TelegramClient(str(sp.with_suffix("")),
                                cfg["api_id"], cfg["api_hash"])
        try:
            await client.connect()
            if not await client.is_user_authorized():
                print(f"[HẾT] {sp.name} - session không còn hợp lệ (đăng ký lại).")
                bad += 1
                continue
            me = await client.get_me()
            print(f"[OK] {me.phone or sp.stem}  id={me.id}  "
                  f"tên={me.first_name} {me.last_name or ''}".rstrip())
            ok += 1
        except Exception as exc:  # noqa: BLE001
            print(f"[FAIL] {sp.name} - {type(exc).__name__}: {exc}")
            bad += 1
        finally:
            try:
                await client.disconnect()
            except Exception:  # noqa: BLE001
                pass
    print(f"\nTổng: {ok} OK, {bad} lỗi.")
    return 0 if bad == 0 else 1


def list_sessions() -> int:
    SESSIONS_DIR.mkdir(parents=True, exist_ok=True)
    files = sorted(SESSIONS_DIR.glob("*.session"))
    if not files:
        print("Chưa có session nào.")
        return 1
    for f in files:
        print(f"  {f.name}  ({f.stat().st_size} bytes)")
    print(f"Tổng: {len(files)} session.")
    return 0


# ----------------------------------------------------------------- main -----
def main() -> int:
    parser = argparse.ArgumentParser(
        prog="telegrambb",
        description="Đăng ký & kiểm tra tài khoản Telegram (miễn phí, Telethon).")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p_reg = sub.add_parser("register", help="đăng ký tài khoản mới")
    p_reg.add_argument("--phone", help="đăng ký 1 số (mặc định: đọc phones.txt)")
    p_reg.add_argument("--first", help="họ/tên đệm (ghi đè config)")
    p_reg.add_argument("--last", help="tên (ghi đè config)")
    p_reg.add_argument("--code", help="mã SMS (bỏ qua hỏi nhập tay)")
    p_reg.add_argument("--code-file",
                       help="chờ mã xuất hiện trong file này (dùng khi chạy nền)")

    sub.add_parser("check", help="kiểm tra các session đã lưu")
    sub.add_parser("list", help="liệt kê file session")

    args = parser.parse_args()

    if args.cmd == "list":
        return list_sessions()

    cfg = load_config()

    if args.cmd == "register":
        phones = read_phones(args.phone)
        if not phones:
            print("Danh sách số trống. Thêm SĐT vào phones.txt "
                  "(mỗi dòng 1 số, ví dụ +84901234567) hoặc dùng --phone.")
            return 1
        code_file = Path(args.code_file) if args.code_file else None
        return asyncio.run(register_phones(phones, cfg, args.first, args.last,
                                           code=args.code,
                                           code_file=code_file))

    if args.cmd == "check":
        return asyncio.run(check_sessions(cfg))

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n[!] Dừng theo yêu cầu.")
        sys.exit(130)
