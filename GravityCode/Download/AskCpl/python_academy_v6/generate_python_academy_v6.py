"""Generate and rigorously verify the complete 9-Course Python 2026 Modular Academy.

Usage:
    python -X utf8 python_academy_v6/generate_python_academy_v6.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from academy_builder import build_and_verify_academy
from courses.k1_core_library import COURSE_SPEC as K1_SPEC
from courses.k2_ai_llm_scratch import COURSE_SPEC as K2_SPEC
from courses.k3_web_distributed import COURSE_SPEC as K3_SPEC
from courses.k4_apps_multimedia import COURSE_SPEC as K4_SPEC
from courses.k5_game_dev import COURSE_SPEC as K5_SPEC
from courses.k6_blockchain_web3 import COURSE_SPEC as K6_SPEC
from courses.k7_auto_iot_compiler import COURSE_SPEC as K7_SPEC
from courses.k8_data_quant_capstone import COURSE_SPEC as K8_SPEC
from courses.k9_modern_2026_agents_fintech import COURSE_SPEC as K9_SPEC

ACADEMY_META = {
    "academy_title": "Học Viện Python Toàn Diện 2026 — Từ Con Số 0 Đến Mọi Lĩnh Vực & Tự Xây AI/LLM",
    "rationale": (
        "Tách thành 9 Khóa học độc lập liên thông (755 ngày học chuyên sâu cô đặc, 0% trùng lặp, 100/100 điểm sức khỏe dưới chế độ strict_pacing) "
        "để người chưa biết gì xây nền CS0 + Python 3.14/3.15 vững chắc ở Khóa 1 (120 ngày), sau đó rẽ nhánh tự do sang Khóa 2 (186 ngày Tự xây & Train AI/LLM 2025–2026) "
        "hoặc bất kỳ khóa chuyên ngành nào (Web Phân tán, App Xem phim/Nghe nhạc, Game 2D/3D/Multiplayer, Blockchain/ZK từ 0, Automation/IoT/VLA/Compiler, "
        "Big Data Lakehouse/Quant/GIS/Quantum/Siêu Đồ Án, và Khóa 9 Agentic AI PydanticAI/DSPy/FastMCP + Temporal.io + Python Web Dashboards + Sổ cái FinTech/VietQR/pyHanko). "
        "Mỗi khóa gọn 54–186 ngày để nạp trực tiếp vào AskCpl 0-API Web Gemini/Grok và mở Offline Knowledge Studio siêu mượt."
    ),
    "latest_trends": [
        "Python 3.14 / 3.15: Free-Threaded No-GIL (PEP 779), t-strings (PEP 750), Subinterpreters (PEP 734), Experimental JIT, lazy import, frozendict, uv & ruff",
        "LLM Frontier 2025–2026: MLA (Multi-Head Latent Attention), Fine-grained MoE, Multi-Token Prediction (MTP), FP8, FlashAttention-3, Triton GPU Kernels",
        "Post-Training & Alignment: SFT, LoRA/QLoRA, Unsloth, DPO, GRPO / RLVR (Reasoning RL kiểu DeepSeek-R1), Synthetic Data & Knowledge Distillation",
        "Interpretability & Beyond Transformers: Mechanistic Interpretability (TransformerLens, Sparse Autoencoders), Mamba / State Space Models (SSM), Flow Matching",
        "Agentic Production & Durable Systems 2026: PydanticAI Typed Agents, DSPy MIPROv2 Compilation, Python mcp SDK (FastMCP), OpenTelemetry GenAI & Temporal.io Durable Workflows",
        "Modern Python Web UI, Lakehouse & FinTech: Streamlit Fragments/AppTest, Gradio 5 Queue, NiceGUI, Reflex, FastHTML+HTMX, DuckDB + Apache Iceberg, Double-Entry Ledger, VietQR EMVCo & pyHanko PAdES",
    ],
    "hardware_or_legal_notes": [
        "Mọi bài thực hành Khóa 1, 3, 4, 5, 6, 7, 8, 9 chạy hoàn toàn trên máy cá nhân thông thường (CPU/RAM 8–16GB).",
        "Khóa 2 (Train AI/LLM): các bài micrograd, makemore, BPE, mini-Transformer (1M–15M tham số) chạy được trên CPU/GPU 6–8GB hoặc Google Colab miễn phí; các bài Distributed FSDP/FP8/DeepSpeed có ghi chú rõ tùy chọn Cloud GPU.",
        "Khóa 6 (Blockchain), Khóa 7 (Bảo mật mạng) & Khóa 9 (FinTech/Chữ ký số): giữ nguyên tắc 100% phòng thủ & phòng lab cục bộ (localhost/testnet/chứng thư tự ký, tham chiếu chuẩn TT200 & Nghị định 70/2025/NĐ-CP), tuyệt đối không áp dụng trái phép lên hệ thống bên ngoài.",
    ],
}

ALL_COURSES = [
    K1_SPEC,
    K2_SPEC,
    K3_SPEC,
    K4_SPEC,
    K5_SPEC,
    K6_SPEC,
    K7_SPEC,
    K8_SPEC,
    K9_SPEC,
]


def verify_markdown_integrity(md_path: Path, expected_days: int) -> dict[str, int | bool]:
    text = md_path.read_text(encoding="utf-8")
    day_nums = [int(m) for m in re.findall(r"(?m)^##\s+Day\s+(\d+)\s+—", text)]
    prompts = len(re.findall(r"(?m)^\*\*Prompt:\*\*", text))
    exercises = len(re.findall(r"(?m)^\*\*Bài tập:\*\*", text))
    tags = len(re.findall(r"(?m)^\*\*Tags:\*\*", text))
    vi_reqs = text.count("TIẾNG VIỆT")
    non_inter = text.count("TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác")
    mojibake = len(re.findall(r"(?:Ã[\x80-\xbf]|Ãƒ|â€[\x80-\xbf]|â€“|â€”|Â[\x80-\xbf])", text))
    continuous = day_nums == list(range(1, expected_days + 1))
    return {
        "days": len(day_nums),
        "expected": expected_days,
        "continuous": continuous,
        "prompts": prompts,
        "exercises": exercises,
        "tags": tags,
        "vi_reqs": vi_reqs,
        "non_interactive": non_inter,
        "mojibake": mojibake,
        "bytes": md_path.stat().st_size,
        "ok": (
            continuous
            and prompts == expected_days
            and exercises == expected_days
            and tags == expected_days
            and vi_reqs >= expected_days
            and non_inter >= expected_days
            and mojibake == 0
        ),
    }


def verify_dldata_identity(dldata_dir: Path, unified_cur: dict) -> tuple[bool, int, int]:
    """Ensure all existing canonical lessons in Dldata/data/days match unified_cur (day, topic_id) 100%."""
    root_dir = HERE.parent
    if str(root_dir) not in sys.path:
        sys.path.insert(0, str(root_dir))
    from curriculum_schema import flatten_days

    days_dir = dldata_dir / "data" / "days"
    if not days_dir.is_dir():
        return True, 0, 0
    day_files = sorted(days_dir.glob("day_*.json"))
    u_days = {int(d["day"]): d for d in flatten_days(unified_cur)}
    mismatches = 0
    for df in day_files:
        rec = json.loads(df.read_text(encoding="utf-8"))
        dn = int(rec.get("day") or 0)
        ud = u_days.get(dn)
        if not ud or rec.get("topic_id") != ud.get("topic_id"):
            mismatches += 1
    return mismatches == 0, len(day_files), mismatches


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    out_dir = HERE / "output"
    manifest = build_and_verify_academy(ACADEMY_META, ALL_COURSES, out_dir)

    print(f"=== {manifest['academy_title']} ===")
    print(
        f"Courses: {manifest['total_courses']} | Total Days: {manifest['total_days']} | "
        f"Cross-Course Dup Errors: {manifest['cross_course_duplicate_errors']}"
    )
    all_ok = manifest["cross_course_duplicate_errors"] == 0
    for c in manifest["courses"]:
        md_check = verify_markdown_integrity(out_dir / c["markdown_md"], c["total_days"])
        c_infos = int(c.get("audit_infos", 0))
        c_ok = (
            bool(c["pass_gate"])
            and c["audit_errors"] == 0
            and c["audit_warnings"] == 0
            and c_infos == 0
            and bool(md_check["ok"])
        )
        if not c_ok:
            all_ok = False
        pacing = c.get("pacing") or {}
        print(
            f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:30s} | {c['total_days']:3d}d | "
            f"Health {c['health_score']:3d}/100 ({c['audit_errors']}E/{c['audit_warnings']}W/{c_infos}I) | "
            f"L1+L2={pacing.get('beginner_l1_l2_pct', 0):4.1f}% HandsOn={pacing.get('hands_on_pct', 0):4.1f}% | "
            f"MD={md_check['days']}/{md_check['expected']} ok={md_check['ok']} mojibake={md_check['mojibake']} "
            f"size={md_check['bytes']/1024:.0f}KB"
        )
    if manifest.get("unified_course"):
        u = manifest["unified_course"]
        u_md = verify_markdown_integrity(out_dir / u["markdown_md"], u["total_days"])
        u_infos = int(u.get("audit_infos", 0))
        u_ok = (
            bool(u["pass_gate"])
            and u["audit_errors"] == 0
            and u["audit_warnings"] == 0
            and u_infos == 0
            and bool(u_md["ok"])
        )
        if not u_ok:
            all_ok = False
        u_pacing = u.get("pacing") or {}
        print(
            f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:30s} | {u['total_days']:3d}d ({u['modules']} modules, {u['chapters']} ch) | "
            f"Health {u['health_score']:3d}/100 ({u['audit_errors']}E/{u['audit_warnings']}W/{u_infos}I) | "
            f"L1+L2={u_pacing.get('beginner_l1_l2_pct', 0):4.1f}% HandsOn={u_pacing.get('hands_on_pct', 0):4.1f}% | "
            f"MD={u_md['days']}/{u_md['expected']} ok={u_md['ok']} mojibake={u_md['mojibake']} "
            f"size={u_md['bytes']/1024:.0f}KB"
        )

    if manifest["cross_course_duplicate_errors"]:
        print("\nCross-course duplicate errors:")
        for hit in manifest["cross_course_duplicates"][:15]:
            print(
                f"  - {hit['course_id']} Day {hit['day']} ('{hit['title']}') <-> "
                f"Day {hit['other_day']} ('{hit['other_title']}'): {hit['reasons']}"
            )

    dldata_dir = next((p for p in (HERE / "DlData", HERE / "Dldata") if p.is_dir()), HERE / "DlData")
    if dldata_dir.is_dir() and manifest.get("unified_course"):
        root_dir = HERE.parent
        if str(root_dir) not in sys.path:
            sys.path.insert(0, str(root_dir))
        from curriculum_schema import save_curriculum
        from offline_exporter import export_offline_studio

        unified_json = out_dir / manifest["unified_course"]["v6_json"]
        unified_cur = json.loads(unified_json.read_text(encoding="utf-8"))
        id_ok, day_file_cnt, mismatches = verify_dldata_identity(dldata_dir, unified_cur)
        if not id_ok:
            all_ok = False
            print(f"  [FAIL] Dldata identity mismatch count={mismatches} across {day_file_cnt} canonical day files!")
        else:
            save_curriculum(dldata_dir / "data" / "curriculum.json", unified_cur)
            studio_res = export_offline_studio(dldata_dir, curriculum=unified_cur)
            print(
                f"  [SYNC] Dldata Offline Studio synced -> {studio_res.get('generated_days', 0)}/{studio_res.get('total_days')} days "
                f"(health={studio_res.get('health_score')}/100, identity_mismatches={mismatches})"
            )

    print(f"\nOutput directory: {out_dir}")
    print(f"Overall Verification: {'ALL PASS' if all_ok else 'NEEDS FIX'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
