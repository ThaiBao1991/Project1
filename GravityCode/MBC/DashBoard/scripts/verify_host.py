import asyncio
import json
import sys
import time
from datetime import date, timedelta

import httpx
import websockets

sys.stdout.reconfigure(encoding="utf-8")


async def check_ws(uri: str, init_payload: dict, label: str):
    try:
        async with websockets.connect(uri, open_timeout=8) as ws:
            await ws.send(json.dumps(init_payload))
            msg = await asyncio.wait_for(ws.recv(), timeout=12)
            obj = json.loads(msg)
            data = obj.get("data", {})
            keys = list(data.keys()) if isinstance(data, dict) else []
            print(f"[PASS] WS {label}: received {len(msg)} bytes, keys={len(keys)} -> {keys[:8]}")
            if label == "line A20":
                oee = data.get("listOEEData")
                eqs = data.get("listEquipmentName")
                is_col = data.get("iIsCollectData")
                print(f"       OEE={oee}, iIsCollectData={is_col}, equipments={str(eqs)[:120]}")
            return True
    except Exception as exc:
        print(f"[FAIL] WS {label} ({uri}): {exc!r}")
        return False


def check_http_all():
    today = date.today()
    start_d = (today - timedelta(days=7)).isoformat()
    end_d = today.isoformat()

    checks = [
        ("MFAServer Line A20", "GET", "http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/", None),
        ("MFAServer Dept 62100", "GET", "http://127.0.0.1:8000/vfa_dashboard/vfa_maindashboard/dept/62100/vn/", None),
        ("MFAServer AllProd", "GET", "http://127.0.0.1:8000/vfa_dashboard/vfa_allproduction/rt_mfa/mfa/vn/", None),
        ("MFAServer M05", "GET", "http://127.0.0.1:8000/vfa_dashboard/vfa_m05/rt_mfa/mfa/vn/", None),
        ("MFAServer M04", "GET", "http://127.0.0.1:8000/vfa_dashboard/vfa_m04/rt_mfa/mfa/vn/", None),
        ("MFAServer Static echarts", "GET", "http://127.0.0.1:8000/static/js/echarts.min.js", None),
        ("MFAServer LAN IP", "GET", "http://192.168.43.172:8000/vfa_dashboard/vfa_maindashboard/line/a20/vn/", None),
        ("MFAWeb API /docs", "GET", "http://127.0.0.1:8001/docs", None),
        ("MFAWeb API /departments", "GET", "http://127.0.0.1:8001/api/v1/system/departments", None),
        ("MFAWeb API /summary/department", "GET", f"http://127.0.0.1:8001/api/v1/production/summary/department?start_date={start_d}&end_date={end_d}&department_cd=62000", None),
        ("MFAWeb API /summary/line", "GET", f"http://127.0.0.1:8001/api/v1/production/summary/line?start_date={start_d}&end_date={end_d}&department_cd=62100", None),
        ("MFAWeb API /summary/equipment", "GET", f"http://127.0.0.1:8001/api/v1/production/summary/equipment?start_date={start_d}&end_date={end_d}&line_cd=A20", None),
        ("MFAWeb API /error_events", "GET", f"http://127.0.0.1:8001/api/v1/production/equipment_error_events?start_date={start_d}&end_date={end_d}&line_cd=A20", None),
        ("MFAWeb API /pareto", "GET", f"http://127.0.0.1:8001/api/v1/production/error_analysis/pareto?start_date={start_d}&end_date={end_d}&line_cd=A20", None),
        ("MFAWeb API /heatmap", "GET", f"http://127.0.0.1:8001/api/v1/production/heatmap?start_date={start_d}&end_date={end_d}&department_cd=62100", None),
        ("MFAWeb API /measure-types", "GET", "http://127.0.0.1:8001/api/v1/measurement/measure-types?line_cd=A20", None),
        ("MFAWeb API /measurement records", "GET", f"http://127.0.0.1:8001/api/v1/measurement/records?work_date={(today - timedelta(days=1)).isoformat()}&shift_cd=D&line_cd=A20", None),
        ("MFAWeb API LAN IP", "GET", "http://192.168.43.172:8001/api/v1/system/departments", None),
        ("MFAWeb API /export error-events", "GET", f"http://127.0.0.1:8001/api/v1/export/error-events?start_date={start_d}&end_date={end_d}&line_cd=A20", None),
        ("MFAWeb Frontend /", "GET", "http://127.0.0.1:3000/", None),
        ("MFAWeb Frontend SPA route", "GET", "http://127.0.0.1:3000/dashboard/production", None),
        ("MFAWeb Frontend LAN IP", "GET", "http://192.168.43.172:3000/", None),
    ]

    all_ok = True
    with httpx.Client(timeout=15.0) as client:
        for name, method, url, data in checks:
            try:
                r = client.request(method, url, data=data)
                if r.status_code == 200:
                    ct = r.headers.get("content-type", "")
                    extra = ""
                    if "application/json" in ct:
                        j = r.json()
                        extra = f"len={len(j)}" if isinstance(j, (list, dict)) else ""
                    print(f"[PASS] {name}: 200 ({len(r.content)} bytes) {extra}")
                else:
                    print(f"[FAIL] {name}: HTTP {r.status_code} - {r.text[:200]}")
                    all_ok = False
            except Exception as exc:
                print(f"[FAIL] {name}: {exc!r}")
                all_ok = False
    return all_ok


async def main():
    # Give servers 3 seconds to finish binding ports
    await asyncio.sleep(3)
    http_ok = check_http_all()
    ws_ok1 = await check_ws(
        "ws://127.0.0.1:8000/ws/dashboard/",
        {"type": "init", "sReportType": "line", "sLineCd": "A20", "sLanguageCd": "vn"},
        "line A20",
    )
    ws_ok2 = await check_ws(
        "ws://127.0.0.1:8000/ws/dashboard_dept/",
        {"type": "init", "sReportType": "dept", "sLineCd": "62100", "sLanguageCd": "vn"},
        "dept 62100",
    )
    ws_ok3 = await check_ws(
        "ws://127.0.0.1:8000/ws/dashboard_allprod/",
        {"type": "init", "sReportType": "rt_mfa", "sLineCd": "mfa", "sLanguageCd": "vn"},
        "allprod",
    )
    if http_ok and ws_ok1 and ws_ok2 and ws_ok3:
        print("\nALL CHECKS PASSED!")
        sys.exit(0)
    else:
        print("\nSOME CHECKS FAILED!")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
