#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Real-Browser End-to-End Verification for Custom TikTok Downloader (addon/myfaveTTT-custom).
Spins up a temporary local HTTPS www.tiktok.com server, loads the unpacked extension into
Microsoft Edge (Chromium), and verifies:
  1. SecureContext injection of c.js + s.js + aside#myfaveTTT-container + #myfaveTTT-badge
  2. Zero FirebaseError (@ a50 / uud12 / nus45) and zero Jsf340 (app-BoCWV0-O.js > 300 KB loaded)
  3. Exact 1x message relay [0, 7, 4] through rl.html/r.js (no 4x duplicate listener)
  4. Full-stack Native Messaging roundtrip: https://www.tiktok.com -> c.js -> b.js -> Python Native Host
  5. Floating Standalone/Auto-Rescue diagnostic modal opens & closes cleanly
  6. Live UI click on 'Download all my Favorites' -> transitions cleanly to 'Choose folder'
"""
import datetime
import http.server
import shutil
import socket
import ssl
import sys
import tempfile
import threading
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ADDON_DIR = PROJECT_ROOT / "addon" / "myfaveTTT-custom"


def _generate_self_signed_cert(cert_path: Path, key_path: Path) -> None:
    from cryptography import x509
    from cryptography.hazmat.primitives import hashes, serialization
    from cryptography.hazmat.primitives.asymmetric import rsa
    from cryptography.x509.oid import NameOID

    key = rsa.generate_private_key(public_exponent=65537, key_size=2048)
    subject = issuer = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "www.tiktok.com")])
    now = datetime.datetime.now(datetime.timezone.utc)
    cert = (
        x509.CertificateBuilder()
        .subject_name(subject)
        .issuer_name(issuer)
        .public_key(key.public_key())
        .serial_number(x509.random_serial_number())
        .not_valid_before(now - datetime.timedelta(days=1))
        .not_valid_after(now + datetime.timedelta(days=2))
        .add_extension(
            x509.SubjectAlternativeName([x509.DNSName("www.tiktok.com")]),
            critical=False,
        )
        .sign(key, hashes.SHA256())
    )
    key_path.write_bytes(
        key.private_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PrivateFormat.TraditionalOpenSSL,
            encryption_algorithm=serialization.NoEncryption(),
        )
    )
    cert_path.write_bytes(cert.public_bytes(serialization.Encoding.PEM))


MOCK_TIKTOK_HTML = """<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8" />
  <title>TikTok - Make Your Day</title>
  <script>
    window.__$UNIVERSAL_DATA$__ = {
      "__DEFAULT_SCOPE__": {
        "webapp.app-context": {
          "language": "vi",
          "region": "VN",
          "wid": "7300000000000000000",
          "odinId": "7300000000000000001",
          "webIdCreatedTime": 1700000000,
          "user": {
            "uid": "7123456789012345678",
            "uniqueId": "tester_offline_vn",
            "nickName": "Offline Verifier",
            "secUid": "MS4wLjABAAAA_offline_verify_secuid",
            "region": "VN"
          }
        },
        "webapp.biz-context": {
          "os": "windows",
          "domains": {
            "mTApi": "https://www.tiktok.com",
            "rootApi": "https://www.tiktok.com"
          }
        }
      }
    };
    window.__e2eRelayedDir3 = [];
    window.__e2eStaticAssetsLen = 0;
    window.__e2ePageErrors = [];
    window.addEventListener('error', function(e){
      window.__e2ePageErrors.push('ERR: ' + String(e && e.message || e));
    });
    window.addEventListener('unhandledrejection', function(e){
      window.__e2ePageErrors.push('REJ: ' + String(e && e.reason && e.reason.message || e.reason || e));
    });
    window.addEventListener('message', function(e){
      if(e && e.data && e.data.direction === 3){
        window.__e2eRelayedDir3.push(e.data.type);
        if(e.data.type === 4 && e.data.payload && e.data.payload.appJs){
          window.__e2eStaticAssetsLen = e.data.payload.appJs.length;
        }
      }
    });
  </script>
</head>
<body style="margin:0;background:#121212;color:#eee;font-family:sans-serif;">
  <div id="app-header" style="padding:24px;"><h2>TikTok HTTPS Live Verification</h2></div>
