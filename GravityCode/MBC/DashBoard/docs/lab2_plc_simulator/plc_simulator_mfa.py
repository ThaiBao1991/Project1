"""
Lab 2: Giả lập PC đầu line / PLC gửi JSON realtime vào MFACollectorService (:6969)
---------------------------------------------------------------------------------
Luồng đi thực tế:
  plc_simulator_mfa.py  --POST JSON 6 khóa-->  MFACollectorService (:6969/maindata_new02)
                                                       |
                                              INSERT mfadb_data.vfa_mtr_datamain
                                                       |
                                              BEFORE/AFTER INSERT Trigger + chksum
                                                       |
                                              Cập nhật mfadb_main.vfa_mtr_sum_mainmax
                                                       |
                                              MFAServer (:8000) WebSocket đẩy số mới lên TV!
"""

import argparse
import random
import sys
import time
from datetime import datetime, time as dtime, timedelta

import httpx
import pymysql

sys.stdout.reconfigure(encoding="utf-8")


def current_shift_window(now: datetime):
    t = now.time()
    if dtime(6, 0, 0) <= t <= dtime(17, 59, 59):
        return now.date(), "D", datetime.combine(now.date(), dtime(6, 0, 0))
    if t >= dtime(18, 0, 0):
        return now.date(), "N", datetime.combine(now.date(), dtime(18, 0, 0))
    wd = now.date() - timedelta(days=1)
    return wd, "N", datetime.combine(wd, dtime(18, 0, 0))


def load_initial_line_state(line_cd: str) -> tuple[str, dict, list[dict]]:
    now = datetime.now()
    work_date, shift_cd, start_dt = current_shift_window(now)
    conn = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="tannhat",
        password="tannhatamr",
        database="mfadb_main",
        charset="utf8mb4",
        cursorclass=pymysql.cursors.DictCursor,
    )
    try:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT line_id, department_id FROM list_line WHERE line_id = %s",
                (line_cd,),
            )
            line_row = cur.fetchone()
            if not line_row:
                raise RuntimeError(f"Không tìm thấy line {line_cd} trong list_line")

            cur.execute(
                """
                SELECT
                    ms.mtr_mst_equip_cd AS equipment_id,
                    eq.equipment_plc_cd,
                    eq.is_calculate_qty,
                    mx.mtr_summx_pro_qty AS qty,
                    mx.mtr_summx_reject_qty AS ng,
                    mx.mtr_summx_error_count AS err_cnt,
                    mx.mtr_summx_online_time AS online_sec,
                    mx.mtr_summx_errprocess_time AS err_sec,
                    mx.mtr_summx_pause_time AS pause_sec,
                    mx.mtr_summx_pre_wait_time AS pre_wait_sec,
                    mx.mtr_summx_errworkprocess_time AS err_work_sec,
                    mx.mtr_summx_online_time_spm AS online_spm_sec,
                    mx.mtr_summx_serial_no AS serial_no,
                    mx.mtr_summx_prod_qty_lst AS prod_qty_lst
                FROM vfa_mtr_sum_master ms
                INNER JOIN list_equipment eq ON ms.mtr_mst_equip_cd = eq.equipment_id
                INNER JOIN vfa_mtr_sum_mainmax mx
                    ON ms.mtr_mst_work_date = mx.mtr_mst_work_date
                   AND ms.mtr_mst_work_month = mx.mtr_mst_work_month
                   AND ms.mtr_mst_id = mx.mtr_mst_id
                WHERE ms.mtr_mst_work_date = %s
                  AND ms.mtr_mst_shift_cd = %s
                  AND ms.mtr_mst_line_cd = %s
                ORDER BY eq.sort_no ASC
                """,
                (work_date, shift_cd, line_cd),
            )
            machines = cur.fetchall()
            if not machines:
                raise RuntimeError(
                    f"Chưa có dữ liệu ca hiện tại ({work_date}, {shift_cd}) cho line {line_cd}. Hãy chạy refresh_demo_today.bat trước!"
                )
            return (
                line_row["department_id"],
                {"work_date": work_date, "shift_cd": shift_cd, "start_dt": start_dt},
                machines,
            )
    finally:
        conn.close()


def update_hourly_slot(qty_lst_str: str, new_qty: int, elapsed_hours: int) -> str:
    parts = [int(x) for x in (qty_lst_str or "0," * 12 + "0").split(",") if x != ""]
    while len(parts) < 13:
        parts.append(0)
    slot_idx = min(12, max(1, elapsed_hours))
    parts[slot_idx] = new_qty
    return ",".join(str(x) for x in parts[:13])


