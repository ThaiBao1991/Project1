"""
Lab 1: Mini OEE Dashboard từ con số 0 (Port 8090)
-------------------------------------------------
Mục tiêu giúp người mới hiểu bản chất:
1. Máy chạy (giả lập 3 máy M01, M02, M03) tạo ra dữ liệu sản xuất mỗi giây.
2. Backend tính các chỉ số A, P, Q, OEE theo công thức chuẩn nhà máy.
3. Phát (push) gói JSON qua WebSocket `/ws/oee` mỗi 1 giây xuống trình duyệt.
4. Cung cấp REST API `/api/toggle-error/{machine_id}` để người dùng bấm thử gây lỗi / sửa lỗi.
"""

import asyncio
import json
import random
import sys
from contextlib import asynccontextmanager
from datetime import datetime
from pathlib import Path

import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse

sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR = Path(__file__).resolve().parent
LOCAL_ECHARTS = Path(
    r"D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\MFAServer\main\static\js\echarts.min.js"
)


def create_initial_state() -> dict:
    return {
        "started_at": datetime.now().strftime("%H:%M:%S"),
        "elapsed_sec": 60,  # Khởi đầu ở phút thứ 1 để biểu đồ có số đẹp ngay
        "machines": {
            "M01": {
                "id": "M01",
                "name": "M01 - Máy Quấn Dây",
                "std_spm": 35.0,  # Chuẩn 35 sản phẩm/phút
                "qty": 34,
                "ng": 1,
                "run_sec": 58,
                "err_sec": 2,
                "status": 1,  # 1 = Chạy, 2 = Lỗi
                "err_msg": "",
            },
            "M02": {
                "id": "M02",
                "name": "M02 - Máy Ép Trục",
                "std_spm": 35.0,
                "qty": 33,
                "ng": 0,
                "run_sec": 60,
                "err_sec": 0,
                "status": 1,
                "err_msg": "",
            },
            "M03": {
                "id": "M03",
                "name": "M03 - Máy Kiểm Tra Cuối",
                "std_spm": 35.0,
                "qty": 33,
                "ng": 1,
                "run_sec": 59,
                "err_sec": 1,
                "status": 1,
                "err_msg": "",
            },
        },
        "history": [],
    }


STATE = create_initial_state()
WS_CLIENTS: set = set()


def compute_oee_snapshot() -> dict:
    """Tính A, P, Q, OEE tổng của cả line và từng máy."""
    machines_out = []
    sum_run = 0
    sum_total = 0
    sum_qty = 0
    sum_expected_qty = 0.0
    sum_ng = 0

    for m in STATE["machines"].values():
        total_sec = max(1, m["run_sec"] + m["err_sec"])
        a = (m["run_sec"] / total_sec) * 100.0
        # Công suất thiết kế tính trên toàn thời gian mở ca
        expected = (m["std_spm"] / 60.0) * total_sec
        p = min(120.0, (m["qty"] / expected) * 100.0) if expected > 0 else 0.0
        q = ((m["qty"] - m["ng"]) / m["qty"]) * 100.0 if m["qty"] > 0 else 100.0
        oee = (a * p * q) / 10000.0

        sum_run += m["run_sec"]
        sum_total += total_sec
        sum_qty += m["qty"]
        sum_expected_qty += expected
        sum_ng += m["ng"]

        machines_out.append(
            {
                "id": m["id"],
                "name": m["name"],
                "status": m["status"],
                "err_msg": m["err_msg"],
                "qty": m["qty"],
                "ng": m["ng"],
                "run_sec": m["run_sec"],
                "err_sec": m["err_sec"],
                "a": round(a, 1),
                "p": round(p, 1),
                "q": round(q, 1),
                "oee": round(oee, 1),
            }
        )

    line_a = (sum_run / max(1, sum_total)) * 100.0
    line_p = min(120.0, (sum_qty / max(1.0, sum_expected_qty)) * 100.0)
    line_q = ((sum_qty - sum_ng) / max(1, sum_qty)) * 100.0
    line_oee = (line_a * line_p * line_q) / 10000.0

    # Lấy sản lượng thực tế của máy cuối dây chuyền (M03 - tương đương is_calculate_qty=1)
    line_output = STATE["machines"]["M03"]["qty"]
    line_ng = sum_ng

    return {
        "timestamp": datetime.now().strftime("%H:%M:%S"),
        "elapsed_sec": STATE["elapsed_sec"],
        "kpi": {
            "a": round(line_a, 1),
            "p": round(line_p, 1),
            "q": round(line_q, 1),
            "oee": round(line_oee, 1),
            "output": line_output,
            "ng": line_ng,
        },
        "machines": machines_out,
        "history": STATE["history"][-30:],
    }


