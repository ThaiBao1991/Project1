import os
import random
import sys
from datetime import date, datetime, time, timedelta
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

MFASERVER_DIR = Path(r"D:\MFA_IOT_DASHBOARD-main\mfa_iot_dashboard\MFAServer")
sys.path.insert(0, str(MFASERVER_DIR))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "VNM.settings")

import django

django.setup()

from django.db import connection, transaction
from main.models import CustomUser

random.seed(20261218)


def cur_shift_window(now: datetime):
    t = now.time()
    if time(6, 0, 0) <= t <= time(17, 59, 59):
        work_date = now.date()
        shift_cd = "D"
        start_dt = datetime.combine(work_date, time(6, 0, 0))
        end_dt = datetime.combine(work_date, time(17, 59, 59))
    elif t >= time(18, 0, 0):
        work_date = now.date()
        shift_cd = "N"
        start_dt = datetime.combine(work_date, time(18, 0, 0))
        end_dt = datetime.combine(work_date + timedelta(days=1), time(5, 59, 59))
    else:
        work_date = now.date() - timedelta(days=1)
        shift_cd = "N"
        start_dt = datetime.combine(work_date, time(18, 0, 0))
        end_dt = datetime.combine(now.date(), time(5, 59, 59))
    return work_date, shift_cd, start_dt, end_dt


def seed_admin_user():
    if not CustomUser.objects.filter(username="admin").exists():
        CustomUser.objects.create_superuser(
            username="admin",
            email="admin@mfa-demo.local",
            password="admin123",
            first_name="Admin",
            last_name="MFA",
            employee_code="00001",
        )
        print("Created superuser: admin / admin123")
    else:
        u = CustomUser.objects.get(username="admin")
        u.set_password("admin123")
        u.is_superuser = True
        u.is_staff = True
        u.is_active = True
        u.save()
        print("Verified superuser: admin / admin123")