def build_payload(
    line_cd: str, dept_cd: str, start_dt: datetime, machines: list[dict], interval: int, cycle: int
) -> dict:
    now = datetime.now()
    ts_str = now.strftime("%Y-%m-%d %H:%M:%S.%f")
    elapsed_hours = max(1, int((now - start_dt).total_seconds() // 3600) + 1)

    rows_main = []
    for m in machines:
        inc = random.randint(2, 4)
        m["qty"] += inc
        m["online_sec"] += interval
        m["online_spm_sec"] += interval
        if random.random() < 0.05:
            m["ng"] += 1

        # Mô phỏng máy thứ 4 thỉnh thoảng báo lỗi ngắn ở chu kỳ chia hết cho 10
        status = 2 if (cycle % 10 == 0 and m["equipment_id"].endswith("04")) else 1
        errcode = 101 if status == 2 else -1
        if status == 2:
            m["err_cnt"] += 1
            m["err_sec"] += interval
            m["err_work_sec"] += interval

        m["prod_qty_lst"] = update_hourly_slot(m["prod_qty_lst"], m["qty"], elapsed_hours)

        # Đúng thứ tự 25 cột khai báo trong MFACollectorService/config/parameters0.txt [1]
        rows_main.append(
            [
                ts_str,                                  # mtr_main_trans_date
                line_cd,                                 # mtr_main_line_cd
                dept_cd,                                 # mtr_main_dept_cd
                "RS-555PH-22110",                        # mtr_main_final_part_cd
                m["equipment_plc_cd"],                   # mtr_main_equip_cd
                m["serial_no"] or f"SN{m['equipment_id']}",  # mtr_main_serial_no
                "RS-555PH-22110",                        # mtr_main_part_cd
                m["qty"],                                # mtr_main_pro_qty
                status,                                  # mtr_main_equip_status
                m["ng"],                                 # mtr_main_reject_qty
                m["err_cnt"],                            # mtr_main_error_count
                m["online_sec"],                         # mtr_main_online_time
                m["err_sec"],                            # mtr_main_errprocess_time
                m["pause_sec"],                          # mtr_main_pause_time
                m["pre_wait_sec"],                       # mtr_main_pre_wait_time
                f"1_{m['ng']}," + ",".join(["0"] * 28),  # mtr_main_reject_lst
                m["err_work_sec"],                       # mtr_main_errworkprocess_time
                m["online_spm_sec"],                     # mtr_main_online_time_spm
                0,                                       # mtr_main_wait_time_pre_process
                0,                                       # mtr_main_wait_time_next_process
                0,                                       # mtr_main_wait_time_assembly
                0,                                       # mtr_main_wait_time_rmv_scrap
                0,                                       # mtr_main_wait_time_clear
                m["prod_qty_lst"],                       # mtr_main_prod_qty_lst
                errcode,                                 # mtr_main_errcode
            ]
        )

    # Đúng cấu trúc 6 khóa của /maindata_new02
    return {
        "1": rows_main,
        "2": [],
        "3": [],
        "4": [],
        "5": [],
        "line": line_cd,
    }


def main():
    parser = argparse.ArgumentParser(description="PLC Simulator for MFA Collector (:6969)")
    parser.add_argument("--line", default="A20", help="Mã line (mặc định: A20)")
    parser.add_argument("--url", default="http://127.0.0.1:6969/maindata_new02", help="Endpoint Collector")
    parser.add_argument("--interval", type=float, default=2.0, help="Chu kỳ gửi (giây)")
    parser.add_argument("--cycles", type=int, default=0, help="Số chu kỳ gửi (0 = chạy vô hạn)")
    args = parser.parse_args()

    dept_cd, shift_info, machines = load_initial_line_state(args.line)
    rep_machine = next((m for m in machines if m["is_calculate_qty"] == 1), machines[-1])
    print(
        f"Khởi động PLC Simulator cho Line {args.line} (Dept {dept_cd}, Ca {shift_info['shift_cd']} {shift_info['work_date']})"
    )
    print(
        f"Số máy: {len(machines)} | Máy chốt sản lượng: {rep_machine['equipment_plc_cd']} (SL ban đầu: {rep_machine['qty']})"
    )
    print(f"Đích gửi: POST {args.url}\n")

    cycle = 0
    with httpx.Client(timeout=10.0) as client:
        while args.cycles == 0 or cycle < args.cycles:
            cycle += 1
            payload = build_payload(
                args.line, dept_cd, shift_info["start_dt"], machines, int(max(1, args.interval)), cycle
            )
            try:
                resp = client.post(args.url, json=payload)
                print(
                    f"[Chu kỳ {cycle:03d}] {datetime.now().strftime('%H:%M:%S')} | "
                    f"SL {rep_machine['equipment_plc_cd']}={rep_machine['qty']} | "
                    f"HTTP {resp.status_code}: {resp.text.strip()}"
                )
            except Exception as exc:
                print(f"[Chu kỳ {cycle:03d}] LỖI kết nối Collector ({args.url}): {exc}")

            if args.cycles == 0 or cycle < args.cycles:
                time.sleep(args.interval)

    print("\nHoàn tất giả lập PLC.")


if __name__ == "__main__":
    main()