async def simulator_loop():
    """Mỗi 1 giây: cập nhật sản lượng/lỗi của 3 máy và đẩy xuống toàn bộ WebSocket client."""
    while True:
        STATE["elapsed_sec"] += 1
        for m in STATE["machines"].values():
            if m["status"] == 1:
                m["run_sec"] += 1
                # Trung bình ~0.58 sp/giây (~35 sp/phút)
                if random.random() < 0.58:
                    m["qty"] += 1
                    if random.random() < 0.02:
                        m["ng"] += 1
            else:
                m["err_sec"] += 1

        snapshot = compute_oee_snapshot()
        STATE["history"].append(
            {"time": snapshot["timestamp"], "oee": snapshot["kpi"]["oee"]}
        )
        STATE["history"] = STATE["history"][-30:]
        snapshot["history"] = STATE["history"]

        payload = json.dumps(snapshot, ensure_ascii=False)
        dead = []
        for ws in list(WS_CLIENTS):
            try:
                await ws.send_text(payload)
            except Exception:
                dead.append(ws)
        for ws in dead:
            WS_CLIENTS.discard(ws)

        await asyncio.sleep(1.0)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    task = asyncio.create_task(simulator_loop())
    yield
    task.cancel()


app = FastAPI(title="Lab 1 - Mini OEE Dashboard", lifespan=lifespan)


@app.get("/", response_class=HTMLResponse)
def home():
    return FileResponse(BASE_DIR / "index.html")


@app.get("/echarts.min.js")
def echarts_js():
    if LOCAL_ECHARTS.exists():
        return FileResponse(LOCAL_ECHARTS, media_type="application/javascript")
    raise HTTPException(status_code=404, detail="echarts.min.js not found locally")


@app.get("/api/state")
def get_state():
    return compute_oee_snapshot()


@app.post("/api/toggle-error/{machine_id}")
def toggle_error(machine_id: str):
    m = STATE["machines"].get(machine_id.upper())
    if not m:
        raise HTTPException(status_code=404, detail=f"Machine {machine_id} not found")
    if m["status"] == 1:
        m["status"] = 2
        m["err_msg"] = "Lỗi kẹt phôi (thử nghiệm)"
    else:
        m["status"] = 1
        m["err_msg"] = ""
    return {"ok": True, "machine": m}


@app.post("/api/reset")
def reset_state():
    global STATE
    STATE = create_initial_state()
    return {"ok": True}


from fastapi import WebSocket, WebSocketDisconnect


@app.websocket("/ws/oee")
async def ws_oee(websocket: WebSocket):
    await websocket.accept()
    WS_CLIENTS.add(websocket)
    try:
        # Gửi ngay snapshot đầu tiên khi vừa kết nối
        await websocket.send_text(
            json.dumps(compute_oee_snapshot(), ensure_ascii=False)
        )
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        pass
    finally:
        WS_CLIENTS.discard(websocket)


if __name__ == "__main__":
    print("Lab 1 Mini OEE Dashboard đang chạy tại: http://127.0.0.1:8090/")
    uvicorn.run(app, host="0.0.0.0", port=8090, log_level="warning")