def seed_master_data(cur):
    # 1. Languages
    langs = [
        ("vn", "Tiếng Việt", 1),
        ("en", "English", 2),
        ("jp", "日本語", 3),
    ]
    for lid, lname, sort_no in langs:
        cur.execute(
            """
            INSERT INTO list_language (language_id, language_name, remark, is_active, is_display, sort_no)
            VALUES (%s, %s, '', 1, 1, %s)
            ON DUPLICATE KEY UPDATE language_name=VALUES(language_name), is_active=1, is_display=1, sort_no=VALUES(sort_no)
            """,
            (lid, lname, sort_no),
        )

    # 2. Label groups & labels
    groups = [
        ("LBG001", "Line/Dept Dashboard Labels"),
        ("LBG002", "Report M04/M05/AllProd Labels"),
        ("CM001", "Common Weekday Labels"),
        ("OPT001", "Filter Option Labels"),
        ("MSG001", "System Message Labels"),
    ]
    for gid, desc in groups:
        cur.execute(
            """
            INSERT INTO list_labelgroup (label_group_id, label_group_description)
            VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE label_group_description=VALUES(label_group_description)
            """,
            (gid, desc),
        )

    labels = [
        # CM001
        ("CM001_001", "CN", "Sun", "日", "CM001", 1),
        ("CM001_002", "T2", "Mon", "月", "CM001", 2),
        ("CM001_003", "T3", "Tue", "火", "CM001", 3),
        ("CM001_004", "T4", "Wed", "水", "CM001", 4),
        ("CM001_005", "T5", "Thu", "木", "CM001", 5),
        ("CM001_006", "T6", "Fri", "金", "CM001", 6),
        ("CM001_007", "T7", "Sat", "土", "CM001", 7),
        # LBG001
        ("LBG001_001", "Khả dụng (A)", "Availability (A)", "稼働率(A)", "LBG001", 1),
        ("LBG001_002", "Hiệu suất (P)", "Performance (P)", "性能(P)", "LBG001", 2),
        ("LBG001_003", "Chất lượng (Q)", "Quality (Q)", "品質(Q)", "LBG001", 3),
        ("LBG001_004", "CHỈ SỐ OEE LINE", "LINE OEE", "ラインOEE", "LBG001", 4),
        ("LBG001_005", "KẾ HOẠCH & THỰC TẾ", "PLAN & ACTUAL", "計画と実績", "LBG001", 5),
        ("LBG001_006", "THỰC TÍCH SẢN XUẤT", "PRODUCTION OUTPUT", "生産実績", "LBG001", 6),
        ("LBG001_007", "OEE Tổng", "Total OEE", "総合OEE", "LBG001", 7),
        ("LBG001_008", "Sản lượng", "Output", "生産数", "LBG001", 8),
        ("LBG001_009", "Phế phẩm", "Reject", "不良", "LBG001", 9),
        ("LBG001_010", "TỐC ĐỘ SPM", "SPM SPEED", "SPM速度", "LBG001", 10),
        ("LBG001_011", "SỰ CỐ & DỪNG MÁY", "ERROR & DOWNTIME", "異常と停止", "LBG001", 11),
        ("LBG001_012", "TRỊ SỐ ĐO (ONM)", "MEASUREMENTS", "測定値", "LBG001", 12),
        ("LBG001_013", "Số lần lỗi", "Error Count", "エラー回数", "LBG001", 13),
        ("LBG001_014", "Thời gian lỗi", "Error Time", "エラー時間", "LBG001", 14),
        ("LBG001_015", "Mã hàng", "Part Code", "品番", "LBG001", 15),
        ("LBG001_016", "Số WO", "WO No", "製造指示", "LBG001", 16),
        ("LBG001_017", "Số Lot", "Lot No", "ロット", "LBG001", 17),
        ("LBG001_018", "Số lỗi/giờ", "Errors/Hour", "時間当エラー", "LBG001", 18),
        ("LBG001_019", "Thời gian sửa TB", "Avg Repair(m)", "平均修理", "LBG001", 19),
        ("LBG001_020", "Giới hạn lỗi/giờ", "Limit/Hour", "上限/時", "LBG001", 20),
        ("LBG001_021", "Tỷ lệ (%)", "Rate (%)", "率(%)", "LBG001", 21),
        ("LBG001_022", "SL lỗi", "Errors", "エラー数", "LBG001", 22),
        ("LBG001_023", "TG dừng (phút)", "Downtime (min)", "停止(分)", "LBG001", 23),
        ("LBG001_024", "Mất kết nối thiết bị:", "Disconnected equipment:", "通信断設備:", "LBG001", 24),
        ("LBG001_025", "Đang mất dữ liệu", "Data loss", "データ未受信", "LBG001", 25),
        ("LBG001_026", "Line #line# chưa có dữ liệu ca hiện tại.", "Line #line# has no shift data yet.", "ライン#line#データなし", "LBG001", 26),
        ("LBG001_027", "Line #line# đang dừng.", "Line #line# stopped.", "ライン#line#停止中", "LBG001", 27),
        ("LBG001_028", "SL tiêu chuẩn/giờ", "Std Qty/Hour", "標準/時", "LBG001", 28),
        ("LBG001_029", "SL kế hoạch WO", "WO Plan", "計画数", "LBG001", 29),
        ("LBG001_030", "SL hoàn thành", "Finished", "完了数", "LBG001", 30),
        ("LBG001_031", "SL còn lại", "Pending", "残数", "LBG001", 31),
        ("LBG001_032", "Ngoài giờ sản xuất", "Outside working hours", "営業時間外", "LBG001", 32),
        ("LBG001_033", "Đang có sự kiện line", "Line event active", "ラインイベント中", "LBG001", 33),
        ("LBG001_034", "Lỗi thiết bị", "Equipment Error", "設備異常", "LBG001", 34),
        ("LBG001_035", "Đang sản xuất", "Running", "稼働中", "LBG001", 35),
        ("LBG001_036", "TOP 10 LỖI & PHẾ PHẨM", "TOP 10 ERRORS & SCRAP", "ワースト10", "LBG001", 36),
        ("LBG001_037", "Tổng hợp phòng ban", "Department Summary", "部門集計", "LBG001", 37),
        ("LBG001_038", "Trạng thái Line", "Line Status", "ライン状態", "LBG001", 38),
        ("LBG001_039", "Thời gian chạy", "Run Time", "稼働時間", "LBG001", 39),
        ("LBG001_040", "Thời gian chờ", "Wait Time", "待機時間", "LBG001", 40),
        ("LBG001_042", "Chưa đạt chuẩn", "Below Standard", "基準未満", "LBG001", 42),
        ("LBG001_043", "Đạt chuẩn", "On Target", "基準達成", "LBG001", 43),
        ("LBG001_044", "Cảnh báo", "Warning", "警告", "LBG001", 44),
        ("LBG001_045", "Thiết bị đang lỗi:", "Faulted equipment:", "異常設備:", "LBG001", 45),
        ("LBG001_046", "Không nhận được dữ liệu PLC", "No PLC data received", "PLCデータ未受信", "LBG001", 46),
        ("LBG001_047", "Đang bảo trì", "Maintenance", "メンテナンス", "LBG001", 47),
        ("LBG001_048", "đang diễn ra", "in progress", "進行中", "LBG001", 48),
        ("LBG001_049", "Cập nhật lúc", "Updated at", "更新", "LBG001", 49),
        ("LBG001_050", "Mất kết nối máy chủ WebSocket", "WebSocket disconnected", "WS切断", "LBG001", 50),
        ("LBG001_051", "Đang kết nối lại...", "Reconnecting...", "再接続中...", "LBG001", 51),
        ("LBG001_052", "Đang tải dữ liệu...", "Loading data...", "読込中...", "LBG001", 52),
        ("LBG001_053", "Khí nén", "Air Pressure", "エア圧", "LBG001", 53),
        ("LBG001_054", "Điện năng", "Power", "電力", "LBG001", 54),
        ("LBG001_055", "Ca hiện tại", "Current Shift", "現在シフト", "LBG001", 55),
        ("LBG001_056", "Xem ca trước", "Prev Shift", "前シフト", "LBG001", 56),
        ("LBG001_057", "Nhân sự phụ trách", "Shift Staff", "担当者", "LBG001", 57),
        ("LBG001_058", "Số lỗi thiết bị", "Fault Count", "故障回数", "LBG001", 58),
        ("LBG001_059", "Phế phẩm (pcs)", "Scrap (pcs)", "不良数", "LBG001", 59),
        ("LBG001_060", "OEE theo từng công đoạn", "OEE by Equipment", "設備別OEE", "LBG001", 60),
        ("LBG001_061", "Lũy kế (%)", "Cumulative (%)", "累計(%)", "LBG001", 61),
        ("LBG001_062", "SL lỗi", "Error Qty", "エラー数", "LBG001", 62),
        ("LBG001_063", "Tỷ lệ phế (%)", "Reject Rate (%)", "不良率(%)", "LBG001", 63),
        ("LBG001_064", "Top 10 sự cố thiết bị", "Top 10 Equipment Errors", "設備エラーTOP10", "LBG001", 64),
        ("LBG001_065", "Top 10 phế phẩm thiết bị", "Top 10 Scrap", "不良TOP10", "LBG001", 65),
        ("LBG001_066", "TOP 10 LỖI", "TOP 10 ERRORS", "エラーTOP10", "LBG001", 66),
        ("LBG001_067", "Tổ trưởng (TL)", "Team Leader", "TL", "LBG001", 67),
        ("LBG001_068", "KTV Trưởng (EL)", "Eng Leader", "EL", "LBG001", 68),
        ("LBG001_069", "Đội trưởng (LL)", "Line Leader", "LL", "LBG001", 69),
        ("LBG001_070", "KTV (ENG)", "Engineer", "ENG", "LBG001", 70),
        ("LBG001_071", "Chuẩn", "Standard", "標準", "LBG001", 71),
        ("LBG001_072", "Thực tế", "Actual", "実績", "LBG001", 72),
        ("LBG001_073", "Chênh lệch", "Diff", "差異", "LBG001", 73),
        ("LBG001_075", "TOP 10 LỖI & PHẾ PHẨM / SPM", "TOP 10 & SPM", "TOP10/SPM", "LBG001", 75),
        ("LBG001_076", "So với ca trước", "vs Prev Shift", "前シフト比", "LBG001", 76),
        ("LBG001_100", "Lũy kế thực tế", "Actual Cum", "累計実績", "LBG001", 100),
        ("LBG001_101", "Lũy kế kế hoạch", "Plan Cum", "累計計画", "LBG001", 101),
        ("LBG001_102", "Thực tế theo giờ", "Hourly Actual", "時間実績", "LBG001", 102),
        ("LBG001_103", "Chuẩn theo giờ", "Hourly Std", "時間標準", "LBG001", 103),
        # LBG002 & MSG001
        ("LBG002_001", "Báo cáo tổng hợp sản xuất", "All Production Report", "全生産レポート", "LBG002", 1),
        ("MSG001_001", "Không có dữ liệu phù hợp", "No matching data found", "データなし", "MSG001", 1),
        ("MSG001_002", "Đang tải dữ liệu báo cáo...", "Loading report data...", "読込中...", "MSG001", 2),
    ]
    for lid, vn, en, jp, gid, sno in labels:
        cur.execute(
            """
            INSERT INTO list_labelsetting (label_id, label_name_vn, label_name_en, label_name_jp, label_name_cn, label_name_zz, option_value, is_active, sort_no, label_group_type_id)
            VALUES (%s, %s, %s, %s, %s, %s, '', 1, %s, %s)
            ON DUPLICATE KEY UPDATE label_name_vn=VALUES(label_name_vn), label_name_en=VALUES(label_name_en), label_name_jp=VALUES(label_name_jp), is_active=1, sort_no=VALUES(sort_no), label_group_type_id=VALUES(label_group_type_id)
            """,
            (lid, vn, en, jp, en, en, sno, gid),
        )

    # 3. Departments (valid MPTT tree)
    depts = [
        ("62000", "Khối Sản Xuất Motor", "Motor Production Division", "モーター製造部", None, 1, 6, 1, 0),
        ("62100", "Phòng Lắp Ráp 1", "Assembly Section 1", "組立1課", "62000", 2, 3, 1, 1),
        ("62200", "Phòng Lắp Ráp 2", "Assembly Section 2", "組立2課", "62000", 4, 5, 1, 1),
    ]
    for did, nvn, nen, njp, pid, lft, rght, tid, lvl in depts:
        cur.execute(
            """
            INSERT INTO list_department (department_id, department_name_vn, department_name_en, department_name_jp, department_name_cn, department_name_zz, remark, is_active, lft, rght, tree_id, mptt_level, parent_id)
            VALUES (%s, %s, %s, %s, %s, %s, 'Demo', 1, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE department_name_vn=VALUES(department_name_vn), department_name_en=VALUES(department_name_en), is_active=1, lft=VALUES(lft), rght=VALUES(rght), tree_id=VALUES(tree_id), mptt_level=VALUES(mptt_level), parent_id=VALUES(parent_id)
            """,
            (did, nvn, nen, njp, nen, nen, lft, rght, tid, lvl, pid),
        )

    # 4. Shifts (D = Day 06:00-17:59:59, N = Night 18:00-05:59:59)
    shifts = [
        ("D", "Ca Ngày (06:00 - 18:00)", "Day Shift (06:00 - 18:00)", "昼勤", "06:00:00", "17:59:59", None, None, 1),
        ("N", "Ca Đêm (18:00 - 06:00)", "Night Shift (18:00 - 06:00)", "夜勤", "18:00:00", "23:59:59", "00:00:00", "05:59:59", 2),
    ]
    for sid, svn, sen, sjp, f1, t1, f2, t2, sno in shifts:
        cur.execute(
            """
            INSERT INTO list_shift (
                shift_id, shift_name_vn, shift_name_en, shift_name_jp, shift_name_cn, shift_name_zz,
                default_from_time1, default_to_time1, default_from_time2, default_to_time2,
                standard_work_from_time1, standard_work_to_time1, standard_work_from_time2, standard_work_to_time2,
                receive_data_from_time1, receive_data_to_time1, receive_data_from_time2, receive_data_to_time2,
                before_start_minute, after_end_minute, remark, is_active, sort_no
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, 15, 15, 'Demo', 1, %s)
            ON DUPLICATE KEY UPDATE
                shift_name_vn=VALUES(shift_name_vn), shift_name_en=VALUES(shift_name_en),
                default_from_time1=VALUES(default_from_time1), default_to_time1=VALUES(default_to_time1),
                default_from_time2=VALUES(default_from_time2), default_to_time2=VALUES(default_to_time2),
                is_active=1, sort_no=VALUES(sort_no)
            """,
            (sid, svn, sen, sjp, sen, sen, f1, t1, f2, t2, f1, t1, f2, t2, f1, t1, f2, t2, sno),
        )

    # Timeline settings (13 slots matching prod_qty_lst)
    cur.execute("DELETE FROM list_dashboardtimelinesetting WHERE shift_id IN ('D', 'N')")
    d_slots = [
        ("06:00:00", 1, 0), ("07:00:00", 2, 0), ("08:00:00", 3, 0), ("09:00:00", 4, 0),
        ("10:00:00", 5, 0), ("11:00:00", 6, 0), ("12:00:00", 7, 0), ("13:00:00", 8, 0),
        ("14:00:00", 9, 0), ("15:00:00", 10, 0), ("16:00:00", 11, 0), ("17:00:00", 12, 0),
        ("18:00:00", 13, 0),
    ]
    n_slots = [
        ("18:00:00", 1, 0), ("19:00:00", 2, 0), ("20:00:00", 3, 0), ("21:00:00", 4, 0),
        ("22:00:00", 5, 0), ("23:00:00", 6, 0), ("00:00:00", 7, 1), ("01:00:00", 8, 1),
        ("02:00:00", 9, 1), ("03:00:00", 10, 1), ("04:00:00", 11, 1), ("05:00:00", 12, 1),
        ("06:00:00", 13, 1),
    ]
    for sid, slots in [("D", d_slots), ("N", n_slots)]:
        for tl, sno, nxt in slots:
            cur.execute(
                """
                INSERT INTO list_dashboardtimelinesetting (time_line, sort_no, is_active, is_next_date, shift_id)
                VALUES (%s, %s, 1, %s, %s)
                """,
                (tl, sno, nxt, sid),
            )

    # 5. Lines
    lines = [
        ("A20", "62100", 2000, 2200, 2200, 2, 92.0, 95.0, 98.0, 5, 1),
        ("A21", "62100", 1900, 2100, 2100, 2, 90.0, 94.0, 98.0, 5, 2),
        ("A37", "62200", 2100, 2300, 2300, 2, 91.0, 95.0, 98.5, 5, 3),
        ("B10", "62200", 1800, 2000, 2000, 2, 90.0, 93.0, 97.5, 6, 4),
    ]
    for lid, did, ptgt, dcap, pcap, weq, a_std, p_std, q_std, lim_p, sno in lines:
        cur.execute(
            """
            INSERT INTO list_line (
                line_id, ip_address, remark, is_active, is_request_amr, is_use_alarm_light,
                line_type, prod_target_qty, design_cap_qty, prod_cap_qty, winding_equip_qty,
                is_maintenance, sort_no, department_id,
                a_standard_parameter, p_standard_parameter, q_standard_parameter, limit_pause_per_hour
            )
            VALUES (%s, '127.0.0.1', 'Demo Line', 1, 0, 1, 'M', %s, %s, %s, %s, 0, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE
                is_active=1, line_type='M', prod_target_qty=VALUES(prod_target_qty),
                design_cap_qty=VALUES(design_cap_qty), prod_cap_qty=VALUES(prod_cap_qty),
                department_id=VALUES(department_id),
                a_standard_parameter=VALUES(a_standard_parameter),
                p_standard_parameter=VALUES(p_standard_parameter),
                q_standard_parameter=VALUES(q_standard_parameter),
                limit_pause_per_hour=VALUES(limit_pause_per_hour)
            """,
            (lid, ptgt, dcap, pcap, weq, sno, did, a_std, p_std, q_std, lim_p),
        )

    # 6. Equipment Groups & Line Specifications
    eq_groups = [
        (1, "Nhóm Quấn Dây (Winding)", 1),
        (2, "Nhóm Lắp Ráp (Assembly)", 2),
        (3, "Nhóm Kiểm Tra (Testing)", 3),
    ]
    for gid, gname, sno in eq_groups:
        cur.execute(
            """
            INSERT INTO list_equipmentgroup (equipment_group_id, equipment_group_name, sort_no, is_active)
            VALUES (%s, %s, %s, 1)
            ON DUPLICATE KEY UPDATE equipment_group_name=VALUES(equipment_group_name), is_active=1
            """,
            (gid, gname, sno),
        )

    cur.execute("DELETE FROM list_linespecification")
    for lid, *_ in lines:
        for gid, eq_qty, spm_rate in [(1, 2, 36.0), (2, 1, 35.0), (3, 1, 36.5)]:
            cur.execute(
                """
                INSERT INTO list_linespecification (equipment_qty, group_spm_rate, equipmentgroup_id, line_id)
                VALUES (%s, %s, %s, %s)
                """,
                (eq_qty, spm_rate, gid, lid),
            )

    # 7. Equipment (MUST be numeric strings because views.py casts int(mtr_mst_equip_cd))
    eq_templates = [
        (1, "Quấn dây 1", "Winding 1", 1, 1, 1, 1, 1, 0, 1.0, 0, 1, 0, 0, 1),
        (2, "Quấn dây 2", "Winding 2", 1, 1, 1, 1, 1, 0, 1.0, 0, 1, 0, 0, 1),
        (3, "Hàn cổ góp", "Commutator Weld", 1, 1, 1, 1, 0, 0, 1.0, 0, 1, 0, 0, 2),
        (4, "Ép trục Rotor", "Shaft Press", 1, 1, 1, 1, 0, 0, 1.0, 0, 1, 0, 0, 2),
        (5, "Cân bằng động", "Dynamic Balance", 1, 1, 1, 1, 0, 0, 1.0, 0, 1, 0, 0, 2),
        (6, "Lắp vỏ Motor", "Housing Assy", 1, 1, 1, 1, 0, 0, 1.0, 0, 0, 1, 0, 2),
        (7, "Lắp nắp Endbell", "Endbell Assy", 1, 1, 1, 1, 0, 0, 1.0, 0, 0, 0, 1, 2),
        (8, "Tra dầu & Ép nắp", "Oiling & Press", 1, 1, 1, 0, 0, 0, 1.0, 1, 0, 0, 0, 2),
        (9, "Kiểm tra điện (AT)", "Auto Test", 1, 1, 1, 1, 0, 0, 1.0, 1, 0, 0, 0, 3),
        (10, "Kiểm tra cuối & Đóng gói", "Final Check", 1, 1, 1, 1, 0, 1, 1.0, 1, 0, 0, 0, 3),
    ]
    line_eq_map = {}
    for l_idx, (lid, *_) in enumerate(lines, start=1):
        base = l_idx * 100
        line_eq_map[lid] = []
        for idx, nvn, nen, ca, cp, cq, scrap, wind, cqty, srate, cm, cr, ch, ce, egid in eq_templates:
            eq_id = str(base + idx)
            plc_cd = eq_id  # Khop ca AFTER INSERT trigger lan usp_auto_vfa_mtr_datamain_chksum
            line_eq_map[lid].append((eq_id, idx, nvn, nen, cqty, cm, cr, ch, ce))
            cur.execute(
                """
                INSERT INTO list_equipment (
                    equipment_id, equipment_plc_cd, equipment_name_vn, equipment_name_en, equipment_name_jp,
                    equipment_name_cn, equipment_name_zz, remark, sort_no, is_active,
                    is_calculate_a, is_calculate_p, is_calculate_q, is_have_scrap, is_calculate_qty,
                    is_winding_equip, standard_rate, is_calculate_motor, is_calculate_rotor,
                    is_calculate_housing, is_calculate_endbell, equipmentgroup_id
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 1, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    equipment_plc_cd=VALUES(equipment_plc_cd),
                    equipment_name_vn=VALUES(equipment_name_vn), equipment_name_en=VALUES(equipment_name_en),
                    is_active=1, is_calculate_qty=VALUES(is_calculate_qty), equipmentgroup_id=VALUES(equipmentgroup_id)
                """,
                (
                    eq_id, plc_cd, f"{lid}-{nvn}", f"{lid}-{nen}", f"{lid}-{nen}",
                    f"{lid}-{nen}", f"{lid}-{nen}", f"Demo {lid}", idx,
                    ca, cp, cq, scrap, cqty, wind, srate, cm, cr, ch, ce, egid,
                ),
            )

    # 8. Equipment Status Types
    for stid, svn, sen in [("1", "Đang chạy", "Running"), ("2", "Đang lỗi", "Error"), ("3", "Đang chờ", "Waiting")]:
        cur.execute(
            """
            INSERT INTO list_equipmentstatustype (status_id, status_name_vn, status_name_en, status_name_jp, status_name_cn, status_name_zz, remark, is_active)
            VALUES (%s, %s, %s, %s, %s, %s, '', 1)
            ON DUPLICATE KEY UPDATE status_name_vn=VALUES(status_name_vn), status_name_en=VALUES(status_name_en), is_active=1
            """,
            (stid, svn, sen, sen, sen, sen),
        )

    # 9. Equipment Errors
    err_defs = [
        (101, "Kẹt phôi cấp liệu", "Feeder Jam"),
        (102, "Đứt dây đồng cuộn", "Wire Break"),
        (103, "Lỗi cảm biến vị trí", "Position Sensor Fault"),
        (104, "Quá dòng động cơ servo", "Servo Overcurrent"),
        (105, "Thiếu linh kiện đầu vào", "Material Empty"),
        (106, "Sai lực ép trục", "Press Force NG"),
        (9999, "Dừng chủ động / 5S", "Planned Stop / 5S"),
    ]
    cur.execute("DELETE FROM list_equipmenterror")
    for lid, eq_list in line_eq_map.items():
        for eq_id, *_ in eq_list:
            for ecd, evn, een in err_defs:
                cur.execute(
                    """
                    INSERT INTO list_equipmenterror (error_cd, error_name_vn, error_name_en, error_name_jp, error_name_cn, error_name_zz, remark, is_active, equipment_id)
                    VALUES (%s, %s, %s, %s, %s, %s, '', 1, %s)
                    """,
                    (ecd, evn, een, een, een, een, eq_id),
                )

    # 10. Measure Types (1,2,3,4,7 for MFAWeb + _02_oee_ext1; 9,10 for _06_oee)
    mtypes = [
        ("1", "Dòng điện không tải", "No-load Current", "A", 0.35, 0.45, 1),
        ("2", "Tốc độ vòng quay", "RPM Speed", "rpm", 8000, 12000, 2),
        ("3", "Điện trở cuộn dây", "Coil Resistance", "Ω", 1.2, 1.8, 3),
        ("4", "Độ ồn động cơ", "Motor Noise", "dB", 45, 62, 4),
        ("7", "Độ đảo trục", "Shaft Runout", "mm", 0.01, 0.05, 5),
        ("9", "Áp suất khí nén", "Air Pressure", "MPa", 0.45, 0.70, 9),
        ("10", "Công suất điện tiêu thụ", "Power Consumption", "kWh", 10.0, 45.0, 10),
    ]
    for mid, mvn, men, munit, wlim, olim, sno in mtypes:
        cur.execute(
            """
            INSERT INTO list_meansuretype (
                meansure_id, meansure_name_vn, meansure_name_en, meansure_name_jp, meansure_name_cn, meansure_name_zz,
                meansure_unit, meansure_warning_limit, meansure_overhead_limit, remark, is_active,
                source_data_type, is_need_cal_avg, is_need_cal_per_prod_qty, sort_no
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 'Demo', 1, 'PLC', 1, 0, %s)
            ON DUPLICATE KEY UPDATE
                meansure_name_vn=VALUES(meansure_name_vn), meansure_name_en=VALUES(meansure_name_en),
                meansure_unit=VALUES(meansure_unit), meansure_warning_limit=VALUES(meansure_warning_limit),
                meansure_overhead_limit=VALUES(meansure_overhead_limit), is_active=1, sort_no=VALUES(sort_no)
            """,
            (mid, mvn, men, men, men, men, munit, wlim, olim, sno),
        )

    # 11. Line Event Types & System Config
    for evid, evn, een in [(1, "Nghỉ giải lao", "Break Time"), (2, "Đổi mã hàng", "Changeover"), (3, "Nghỉ bảo trì", "Maintenance")]:
        cur.execute(
            """
            INSERT INTO list_lineeventtype (line_event_type_id, line_event_type_name_vn, line_event_type_name_en, line_event_type_name_jp, line_event_type_name_cn, line_event_type_name_zz, remark, sort_no, is_active)
            VALUES (%s, %s, %s, %s, %s, %s, '', %s, 1)
            ON DUPLICATE KEY UPDATE line_event_type_name_vn=VALUES(line_event_type_name_vn), is_active=1
            """,
            (evid, evn, een, een, een, een, evid),
        )

    cur.execute(
        """
        INSERT INTO list_systemconfig (system_config_id, system_config_description, system_config_value)
        VALUES ('CFG001', 'Demo Mode', '1')
        ON DUPLICATE KEY UPDATE system_config_value='1'
        """
    )

    # 12. Auth Groups & Main GroupInfo (for getLineEmpInfo TL/LL/EL/ENG)
    role_groups = [
        (1, "01", "TL_Group", "Tổ trưởng", "Team Leader", "組長", 1),
        (2, "02", "LL_Group", "Đội trưởng", "Line Leader", "班長", 2),
        (3, "03", "EL_Group", "KTV Trưởng", "Eng Leader", "技術主任", 3),
        (4, "04", "ENG_Group", "Kỹ thuật viên", "Engineer", "技術員", 4),
    ]
    for gid, ginfo_id, ag_name, gvn, gen, gjp, gsort in role_groups:
        cur.execute(
            """
            INSERT INTO auth_group (id, name) VALUES (%s, %s)
            ON DUPLICATE KEY UPDATE name=VALUES(name)
            """,
            (gid, ag_name),
        )
        cur.execute(
            """
            INSERT INTO main_groupinfo (group_info_id, group_name_vn, group_name_en, group_name_jp, group_name_cn, group_name_zz, group_id, group_sortno)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            ON DUPLICATE KEY UPDATE group_name_vn=VALUES(group_name_vn), group_name_en=VALUES(group_name_en), group_sortno=VALUES(group_sortno)
            """,
            (ginfo_id, gvn, gen, gjp, gen, gen, gid, gsort),
        )

    return lines, line_eq_map


