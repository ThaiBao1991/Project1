#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Authenticated Signed TikTok Mobile Feed Client (`src/mobile_signer.py`).

Unlocks "Double-Locked" TikTok videos where:
  1. TikTok Web strips video streams (`isECVideo: 1` TikTok Shop cart videos -> `playAddr == ""`, MP3-only on Web), AND
  2. Anonymous resolvers (`tikwm.com` / anonymous `tiktokv.com`) fail because the author is Private / Followers-Only
     (`privateAccount: true`) or Age-Restricted (`18+`).

Protocol:
  - Endpoint: `GET https://api16-normal-c-alisg.tiktokv.com/aweme/v1/feed/` (`aid=1180`, Trill `35.1.3` / `2023501030`)
  - Atomic Registered 4-Tuple: `(device_id, iid, openudid, cdid)` persisted in `mobile_device.json`
    (with automatic `service/2/device_register/` refresh via `TTEncrypt` + `Gorgon 4404` if `X-TT-System-Error == 26`)
  - Signatures: `X-Gorgon` (`8404`), `X-Argus` (`SM3` + `SIMON-128/256` + `ProtoBuf` + `AES-128-CBC`), `X-Ladon`, `X-Khronos`
  - Pacing: Thread-safe 4.8s spacing + adaptive `429` backoff (`8s -> 16s -> 26s`) to prevent `ratelimit triggered`.

Cryptographic primitives adapted from open-source reference `is-L7N/SignerPy` (MIT License) with:
  - `cryptography` std-ecosystem AES-CBC backend (zero PyCryptodome requirement)
  - Clean 12-line `SHA-512 + AES-128-CBC` `ttencrypt_pack` (eliminates upstream mutable class-list bug)
