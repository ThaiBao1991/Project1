"""Interactive 3-stage launcher for Google Flow V3.1 on Microsoft Edge slot_1.

Stages:
  [0] 0-Credit DOM Inspect & Harvest Existing Clip from Edge screen
  [1] 1-Shot Credit-Safe End-to-End Test (~12 credits -> Episode_001_Preview_1Shot.mp4)
  [2] Full Episode 1 Render (8 shots, reusing Shot 1 from Stage [1] -> Episode_001.mp4)
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from pathlib import Path

if sys.platform == "win32":
    for _sn in ("stdout", "stderr"):
        _st = getattr(sys, _sn, None)
        if _st is not None and hasattr(_st, "reconfigure"):
            try:
                _st.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass

from making_movie import (
    DEFAULT_DATA_ROOT,
    flow_browser_launcher,
    flow_studio_bridge,
    render_pipeline,
    secrets_store,
    story_engine,
    visual_qa_gate,
)
from making_movie.models import ProjectConfig, WorldBible, episode_dir, read_json


def _copy_clipboard(text: str) -> bool:
    if sys.platform != "win32" or not text:
        return False
    try:
        proc = subprocess.run(
            ["clip"],
            input=text,
            text=True,
            encoding="utf-8",
            capture_output=True,
            timeout=3,
        )
        return proc.returncode == 0
    except Exception:
        return False


def _run_stage_zero(bridge: flow_studio_bridge.FlowStudioBridge, data_root: Path, slug: str) -> None:
    print("\n--- [BƯỚC 0: 0 TÍN DỤNG] QUÉT GIAO DIỆN & GẶT VIDEO CÓ SẴN TRÊN EDGE ---")
    meta = flow_studio_bridge.inspect_flow_slot_dom(
        timeout_sec=20.0,
        bridge=bridge,
        port=bridge.port,
        data_root=data_root,
    )
    if meta is None:
        print("  ⚠️ Không nhận được phản hồi inspect_dom. Hãy nhấn F5 tải lại tab Google Flow trên Edge!")
        return

    print(f"  ✅ URL hiện tại    : {meta.get('url')}")
    print(f"  ✅ Đã thấy ô nhập  : {meta.get('composerFound')} ({meta.get('composerTag')})")
    print(f"  ✅ Đang tạo dở     : {meta.get('isGenerating')}")
    print(f"  ✅ Số thẻ <video>  : {meta.get('videoCount')} | Thẻ nút ▶ (play): {meta.get('playableCardCount')}")
    btns = meta.get("buttons") or []
    if btns:
        preview_btns = [
            b.get("text") or b.get("aria")
            for b in btns[:12]
            if (b.get("text") or b.get("aria"))
        ]
        print(f"  ✅ Các nút phát hiện: {preview_btns}")

    harvest_path = data_root / slug / "Harvested_Edge_Clip.mp4"
    print(f"\n  -> Đang thử gặt video sẵn có trên màn hình Edge về: {harvest_path} (0 tín dụng)...")
    got = flow_studio_bridge.harvest_latest_flow_video(
        harvest_path,
        timeout_sec=35.0,
        bridge=bridge,
        port=bridge.port,
        data_root=data_root,
    )
    if got is not None and got.is_file():
        sz_mb = got.stat().st_size / 1048576.0
        print(f"  🎉 ĐÃ GẶT THÀNH CÔNG VIDEO TỪ EDGE (0 TÍN DỤNG): {got} ({sz_mb:.2f} MiB)")
        try:
            q1 = visual_qa_gate.check_video_segment_quality(got, context="harvest_edge")
            q2 = visual_qa_gate.check_non_rigid_video_motion(got, context="harvest_edge")
            print(f"  ✅ Kiểm định QA Hình ảnh & Chuyển động thật: ĐẠT ({q1.get('width')}x{q1.get('height')}, motion={q2.get('mean_diff'):.2f})")
        except Exception as exc:
            print(f"  ℹ️ Ghi chú QA trên clip gặt: {exc}")
        if sys.platform == "win32":
            subprocess.Popen(["explorer.exe", f"/select,{got}"])
    else:
        print("  ℹ️ Chưa có thẻ video nào sẵn sàng tải trên trang hiện tại (hoặc hãy mở vào Bộ sưu tập có video).")


def _run_render_stage(
    bridge: flow_studio_bridge.FlowStudioBridge,
    data_root: Path,
    slug: str,
    *,
    max_shots: int | None,
) -> None:
    proj_root = data_root / slug
    cfg = ProjectConfig.from_dict(read_json(proj_root / "project.json"))
    cfg.require_generative_motion = True
    if not getattr(cfg, "flow_model_mode", ""):
        cfg.flow_model_mode = "omni_flash"
    bible = WorldBible.from_dict(read_json(proj_root / "world_bible.json"))
    sb_path = episode_dir(cfg, 1) / "storyboard.json"
    plan = story_engine.load_storyboard(sb_path)

    total_ep_shots = sum(len(s.shots) for s in plan.scenes)
    if max_shots is not None:
        print(
            f"\n--- [BƯỚC 1: TIẾT KIỆM TÍN DỤNG] DỰNG THỬ {max_shots} CÚ MÁY ĐẦU TIÊN "
            f"(model={cfg.flow_model_mode}, ~12 tín dụng) ---"
        )
    else:
        print(
            f"\n--- [BƯỚC 2: TRỌN TẬP 1] DỰNG {len(plan.scenes)} CẢNH ({total_ep_shots} CÚ MÁY) "
            f"— TỰ ĐỘNG TÁI SỬ DỤNG CÁC CÚ MÁY ĐÃ CÓ ---"
        )

    res = render_pipeline.render_episode(
        cfg,
        bible,
        plan,
        allow_network_tts=True,
        progress_cb=lambda msg, frac: print(f"[{int(round(frac * 100)):3d}%] {msg}", flush=True),
        require_generative_motion=True,
        flow_bridge=bridge,
        bridge_port=bridge.port,
        max_shots=max_shots,
    )
    out_mp4 = Path(res.output_mp4)
    print("\n======================================================================")
    print(f"🎉 HOÀN TẤT XUẤT VIDEO: {out_mp4}")
    print(f"   Thời lượng : {res.duration_sec:.2f}s | Dung lượng: {res.size_bytes / 1048576:.2f} MiB")
    print(f"   Nguồn cảnh : {res.scene_sources}")
    print(f"   Phụ đề ASS : {res.ass_path}")
    print("======================================================================")
    if sys.platform == "win32" and out_mp4.is_file():
        subprocess.Popen(["explorer.exe", f"/select,{out_mp4}"])


def main() -> int:
    data_root = Path(DEFAULT_DATA_ROOT)
    slug = "thu_nghiem_online_v3"
    port = 5695

    print("======================================================================")
    print("  MAKINGMOVIE STUDIO V3.1 — TRẠM ĐIỀU KHIỂN GOOGLE FLOW TRÊN EDGE")
    print("======================================================================")

    token = secrets_store.ensure_flow_bridge_token(data_root)
    flow_browser_launcher.sync_addon_local_bridge_config(token, port)
    copied = _copy_clipboard(token)

    bridge = flow_studio_bridge.get_flow_bridge(
        port=port,
        bridge_token=token,
        data_root=data_root,
    )
    print(f"[1/3] Đã bật Cầu nối FlowStudioBridge V3.1 tại http://127.0.0.1:{bridge.port}")
    print(
        f"      Bridge Token ({secrets_store.mask_secret(token)}): "
        f"{'Tự động đồng bộ vào Addon & Clipboard' if copied else 'Tự động đồng bộ vào Addon'}"
    )

    res_launch = flow_browser_launcher.launch_flow_slot(
        slot_id="slot_1",
        bridge_port=bridge.port,
        data_root=data_root,
    )
    if not res_launch.get("ok"):
        print(f"[LỖI] Không mở được trình duyệt Edge: {res_launch.get('error')}")
        flow_studio_bridge.stop_flow_bridge()
        return 1

    print(f"[2/3] Đã mở/kích hoạt Microsoft Edge 'slot_1' (PID={res_launch.get('pid')})")
    print("      📌 LƯU Ý QUAN TRỌNG NẾU CỬA SỔ EDGE ĐANG MỞ TỪ TRƯỚC:")
    print("         1. Vào edge://extensions -> bấm nút 'Tải lại' (Reload ↻) ở tiện ích 'MakingMovie Flow Worker'")
    print("            để nhận bản nâng cấp V3.1 (tự bấm 'Luôn phê duyệt trong dự án' + tự gặt video).")
    print("         2. Quay lại tab flow.google.com và nhấn F5 một lần.")

    print("\n[3/3] Đang chờ tiện ích 'MakingMovie Flow Worker' trên Edge kết nối về cổng 5695...")
    t0 = time.monotonic()
    while not bridge.healthy_slots() and (time.monotonic() - t0) < 90.0:
        time.sleep(1.0)

    if bridge.healthy_slots():
        print(f"      ✅ ĐÃ NHẬN KẾT NỐI TỪ EDGE: {bridge.healthy_slots()}")
    else:
        print("      ⚠️ Chưa thấy nhịp kết nối (hãy F5 tab flow.google.com trên Edge — hệ thống vẫn tiếp tục lắng nghe).")

    try:
        while True:
            slots_now = bridge.healthy_slots()
            print("\n----------------------------------------------------------------------")
            print(f"Trạng thái Edge Slot: {'ONLINE ' + json.dumps(slots_now) if slots_now else 'ĐANG CHỜ TAB FLOW...'}")
            print("Chọn chế độ kiểm tra & dựng phim an toàn tín dụng:")
            print("  [0] TỐN 0 TÍN DỤNG  — Quét nút giao diện & Gặt thử video sẵn có trên màn hình Edge")
            print("  [1] TỐN ~12 TÍN DỤNG — Chạy thử chuẩn 1 Cú Máy đầu tiên -> Episode_001_Preview_1Shot.mp4")
            print("  [2] DỰNG TRỌN TẬP 1 — Dựng đủ 8 cú máy (tự tái sử dụng cú máy số 1 đã tạo ở bước [1])")
            print("  [q] Thoát")
            try:
                choice = input("👉 Nhập lựa chọn [0 / 1 / 2 / q] rồi nhấn ENTER (mặc định = 0): ").strip().lower()
            except EOFError:
                break

            if choice in {"q", "quit", "exit"}:
                break
            if choice in {"", "0"}:
                _run_stage_zero(bridge, data_root, slug)
            elif choice == "1":
                _run_render_stage(bridge, data_root, slug, max_shots=1)
            elif choice == "2":
                _run_render_stage(bridge, data_root, slug, max_shots=None)
            else:
                print("  ⚠️ Lựa chọn không hợp lệ, vui lòng nhập 0, 1, 2 hoặc q.")
        return 0
    finally:
        flow_studio_bridge.stop_flow_bridge()


if __name__ == "__main__":
    try:
        rc = main()
    except KeyboardInterrupt:
        rc = 130
    except Exception as exc:
        print(f"\n[LỖI DỰNG PHIM]: {exc}")
        rc = 1
    if os.environ.get("MM_NO_PAUSE") != "1":
        try:
            input("\nNhấn [ENTER] để đóng cửa sổ...")
        except EOFError:
            pass
    raise SystemExit(rc)