def seed_transactional_demo(cur, lines, line_eq_map):
    now = datetime.now().replace(microsecond=0)
    cur_work_date, cur_shift_cd, cur_start_dt, cur_end_dt = cur_shift_window(now)
    print(f"Current active shift: work_date={cur_work_date}, shift={cur_shift_cd} ({cur_start_dt} -> {cur_end_dt})")

    # Clean demo transactional tables before re-seeding cleanly
    for tbl in [
        "vfa_work_plan_event",
        "vfa_work_plan_employee",
        "vfa_work_plan",
        "vfa_mtr_map_wos",
        "vfa_mtr_sum_dataerror",
        "vfa_mtr_sum_measure",
        "vfa_mtr_sum_measure2",
        "vfa_mtr_sum_measure_spec_log",
        "vfa_mtr_sum_main_equipstatus",
        "vfa_mtr_sum_main_oee_byshift",
        "vfa_mtr_sum_main_spm",
        "vfa_mtr_sum_main_bymin",
        "vfa_mtr_sum_mainmax",
        "vfa_mtr_sum_master",
    ]:
        cur.execute(f"DELETE FROM {tbl}")

    # Build list of (work_date, shift_cd, from_dt, to_dt, is_current)
    # 7 past days (both D and N where completed) + current shift
    shift_records = []
    for day_offset in range(7, 0, -1):
        wd = cur_work_date - timedelta(days=day_offset)
        shift_records.append((wd, "D", datetime.combine(wd, time(6, 0, 0)), datetime.combine(wd, time(17, 59, 59)), False))
        shift_records.append((wd, "N", datetime.combine(wd, time(18, 0, 0)), datetime.combine(wd + timedelta(days=1), time(5, 59, 59)), False))

    # If current shift is N (18:00..23:59 or 00:00..05:59), D of cur_work_date already finished!
    if cur_shift_cd == "N":
        shift_records.append((cur_work_date, "D", datetime.combine(cur_work_date, time(6, 0, 0)), datetime.combine(cur_work_date, time(17, 59, 59)), False))

    shift_records.append((cur_work_date, cur_shift_cd, cur_start_dt, cur_end_dt, True))

    part_codes = {
        "A20": ("RS-555PH-22110", "LOT2612A"),
        "A21": ("FC-280SA-18165", "LOT2612B"),
        "A37": ("RK-370CA-15370", "LOT2612C"),
        "B10": ("FF-180SH-24850", "LOT2612D"),
    }

    staff_pool = {
        "A20": ("Nguyễn Văn An", "Trần Minh Tuấn", "Lê Hoàng Nam", "Phạm Đức Huy"),
        "A21": ("Lê Thị Mai", "Nguyễn Quốc Bảo", "Võ Thành Công", "Đặng Hữu Phước"),
        "A37": ("Trần Văn Hùng", "Bùi Quang Vinh", "Hoàng Minh Khôi", "Đỗ Anh Khoa"),
        "B10": ("Phạm Thị Lan", "Ngô Xuân Trường", "Vũ Hải Đăng", "Cao Thanh Tùng"),
    }

    err_codes_normal = [101, 102, 103, 104, 105, 106]
    measure_specs = [
        (1, 0.36, 0.44, 0.40),
        (2, 8500.0, 11500.0, 10120.0),
        (3, 1.30, 1.70, 1.48),
        (4, 46.0, 58.0, 52.4),
        (7, 0.012, 0.045, 0.024),
    ]

    for wd, scd, from_dt, to_dt, is_cur in shift_records:
        elapsed_min = max(90, int((min(now, to_dt) - from_dt).total_seconds() // 60)) if is_cur else 720
        elapsed_hrs = elapsed_min / 60.0

        for lid, did, ptgt, dcap, pcap, weq, a_std, p_std, q_std, lim_p, sno in lines:
            part_cd, lot_no = part_codes[lid]
            tl_name, el_name, ll_name, eng_name = staff_pool[lid]

            # Work Plan
            cur.execute(
                """
                INSERT INTO vfa_work_plan (
                    work_date, shift_cd, line_cd, dept_cd, from_work_datetime, to_work_datetime,
                    before_start_minute, after_end_minute, is_active, is_request_amr,
                    create_user, tl_emp, eng_emp, ll_emp
                )
                VALUES (%s, %s, %s, %s, %s, %s, 15, 15, 1, 0, 'admin', %s, %s, %s)
                """,
                (wd, scd, lid, did, from_dt, to_dt, tl_name, eng_name, ll_name),
            )
            plan_id = cur.lastrowid

            # Employees (TL, EL, LL, ENG) for current shift
            if is_cur:
                for emp_idx, (role, ename, ecode) in enumerate(
                    [("TL", tl_name, "E101"), ("EL", el_name, "E102"), ("LL", ll_name, "E103"), ("ENG", eng_name, "E104")],
                    start=1,
                ):
                    cur.execute(
                        """
                        INSERT INTO vfa_work_plan_employee (work_date, shift_cd, line_cd, plan_id, emp_userid, emp_code, emp_firstname, emp_role)
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
                        """,
                        (wd, scd, lid, plan_id, emp_idx, ecode, ename, role),
                    )

            # Work Orders (1 finished + 1 active)
            fin_qty = int(ptgt * min(elapsed_hrs, 3.0) * 0.45)
            cur.execute(
                """
                INSERT INTO vfa_mtr_map_wos (
                    wo_no, wo_prod_date, wo_shift_cd, wo_line_cd, wo_part_cd, wo_lot_no, wo_lot_no_expand,
                    wo_plan_qty, wo_prod_qty, wo_start_datetime, wo_end_datetime, wo_prepare_datetime,
                    wo_register_status_id, wo_create_user
                )
                VALUES (%s, %s, %s, %s, %s, %s, '-01', %s, %s, %s, %s, %s, 9, 'admin')
                """,
                (
                    f"WO-{lid}-{wd.strftime('%m%d')}-1",
                    wd, scd, lid, part_cd, lot_no,
                    fin_qty, fin_qty, from_dt, from_dt + timedelta(minutes=8),
                    from_dt + timedelta(minutes=8),
                ),
            )
            cur.execute(
                """
                INSERT INTO vfa_mtr_map_wos (
                    wo_no, wo_prod_date, wo_shift_cd, wo_line_cd, wo_part_cd, wo_lot_no, wo_lot_no_expand,
                    wo_plan_qty, wo_prod_qty, wo_start_datetime, wo_end_datetime, wo_prepare_datetime,
                    wo_register_status_id, wo_create_user
                )
                VALUES (%s, %s, %s, %s, %s, %s, '-02', %s, %s, %s, %s, NULL, %s, 'admin')
                """,
                (
                    f"WO-{lid}-{wd.strftime('%m%d')}-2",
                    wd, scd, lid, part_cd, lot_no,
                    int(ptgt * 10), int(ptgt * elapsed_hrs * 0.92),
                    from_dt + timedelta(minutes=15), None if is_cur else to_dt,
                    2 if is_cur else 9,
                ),
            )

            # Line base production count
            line_factor = {"A20": 0.94, "A21": 0.91, "A37": 0.95, "B10": 0.87}[lid]
            base_prod_qty = max(300, int((dcap / 60.0) * elapsed_min * line_factor * random.uniform(0.96, 1.03)))

            # Build 13 cumulative hourly buckets for mtr_summx_prod_qty_lst
            slots_elapsed = min(12, max(2, int(elapsed_min // 60) + 1))
            cum_list = [0]
            for s in range(1, 13):
                if s <= slots_elapsed:
                    cum_list.append(int(base_prod_qty * (s / slots_elapsed)))
                else:
                    cum_list.append(0)
            prod_qty_lst_str = ",".join(str(x) for x in cum_list)

            line_a_vals, line_p_vals, line_q_vals = [], [], []
            total_line_err_sec = 0

            for eq_id, eq_idx, nvn, nen, is_calc_qty, cm, cr, ch, ce in line_eq_map[lid]:
                # Master record
                cur.execute(
                    """
                    INSERT INTO vfa_mtr_sum_master (
                        mtr_mst_work_date, mtr_mst_shift_cd, mtr_mst_line_cd, mtr_mst_equip_cd, mtr_mst_dept_cd,
                        mtr_mst_standard_qty, mtr_mst_work_time, mtr_mst_last_activity_date, mtr_mst_start_qty,
                        mtr_mst_design_qty, mtr_mst_start_error_time, mtr_mst_start_error_count,
                        mtr_mst_is_calc_a, mtr_mst_is_calc_p, mtr_mst_is_calc_q, mtr_mst_is_calc_qty
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 0, %s, 0, 0, 1, 1, 1, %s)
                    """,
                    (
                        wd, scd, lid, eq_id, did,
                        ptgt, elapsed_min, now if is_cur else to_dt, str(dcap), is_calc_qty,
                    ),
                )
                mst_id = cur.lastrowid

                eq_prod = base_prod_qty + random.randint(-15, 20)
                eq_reject = max(1, int(eq_prod * random.uniform(0.008, 0.025)))
                err_cnt = random.randint(1, 5)
                err_sec = err_cnt * random.randint(90, 260)
                total_line_err_sec += err_sec
                online_sec = max(600, elapsed_min * 60 - err_sec)
                spm_val = round((dcap / 60.0) * random.uniform(0.88, 1.02), 1)
                eq_status = 2 if (is_cur and lid == "B10" and eq_idx == 4) else (3 if (is_cur and eq_idx == 8) else 1)
                eq_errcode = 104 if eq_status == 2 else 0

                a_val = max(0.0, min(100.0, (elapsed_min * 60 - err_sec) / max(1, elapsed_min * 60) * 100.0))
                p_val = max(0.0, min(120.0, eq_prod / max(1.0, (dcap / 60.0) * elapsed_min) * 100.0))
                q_val = max(0.0, min(100.0, (eq_prod - eq_reject) / max(1, eq_prod) * 100.0))
                line_a_vals.append(a_val)
                line_p_vals.append(p_val)
                line_q_vals.append(q_val)

                # Mainmax
                cur.execute(
                    """
                    INSERT INTO vfa_mtr_sum_mainmax (
                        mtr_mst_work_date, mtr_mst_id, mtr_summx_trans_date, mtr_summx_pro_qty,
                        mtr_summx_equip_status, mtr_summx_reject_qty, mtr_summx_error_count,
                        mtr_summx_online_time, mtr_summx_errprocess_time, mtr_summx_pause_time,
                        mtr_summx_pre_wait_time, mtr_summx_reject_lst, mtr_summx_errworkprocess_time,
                        mtr_summx_online_time_spm, mtr_summx_prod_qty_lst, mtr_summx_update_date,
                        mtr_summx_errcode, mtr_summx_program_code, mtr_summx_serial_no,
                        mtr_summx_pro_qty_uncombine, mtr_summx_pro_spm, mtr_summx_pro_5avgspm,
                        mtr_summx_pro_downtime_M05_sec, mtr_summx_pro_changeover_M04_sec,
                        mtr_summx_error_count_new, mtr_summx_ng_spm_count, mtr_summx_ng_err_count
                    )
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, 120, 60, %s, %s, %s, %s, %s, %s, 'PRG01', %s, 0, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        wd, mst_id, now if is_cur else to_dt, eq_prod,
                        eq_status, eq_reject, err_cnt,
                        online_sec, err_sec,
                        f"1_{eq_reject}", int(err_sec * 0.8), online_sec, prod_qty_lst_str,
                        now if is_cur else to_dt, eq_errcode, f"SN{eq_id}",
                        spm_val, spm_val, err_sec, 480 if eq_idx == 1 else 0,
                        str(err_cnt), 2 if (is_cur and lid == "B10" and eq_idx == 1) else 0,
                        3 if (is_cur and lid == "B10" and eq_idx == 4) else 0,
                    ),
                )

                # SPM last 5 min for current shift (used by usp_dsblive_...dept_02_oee)
                if is_cur and is_calc_qty == 1:
                    for m_back in range(0, 6):
                        t_spm = (now - timedelta(minutes=m_back)).replace(second=0)
                        cur.execute(
                            """
                            INSERT INTO vfa_mtr_sum_main_spm (
                                mtr_mst_work_date, mtr_mst_work_month, mtr_mst_id, mtr_sumspm_round_trans_date,
                                mtr_sumspm_trans_date, mtr_sumspm_time, mtr_sumspm_qty, mtr_sumspm_smp, mtr_sumspm_smpreal, mtr_sumspm_5mavg
                            )
                            VALUES (%s, %s, %s, %s, %s, 60, %s, %s, %s, %s)
                            """,
                            (wd, wd.month, mst_id, t_spm, t_spm, int(spm_val), spm_val, spm_val, spm_val),
                        )

                # Equipstatus durations (used by dept_03_oee)
                if is_cur:
                    for stid, sec_dur in [("1", online_sec), ("2", err_sec), ("3", 180)]:
                        b_t = from_dt + timedelta(seconds=int(stid) * 10)
                        cur.execute(
                            """
                            INSERT INTO vfa_mtr_sum_main_equipstatus (
                                mtr_mst_work_date, mtr_mst_work_month, mtr_mst_id,
                                mtr_sts_begin_time, mtr_sts_end_time, mtr_sts_total_in_second, mtr_sts_equip_status
                            )
                            VALUES (%s, %s, %s, %s, %s, %s, %s)
                            """,
                            (wd, wd.month, mst_id, b_t, b_t + timedelta(seconds=sec_dur), sec_dur, int(stid)),
                        )

                # Error events in vfa_mtr_sum_dataerror
                for e_seq in range(1, err_cnt + 1):
                    offset_min = min(elapsed_min - 10, max(5, int((e_seq / (err_cnt + 1)) * elapsed_min)))
                    err_start = from_dt + timedelta(minutes=offset_min)
                    rep_sec = random.randint(90, 320)
                    err_end = min(to_dt, err_start + timedelta(seconds=rep_sec))
                    ecd = 9999 if (e_seq == 1 and eq_idx in (2, 6)) else random.choice(err_codes_normal)
                    cur.execute(
                        """
                        INSERT INTO vfa_mtr_sum_dataerror (
                            mtr_mst_work_date, mtr_mst_id, mtr_sumer_seqno, mtr_sumer_err_date, mtr_sumer_err_date_end,
                            mtr_sumer_trans_date, mtr_sumer_errcode, mtr_sumer_repair_time, mtr_sumer_create_date,
                            mtr_sumer_hh, mtr_sumer_mm, mtr_sumer_ss, mtr_sumer_serial_no, mtr_sumer_line_event_type_id
                        )
                        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, NULL)
                        """,
                        (
                            wd, mst_id, e_seq, err_start, err_end,
                            err_end, ecd, rep_sec, err_end,
                            err_start.hour, err_start.minute, err_start.second, f"SN{eq_id}",
                        ),
                    )

                # Measurements (on test/final equipment idx 9 & 10)
                if eq_idx in (9, 10):
                    for mtype_id, mmin, mmax, mtarget in measure_specs:
                        for sample_idx in range(1, 4):
                            pqty_idx = sample_idx * 150
                            real_v = round(mtarget + random.uniform(-(mmax - mmin) * 0.25, (mmax - mmin) * 0.25), 4)
                            cur.execute(
                                """
                                INSERT INTO vfa_mtr_sum_measure (
                                    mtr_mst_work_date, mtr_mst_id, mtr_msdt_type_id, mtr_msdt_prod_qty,
                                    mtr_msdt_trans_date, mtr_msdt_real_val, mtr_msdt_min_val, mtr_msdt_max_val,
                                    mtr_msdt_create_date, mtr_msdt_part_cd, mtr_msdt_rtr_cd
                                )
                                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                                """,
                                (
                                    wd, mst_id, mtype_id, pqty_idx,
                                    from_dt + timedelta(minutes=sample_idx * 30), real_v, mmin, mmax,
                                    from_dt + timedelta(minutes=sample_idx * 30), part_cd, part_cd,
                                ),
                            )
                        if is_cur:
                            cur.execute(
                                """
                                INSERT INTO vfa_mtr_sum_measure_spec_log (
                                    mtr_mst_work_date, mtr_mst_id, mtr_msdt_type_id, mtr_msdt_part_cd, mtr_msdt_rtr_cd,
                                    mtr_msdt_srt_prod_qty, mtr_msdt_prod_qty, mtr_msdt_min_val, mtr_msdt_max_val,
                                    mtr_msdt_r_min_val, mtr_msdt_r_max_val, mtr_msdt_latest_val, mtr_msdt_avg_val, mtr_msdt_trans_date
                                )
                                VALUES (%s, %s, %s, %s, %s, 1, 500, %s, %s, %s, %s, %s, %s, %s)
                                """,
                                (
                                    wd, mst_id, mtype_id, part_cd, part_cd,
                                    mmin, mmax, round(mtarget * 0.96, 4), round(mtarget * 1.04, 4),
                                    mtarget, mtarget, now,
                                ),
                            )

                # Measure2 (Air Pressure 9, Power 10) for current shift
                if is_cur and eq_idx == 10:
                    for mtype2, val2, pqty2 in [(9, 0.56 * base_prod_qty, base_prod_qty), (10, 24.5 * base_prod_qty, base_prod_qty)]:
                        cur.execute(
                            """
                            INSERT INTO vfa_mtr_sum_measure2 (
                                mtr_mst_work_date, mtr_mst_id, mtr_msdt_type_id, mtr_msdt_trans_date,
                                mtr_msdt_real_val, mtr_msdt_min_val, mtr_msdt_max_val, mtr_msdt_create_date,
                                mtr_msdt_prod_qty, mtr_msdt_prod_qty_check
                            )
                            VALUES (%s, %s, %s, %s, %s, 0, 100, %s, %s, %s)
                            """,
                            (wd, mst_id, mtype2, now, val2, now, pqty2, pqty2),
                        )

            # Previous OEE snapshot for non-current shifts (for trend comparison in _01_oee_ext1)
            if not is_cur:
                avg_a = round(sum(line_a_vals) / len(line_a_vals), 2)
                avg_p = round(sum(line_p_vals) / len(line_p_vals), 2)
                avg_q = round(sum(line_q_vals) / len(line_q_vals), 2)
                avg_oee = round((avg_a * avg_p * avg_q) / 10000.0, 2)
                cur.execute(
                    """
                    INSERT INTO vfa_mtr_sum_main_oee_byshift (
                        mtr_moee_work_date, mtr_moee_shift_cd, mtr_moee_line_cd, mtr_moee_dept_cd,
                        mtr_moee_prework_time, mtr_moee_work_time, mtr_moee_error_time,
                        mtr_moee_qty_prod, mtr_moee_qty_ng,
                        mtr_moee_a_value, mtr_moee_p_value, mtr_moee_q_value, mtr_moee_oee_value
                    )
                    VALUES (%s, %s, %s, %s, 0, %s, %s, %s, %s, %s, %s, %s, %s)
                    """,
                    (
                        wd, scd, lid, did, elapsed_min, int(total_line_err_sec / 600),
                        base_prod_qty, int(base_prod_qty * 0.015),
                        avg_a, avg_p, avg_q, avg_oee,
                    ),
                )


def main():
    seed_admin_user()
    with transaction.atomic():
        with connection.cursor() as cur:
            lines, line_eq_map = seed_master_data(cur)
            seed_transactional_demo(cur, lines, line_eq_map)
    print("DEMO DATA SEEDED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