"""

from __future__ import annotations

import base64
import binascii
import gzip
import hashlib
import json
import os
import random
import secrets
import string
import struct
import threading
import time
import uuid
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple
from urllib.parse import parse_qs, urlencode

import requests
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Trill Asia Android client constants (aid=1180)
MOBILE_AID = 1180
MOBILE_LICENSE_ID = 1611921764
MOBILE_APP_NAME = "trill"
MOBILE_VERSION_NAME = "35.1.3"
MOBILE_VERSION_CODE = "350103"
MOBILE_MANIFEST_VERSION = "2023501030"
MOBILE_SDK_VERSION_STR = "v05.00.06-ov-android"
MOBILE_SDK_VERSION_INT = 167775296
MOBILE_UA = (
    "com.ss.android.ugc.trill/2023501030 "
    "(Linux; U; Android 13; vi_VN; Pixel 7; Build/TQ3A.230805.001; Cronet/58.0.2991.0)"
)

FEED_HOSTS = (
    "api16-normal-c-alisg.tiktokv.com",
    "api16-core-c-alisg.tiktokv.com",
)
REGISTER_HOSTS = (
    "log16-normal-alisg.tiktokv.com",
)

AUTH_COOKIE_KEYS = (
    "sessionid",
    "sessionid_ss",
    "sid_tt",
    "uid_tt",
    "uid_tt_ss",
    "sid_guard",
    "sid_ucp_v1",
    "ssid_ucp_v1",
)

# Verified registered log16 4-tuple pool (kept atomic; scheduled per-device with 26s cooldown)
DEFAULT_DEVICE_TUPLE: Dict[str, str] = {
    "device_id": "7716208584049083922",
    "iid": "7716209493135378194",
    "openudid": "aa026e285d135905",
    "cdid": "4c3d8dd7-b3c9-42df-8465-4adc2c7ca07a",
}
FALLBACK_DEVICE_POOL: Tuple[Dict[str, str], ...] = (
    DEFAULT_DEVICE_TUPLE,
    {
        "device_id": "7716200212075890194",
        "iid": "7716201328539682567",
        "openudid": "e60e9e3c61ad380d",
        "cdid": "85cb2810-5af7-4e19-952a-d1e0b96922be",
    },
    {
        "device_id": "7716211357221307922",
        "iid": "7716212149912487686",
        "openudid": "d158728287c8acc5",
        "cdid": "5e3b85d3-3afb-4060-b49c-b37b44818789",
    },
    {
        "device_id": "7716212871403587080",
        "iid": "7716213826123384582",
        "openudid": "700ebacb25637477",
        "cdid": "a53cd255-c19c-4990-97c9-28273687ccd7",
    },
    {
        "device_id": "7716189477475780104",
        "iid": "7716190336175425298",
        "openudid": "0fa83f4bbde3d740",
        "cdid": "d5d18696-9e8f-40f6-bc09-d57839cd11ac",
    },
)

_ARGUS_SIGN_KEY = (
    b"\xac\x1a\xda\xae\x95\xa7\xaf\x94\xa5\x11J\xb3\xb3\xa9}\xd8"
    b"\x00P\xaa\n91L@R\x8c\xae\xc9RV\xc2\x8c"
)
_ARGUS_SM3_KEY = (
    b"\xfcx\xe0\xa9ez\x0ct\x8c\xe5\x15Y\x90<\xcf\x03"
    b"Q\x0eQ\xd3\xcf\xf22\xd7\x13C\xe8\x8a2\x1cS\x04"
)
_TTENCRYPT_ORD = bytes([
    77, 212, 194, 230, 184, 49, 98, 9, 14, 82, 179, 199, 166, 115, 59, 164,
    28, 178, 70, 43, 130, 154, 181, 138, 25, 107, 57, 219, 87, 23, 117, 36,
    244, 155, 175, 127, 8, 232, 214, 141, 38, 167, 46, 55, 193, 169, 90, 47,
    31, 5, 165, 24, 146, 174, 242, 148, 151, 50, 182, 42, 56, 170, 221, 88,
])

MIN_FEED_INTERVAL_SEC = 14.0
PER_DEVICE_COOLDOWN_OK_SEC = 34.0
PER_DEVICE_COOLDOWN_26_SEC = 45.0
PER_DEVICE_COOLDOWN_429_SEC = 240.0
_FEED_LOCK = threading.Lock()
_LAST_FEED_TS = 0.0
_DEVICE_READY_TS: Dict[str, float] = {}
_POOL_CURSOR = 0
_SHARED_SESSION: Optional[requests.Session] = None


def _get_session() -> requests.Session:
    global _SHARED_SESSION
    if _SHARED_SESSION is None:
        s = requests.Session()
        adapter = requests.adapters.HTTPAdapter(pool_connections=4, pool_maxsize=8)
        s.mount("https://", adapter)
        s.mount("http://", adapter)
        _SHARED_SESSION = s
    return _SHARED_SESSION


# ======================================================================
# 1. CRYPTOGRAPHIC PRIMITIVES (AES-CBC, SM3, SIMON, PROTOBUF, LADON, GORGON, ARGUS, TTENCRYPT)
# ======================================================================
def _pkcs7_pad(data: bytes, block_size: int = 16) -> bytes:
    pad_len = block_size - (len(data) % block_size)
    return data + bytes([pad_len] * pad_len)


def _aes_cbc_encrypt(key: bytes, iv: bytes, plaintext_padded: bytes) -> bytes:
    enc = Cipher(algorithms.AES(key), modes.CBC(iv)).encryptor()
    return enc.update(plaintext_padded) + enc.finalize()


def _rol32(a: int, k: int) -> int:
    k &= 31
    if k == 0:
        return a & 0xFFFFFFFF
    return (((a << k) & 0xFFFFFFFF) | ((a & 0xFFFFFFFF) >> (32 - k))) & 0xFFFFFFFF


def sm3_hash(msg: bytes) -> bytes:
    """GM/T 0004-2012 SM3 256-bit cryptographic hash."""
    iv = [
        0x7380166F, 0x4914B2B9, 0x172442D7, 0xDA8A0600,
        0xA96F30BC, 0x163138AA, 0xE38DEE4D, 0xB0FB0E4E,
    ]
    buf = bytearray(msg)
    orig_bits = len(buf) * 8
    buf.append(0x80)
    while (len(buf) % 64) != 56:
        buf.append(0x00)
    buf.extend(orig_bits.to_bytes(8, "big"))

    v = iv[:]
    for off in range(0, len(buf), 64):
        w = list(struct.unpack(">16I", buf[off : off + 64])) + [0] * 52
        for j in range(16, 68):
            x = w[j - 16] ^ w[j - 9] ^ _rol32(w[j - 3], 15)
            p1 = x ^ _rol32(x, 15) ^ _rol32(x, 23)
            w[j] = (p1 ^ _rol32(w[j - 13], 7) ^ w[j - 6]) & 0xFFFFFFFF
        w1 = [w[j] ^ w[j + 4] for j in range(64)]

        a, b, c, d, e, f, g, h = v
        for j in range(64):
            tj = 0x79CC4519 if j < 16 else 0x7A879D8A
            a12 = _rol32(a, 12)
            ss1 = _rol32((a12 + e + _rol32(tj, j)) & 0xFFFFFFFF, 7)
            ss2 = ss1 ^ a12
            ff = (a ^ b ^ c) if j < 16 else ((a & b) | (a & c) | (b & c))
            gg = (e ^ f ^ g) if j < 16 else ((e & f) | ((~e & 0xFFFFFFFF) & g))
            tt1 = (ff + d + ss2 + w1[j]) & 0xFFFFFFFF
            tt2 = (gg + h + ss1 + w[j]) & 0xFFFFFFFF
            d = c
            c = _rol32(b, 9)
            b = a
            a = tt1
            h = g
            g = _rol32(f, 19)
            f = e
            e = tt2 ^ _rol32(tt2, 9) ^ _rol32(tt2, 17)
        v = [(x ^ y) & 0xFFFFFFFF for x, y in zip((a, b, c, d, e, f, g, h), v)]

    return struct.pack(">8I", *v)


def _rol64(v: int, n: int) -> int:
    n &= 63
    return (((v << n) | (v >> (64 - n))) & 0xFFFFFFFFFFFFFFFF) if n else (v & 0xFFFFFFFFFFFFFFFF)


def _ror64(v: int, n: int) -> int:
    n &= 63
    return (((v >> n) | (v << (64 - n))) & 0xFFFFFFFFFFFFFFFF) if n else (v & 0xFFFFFFFFFFFFFFFF)


def simon_enc(pt: Sequence[int], k: Sequence[int]) -> Tuple[int, int]:
    """SIMON 128/256 block cipher (72 rounds)."""
    key = [0] * 72
    key[0], key[1], key[2], key[3] = (x & 0xFFFFFFFFFFFFFFFF for x in k[:4])
    z_const = 0x3DC94C3A046D678B
    for i in range(4, 72):
        tmp = _ror64(key[i - 1], 3) ^ key[i - 3]
        tmp ^= _ror64(tmp, 1)
        z_bit = (z_const >> ((i - 4) % 62)) & 1
        key[i] = ((~key[i - 4]) & 0xFFFFFFFFFFFFFFFF) ^ tmp ^ z_bit ^ 3

    x0 = pt[0] & 0xFFFFFFFFFFFFFFFF
    x1 = pt[1] & 0xFFFFFFFFFFFFFFFF
    for i in range(72):
        tmp = x1
        f = _rol64(x1, 1) & _rol64(x1, 8)
        x1 = x0 ^ f ^ _rol64(x1, 2) ^ key[i]
        x0 = tmp
    return x0, x1


def _write_varint(out: bytearray, val: int) -> None:
    v = val & 0xFFFFFFFF
    while v >= 0x80:
        out.append((v & 0x7F) | 0x80)
        v >>= 7
    out.append(v & 0x7F)


def encode_protobuf(fields: dict) -> bytes:
    """Deterministic minimal Protobuf wire encoder for Argus bean."""
    out = bytearray()
    for idx, val in fields.items():
        if isinstance(val, int):
            _write_varint(out, (idx << 3) | 0)
            _write_varint(out, val)
        elif isinstance(val, str):
            raw = val.encode("utf-8")
            _write_varint(out, (idx << 3) | 2)
            _write_varint(out, len(raw))
            out.extend(raw)
        elif isinstance(val, (bytes, bytearray)):
            _write_varint(out, (idx << 3) | 2)
            _write_varint(out, len(val))
            out.extend(val)
        elif isinstance(val, dict):
            sub = encode_protobuf(val)
            _write_varint(out, (idx << 3) | 2)
            _write_varint(out, len(sub))
            out.extend(sub)
    return bytes(out)


def ladon_encrypt(
    khronos: int,
    lc_id: int = MOBILE_LICENSE_ID,
    aid: int = MOBILE_AID,
    random_bytes: Optional[bytes] = None,
) -> str:
    """X-Ladon header generator."""
    rnd = random_bytes if (random_bytes and len(random_bytes) == 4) else os.urandom(4)
    md5hex = hashlib.md5(rnd + str(aid).encode("utf-8")).hexdigest().encode("ascii")

    hash_table = bytearray(288)
    hash_table[:32] = md5hex
    temp = [int.from_bytes(hash_table[i * 8 : (i + 1) * 8], "little") for i in range(4)]
    b0, b8 = temp[0], temp[1]
    temp = temp[2:]

    for i in range(0x22):
        x9 = b0
        x8 = (_ror64(b8, 8) + x9) & 0xFFFFFFFFFFFFFFFF
        x8 ^= i
        temp.append(x8)
        x8 ^= _ror64(x9, 61)
        hash_table[(i + 1) * 8 : (i + 2) * 8] = x8.to_bytes(8, "little")
        b0 = x8
        b8 = temp.pop(0)

    raw = f"{int(khronos)}-{lc_id}-{aid}".encode("utf-8")
    padded = bytearray(_pkcs7_pad(raw, 16))
    out = bytearray(4 + len(padded))
    out[:4] = rnd

    for blk in range(0, len(padded), 16):
        d0 = int.from_bytes(padded[blk : blk + 8], "little")
        d1 = int.from_bytes(padded[blk + 8 : blk + 16], "little")
        for i in range(0x22):
            hk = int.from_bytes(hash_table[i * 8 : (i + 1) * 8], "little")
            d1 = (hk ^ ((d0 + _ror64(d1, 8)) & 0xFFFFFFFFFFFFFFFF)) & 0xFFFFFFFFFFFFFFFF
            d0 = (d1 ^ _ror64(d0, 0x3D)) & 0xFFFFFFFFFFFFFFFF
        out[4 + blk : 4 + blk + 8] = d0.to_bytes(8, "little")
        out[4 + blk + 8 : 4 + blk + 16] = d1.to_bytes(8, "little")

    return base64.b64encode(bytes(out)).decode("ascii")


def gorgon_sign(
    params_qs: str,
    unix: int,
    payload: str = "",
    cookie: str = "",
    version: int = 8404,
    rand_pair: Optional[Tuple[int, int]] = None,
) -> Dict[str, str]:
    """Generate X-Gorgon (8404 for feed, 4404 for device_register), X-Khronos, X-SS-Req-Ticket."""
    u_ts = int(unix)
    p_md5 = hashlib.md5(params_qs.encode("utf-8")).digest()[:4]
    d_md5 = hashlib.md5(payload.encode("utf-8")).digest()[:4] if payload else b"\x00\x00\x00\x00"
    c_md5 = hashlib.md5(cookie.encode("utf-8")).digest()[:4] if cookie else b"\x00\x00\x00\x00"
    t_bytes = (u_ts & 0xFFFFFFFF).to_bytes(4, "big")

    if version == 8404:
        gorgon_body = p_md5 + d_md5 + c_md5 + bytes([0x01, 0x01, 0x02, 0x04]) + t_bytes
        r0 = (rand_pair[0] & 0xF0) if rand_pair else (random.randint(0, 254) & 0xF0)
        r1 = (rand_pair[1] & 0xFF) if rand_pair else random.randint(0, 254)
        xg = f"8404{r0:02x}{r1:02x}0000{gorgon_body.hex()}"
    else:
        # 4404 / 8402 bit-reversal chain
        key = [
            0xDF, 0x77, 0xB9, 0x40, 0xB9, 0x9B, 0x84, 0x83, 0xD1, 0xB9,
            0xCB, 0xD1, 0xF7, 0xC2, 0xB9, 0x85, 0xC3, 0xD0, 0xFB, 0xC3,
        ]
        param_list = list(p_md5 + d_md5 + c_md5 + bytes([0x00, 0x06, 0x0B, 0x1C]) + t_bytes)
        eor = [a ^ b for a, b in zip(param_list, key)]
        for i in range(20):
            c_swapped = ((eor[i] & 0x0F) << 4) | ((eor[i] >> 4) & 0x0F)
            d_next = eor[(i + 1) % 20]
            v = c_swapped ^ d_next
            rbit = int(f"{v:08b}"[::-1], 2)
            eor[i] = ((rbit ^ 0xFFFFFFFF) ^ 0x14) & 0xFF
        prefix = "0404b0d30000" if version == 4404 else "840280416000"
        xg = prefix + "".join(f"{b:02x}" for b in eor)

    return {
        "x-ss-req-ticket": str(u_ts * 1000),
        "x-khronos": str(u_ts),
        "x-gorgon": xg,
    }


def argus_sign(
    params_qs: str,
    x_ss_stub: str,
    unix: int,
    aid: int = MOBILE_AID,
    license_id: int = MOBILE_LICENSE_ID,
    sec_device_id: str = "",
    sdk_version_str: str = MOBILE_SDK_VERSION_STR,
    sdk_version_int: int = MOBILE_SDK_VERSION_INT,
    rand_u31: Optional[int] = None,
) -> str:
    """Generate X-Argus signature."""
    parsed = parse_qs(params_qs)
    device_id = (parsed.get("device_id") or ["0"])[0]
    app_ver = (parsed.get("version_name") or [MOBILE_VERSION_NAME])[0]

    body_hash = sm3_hash(bytes.fromhex(x_ss_stub) if x_ss_stub else bytes(16))[:6]
    query_hash = sm3_hash(params_qs.encode("utf-8") if params_qs else bytes(16))[:6]
    sec_tok = sec_device_id or ("AadCFwpTyztA5j9L" + "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(9)))
    rnd_val = rand_u31 if rand_u31 is not None else random.randint(0, 0x7FFFFFFF)

    bean = {
        1: 0x20200929 << 1,
        2: 2,
        3: rnd_val,
        4: str(aid),
        5: str(device_id),
        6: str(license_id),
        7: str(app_ver),
        8: sdk_version_str,
        9: sdk_version_int,
        10: bytes(8),
        11: 0,
        12: (int(unix) << 1) & 0xFFFFFFFF,
        13: body_hash,
        14: query_hash,
        15: {1: 1, 2: 1, 3: 1, 7: 3348294860},
        16: sec_tok,
        20: "none",
        21: 738,
        23: {1: "NX551J", 2: 8196, 4: 2162219008},
        25: 2,
    }
    pb_padded = _pkcs7_pad(encode_protobuf(bean), 16)
    key_words = list(struct.unpack("<4Q", _ARGUS_SM3_KEY[:32]))

    enc_pb = bytearray(len(pb_padded))
    for off in range(0, len(pb_padded), 16):
        pt = struct.unpack("<2Q", pb_padded[off : off + 16])
        c0, c1 = simon_enc(pt, key_words)
        enc_pb[off : off + 8] = c0.to_bytes(8, "little")
        enc_pb[off + 8 : off + 16] = c1.to_bytes(8, "little")

    combined = bytearray(b"\xf2\xf7\xfc\xff\xf2\xf7\xfc\xff" + enc_pb)
    xor_head = combined[:8]
    for i in range(8, len(combined)):
        combined[i] ^= xor_head[i % 8]
    reversed_buf = bytes(combined[::-1])

    b_buf = b"\xa6n\xad\x9fw\x01\xd0\x0c\x18" + reversed_buf + b"ao"
    aes_key = hashlib.md5(_ARGUS_SIGN_KEY[:16]).digest()
    aes_iv = hashlib.md5(_ARGUS_SIGN_KEY[16:]).digest()
    ct = _aes_cbc_encrypt(aes_key, aes_iv, _pkcs7_pad(b_buf, 16))
    return base64.b64encode(b"\xf2\x81" + ct).decode("ascii")


def ttencrypt_pack(json_text: str) -> bytes:
    """Clean 12-line SHA-512 + AES-128-CBC TTEncrypt packer for service/2/device_register/."""
    gz = bytearray(gzip.compress(json_text.encode("utf-8"), compresslevel=9, mtime=0))
    gz[:10] = bytes([31, 139, 8, 0, 0, 0, 0, 0, 0, 0])
    rand32 = os.urandom(32)
    k_iv = hashlib.sha512(hashlib.sha512(rand32).digest() + _TTENCRYPT_ORD).digest()
    plain = hashlib.sha512(bytes(gz)).digest() + bytes(gz)
    ct = _aes_cbc_encrypt(k_iv[:16], k_iv[16:32], _pkcs7_pad(plain, 16))
    return bytes([0x74, 0x63, 0x05, 0x10, 0x00, 0x00]) + rand32 + ct


def sign_mobile_request(
    params_qs: str,
    payload: str = "",
    cookie: str = "",
    aid: int = MOBILE_AID,
    version: int = 8404,
    unix: Optional[int] = None,
    sec_device_id: str = "",
    ladon_rand: Optional[bytes] = None,
    gorgon_rand: Optional[Tuple[int, int]] = None,
    argus_rand: Optional[int] = None,
) -> Dict[str, str]:
    """Generate full signed header dict for TikTok Mobile API."""
    u_ts = int(unix if unix is not None else time.time())
    stub = hashlib.md5(payload.encode("utf-8")).hexdigest().upper() if payload else hashlib.md5(b"").hexdigest().upper()
    headers = gorgon_sign(params_qs, u_ts, payload=payload, cookie=cookie, version=version, rand_pair=gorgon_rand)
    headers["x-ss-stub"] = stub
    headers["x-ladon"] = ladon_encrypt(u_ts, MOBILE_LICENSE_ID, aid, random_bytes=ladon_rand)
    headers["x-argus"] = argus_sign(
        params_qs,
        stub,
        u_ts,
        aid=aid,
        license_id=MOBILE_LICENSE_ID,
        sec_device_id=sec_device_id,
        rand_u31=argus_rand,
    )
    return headers


# ======================================================================
# 2. COOKIE PARSER & ATOMIC 4-TUPLE DEVICE CACHE / AUTO-REGISTRATION
# ======================================================================
def load_cookie_header(cookies_file: Optional[str] = None, raw_cookie_str: str = "") -> str:
    """Load `k=v; ...` cookie header from Netscape cookies.txt or raw cookie string."""
    cookie_map: Dict[str, str] = {}
    if raw_cookie_str:
        for part in raw_cookie_str.split(";"):
            part = part.strip()
            if "=" in part:
                k, v = part.split("=", 1)
                if k.strip() and v.strip():
                    cookie_map[k.strip()] = v.strip()

    if cookies_file and os.path.exists(cookies_file):
        try:
            text = Path(cookies_file).read_text(encoding="utf-8", errors="ignore")
            for raw_line in text.splitlines():
                line = raw_line.strip()
                if not line:
                    continue
                if line.startswith("#HttpOnly_"):
                    line = line[len("#HttpOnly_") :]
                elif line.startswith("#"):
                    continue
                parts = line.split("\t")
                if len(parts) >= 7:
                    domain = parts[0].lower()
                    name = parts[5].strip()
                    val = parts[6].strip()
                    if "tiktok" in domain and name and val:
                        cookie_map[name] = val
        except Exception:
            pass

    # Chỉ giữ các cookie xác thực phiên cốt lõi để tránh tt_session_tlb_tag / odin_tt của Web gây xung đột TLB (sys_err=26)
    filtered = [f"{k}={cookie_map[k]}" for k in AUTH_COOKIE_KEYS if k in cookie_map and cookie_map[k]]
    if filtered:
        return "; ".join(filtered)
    return "; ".join(f"{k}={v}" for k, v in cookie_map.items())


def _resolve_device_cache_path(cookies_file: Optional[str] = None, cache_path: Optional[Path] = None) -> Path:
    if cache_path:
        return Path(cache_path)
    if cookies_file:
        cp = Path(cookies_file).resolve()
        if cp.parent.exists():
            return cp.parent / "mobile_device.json"
    return Path(__file__).resolve().parent.parent / "downloads" / "mobile_device.json"


def load_cached_device(cache_path: Path) -> Dict[str, str]:
    """Load persisted atomic 4-tuple and cross-process per-device cooldowns."""
    now_t = time.time()
    try:
        if cache_path.exists():
            data = json.loads(cache_path.read_text(encoding="utf-8"))
            cd_map = data.get("device_cooldowns")
            if isinstance(cd_map, dict):
                with _FEED_LOCK:
                    for did_k, ts_v in cd_map.items():
                        try:
                            ts_f = float(ts_v)
                            if ts_f > now_t and ts_f > _DEVICE_READY_TS.get(str(did_k), 0.0):
                                _DEVICE_READY_TS[str(did_k)] = ts_f
                        except Exception:
                            pass
            if all(data.get(k) for k in ("device_id", "iid", "openudid", "cdid")) and str(data["device_id"]) != "0":
                return {
                    "device_id": str(data["device_id"]),
                    "iid": str(data["iid"]),
                    "openudid": str(data["openudid"]),
                    "cdid": str(data["cdid"]),
                }
    except Exception:
        pass
    try:
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(
            json.dumps({**DEFAULT_DEVICE_TUPLE, "updated_at": int(now_t), "device_cooldowns": {}}, indent=2),
            encoding="utf-8",
        )
    except Exception:
        pass
    return dict(DEFAULT_DEVICE_TUPLE)


def _persist_device_cooldowns(cache_path: Optional[Path], primary_dev: Dict[str, str]) -> None:
    if not cache_path:
        return
    try:
        now_t = time.time()
        active_cd = {k: round(v, 2) for k, v in _DEVICE_READY_TS.items() if v > now_t}
        cache_path.parent.mkdir(parents=True, exist_ok=True)
        cache_path.write_text(
            json.dumps({**primary_dev, "updated_at": int(now_t), "device_cooldowns": active_cd}, indent=2),
            encoding="utf-8",
        )
    except Exception:
        pass


def register_fresh_device(cache_path: Optional[Path] = None) -> Optional[Dict[str, str]]:
    """Register a brand-new `(device_id, iid, openudid, cdid)` 4-tuple via TTEncrypt if needed."""
    openudid = binascii.hexlify(os.urandom(8)).decode("ascii")
    cdid = str(uuid.uuid4())
    mc = ":".join(f"{random.randint(0, 255):02x}" for _ in range(6))
    now_ms = int(time.time() * 1000)
    now_s = now_ms // 1000

    reg_payload = json.dumps({
        "magic_tag": "ss_app_log",
        "header": {
            "display_name": "TikTok",
            "update_version_code": int(MOBILE_MANIFEST_VERSION),
            "manifest_version_code": int(MOBILE_MANIFEST_VERSION),
            "aid": MOBILE_AID,
            "channel": "googleplay",
            "package": "com.ss.android.ugc.trill",
            "app_version": MOBILE_VERSION_NAME,
            "version_code": int(MOBILE_VERSION_CODE),
            "sdk_version": "3.9.17-bugfix.9",
            "os": "Android",
            "os_version": "13",
            "os_api": "33",
            "device_model": "Pixel 7",
            "device_brand": "Google",
            "device_manufacturer": "Google",
            "cpu_abi": "arm64-v8a",
            "release_build": "5f9640e_20230621",
            "density_dpi": 420,
            "display_density": "xxhdpi",
            "resolution": "2400x1080",
            "language": "vi",
            "mc": mc,
            "timezone": 7,
            "access": "wifi",
            "not_request_sender": 0,
            "rom": "TQ3A.230805.001",
            "rom_version": "TQ3A.230805.001",
            "openudid": openudid,
            "cdid": cdid,
            "sig_hash": "194326e82c84a639a52e5c023116f12a",
            "region": "VN",
            "tz_name": "Asia/Ho_Chi_Minh",
            "tz_offset": 25200,
        },
        "_gen_time": now_ms,
    })

    enc_body = ttencrypt_pack(reg_payload)
    base_params = {
        "aid": str(MOBILE_AID),
        "app_name": MOBILE_APP_NAME,
        "version_code": MOBILE_VERSION_CODE,
        "version_name": MOBILE_VERSION_NAME,
        "device_platform": "android",
        "ssmix": "a",
        "device_type": "Pixel 7",
        "device_brand": "Google",
        "language": "vi",
        "os_api": "33",
        "os_version": "13",
        "openudid": openudid,
        "manifest_version_code": MOBILE_MANIFEST_VERSION,
        "resolution": "1080*2400",
        "dpi": "420",
        "update_version_code": MOBILE_MANIFEST_VERSION,
        "_rticket": str(now_ms),
        "ts": str(now_s),
        "cdid": cdid,
        "ac": "wifi",
        "channel": "googleplay",
        "tt_data": "a",
    }
    reg_qs = urlencode(base_params)
    sign_qs = urlencode({**base_params, "device_id": "0"})
    sig_headers = sign_mobile_request(
        params_qs=sign_qs,
        payload=enc_body.hex(),
        aid=MOBILE_AID,
        version=4404,
        unix=now_s,
    )

    sess = _get_session()
    for host in REGISTER_HOSTS:
        try:
            resp = sess.post(
                f"https://{host}/service/2/device_register/?{reg_qs}",
                data=enc_body,
                headers={
                    "User-Agent": MOBILE_UA,
                    "Content-Type": "application/octet-stream;tt-data=a",
                    **sig_headers,
                },
                timeout=12,
            )
            if resp.status_code != 200:
                continue
            rj = resp.json()
            did = str(rj.get("device_id_str") or rj.get("device_id") or "")
            iid = str(rj.get("install_id_str") or rj.get("install_id") or "")
            if did and iid and did != "0" and iid != "0" and int(rj.get("new_user") or 0) == 1:
                fresh = {"device_id": did, "iid": iid, "openudid": openudid, "cdid": cdid}
                if cache_path:
                    try:
                        cache_path.parent.mkdir(parents=True, exist_ok=True)
                        cache_path.write_text(
                            json.dumps({**fresh, "updated_at": int(time.time())}, indent=2),
                            encoding="utf-8",
                        )
                    except Exception:
                        pass
                return fresh
        except Exception:
            continue
    return None


# ======================================================================
# 3. AUTHENTICATED SIGNED MOBILE FEED RESOLVER & DOWNLOADER
# ======================================================================
def _extract_candidate_streams(video_obj: dict) -> List[str]:
    """Collect valid H.264/HEVC MP4 URLs from mobile aweme `video` dict (excludes bytevc2 & MP3)."""
    cands: List[Tuple[int, int, int, str]] = []

    def _push(addr: Optional[dict], is_hevc: bool, bitrate: int) -> None:
        if not isinstance(addr, dict):
            return
        uk = str(addr.get("url_key") or "").lower()
        if "bytevc2" in uk:
            return
        width = int(addr.get("width") or video_obj.get("width") or 576)
        for u in addr.get("url_list") or []:
            if not u or not isinstance(u, str) or not u.startswith("http"):
                continue
            if ".mp3" in u or "-music-" in u:
                continue
            api_penalty = 1 if "aweme/v1/play" in u else 0
            cands.append((api_penalty, -width, -int(bitrate or 0), u))

    for br in video_obj.get("bit_rate") or []:
        if isinstance(br, dict):
            _push(
                br.get("play_addr"),
                bool(br.get("is_bytevc1") == 1 or br.get("is_h265") == 1),
                int(br.get("bit_rate") or 0),
            )

    _push(video_obj.get("play_addr"), False, int(video_obj.get("bit_rate_val") or 1000000))
    _push(video_obj.get("download_addr"), False, 500000)

    cands.sort(key=lambda t: (t[0], t[1], t[2]))
    deduped: List[str] = []
    seen = set()
    for *_, u in cands:
        if u not in seen:
            seen.add(u)
            deduped.append(u)
    return deduped


def _build_active_pool(primary_dev: Dict[str, str]) -> List[Dict[str, str]]:
    pool: List[Dict[str, str]] = []
    seen = set()
    for d in (primary_dev, *FALLBACK_DEVICE_POOL):
        did = str(d.get("device_id") or "")
        if did and did != "0" and did not in seen:
            seen.add(did)
            pool.append(d)
    return pool


def _paced_signed_feed_fetch(
    vid_id: str,
    dev: Dict[str, str],
    cookie_str: str,
    cache_path: Optional[Path] = None,
) -> Tuple[Optional[dict], Optional[str], str]:
    """
    Execute rate-paced signed `aweme/v1/feed/` across the registered log16 device pool.
    Each device_id enforces a 34s cooldown (45s on TLB sys_err=26, 240s on 429) persisted across runs.
    Returns `(aweme_dict_or_None, sys_err_header, status_reason)`.
    """
    global _LAST_FEED_TS, _POOL_CURSOR
    sess = _get_session()
    pool = _build_active_pool(dev)
    last_reason = "signed_feed_empty"
    last_sys_err: Optional[str] = None
    not_found_hits = 0

    for attempt in range(5):
        with _FEED_LOCK:
            now_pre = time.time()
            # Select device with earliest ready timestamp (breaking ties via round-robin cursor)
            best_idx = 0
            best_ready = float("inf")
            for offset in range(len(pool)):
                idx = (_POOL_CURSOR + offset) % len(pool)
                r_ts = _DEVICE_READY_TS.get(pool[idx]["device_id"], 0.0)
                if r_ts < best_ready:
                    best_ready = r_ts
                    best_idx = idx
            chosen_dev = pool[best_idx]
            _POOL_CURSOR = (best_idx + 1) % len(pool)

            target_ts = max(best_ready, _LAST_FEED_TS + MIN_FEED_INTERVAL_SEC)
            if target_ts > now_pre:
                time.sleep(target_ts - now_pre)

            now_ms = int(time.time() * 1000)
            now_s = now_ms // 1000
            q_params = {
                "aid": str(MOBILE_AID),
                "app_name": MOBILE_APP_NAME,
                "version_code": MOBILE_VERSION_CODE,
                "version_name": MOBILE_VERSION_NAME,
                "device_platform": "android",
                "ssmix": "a",
                "device_type": "Pixel 7",
                "device_brand": "Google",
                "language": "vi",
                "os_api": "33",
                "os_version": "13",
                "openudid": chosen_dev["openudid"],
                "cdid": chosen_dev["cdid"],
                "device_id": chosen_dev["device_id"],
                "iid": chosen_dev["iid"],
                "manifest_version_code": MOBILE_MANIFEST_VERSION,
                "resolution": "1080*2400",
                "dpi": "420",
                "update_version_code": MOBILE_MANIFEST_VERSION,
                "ac": "wifi",
                "channel": "googleplay",
                "carrier_region": "VN",
                "sys_region": "VN",
                "region": "VN",
                "app_language": "vi",
                "timezone_name": "Asia/Ho_Chi_Minh",
                "timezone_offset": "25200",
                "_rticket": str(now_ms),
                "ts": str(now_s),
                "aweme_id": str(vid_id),
            }
            qs = urlencode(q_params)
            sig = sign_mobile_request(
                params_qs=qs,
                payload="",
                cookie=cookie_str,
                aid=MOBILE_AID,
                version=8404,
                unix=now_s,
            )
            host = FEED_HOSTS[attempt % len(FEED_HOSTS)]
            headers = {
                "User-Agent": MOBILE_UA,
                "Accept-Encoding": "gzip, deflate",
                **sig,
            }
            if cookie_str:
                headers["Cookie"] = cookie_str

            try:
                resp = sess.get(
                    f"https://{host}/aweme/v1/feed/?{qs}",
                    headers=headers,
                    timeout=15,
                )
                done_ts = time.time()
                _LAST_FEED_TS = done_ts
            except Exception as e:
                done_ts = time.time()
                _LAST_FEED_TS = done_ts
                _DEVICE_READY_TS[chosen_dev["device_id"]] = done_ts + 15.0
                last_reason = f"signed_feed_net_err: {type(e).__name__}"
                continue

            last_sys_err = resp.headers.get("X-TT-System-Error")
            raw = gzip.decompress(resp.content) if resp.content[:2] == b"\x1f\x8b" else resp.content

            if resp.status_code == 429 or b"ratelimit" in raw[:64].lower():
                _DEVICE_READY_TS[chosen_dev["device_id"]] = done_ts + PER_DEVICE_COOLDOWN_429_SEC
                _persist_device_cooldowns(cache_path, dev)
                last_reason = "signed_feed_429_ratelimit"
                continue

            if last_sys_err == "26":
                _DEVICE_READY_TS[chosen_dev["device_id"]] = done_ts + PER_DEVICE_COOLDOWN_26_SEC
                _persist_device_cooldowns(cache_path, dev)
                last_reason = "signed_feed_sys_err_26"
                continue

            _DEVICE_READY_TS[chosen_dev["device_id"]] = done_ts + PER_DEVICE_COOLDOWN_OK_SEC
            _persist_device_cooldowns(cache_path, dev)

        if resp.status_code != 200 or not raw.lstrip().startswith(b"{"):
            last_reason = f"signed_feed_http_{resp.status_code}"
            continue

        try:
            data = json.loads(raw.decode("utf-8", errors="replace"))
        except Exception:
            last_reason = "signed_feed_bad_json"
            continue

        aweme_list = data.get("aweme_list") or []
        matched = next((x for x in aweme_list if str(x.get("aweme_id")) == str(vid_id)), None)
        if matched:
            return matched, None, ""

        # Live origin reached (sys_err is None): retry once on a second device in case edge omitted insertion once
        not_found_hits += 1
        status_code = data.get("status_code")
        last_reason = f"signed_feed_not_found(status={status_code})"
        if not_found_hits >= 2:
            return None, None, last_reason

    return None, last_sys_err, last_reason


def resolve_and_download_via_signed_mobile_feed(
    vid_id: str,
    target_mp4: Path,
    validate_mp4_fn,
    cookies_file: Optional[str] = None,
    raw_cookie_str: str = "",
    cache_path: Optional[Path] = None,
) -> Tuple[Optional[Path], Optional[dict], str]:
    """
    Resolve and download `vid_id` via Authenticated Signed Mobile Feed (`Gorgon 8404` + `Argus` + `Ladon`).
    Validates downloaded MP4 with `validate_mp4_fn` (`ISO BMFF 'vide'` track check).
    Returns `(target_mp4_or_None, metadata_dict_or_None, error_reason)`.
    """
    vid_id = str(vid_id).strip()
    if not vid_id.isdigit():
        return None, None, "invalid_video_id"

    cookie_str = load_cookie_header(cookies_file=cookies_file, raw_cookie_str=raw_cookie_str)
    dev_cache = _resolve_device_cache_path(cookies_file=cookies_file, cache_path=cache_path)
    dev = load_cached_device(dev_cache)

    aweme, sys_err, err_reason = _paced_signed_feed_fetch(vid_id, dev, cookie_str, cache_path=dev_cache)
    if aweme is None and sys_err == "26":
        fresh_dev = register_fresh_device(cache_path=dev_cache)
        if fresh_dev:
            # Newly minted log16 device needs ~90s before TLB syncs; record cooldown for future calls
            _DEVICE_READY_TS[fresh_dev["device_id"]] = time.time() + 90.0

    if not aweme:
        return None, None, err_reason or "signed_mobile_feed_no_match"

    if aweme.get("image_post_info") and (aweme["image_post_info"].get("images") or []):
        return None, None, "photo_slideshow_post"

    video_obj = aweme.get("video") or {}
    cand_urls = _extract_candidate_streams(video_obj)
    if not cand_urls:
        return None, None, "signed_mobile_feed_no_video_streams"

    sess = _get_session()
    dl_headers = {"User-Agent": MOBILE_UA}
    if cookie_str:
        dl_headers["Cookie"] = cookie_str

    target_mp4 = Path(target_mp4)
    target_mp4.parent.mkdir(parents=True, exist_ok=True)

    for cu in cand_urls[:4]:
        try:
            dl = sess.get(cu, headers=dl_headers, timeout=45)
            if dl.status_code in (200, 206) and len(dl.content) >= 8192:
                target_mp4.write_bytes(dl.content)
                if validate_mp4_fn(target_mp4):
                    cover_u = (
                        ((video_obj.get("origin_cover") or {}).get("url_list") or [""])[0]
                        or ((video_obj.get("cover") or {}).get("url_list") or [""])[0]
                    )
                    auth = aweme.get("author") or {}
                    stats = aweme.get("statistics") or {}
                    dur_raw = int(video_obj.get("duration") or 0)
                    dur_sec = dur_raw // 1000 if dur_raw > 1000 else dur_raw
                    meta = {
                        "id": vid_id,
                        "title": aweme.get("desc") or "",
                        "uploader": auth.get("unique_id") or "",
                        "uploader_id": str(auth.get("uid") or ""),
                        "duration": dur_sec,
                        "timestamp": int(aweme.get("create_time") or 0),
                        "view_count": int(stats.get("play_count") or 0),
                        "like_count": int(stats.get("digg_count") or 0),
                        "comment_count": int(stats.get("comment_count") or 0),
                        "thumbnail": cover_u,
                    }
                    return target_mp4, meta, ""
                target_mp4.unlink(missing_ok=True)
        except Exception:
            target_mp4.unlink(missing_ok=True)
            continue

    return None, None, "signed_mobile_feed_stream_had_no_video_track"