</body>
</html>
"""


class _QuietHandler(http.server.BaseHTTPRequestHandler):
    collect_attempts = []
    uncollected_ids = []
    gone_ids = set()
    undigged_ids = []
    rate_limited_once = set()
    native_db_deleted = set()
    probe_collect_ids = []
    verify_list_calls = 0
    last_digg_aid = ""
    enable_mobile_listcollection = False
    mobile_gateway_error = False
    mobile_aweme_ids = []
    mobile_list_device_ids = []
    mobile_list_gorgons = []
    action_captcha_once = False
    verify_captcha_once = False
    verify_ratelimit_budget = 0
    collect_post_count = 0
    raw_unsigned_posts = 0
    simulate_mode = "normal"

    def _send_empty(self, content_type: str = "text/plain", extra_headers: dict = None, http_status: int = 200):
        self.send_response(http_status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", "0")
        if extra_headers:
            for hk, hv in extra_headers.items():
                self.send_header(hk, hv)
        self.end_headers()

    def _send_json(self, obj: dict, extra_headers: dict = None, http_status: int = 200):
        import json as _json
        raw = _json.dumps(obj).encode("utf-8")
        self.send_response(http_status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(raw)))
        if extra_headers:
            for hk, hv in extra_headers.items():
                self.send_header(hk, hv)
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        import urllib.parse
        if "/aweme/v1/aweme/listcollection/" in self.path:
            if not _QuietHandler.enable_mobile_listcollection:
                self.send_response(404)
                self.send_header("Content-Type", "text/plain")
                self.send_header("Content-Length", "9")
                self.end_headers()
                self.wfile.write(b"not_found")
                return
            if _QuietHandler.mobile_gateway_error:
                self._send_json({"message": "error", "data": {"description": "gateway_error"}})
                return
            qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            _QuietHandler.mobile_list_device_ids.append((qs.get("device_id") or [""])[0])
            _QuietHandler.mobile_list_gorgons.append(self.headers.get("x-gorgon") or "")
            self._send_json({
                "status_code": 0,
                "has_more": 0,
                "cursor": 0,
                "aweme_list": [
                    {
                        "aweme_id": x,
                        "desc": f"mobile_item_{x}",
                        "author": {"uid": "100", "unique_id": "mob_u", "nickname": "Mob", "sec_uid": "SEC_MOB"},
                    }
                    for x in _QuietHandler.mobile_aweme_ids
                ],
            })
            return
        if "/api/user/collect/item_list/" in self.path:
            if _QuietHandler.simulate_mode == "verify_http_403_no_status_code":
                self._send_json({"error": "waf_blocked"}, http_status=403)
                return
            if _QuietHandler.simulate_mode == "verify_http_200_empty_dict":
                self._send_json({})
                return
            if _QuietHandler.simulate_mode == "captcha_pause_resume_e2e":
                rem_items = [
                    {"id": x, "author": {"uniqueId": f"cap_{x}", "secUid": f"SEC_{x}"}}
                    for x in ("791001", "791002")
                    if x not in _QuietHandler.native_db_deleted
                ]
                if not rem_items:
                    # Protobuf omitempty empty-list response (itemList key intentionally omitted!)
                    self._send_json({"statusCode": 0, "status_code": 0, "hasMore": False, "cursor": "0"})
                else:
                    self._send_json({"statusCode": 0, "status_code": 0, "hasMore": False, "cursor": "0", "itemList": rem_items})
                return
            if _QuietHandler.simulate_mode == "verify_captcha_pause_resume_e2e":
                if _QuietHandler.verify_captcha_once and "792001" in _QuietHandler.native_db_deleted:
                    self._send_json({"type": "verify", "code": 10000})
                    return
                rem_v = [
                    {"id": "792001", "author": {"uniqueId": "vcap_1", "secUid": "SEC_VC1"}}
                    for _ in (1,)
                    if "792001" not in _QuietHandler.native_db_deleted
                ]
                if not rem_v:
                    self._send_json({"statusCode": 0, "hasMore": False, "cursor": "0"})
                else:
                    self._send_json({"statusCode": 0, "hasMore": False, "cursor": "0", "itemList": rem_v})
                return
            if _QuietHandler.simulate_mode == "circuit_breaker_8_items":
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": [{"id": f"79400{i}", "author": {"uniqueId": f"cb_{i}", "secUid": f"SEC_CB{i}"}} for i in range(1, 9)],
                })
                return
            if _QuietHandler.simulate_mode == "probe_slow_list_450ms":
                time.sleep(0.45)
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": [{"id": "796001", "author": {"uniqueId": "slow_u", "secUid": "SEC_SL"}}],
                })
                return
            if _QuietHandler.simulate_mode == "page2_verify_ratelimit_recovery":
                qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
                cur = (qs.get("cursor") or ["0"])[0]
                if cur != "0" and "795017" in _QuietHandler.native_db_deleted and _QuietHandler.verify_ratelimit_budget > 0:
                    _QuietHandler.verify_ratelimit_budget -= 1
                    self._send_json({"statusCode": 2150, "status_code": 2150, "status_msg": "rate_limit"})
                    return
                keep_16 = [{"id": f"7950{i:02d}", "author": {"uniqueId": f"k16_{i}", "secUid": f"SEC_K16_{i}"}} for i in range(1, 17)]
                tail_p2 = (
                    []
                    if "795017" in _QuietHandler.native_db_deleted
                    else [{"id": "795017", "author": {"uniqueId": "dl_p2_target", "secUid": "SEC_P2T"}}]
                )
                if cur == "0":
                    has_more = len(tail_p2) > 0
                    self._send_json({
                        "statusCode": 0,
                        "hasMore": has_more,
                        "cursor": "1796601008" if has_more else "0",
                        "itemList": keep_16,
                    })
                else:
                    self._send_json({
                        "statusCode": 0,
                        "hasMore": False,
                        "cursor": "0",
                        "itemList": tail_p2,
                    })
                return
            if _QuietHandler.simulate_mode == "verify_list_http_500":
                _QuietHandler.verify_list_calls += 1
                if _QuietHandler.verify_list_calls == 1:
                    self._send_json({
                        "statusCode": 0,
                        "hasMore": False,
                        "cursor": "0",
                        "itemList": [{"id": "788801", "author": {"uniqueId": "err_list_u", "secUid": "SEC_EL"}}],
                    })
                else:
                    self._send_json({"statusCode": 500, "status_msg": "internal_error"}, http_status=500)
                return
            if _QuietHandler.simulate_mode in ("probe_frozen_with_keep10", "probe_unlocked_with_dead_10241"):
                keep_10 = [{"id": f"75000000000000000{i:02d}", "author": {"uniqueId": f"keep_{i}", "secUid": f"SEC_K{i}"}} for i in range(1, 11)]
                tail_ids = (
                    ["7549011469715639570", "7549011469715639571"]
                    if _QuietHandler.simulate_mode == "probe_frozen_with_keep10"
                    else ["7549011469715639569", "7549011469715639570", "7549011469715639571"]
                )
                tail_items = [
                    {"id": tid, "author": {"uniqueId": f"dl_{tid[-3:]}", "secUid": f"SEC_{tid[-3:]}"}}
                    for tid in tail_ids
                    if tid not in _QuietHandler.native_db_deleted
                ]
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": (keep_10 + tail_items)[:16],
                })
                return
            if _QuietHandler.simulate_mode == "auth_expired_56009":
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": [
                        {"id": "777001", "author": {"uniqueId": "auth_a", "secUid": "SEC_AA"}},
                        {"id": "777002", "author": {"uniqueId": "auth_b", "secUid": "SEC_AB"}},
                    ],
                })
                return
            if _QuietHandler.simulate_mode == "mid_run_freeze_at_5":
                items_12 = [
                    {"id": f"76600{i:02d}", "author": {"uniqueId": f"mid_{i}", "secUid": f"SEC_M{i}"}}
                    for i in range(1, 13)
                    if f"76600{i:02d}" not in _QuietHandler.native_db_deleted
                ]
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": items_12,
                })
                return
            if _QuietHandler.simulate_mode == "native_sdk_multipage_db_filter":
                qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
                cur = (qs.get("cursor") or ["0"])[0]
                full_items = (
                    [{"id": f"75000000000000000{i:02d}", "author": {"uniqueId": f"keep_{i}", "secUid": f"SEC_K{i}"}} for i in range(1, 11)]
                    + [
                        {"id": "7549011469715639570", "author": {"uniqueId": "mi17102001", "secUid": "SEC_MI"}},
                        {"id": "7549011469715639571", "author": {"uniqueId": "dl_two", "secUid": "SEC_D2"}},
                        {"id": "7549011469715639572", "author": {"uniqueId": "dl_gone_400", "secUid": "SEC_D3"}},
                        {"id": "7549011469715639573", "author": {"uniqueId": "dl_page2", "secUid": "SEC_D4"}},
                    ]
                )
                remaining = [x for x in full_items if x["id"] not in _QuietHandler.native_db_deleted]
                if cur == "0":
                    page_slice = remaining[:12]
                    has_more = len(remaining) > 12
                    self._send_json({
                        "statusCode": 0,
                        "hasMore": has_more,
                        "cursor": "1796601008" if has_more else "0",
                        "itemList": page_slice,
                    })
                else:
                    page_slice = remaining[12:]
                    self._send_json({
                        "statusCode": 0,
                        "hasMore": False,
                        "cursor": "0",
                        "itemList": page_slice,
                    })
                return
            if _QuietHandler.simulate_mode in ("ticket_guard_1104", "fake_zero_no_delete"):
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": [
                        {"id": "799901", "author": {"uniqueId": "phantom_a", "secUid": "SEC_PA"}},
                        {"id": "799902", "author": {"uniqueId": "phantom_b", "secUid": "SEC_PB"}},
                    ],
                })
                return
            all_favs = [
                {"id": "700001", "author": {"uniqueId": "shop_a", "secUid": "SEC_A"}},
                {"id": "700002", "author": {"uniqueId": "shop_b", "secUid": "SEC_B"}},
                {"id": "700003", "author": {"uniqueId": "gone_c", "secUid": "SEC_C"}},
                {"id": "700004", "author": {"uniqueId": "shop_d", "secUid": "SEC_D"}},
            ]
            removed_set = set(_QuietHandler.uncollected_ids) | _QuietHandler.gone_ids
            self._send_json({
                "statusCode": 0,
                "hasMore": False,
                "cursor": "0",
                "itemList": [x for x in all_favs if x["id"] not in removed_set],
            })
            return
        if "/api/favorite/item_list/" in self.path:
            if _QuietHandler.simulate_mode == "verify_http_200_empty_dict":
                self._send_json({})
                return
            if _QuietHandler.simulate_mode == "digg_silent_reject_is_digg_0":
                self._send_json({
                    "statusCode": 0,
                    "hasMore": False,
                    "cursor": "0",
                    "itemList": [
                        {"id": "880001", "author": {"uniqueId": "frozen_like_a", "secUid": "SEC_FLA"}},
                        {"id": "880002", "author": {"uniqueId": "frozen_like_b", "secUid": "SEC_FLB"}},
                    ],
                })
                return
            all_likes = [
                {"id": "800001", "author": {"uniqueId": "like_a", "secUid": "SEC_LA"}},
                {"id": "800002", "author": {"uniqueId": "like_b", "secUid": "SEC_LB"}},
            ]
            removed_likes = set(_QuietHandler.undigged_ids)
            self._send_json({
                "statusCode": 0,
                "hasMore": False,
                "cursor": "0",
                "itemList": [x for x in all_likes if x["id"] not in removed_likes],
            })
            return
        body = MOCK_TIKTOK_HTML.encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        import urllib.parse
        length = int(self.headers.get("Content-Length") or 0)
        body_txt = self.rfile.read(length).decode("utf-8", errors="replace") if length > 0 else ""
        # Enforce zero POST body and no forged x-secsdk-csrf-token (exact Akamai/secsdk requirement!)
        if length != 0 or body_txt or self.headers.get("x-secsdk-csrf-token"):
            raw = b"<HTML><HEAD><TITLE>403 Forbidden</TITLE></HEAD></HTML>"
            self.send_response(403)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(raw)))
            self.end_headers()
            self.wfile.write(raw)
            return

        qs = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        if "/api/item/collect/" in self.path:
            vid = (qs.get("itemId") or [""])[0]
            act = (qs.get("action") or [""])[0]
            if vid and act == "2" and "aweme_id" not in qs:
                if _QuietHandler.simulate_mode == "circuit_breaker_8_items":
                    if not self.headers.get("tt-ticket-guard-client-data"):
                        _QuietHandler.raw_unsigned_posts += 1
                    self._send_json({"statusCode": 0, "status_code": 0, "status_msg": ""})
                    return
                if _QuietHandler.simulate_mode == "captcha_pause_resume_e2e":
                    _QuietHandler.collect_post_count += 1
                    if _QuietHandler.action_captcha_once:
                        _QuietHandler.action_captcha_once = False
                        self._send_json({"type": "verify", "code": 10000})
                        return
                    _QuietHandler.native_db_deleted.add(vid)
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "verify_captcha_pause_resume_e2e":
                    _QuietHandler.collect_post_count += 1
                    _QuietHandler.native_db_deleted.add(vid)
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "page2_verify_ratelimit_recovery":
                    _QuietHandler.collect_post_count += 1
                    _QuietHandler.native_db_deleted.add(vid)
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "verify_list_http_500":
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "probe_frozen_with_keep10":
                    _QuietHandler.probe_collect_ids.append(vid)
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "probe_unlocked_with_dead_10241":
                    _QuietHandler.probe_collect_ids.append(vid)
                    _QuietHandler.native_db_deleted.add(vid)
                    if vid == "7549011469715639569":
                        self._send_json(
                            {"statusCode": 10241, "status_code": 10241, "status_msg": "VideoDeleted"},
                            extra_headers={"tt-ticket-guard-result": "0"},
                            http_status=400,
                        )
                        return
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "auth_expired_56009":
                    self._send_json(
                        {"statusCode": 56009, "status_code": 56009, "status_msg": "BlockedAndLogout"},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "mid_run_freeze_at_5":
                    if len(_QuietHandler.native_db_deleted) < 4:
                        _QuietHandler.native_db_deleted.add(vid)
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "native_sdk_multipage_db_filter":
                    # Enforce real TikTok SecureSDK requirement: ONLY mutate DB if tt-ticket-guard-client-data was attached by nativeHttp!
                    has_tg_client = bool(self.headers.get("tt-ticket-guard-client-data"))
                    if not has_tg_client:
                        # Reproduce real TikTok silent drop when raw window.fetch omits tt-ticket-guard-*!
                        self._send_json({"statusCode": 0, "status_code": 0, "status_msg": ""})
                        return
                    if vid == "7549011469715639572":
                        # Simulate real TikTok HTTP 400 + statusCode=10201 (nativeHttp rejects Response object R!)
                        _QuietHandler.native_db_deleted.add(vid)
                        self._send_json(
                            {"statusCode": 10201, "status_code": 10201, "status_msg": ""},
                            extra_headers={"tt-ticket-guard-result": "0"},
                            http_status=400,
                        )
                        return
                    _QuietHandler.native_db_deleted.add(vid)
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                if _QuietHandler.simulate_mode == "ticket_guard_1104":
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "1104"},
                    )
                    return
                if _QuietHandler.simulate_mode == "fake_zero_no_delete":
                    self._send_json(
                        {"statusCode": 0, "status_code": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                _QuietHandler.collect_attempts.append(vid)
                # Simulate real TikTok VideoLikeFreq (status_code=2150) on first attempt of 700002
                if vid == "700002" and vid not in _QuietHandler.rate_limited_once:
                    _QuietHandler.rate_limited_once.add(vid)
                    self._send_json({"statusCode": 2150, "status_code": 2150, "status_msg": "You are tapping too fast."})
                    return
                # Simulate already-deleted video on TikTok (status_code=2054) for 700003
                if vid == "700003":
                    _QuietHandler.gone_ids.add(vid)
                    self._send_json({"statusCode": 2054, "status_code": 2054, "status_msg": "Video unavailable"})
                    return
                _QuietHandler.uncollected_ids.append(vid)
                self._send_json({"statusCode": 0, "status_code": 0, "status_msg": ""}, extra_headers={"tt-ticket-guard-result": "0"})
                return
        if "/api/commit/item/digg/" in self.path:
            vid = (qs.get("aweme_id") or [""])[0]
            tp = (qs.get("type") or [""])[0]
            ch = (qs.get("channel_id") or [""])[0]
            _QuietHandler.last_digg_aid = (qs.get("aid") or [""])[0]
            if vid and tp == "0" and ch == "3" and "itemId" not in qs:
                if _QuietHandler.simulate_mode == "bdturing_header_empty_200":
                    self._send_empty(
                        content_type="text/plain; charset=utf-8",
                        extra_headers={"bdturing-verify": '{"code":10000}'},
                    )
                    return
                if _QuietHandler.simulate_mode == "digg_empty_text_1104":
                    self._send_empty(
                        content_type="text/plain; charset=utf-8",
                        extra_headers={"tt-ticket-guard-result": "1104"},
                    )
                    return
                if _QuietHandler.simulate_mode == "digg_empty_json_1104":
                    self._send_empty(
                        content_type="application/json; charset=utf-8",
                        extra_headers={"tt-ticket-guard-result": "1104"},
                    )
                    return
                if _QuietHandler.simulate_mode == "digg_silent_reject_is_digg_0":
                    self._send_json(
                        {"status_code": 0, "is_digg": 0, "status_msg": ""},
                        extra_headers={"tt-ticket-guard-result": "0"},
                    )
                    return
                _QuietHandler.undigged_ids.append(vid)
                self._send_json({"status_code": 0, "is_digg": 1, "status_msg": ""})
                return
        self._send_json({"status_code": 10201, "status_msg": f"bad_params:{self.path}"})

    def log_message(self, fmt, *args):
        pass


def main() -> int:
    from selenium import webdriver

    if not (ADDON_DIR / "manifest.json").exists():
        print(f"FAIL: Missing {ADDON_DIR / 'manifest.json'}")
        return 1

    tmp_root = Path(tempfile.mkdtemp(prefix="ttt_e2e_"))
    driver = None
    httpd = None
    try:
        cert_file = tmp_root / "cert.pem"
        key_file = tmp_root / "key.pem"
        _generate_self_signed_cert(cert_file, key_file)

        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]
        sock.close()

        httpd = http.server.ThreadingHTTPServer(("127.0.0.1", port), _QuietHandler)
        ssl_ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
        ssl_ctx.load_cert_chain(certfile=str(cert_file), keyfile=str(key_file))
        httpd.socket = ssl_ctx.wrap_socket(httpd.socket, server_side=True)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()

        driver = None
        for _drv_try in range(2):
            profile_dir = tmp_root / f"edge_profile_{_drv_try}"
            profile_dir.mkdir(parents=True, exist_ok=True)
            opts = webdriver.EdgeOptions()
            opts.add_argument("--headless=new")
            opts.add_argument("--disable-gpu")
            opts.add_argument("--window-size=1440,900")
            opts.add_argument("--ignore-certificate-errors")
            opts.add_argument("--allow-insecure-localhost")
            opts.add_argument("--no-first-run")
            opts.add_argument("--no-default-browser-check")
            opts.add_argument("--host-resolver-rules=MAP www.tiktok.com 127.0.0.1")
            opts.add_argument(f"--user-data-dir={profile_dir}")
            opts.add_argument(f"--load-extension={ADDON_DIR}")
            try:
                driver = webdriver.Edge(options=opts)
                break
            except Exception:
                if _drv_try == 1:
                    raise
                time.sleep(1.0)
        driver.set_script_timeout(20)
        driver.get(f"https://www.tiktok.com:{port}/")

        # Wait up to 8s for full UI <-> r.js <-> s.js handshake
        deadline = time.time() + 8.0
        state = {}
        while time.time() < deadline:
            state = driver.execute_script(
                """
                return {
                  secure: window.isSecureContext,
                  aside: !!document.getElementById('myfaveTTT-container'),
                  badge: !!document.getElementById('myfaveTTT-badge'),
                  relayed: window.__e2eRelayedDir3 || [],
                  appJsLen: window.__e2eStaticAssetsLen || 0,
                  proSynced: !!(window.__tttInternal && window.__tttInternal.O && window.__tttInternal.O.u && window.__tttInternal.O.u.profile && window.__tttInternal.O.u.profile.uid),
                  errs: window.__e2ePageErrors || []
                };
                """
            )
            if state.get("proSynced") and state.get("appJsLen", 0) > 300000 and 4 in state.get("relayed", []):
                break
            time.sleep(0.3)

        print(f"[E2E 1] SecureContext={state.get('secure')} | aside={state.get('aside')} | badge={state.get('badge')} | page_errs={state.get('errs')}")
        print(f"[E2E 2] Relayed dir=3 sequence={state.get('relayed')} | appJsLen={state.get('appJsLen')} bytes | proSynced={state.get('proSynced')}")

        assert state.get("secure") is True, "Expected HTTPS SecureContext"
        assert state.get("aside") is True, "Missing aside#myfaveTTT-container"
        assert state.get("badge") is True, "Missing #myfaveTTT-badge"
        assert not state.get("errs"), f"Unexpected page errors: {state.get('errs')}"
        assert state.get("relayed") == [0, 7, 4], f"Expected exact 1x [0, 7, 4] relay, got {state.get('relayed')}"
        assert state.get("appJsLen", 0) > 300000, f"Offline viewer app.js missing or truncated: {state.get('appJsLen')}"
        assert state.get("proSynced") is True, "s.js O.u profile did not sync from UI user_doc_snapshot"

        # Verify Native Messaging bridge roundtrip via window.__tttCallSW -> c.js -> b.js -> com.mytiktok.downloader
        native_ping = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttCallSW('PYTHON_FALLBACK_DOWNLOAD', { action: 'ping' }, 8000).then(done);
            """
        )
        print(f"[E2E 3] Native Host ping roundtrip: {native_ping}")
        assert isinstance(native_ping, dict) and native_ping.get("success") is True and native_ping.get("status") == "ok" and native_ping.get("version") == "1.13.9", (
            f"Native Host ping failed or wrong version: {native_ping}"
        )

        # Verify MV3 Service Worker Pure-JS + WebCrypto Signed Mobile Feed (8404 + Argus + Ladon) matches Python byte-for-byte + HTTP Bridge health version!
        sys.path.insert(0, str(PROJECT_ROOT / "src"))
        import bridge_server as bs
        import mobile_signer as ms
        import urllib.request as _ureq

        ephemeral_bridge = bs.start_bridge_background(port=0)
        assert ephemeral_bridge is not None, "Failed to start ephemeral bridge_server for health check"
        try:
            b_port = ephemeral_bridge.server_address[1]
            import json as _bjson
            health_obj = _bjson.loads(_ureq.urlopen(f"http://127.0.0.1:{b_port}/api/bridge/health", timeout=3).read().decode("utf-8"))
            assert health_obj.get("ok") is True and health_obj.get("version") == "1.13.9", f"Bridge /api/bridge/health version mismatch: {health_obj}"
        finally:
            ephemeral_bridge.shutdown()
            ephemeral_bridge.server_close()

        vec_qs = "aid=1180&app_name=trill&version_name=35.1.3&device_id=7716189477475780104&aweme_id=7653551283324062996"
        vec_ck = "sessionid=abc123def456; sid_tt=9988776655"
        py_sig = ms.sign_mobile_request(
            params_qs=vec_qs,
            payload="",
            cookie=vec_ck,
            aid=1180,
            version=8404,
            unix=1765000000,
            sec_device_id="AadCFwpTyztA5j9L123456789",
            ladon_rand=bytes.fromhex("31323334"),
            gorgon_rand=(0x80, 0x42),
            argus_rand=123456789,
        )
        sw_sig_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttCallSW('TEST_MOBILE_SIGNER_VECTOR', {
              paramsQs: arguments[0],
              payloadStr: '',
              cookieStr: arguments[1],
              aid: 1180,
              version: 8404,
              unixSec: 1765000000,
              secDeviceId: 'AadCFwpTyztA5j9L123456789',
              ladonRandHex: '31323334',
              gorgonRand: [0x80, 0x42],
              argusRand: 123456789
            }, 8000).then(done);
            """,
            vec_qs,
            vec_ck,
        )
        print(f"[E2E 3B] SW Mobile Signer 8404 byte-for-byte parity: {sw_sig_res.get('success') if isinstance(sw_sig_res, dict) else sw_sig_res}")
        assert isinstance(sw_sig_res, dict) and sw_sig_res.get("success") is True, f"SW signer failed: {sw_sig_res}"
        assert sw_sig_res.get("headers") == py_sig, (
            f"SW vs Python signature mismatch!\nSW: {sw_sig_res.get('headers')}\nPY: {py_sig}"
        )

        # Verify floating badge modal opens and closes cleanly
        driver.execute_script("document.getElementById('myfaveTTT-badge').click();")
        time.sleep(0.25)
        modal_ok = driver.execute_script(
            """
            const box = document.getElementById('myfaveTTT-error-box');
            const ok = !!(box && box.style.display === 'block' && box.innerText.includes('TIKTOK STANDALONE'));
            const closeBtn = document.getElementById('ttt-btn-close');
            if(closeBtn) closeBtn.click();
            return ok;
            """
        )
        print(f"[E2E 4] Floating diagnostic modal opened cleanly: {modal_ok}")
        assert modal_ok is True, "Floating modal failed to open"

        # Switch into aside -> iframe#myfaveTTT (rl.html) -> iframe#ui (ui/index.html)
        driver.switch_to.frame("myfaveTTT")
        driver.switch_to.frame("ui")

        ui_text_before = driver.execute_script("return document.body.innerText;")
        print("[E2E 5] Sidebar UI initial screen:", " | ".join(line.strip() for line in ui_text_before.splitlines() if line.strip()))
        assert "FirebaseError" not in ui_text_before and "Something went wrong" not in ui_text_before, (
            f"UI showed error screen:\n{ui_text_before}"
        )
        assert "Download all my Favorites" in ui_text_before, f"Missing Favorites button:\n{ui_text_before}"
        assert "Dọn Favorites / Likes trên TikTok" in ui_text_before, f"Missing Sidebar Cleanup button:\n{ui_text_before}"

        # Click Sidebar Cleanup button and verify Unthrottled SW_SLEEP + Background Tab Execution + Rate-Limit 2150 Auto-Recovery
        driver.execute_script("document.getElementById('ttt-sidebar-cleanup-btn').click();")
        time.sleep(0.4)
        driver.switch_to.default_content()
        tiktok_handle = driver.current_window_handle

        # [E2E 5A] Verify SW_SLEEP + instant 0ms SW_SLEEP_CANCEL
        sleep_test = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              const t0 = performance.now();
              await window.__tttUnthrottledSleep(350);
              const swElapsed = Math.round(performance.now() - t0);

              let aborted = false;
              const t1 = performance.now();
              setTimeout(() => { aborted = true; window.__tttWakeInterruptibleSleeps(); }, 120);
              await window.__tttUnthrottledSleep(8000, () => aborted);
              const cancelElapsed = Math.round(performance.now() - t1);
              done({ swElapsed, cancelElapsed });
            })();
            """
        )
        print(f"[E2E 5A] SW_SLEEP & instant cancel timing: {sleep_test}")
        assert 280 <= sleep_test["swElapsed"] <= 1500, f"SW_SLEEP inaccurate: {sleep_test}"
        assert sleep_test["cancelElapsed"] < 1000, f"SW_SLEEP_CANCEL did not wake immediately: {sleep_test}"

        # Start Favorites Cleanup on TikTok tab, then IMMEDIATELY switch to a foreground blank tab
        # so the TikTok tab runs occluded in the background while hitting status_code=2150!
        start_info = driver.execute_script(
            """
            const modal = document.getElementById('myfaveTTT-cleanup-modal');
            if(!modal || modal.style.display !== 'block') return { error: 'cleanup_modal_not_open' };
            const defaultOk = (
              window.__tttCleanupState.batchLimit === 0
              && window.__tttCleanupState.onlyDownloaded === false
              && window.__tttCleanupState.speedProfile === 'adaptive'
            );
            window.__tttRateLimitCooldownOverrideSec = 2;
            window.__tttCleanupMinDelayOverrideMs = 150;
            window.__tttVerifyFastRetryMs = 60;
            document.getElementById('ttt-cl-start').click();
            const hasStep2 = !!document.getElementById('ttt-cl-confirm-yes');
            if(!hasStep2) return { error: 'missing_2step_confirm' };
            document.getElementById('ttt-cl-confirm-yes').click();
            return {
              defaultOk: defaultOk,
              hasStep2: hasStep2,
              keepAliveOnStart: window.__tttKeepAliveActive,
              layersOnStart: window.__tttKeepAliveLayers
            };
            """
        )
        assert start_info.get("defaultOk") is True, f"Unexpected cleanup defaults: {start_info}"
        assert start_info.get("keepAliveOnStart") is True, f"KeepAlive did not engage on start: {start_info}"

        # Switch browser focus to a brand-new foreground tab while TikTok tab executes in background!
        driver.switch_to.new_window("tab")
        bg_other_tab = driver.current_window_handle
        driver.get("about:blank")
        time.sleep(3.6)  # Allow background tab to hit 2150, wait 2s cooldown via SW_SLEEP, retry 700002, and finish!

        driver.close()
        driver.switch_to.window(tiktok_handle)

        cleanup_e2e = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              const deadline = Date.now() + 8000;
              while(window.__tttCleanupState.running && Date.now() < deadline){
                await new Promise(r => setTimeout(r, 150));
              }
              const favRes = {
                scanned: window.__tttCleanupState.scanned,
                removed: window.__tttCleanupState.removed,
                failed: window.__tttCleanupState.failed,
                cooldownCount: window.__tttCleanupState.cooldownCount,
                adaptiveFactor: window.__tttCleanupState.adaptiveFactor,
                keepAliveAfterFinish: window.__tttKeepAliveActive
              };

              // Run 2: Switch to Likes tab and run Unlimited Wipe All (must remove both Likes via XHR aweme_id!)
              document.getElementById('ttt-cl-tab-like').click();
              document.getElementById('ttt-cl-start').click();
              document.getElementById('ttt-cl-confirm-yes').click();
              while(window.__tttCleanupState.running){
                await new Promise(r => setTimeout(r, 150));
              }
              const likeRes = {
                removed: window.__tttCleanupState.removed,
                failed: window.__tttCleanupState.failed,
                keepAliveAfterLikes: window.__tttKeepAliveActive
              };

              document.getElementById('ttt-cl-close').click();
              done({
                startInfo: arguments[0],
                favRes: favRes,
                likeRes: likeRes,
                errs: window.__e2ePageErrors || []
              });
            })();
            """,
            start_info,
        )
        print(
            f"[E2E 5B] Background Tab + Rate-Limit 2150 Auto-Recovery E2E: {cleanup_e2e} | "
            f"Attempts={_QuietHandler.collect_attempts} | Uncollected={_QuietHandler.uncollected_ids} | Undigged={_QuietHandler.undigged_ids}"
        )
        assert cleanup_e2e.get("favRes") == {
            "scanned": 4,
            "removed": 4,
            "failed": 0,
            "cooldownCount": 1,
            "adaptiveFactor": 1.25,
            "keepAliveAfterFinish": False,
        }, f"Favorites background + 2150 recovery failed: {cleanup_e2e}"
        assert cleanup_e2e.get("likeRes") == {
            "removed": 2,
            "failed": 0,
            "keepAliveAfterLikes": False,
        }, f"Likes XHR cleanup failed: {cleanup_e2e}"
        assert _QuietHandler.collect_attempts == ["700001", "700002", "700002", "700003", "700004"], (
            f"700002 was not retried cleanly after 2150 cooldown: {_QuietHandler.collect_attempts}"
        )
        assert _QuietHandler.uncollected_ids == ["700001", "700002", "700004"]
        assert _QuietHandler.undigged_ids == ["800001", "800002"]

        # [E2E 5C] Verify Ticket-Guard Silent-Drop (tt-ticket-guard-result: 1104 with fake status_code=0) is BLOCKED immediately!
        _QuietHandler.simulate_mode = "ticket_guard_1104"
        tg_guard_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = false;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const st = window.__tttCleanupState;
              done({
                removed: st.removed,
                failed: st.failed,
                haltedByError: st.haltedByError,
                statusText: st.statusText
              });
            })();
            """
        )
        print(f"[E2E 5C] Ticket-Guard 1104 Silent-Drop Blocked E2E: {tg_guard_res}")
        assert tg_guard_res["removed"] == 0 and tg_guard_res["failed"] == 1 and tg_guard_res["haltedByError"] is True, (
            f"Ticket-Guard 1104 fake-0 was not blocked: {tg_guard_res}"
        )
        assert "1104" in tg_guard_res["statusText"], f"Expected 1104 warning in statusText: {tg_guard_res}"

        # [E2E 5D] Verify Server-Side Fake-0 Persistence Guard (__tttVerifyRemovedOnServer catches item remaining in list!)
        _QuietHandler.simulate_mode = "fake_zero_no_delete"
        fake_zero_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = false;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const st = window.__tttCleanupState;
              const clBtn = document.getElementById('ttt-cl-close');
              if(clBtn) clBtn.click();
              done({
                removed: st.removed,
                failed: st.failed,
                haltedByError: st.haltedByError,
                statusText: st.statusText
              });
            })();
            """
        )
        _QuietHandler.simulate_mode = "normal"
        print(f"[E2E 5D] Server-Side Fake-0 Persistence Blocked E2E: {fake_zero_res}")
        assert fake_zero_res["removed"] == 0 and fake_zero_res["failed"] == 1 and fake_zero_res["haltedByError"] is True, (
            f"Server-side fake-0 persistence was not caught: {fake_zero_res}"
        )

        # [E2E 5E & 5F] Verify Native Webpack HTTP Client (__LOADABLE_LOADED_CHUNKS__ -> 345146 + 239034 3-SDK pre-warm + HTTP 400 10201 Response rejection + Multi-Page DB Filter keeping 10 & removing 4 incl. 7549011469715639570!)
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.simulate_mode = "native_sdk_multipage_db_filter"
        native_sdk_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              // Simulate TikTok Web Webpack 5 chunk runtime (__LOADABLE_LOADED_CHUNKS__) with lazy SDKs 239034 + fetch@tiktok/webapp-common 345146
              window._FETCH_SDK_INIT_SECSDK = false;
              window._FETCH_SDK_INIT_CTHULHU = false;
              window._FETCH_SDK_INIT_ZTI = false;
              window.__tttSkipTokenBeat = true;
              if(window.__tttResetNativeWpHttp) window.__tttResetNativeWpHttp();

              const wpModules = {
                '239034': function(mod, exp){
                  const flagCheck = '_FETCH_SDK_INIT_CTHULHU' + '_FETCH_SDK_INIT_ZTI';
                  void flagCheck;
                  exp.Qf = { load: async () => { window._FETCH_SDK_INIT_SECSDK = true; } };
                  exp.er = { load: async () => { window._FETCH_SDK_INIT_CTHULHU = true; } };
                  exp.ZC = { load: async () => { window._FETCH_SDK_INIT_ZTI = true; } };
                },
                '345146': function(mod, exp){
                  const tag = 'fetch@tiktok/webapp-common:beforeHandleQuery:csrfToken';
                  void tag;
                  const options = {
                    onJsonResponse: async function(ctx){
                      ctx.json.__headers = { url: ctx.response.url };
                      return ctx.json;
                    }
                  };
                  const client = {
                    options: options,
                    appContext: null,
                    isPageVisible: false,
                    isFocus: false,
                    get csrfToken(){ return this.appContext ? this.appContext.csrfToken : ''; },
                    init: async function(){
                      this.appContext = { csrfToken: 'NATIVE_CSRF_36', user: { secUid: 'SEC_USER_BNB' } };
                    },
                    get: async function(url, opts){
                      const u = new URL(url, location.origin);
                      const q = (opts && opts.query) || {};
                      Object.keys(q).forEach(k => u.searchParams.set(k, String(q[k])));
                      const r = await window.fetch(u.toString(), { method: 'GET', credentials: 'include', cache: 'no-store' });
                      if(r.status >= 400) return Promise.reject(r);
                      const j = await r.json();
                      return this.options.onJsonResponse({ response: r, config: opts, json: j });
                    },
                    post: async function(url, opts){
                      const u = new URL(url, location.origin);
                      const q = (opts && opts.query) || {};
                      Object.keys(q).forEach(k => u.searchParams.set(k, String(q[k])));
                      const hdrs = Object.assign({}, (opts && opts.headers) || {});
                      if(window._FETCH_SDK_INIT_ZTI && window._FETCH_SDK_INIT_CTHULHU){
                        hdrs['tt-ticket-guard-client-data'] = 'VALID_ECDSA_TICKET_CERT';
                        hdrs['tt-ticket-guard-version'] = '2';
                      }
                      const r = await window.fetch(u.toString(), { method: 'POST', credentials: 'include', headers: hdrs });
                      if(r.status >= 400) return Promise.reject(r);
                      const ct = String(r.headers.get('content-type') || '').toLowerCase();
                      if(!ct.includes('application/json')) return r.text();
                      try {
                        const j = await r.json();
                        return this.options.onJsonResponse({ response: r, config: opts, json: j });
                      } catch(_e){
                        return Promise.reject(r);
                      }
                    }
                  };
                  exp.h = client;
                }
              };
              const wpCache = {};
              function wpReq(id){
                if(!wpCache[id]){
                  const m = { exports: {} };
                  wpModules[id](m, m.exports, wpReq);
                  wpCache[id] = m.exports;
                }
                return wpCache[id];
              }
              wpReq.m = wpModules;
              window.__LOADABLE_LOADED_CHUNKS__ = [];
              window.__LOADABLE_LOADED_CHUNKS__.push = function(entry){
                if(Array.isArray(entry) && typeof entry[2] === 'function') entry[2](wpReq);
                return Array.prototype.push.call(this, entry);
              };

              // Populate DB filter set matching user's D:\\dlvideott scenario (10 newer items NOT in DB, 4 items IN DB incl. 7549011469715639570)
              window.__tttCleanupState.localDb = {
                folderName: 'dlvideott',
                bookmarked: new Set([
                  '7549011469715639570',
                  '7549011469715639571',
                  '7549011469715639572',
                  '7549011469715639573'
                ]),
                likes: new Set()
              };
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = true;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const st = window.__tttCleanupState;
              done({
                sdkFlags: {
                  sec: !!window._FETCH_SDK_INIT_SECSDK,
                  cthulhu: !!window._FETCH_SDK_INIT_CTHULHU,
                  zti: !!window._FETCH_SDK_INIT_ZTI
                },
                scanned: st.scanned,
                removed: st.removed,
                skippedNotInDb: st.skippedNotInDb,
                failed: st.failed,
                haltedByError: st.haltedByError,
                statusText: st.statusText
              });
            })().catch(e => done({ error: String(e && e.stack || e) }));
            """
        )
        _QuietHandler.simulate_mode = "normal"
        print(f"[E2E 5E/5F] Native Webpack SDK + Multi-Page DB Filter (10 kept / 4 removed incl. 400-10201) E2E: {native_sdk_res}")
        assert native_sdk_res["sdkFlags"] == {"sec": True, "cthulhu": True, "zti": True}, f"SDKs not pre-warmed: {native_sdk_res}"
        assert (
            native_sdk_res["scanned"] == 14
            and native_sdk_res["removed"] == 4
            and native_sdk_res["skippedNotInDb"] == 10
            and native_sdk_res["failed"] == 0
            and native_sdk_res["haltedByError"] is False
        ), f"Native SDK multi-page DB filter failed: {native_sdk_res}"
        assert _QuietHandler.native_db_deleted == {
            "7549011469715639570",
            "7549011469715639571",
            "7549011469715639572",
            "7549011469715639573",
        }, f"Server DB mismatch: {_QuietHandler.native_db_deleted}"
        assert "24–72h" in fake_zero_res["statusText"] and "1104" not in fake_zero_res["statusText"], (
            f"Expected accurate 24-72h anti-spam write-freeze diagnosis when tg=0, got: {fake_zero_res['statusText']}"
        )

        # [E2E 5G] Verify Empty HTTP 200 Non-JSON tt-ticket-guard=1104 capture (both text/plain & empty application/json) + Likes is_digg=0 silent reject + aid=1988 + Zero blind UI click when nativeHttp is active!
        _QuietHandler.simulate_mode = "digg_empty_text_1104"
        empty_txt_1104 = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttApiUnmarkItem({ id: '880001' }, 'likes').then(done);
            """
        )
        _QuietHandler.simulate_mode = "digg_empty_json_1104"
        empty_json_1104 = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttApiUnmarkItem({ id: '880002' }, 'likes').then(done);
            """
        )
        _QuietHandler.last_digg_aid = ""
        _QuietHandler.simulate_mode = "digg_silent_reject_is_digg_0"
        likes_silent_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              let decoyClicks = 0;
              const decoyWrap = document.createElement('div');
              decoyWrap.id = 'e2e-decoy-browse';
              decoyWrap.setAttribute('data-e2e', 'browse-video');
              decoyWrap.innerHTML = '<button id="e2e-decoy-like-btn" aria-pressed="true"><span data-e2e="browse-like-icon"></span></button>';
              document.body.appendChild(decoyWrap);
              document.getElementById('e2e-decoy-like-btn').addEventListener('click', () => { decoyClicks++; });

              window.__tttCleanupState.target = 'likes';
              window.__tttCleanupState.onlyDownloaded = false;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const st = window.__tttCleanupState;
              decoyWrap.remove();
              done({
                removed: st.removed,
                failed: st.failed,
                haltedByError: st.haltedByError,
                statusText: st.statusText,
                decoyClicks: decoyClicks
              });
            })();
            """
        )
        _QuietHandler.simulate_mode = "normal"
        print(
            f"[E2E 5G] Empty-200 TG-1104 (text={empty_txt_1104.get('tgCode')}, jsonErr={empty_json_1104.get('tgCode')}) "
            f"| Likes aid={_QuietHandler.last_digg_aid} | Likes is_digg=0 & Zero Blind UI Click: {likes_silent_res}"
        )
        assert empty_txt_1104.get("ticketGuardFailed") is True and empty_txt_1104.get("tgCode") == "1104", f"Missed text/plain 1104: {empty_txt_1104}"
        assert empty_json_1104.get("ticketGuardFailed") is True and empty_json_1104.get("tgCode") == "1104", f"Missed empty json 1104: {empty_json_1104}"
        assert _QuietHandler.last_digg_aid == "1988", f"Expected explicit aid=1988 on likes nativeHttp post, got {_QuietHandler.last_digg_aid!r}"
        assert (
            likes_silent_res["removed"] == 0
            and likes_silent_res["failed"] == 1
            and likes_silent_res["haltedByError"] is True
            and likes_silent_res["decoyClicks"] == 0
            and "is_digg=0" in likes_silent_res["statusText"]
        ), f"Likes is_digg=0 or UI click guard failed: {likes_silent_res}"

        # [E2E 5H] Verify __tttVerifyRemovedOnServer False-Positive Immunity on List Error + SW_LIST_COLLECTION Fallback + 5-Device Pool Rotation (__poolCursor)
        _QuietHandler.verify_list_calls = 0
        _QuietHandler.enable_mobile_listcollection = False
        _QuietHandler.simulate_mode = "verify_list_http_500"
        verify_unavail_job = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = false;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const st = window.__tttCleanupState;
              done({
                removed: st.removed,
                failed: st.failed,
                haltedByError: st.haltedByError,
                statusText: st.statusText
              });
            })();
            """
        )
        # Now enable real Signed Mobile SW_LIST_COLLECTION fallback while Web list keeps returning HTTP 500!
        _QuietHandler.enable_mobile_listcollection = True
        _QuietHandler.mobile_list_device_ids.clear()
        _QuietHandler.mobile_list_gorgons.clear()
        _QuietHandler.mobile_aweme_ids = ["788801", "788802"]  # 788801 still on phone -> must catch fake deletion!
        mob_fb_still_there = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttVerifyRemovedOnServer('bookmarked', '788801', '0', true).then(done);
            """
        )
        _QuietHandler.mobile_aweme_ids = ["788802"]  # 788801 gone on phone -> SW_LIST_COLLECTION confirms removal!
        mob_fb_gone = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttVerifyRemovedOnServer('bookmarked', '788801', '0', true).then(done);
            """
        )
        # Make one more SW_LIST_COLLECTION call so we have >= 4 consecutive calls to prove __poolCursor device rotation
        driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttCallSW('SW_LIST_COLLECTION', { cursor: '0', count: 16, localTestOrigin: location.origin }, 10000).then(done);
            """
        )
        _QuietHandler.enable_mobile_listcollection = False
        _QuietHandler.simulate_mode = "normal"
        print(
            f"[E2E 5H] Verify No-False-Positive on HTTP 500={verify_unavail_job} | Mobile Fallback StillThere={mob_fb_still_there} "
            f"| Gone={mob_fb_gone} | Rotated Mobile DeviceIDs={_QuietHandler.mobile_list_device_ids}"
        )
        assert (
            verify_unavail_job["removed"] == 0
            and verify_unavail_job["failed"] == 1
            and verify_unavail_job["haltedByError"] is True
        ), f"__tttVerifyRemovedOnServer returned false-positive verified=true on HTTP 500: {verify_unavail_job}"
        assert mob_fb_still_there.get("verified") is False and mob_fb_still_there.get("source") == "phone_listcollection", (
            f"SW_LIST_COLLECTION fallback failed to catch item still on phone: {mob_fb_still_there}"
        )
        assert mob_fb_gone == {"verified": True, "source": "phone_listcollection"}, (
            f"SW_LIST_COLLECTION fallback failed to confirm removal when Web list was 500: {mob_fb_gone}"
        )
        assert len(_QuietHandler.mobile_list_device_ids) >= 3 and len(set(_QuietHandler.mobile_list_device_ids[:3])) == 3, (
            f"SW_LIST_COLLECTION did not rotate __poolCursor across devices: {_QuietHandler.mobile_list_device_ids}"
        )
        assert all(g.startswith("8404") for g in _QuietHandler.mobile_list_gorgons), (
            f"Invalid Gorgon 8404 headers on SW_LIST_COLLECTION: {_QuietHandler.mobile_list_gorgons}"
        )

        # [E2E 5I] Verify 1-Click '🔍 Kiểm tra mở khóa (Thử 1 bài)' (#ttt-cl-probe) + Multi-line readable #ttt-cl-status & taller #ttt-cl-logs
        _QuietHandler.probe_collect_ids.clear()
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.simulate_mode = "probe_frozen_with_keep10"
        probe_frozen = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = true;
              window.__tttCleanupState.localDb = {
                folderName: 'dlvideott',
                bookmarked: new Set(['7549011469715639569', '7549011469715639570', '7549011469715639571']),
                likes: new Set()
              };
              window.__tttOpenCleanupModal();
              const probeBtn = document.getElementById('ttt-cl-probe');
              if(!probeBtn) return done({ error: 'missing_probe_btn' });
              probeBtn.click();
              while(window.__tttCleanupState.running){
                await new Promise(r => setTimeout(r, 60));
              }
              const stEl = document.getElementById('ttt-cl-status');
              const logEl = document.getElementById('ttt-cl-logs');
              const cs = window.getComputedStyle(stEl);
              done({
                scanned: window.__tttCleanupState.scanned,
                skippedNotInDb: window.__tttCleanupState.skippedNotInDb,
                removed: window.__tttCleanupState.removed,
                failed: window.__tttCleanupState.failed,
                statusText: window.__tttCleanupState.statusText,
                whiteSpace: cs.whiteSpace,
                statusHeight: stEl.offsetHeight,
                logsHeight: logEl.offsetHeight
              });
            })();
            """
        )
        assert _QuietHandler.probe_collect_ids == ["7549011469715639570"], (
            f"Frozen 1-item probe should have tested ONLY 7549011469715639570, got {_QuietHandler.probe_collect_ids}"
        )
        assert (
            probe_frozen["scanned"] == 11
            and probe_frozen["skippedNotInDb"] == 10
            and probe_frozen["removed"] == 0
            and probe_frozen["failed"] == 1
            and probe_frozen["whiteSpace"] == "normal"
            and probe_frozen["statusHeight"] >= 36
            and probe_frozen["logsHeight"] >= 120
            and "24–72h" in probe_frozen["statusText"]
        ), f"Frozen 1-item probe or multi-line CSS check failed: {probe_frozen}"

        # Now test 1-item probe when TikTok unlocks (with 1 dead 10241 video ahead of 1 live video; must NOT touch the 2nd live video 7549011469715639571!)
        _QuietHandler.probe_collect_ids.clear()
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.simulate_mode = "probe_unlocked_with_dead_10241"
        probe_unlocked = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              document.getElementById('ttt-cl-probe').click();
              while(window.__tttCleanupState.running){
                await new Promise(r => setTimeout(r, 60));
              }
              done({
                scanned: window.__tttCleanupState.scanned,
                skippedNotInDb: window.__tttCleanupState.skippedNotInDb,
                removed: window.__tttCleanupState.removed,
                failed: window.__tttCleanupState.failed,
                statusText: window.__tttCleanupState.statusText
              });
            })();
            """
        )
        print(f"[E2E 5I] 1-Click Unlock Probe (Frozen -> Unlocked, CSS whiteSpace={probe_frozen['whiteSpace']}, h={probe_frozen['statusHeight']}px): {probe_unlocked}")
        assert _QuietHandler.probe_collect_ids == ["7549011469715639569", "7549011469715639570"], (
            f"Unlocked probe must advance past dead 10241 and stop after 1 live item (leaving 7549011469715639571 untouched): {_QuietHandler.probe_collect_ids}"
        )
        assert (
            probe_unlocked["removed"] == 2
            and probe_unlocked["failed"] == 0
            and probe_unlocked["statusText"].startswith("🟢 ĐÃ MỞ KHÓA THÀNH CÔNG!")
        ), f"Unlocked 1-item probe failed: {probe_unlocked}"

        # [E2E 5J] Verify TikTok 2026 Status Codes (10217, 10241, 10113, 10114, -4, 10102, 56009), position:fixed #zti-idv-modal-container Captcha Timeout Safety & Tighter (1, 5, 10) Verification Cadence!
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.simulate_mode = "auth_expired_56009"
        codes_and_captcha_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              const c10217 = window.__tttClassifyActionResponse({ status_code: 10217 }, 200, '0', 'NATIVE_SDK', 'bookmarked');
              const c10241 = window.__tttClassifyActionResponse({ status_code: 10241 }, 200, '0', 'NATIVE_SDK', 'bookmarked');
              const c10113 = window.__tttClassifyActionResponse({ status_code: 10113 }, 200, '0', 'NATIVE_SDK', 'bookmarked');
              const c10114 = window.__tttClassifyActionResponse({ status_code: 10114 }, 200, '0', 'NATIVE_SDK', 'bookmarked');
              const cNeg4 = window.__tttClassifyActionResponse({ status_code: -4 }, 200, '0', 'NATIVE_SDK', 'bookmarked');
              const c10102 = window.__tttClassifyActionResponse({ status_code: 10102 }, 200, '0', 'NATIVE_SDK', 'bookmarked');
              const cadence25 = [];
              for(let n = 1; n <= 25; n++){
                if(window.__tttShouldVerifyRemovalAt(n)) cadence25.push(n);
              }

              // Live protective stop on 56009 (BlockedAndLogout)
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = false;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const auth56009Job = {
                scanned: window.__tttCleanupState.scanned,
                removed: window.__tttCleanupState.removed,
                failed: window.__tttCleanupState.failed,
                haltedByError: window.__tttCleanupState.haltedByError,
                statusText: window.__tttCleanupState.statusText
              };

              // Test position:fixed #zti-idv-modal-container (offsetParent === null!) during a timeout rejection
              const origPost = window.__tttNativeWpHttp.post;
              const ztiModal = document.createElement('div');
              ztiModal.id = 'zti-idv-modal-container';
              ztiModal.style.cssText = 'position:fixed;top:0;left:0;width:400px;height:320px;z-index:99999;background:#fff;';
              ztiModal.textContent = 'ZTI Captcha Challenge';
              let offsetParentWasNull = false;
              let detectedFixedCaptcha = false;
              let timeoutRes = null;
              try {
                window.__tttNativeWpHttp.post = async function(){
                  document.body.appendChild(ztiModal);
                  offsetParentWasNull = (ztiModal.offsetParent === null);
                  detectedFixedCaptcha = window.__tttDetectCaptchaOnPage();
                  throw new Error('native_post_timeout_15s');
                };
                timeoutRes = await window.__tttApiUnmarkItem({ id: '799999' }, 'bookmarked');
              } finally {
                window.__tttNativeWpHttp.post = origPost;
                ztiModal.remove();
              }

              done({
                alreadyGoneOk: !!(c10217.alreadyGone && c10241.alreadyGone),
                captchaCodesOk: !!(c10113.captcha && c10114.captcha && cNeg4.captcha),
                auth10102Ok: !!c10102.authExpired,
                cadence25: cadence25,
                auth56009Job: auth56009Job,
                offsetParentWasNull: offsetParentWasNull,
                detectedFixedCaptcha: detectedFixedCaptcha,
                timeoutConvertedToCaptcha: !!(timeoutRes && timeoutRes.captcha && !timeoutRes.ok)
              });
            })();
            """
        )

        # Mid-run freeze starting at item #5 -> caught immediately at milestone #5 instead of waiting until #16!
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.simulate_mode = "mid_run_freeze_at_5"
        mid_freeze_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = false;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const clBtn = document.getElementById('ttt-cl-close');
              if(clBtn) clBtn.click();
              done({
                scanned: window.__tttCleanupState.scanned,
                removed: window.__tttCleanupState.removed,
                failed: window.__tttCleanupState.failed,
                haltedByError: window.__tttCleanupState.haltedByError,
                statusText: window.__tttCleanupState.statusText
              });
            })();
            """
        )
        _QuietHandler.simulate_mode = "normal"
        print(f"[E2E 5J] 2026 Codes + Fixed ZTI Captcha Timeout + Mid-Run Freeze @ #5: codes={codes_and_captcha_res} | midFreeze5={mid_freeze_res}")
        assert (
            codes_and_captcha_res["alreadyGoneOk"] is True
            and codes_and_captcha_res["captchaCodesOk"] is True
            and codes_and_captcha_res["auth10102Ok"] is True
            and codes_and_captcha_res["cadence25"] == [1, 5, 10, 20]
            and codes_and_captcha_res["offsetParentWasNull"] is True
            and codes_and_captcha_res["detectedFixedCaptcha"] is True
            and codes_and_captcha_res["timeoutConvertedToCaptcha"] is True
        ), f"2026 codes or fixed ZTI Captcha timeout detection failed: {codes_and_captcha_res}"
        assert (
            codes_and_captcha_res["auth56009Job"]["scanned"] == 1
            and codes_and_captcha_res["auth56009Job"]["removed"] == 0
            and codes_and_captcha_res["auth56009Job"]["failed"] == 1
            and codes_and_captcha_res["auth56009Job"]["haltedByError"] is True
            and "56009" in codes_and_captcha_res["auth56009Job"]["statusText"]
        ), f"56009 immediate protective stop failed: {codes_and_captcha_res}"
        assert (
            mid_freeze_res["scanned"] == 5
            and mid_freeze_res["removed"] == 4
            and mid_freeze_res["failed"] == 1
            and mid_freeze_res["haltedByError"] is True
            and "24–72h" in mid_freeze_res["statusText"]
        ), f"Mid-run anti-spam freeze at item #5 was not caught immediately: {mid_freeze_res}"

        # [E2E 5K] Verify In-Place Captcha Auto-Pause & Resume (res.captcha type:'verify' + vCheck.captcha) + Strict List Schema Validation (403/empty/{message:'error'} vs valid protobuf empty list)
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.collect_post_count = 0
        _QuietHandler.action_captcha_once = True
        _QuietHandler.simulate_mode = "captcha_pause_resume_e2e"
        driver.execute_script(
            """
            window.__tttCleanupState.target = 'bookmarked';
            window.__tttCleanupState.onlyDownloaded = false;
            window.__tttCleanupState.batchLimit = 0;
            window.__tttOpenCleanupModal();
            window.__e2eCapPromise1 = window.__tttRunCleanupJob();
            """
        )
        time.sleep(0.35)
        cap1_mid = driver.execute_script(
            """
            const st = window.__tttCleanupState;
            const pauseBtn = document.getElementById('ttt-cl-pause');
            const snap = {
              running: st.running,
              paused: st.paused,
              pauseBtnTxt: pauseBtn ? pauseBtn.textContent : '',
              statusText: st.statusText
            };
            if(pauseBtn && st.paused) pauseBtn.click();
            return snap;
            """
        )
        cap1_end = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__e2eCapPromise1.then(() => {
              const st = window.__tttCleanupState;
              done({
                running: st.running,
                scanned: st.scanned,
                removed: st.removed,
                failed: st.failed,
                haltedByError: st.haltedByError,
                statusText: st.statusText
              });
            });
            """
        )
        assert cap1_mid["running"] is True and cap1_mid["paused"] is True and "Tiếp tục" in cap1_mid["pauseBtnTxt"], (
            f"res.captcha on single-page list failed to pause in-place (prematurely exited!): {cap1_mid}"
        )
        assert cap1_end["removed"] == 2 and cap1_end["failed"] == 0 and cap1_end["haltedByError"] is False, (
            f"res.captcha resume failed to complete remaining items on page: {cap1_end}"
        )

        # Now test vCheck.captcha during milestone #1 verification (must pause without double-POSTing and resume cleanly on valid omitted-itemList empty response!)
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.collect_post_count = 0
        _QuietHandler.verify_captcha_once = True
        _QuietHandler.simulate_mode = "verify_captcha_pause_resume_e2e"
        driver.execute_script(
            """
            window.__tttCleanupState.target = 'bookmarked';
            window.__tttCleanupState.onlyDownloaded = false;
            window.__tttCleanupState.batchLimit = 0;
            window.__e2eCapPromise2 = window.__tttRunCleanupJob();
            """
        )
        time.sleep(0.45)
        _QuietHandler.verify_captcha_once = False
        cap2_mid = driver.execute_script(
            """
            const st = window.__tttCleanupState;
            const pauseBtn = document.getElementById('ttt-cl-pause');
            const snap = { running: st.running, paused: st.paused, statusText: st.statusText };
            if(pauseBtn && st.paused) pauseBtn.click();
            return snap;
            """
        )
        cap2_end = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__e2eCapPromise2.then(() => {
              const st = window.__tttCleanupState;
              done({ removed: st.removed, failed: st.failed, haltedByError: st.haltedByError, statusText: st.statusText });
            });
            """
        )
        assert cap2_mid["running"] is True and cap2_mid["paused"] is True, f"vCheck.captcha failed to pause in-place: {cap2_mid}"
        assert cap2_end["removed"] == 1 and cap2_end["failed"] == 0 and _QuietHandler.collect_post_count == 1, (
            f"vCheck.captcha resume double-POSTed or failed omitted-itemList empty verification: end={cap2_end}, posts={_QuietHandler.collect_post_count}"
        )

        # Test strict schema rejection on HTTP 403 {"error":"waf_blocked"} + Mobile {"message":"error"} + HTTP 200 {}
        _QuietHandler.enable_mobile_listcollection = True
        _QuietHandler.mobile_gateway_error = True
        _QuietHandler.simulate_mode = "verify_http_403_no_status_code"
        v_403_gw = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttVerifyRemovedOnServer('bookmarked', '793001', '0', true).then(done);
            """
        )
        _QuietHandler.enable_mobile_listcollection = False
        _QuietHandler.mobile_gateway_error = False
        _QuietHandler.simulate_mode = "verify_http_200_empty_dict"
        v_empty_dict = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            window.__tttVerifyRemovedOnServer('likes', '793002', '0', false).then(done);
            """
        )
        _QuietHandler.simulate_mode = "normal"
        print(
            f"[E2E 5K] In-Place Captcha Pause/Resume (action={cap1_end['removed']}/2, verify={cap2_end['removed']}/1 @ 1 POST) "
            f"| Malformed List Immunity (403+MobGW={v_403_gw.get('verified')}, emptyObj={v_empty_dict.get('verified')})"
        )
        assert v_403_gw.get("verified") is False and v_403_gw.get("verifyUnavailable") is True, (
            f"False-positive verified=True on HTTP 403 + Mobile gateway error: {v_403_gw}"
        )
        assert v_empty_dict.get("verified") is False and v_empty_dict.get("verifyUnavailable") is True, (
            f"False-positive verified=True on empty JSON object {{}}: {v_empty_dict}"
        )

        # [E2E 5L] Verify nativeHttp Network-Failure Isolation (0 unsigned fallback POSTs + 5-failure circuit breaker) + bdturing-verify Header via URL Object + Probe Stop/UX + Page-2 Verify Rate-Limit Cooldown!
        _QuietHandler.simulate_mode = "bdturing_header_empty_200"
        bdturing_url_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              const origPost = window.__tttNativeWpHttp.post;
              try {
                // Pass a real URL instance into window.fetch to verify passive sniffer URL.href extraction + bdturing-verify header classification!
                window.__tttNativeWpHttp.post = async function(url, opts){
                  const u = new URL(url, location.origin);
                  const q = (opts && opts.query) || {};
                  Object.keys(q).forEach(k => u.searchParams.set(k, String(q[k])));
                  const r = await window.fetch(u, { method: 'POST', credentials: 'include' });
                  return r.text();
                };
                const res = await window.__tttApiUnmarkItem({ id: '889901' }, 'likes');
                done(res);
              } finally {
                window.__tttNativeWpHttp.post = origPost;
              }
            })();
            """
        )
        assert bdturing_url_res.get("ok") is False and bdturing_url_res.get("captcha") is True, (
            f"Missed bdturing-verify header on empty HTTP 200 via URL object: {bdturing_url_res}"
        )

        _QuietHandler.raw_unsigned_posts = 0
        _QuietHandler.simulate_mode = "circuit_breaker_8_items"
        cb_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              const origPost = window.__tttNativeWpHttp.post;
              try {
                window.__tttNativeWpHttp.post = async function(){
                  throw new TypeError('Failed to fetch');
                };
                window.__tttCleanupState.target = 'bookmarked';
                window.__tttCleanupState.onlyDownloaded = false;
                window.__tttCleanupState.batchLimit = 0;
                await window.__tttRunCleanupJob();
                const st = window.__tttCleanupState;
                done({
                  scanned: st.scanned,
                  removed: st.removed,
                  failed: st.failed,
                  haltedByError: st.haltedByError,
                  statusText: st.statusText
                });
              } finally {
                window.__tttNativeWpHttp.post = origPost;
              }
            })();
            """
        )
        assert _QuietHandler.raw_unsigned_posts == 0, (
            f"nativeHttp.post network failure fell through to unsigned window.fetch ({_QuietHandler.raw_unsigned_posts} raw POSTs)!"
        )
        assert cb_res["scanned"] == 5 and cb_res["removed"] == 0 and cb_res["failed"] == 5 and cb_res["haltedByError"] is True, (
            f"5-consecutive-failure circuit breaker failed: {cb_res}"
        )

        # Verify stale missing-DB warning clears on switching to #ttt-cl-scope-all, and #ttt-cl-stop cleanly updates status during #ttt-cl-probe
        _QuietHandler.simulate_mode = "probe_slow_list_450ms"
        probe_ux_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttCleanupState.localDb = { folderName: '', bookmarked: null, likes: null };
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = true;
              window.__tttOpenCleanupModal();
              await window.__tttRunUnlockProbe();
              const warnBefore = window.__tttCleanupState.statusText;
              const rdAll = document.getElementById('ttt-cl-scope-all');
              rdAll.checked = true;
              rdAll.dispatchEvent(new Event('change'));
              const statusAfterSwitchAll = window.__tttCleanupState.statusText;

              const probePromise = window.__tttRunUnlockProbe();
              await new Promise(r => setTimeout(r, 90));
              const stopBtn = document.getElementById('ttt-cl-stop');
              const hadStopBtn = !!stopBtn;
              if(stopBtn) stopBtn.click();
              await probePromise;
              done({
                warnBefore: warnBefore,
                statusAfterSwitchAll: statusAfterSwitchAll,
                hadStopBtn: hadStopBtn,
                runningAfterStop: window.__tttCleanupState.running,
                statusAfterStop: window.__tttCleanupState.statusText
              });
            })();
            """
        )
        assert "chưa nạp thư mục kho" in probe_ux_res["warnBefore"] and probe_ux_res["statusAfterSwitchAll"] == "Sẵn sàng", (
            f"Stale missing-DB warning was not cleared when switching to wipe-all: {probe_ux_res}"
        )
        assert probe_ux_res["hadStopBtn"] is True and probe_ux_res["runningAfterStop"] is False and probe_ux_res["statusAfterStop"].startswith("⏹️"), (
            f"Probe stop left stale running status text: {probe_ux_res}"
        )

        # Verify Page-2 timestamp cursor ('1796601008', 16 kept items ahead) hitting rateLimited: true during server verification cools down & re-verifies cleanly!
        _QuietHandler.native_db_deleted.clear()
        _QuietHandler.collect_post_count = 0
        _QuietHandler.verify_ratelimit_budget = 3
        _QuietHandler.simulate_mode = "page2_verify_ratelimit_recovery"
        p2_rl_res = driver.execute_async_script(
            """
            const done = arguments[arguments.length - 1];
            (async () => {
              window.__tttRateLimitCooldownOverrideSec = 1;
              window.__tttCleanupState.localDb = {
                folderName: 'dlvideott',
                bookmarked: new Set(['795017']),
                likes: new Set()
              };
              window.__tttCleanupState.target = 'bookmarked';
              window.__tttCleanupState.onlyDownloaded = true;
              window.__tttCleanupState.batchLimit = 0;
              await window.__tttRunCleanupJob();
              const clBtn = document.getElementById('ttt-cl-close');
              if(clBtn) clBtn.click();
              const st = window.__tttCleanupState;
              done({
                scanned: st.scanned,
                skippedNotInDb: st.skippedNotInDb,
                removed: st.removed,
                failed: st.failed,
                cooldownCount: st.cooldownCount,
                haltedByError: st.haltedByError,
                statusText: st.statusText
              });
            })();
            """
        )
        _QuietHandler.simulate_mode = "normal"
        print(
            f"[E2E 5L] Native Network Isolation (rawPosts={_QuietHandler.raw_unsigned_posts}, cbFailed={cb_res['failed']}) "
            f"| BDTuring URL Header={bdturing_url_res.get('captcha')} | Probe Stop={probe_ux_res['statusAfterStop']} | Page2 Verify RL={p2_rl_res}"
        )
        assert (
            p2_rl_res["scanned"] == 17
            and p2_rl_res["skippedNotInDb"] == 16
            and p2_rl_res["removed"] == 1
            and p2_rl_res["failed"] == 0
            and p2_rl_res["cooldownCount"] == 1
            and p2_rl_res["haltedByError"] is False
        ), f"Page-2 verification rate-limit cooldown + re-verify failed: {p2_rl_res}"

        driver.switch_to.frame("myfaveTTT")
        driver.switch_to.frame("ui")

        # Click 'Download all my Favorites' and verify transition to 'Choose folder' + Preferences modal Ak() save
        driver.execute_script(
            """
            const btn = Array.from(document.querySelectorAll('*')).find(
              el => (el.textContent || '').includes('Download all my Favorites') && (el.className || '').toString().includes('pressable')
            );
            if(btn) btn.click();
            """
        )
        time.sleep(0.8)

        ui_text_after = driver.execute_script("return document.body.innerText;")
        print("[E2E 6] Sidebar UI after clicking Favorites:", " | ".join(line.strip() for line in ui_text_after.splitlines() if line.strip()))
        assert "FirebaseError" not in ui_text_after and "Something went wrong" not in ui_text_after, (
            f"UI crashed after clicking Favorites:\n{ui_text_after}"
        )
        assert "Choose folder" in ui_text_after, f"Expected 'Choose folder' screen, got:\n{ui_text_after}"

        # Verify local Ak() + dp(1) Firestore-free state update + s.js Downloader KeepAlive lifecycle
        driver.switch_to.default_content()
        dl_ka_on = driver.execute_script(
            """
            window.__tttInternal.postUI(20, 'bookmarked');
            return window.__tttKeepAliveActive;
            """
        )
        time.sleep(0.5)
        runs_synced = driver.execute_script(
            """
            const u = window.__tttInternal && window.__tttInternal.O && window.__tttInternal.O.u;
            window.__tttInternal.postUI(54, { officialListLength: 0, numMp4InLocalFolder: 0 });
            return {
              dlKeepAliveOnStart: arguments[0],
              dlKeepAliveAfterDone: window.__tttKeepAliveActive,
              bookmarkedStarted: u && u.behavior && u.behavior.runs && u.behavior.runs.bookmarkedStarted,
              errs: window.__e2ePageErrors || []
            };
            """,
            dl_ka_on,
        )
        driver.switch_to.frame("myfaveTTT")
        driver.switch_to.frame("ui")
        ui_after_ak = driver.execute_script("return document.body.innerText;")
        print(f"[E2E 7] Downloader KeepAlive + Local Ak(dp(1)) sync check: {runs_synced}")
        assert runs_synced.get("dlKeepAliveOnStart") is True and runs_synced.get("dlKeepAliveAfterDone") is False, (
            f"Downloader KeepAlive lifecycle failed: {runs_synced}"
        )
        assert runs_synced.get("bookmarkedStarted") == 1 and not runs_synced.get("errs"), f"Ak(dp(1)) failed: {runs_synced}"
        assert "FirebaseError" not in ui_after_ak and "uud12" not in ui_after_ak, f"uud12 triggered:\n{ui_after_ak}"

        print("\n[ALL 20 REAL-BROWSER E2E VERIFICATION CHECKS PASSED 100%!]")
        return 0
    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception:
                pass
        if httpd is not None:
            try:
                httpd.shutdown()
                httpd.server_close()
            except Exception:
                pass
        shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
