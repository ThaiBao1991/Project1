"""Generate and rigorously verify the complete 9-Course JavaScript & TypeScript 2026 Modular Academy.

Usage:
    python -X utf8 javascript_academy_v6/generate_javascript_academy_v6.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from js_academy_builder import build_and_verify_academy
from courses.j1_js_core_v8_internals import COURSE_SPEC as J1_SPEC
from courses.j2_typescript_architecture_testing import COURSE_SPEC as J2_SPEC
from courses.j3_modern_frontend_motion_pwa import COURSE_SPEC as J3_SPEC
from courses.j4_backend_fintech_saas_distributed import COURSE_SPEC as J4_SPEC
from courses.j5_realtime_ott_collab_gis import COURSE_SPEC as J5_SPEC
from courses.j6_3d_webgpu_creative_gamedev import COURSE_SPEC as J6_SPEC
from courses.j7_mobile_desktop_superapp_iot import COURSE_SPEC as J7_SPEC
from courses.j8_extensions_ide_ast_office_automation import COURSE_SPEC as J8_SPEC
from courses.j9_ai_webllm_wasm_web3_capstone import COURSE_SPEC as J9_SPEC

ACADEMY_META = {
    "academy_title": "Học Viện JavaScript & TypeScript Toàn Diện 2026 — Từ Con Số 0 Đến 100% Mọi Nền Tảng Thực Chiến",
    "rationale": (
        "Thiết kế theo kiến trúc Modular Academy V6 gồm 9 Khóa học độc lập liên thông (0% trùng lặp, 100% có Unit Contract khóa phạm vi, Điểm sức khỏe 100/100) "
        "kèm 1 bản gộp toàn tập duy nhất (`javascript_complete_<N>d.md` & `.v6.json`). Người học đi từ con số 0 tuyệt đối (cơ chế Web/HTTP/UTF-8, JS ES6→ES2026, "
        "ruột máy ảo V8 JIT, chuẩn Intl tiếng Việt, DSA, tự viết Signals/VDOM) tiến tới làm chủ trọn vẹn mọi thứ JavaScript làm được ngoài đời thực: "
        "TypeScript 7 (tsgo)/Monorepo/Testing/k6/RUM, Đa hệ sinh thái Frontend (React 19/Next, Vue 3.5 Vapor, Svelte 5 Runes, Solid, Angular Signals, Astro, Motion, PWA/Local-First), "
        "Backend đa runtime (Node 24/Bun/Deno 2, TCP/mTLS/Protobuf, Postgres/Drizzle/Redis, E2EE WebCrypto, OWASP, FinTech VietQR/Stripe, Multi-Tenant SaaS), "
        "WebRTC/OTT Streaming DRM/Smart TV/WebCodecs/Web Audio/App cộng tác/DuckDB-WASM/GIS, Đồ họa 3D/Shaders/WebGPU/Game Multiplayer, "
        "Mobile React Native Fabric/JSI + Zalo/Telegram Mini App + Electron/Tauri 2 + Phần cứng IoT, Chrome Extension MV3 + VS Code LSP + Compiler/AST + Google Apps Script/Office.js/Figma, "
        "và In-Browser AI (WebLLM) + Agentic RAG/MCP + WebAssembly (Rust/C++ SIMD) + Web3 Testnet + Đại Đồ Án Liên Ngành 25 Ngày."
    ),
    "latest_trends": [
        "ECMAScript 2025 & 2026: Temporal API Stage 4, Iterator Helpers, Set Algebra Methods, Explicit Resource Management (using / await using), Array.fromAsync, Error.isError, Math.sumPrecise, Float16Array, Uint8Array Base64/Hex, RegExp /v & RegExp.escape",
        "V8 Engine & TypeScript Frontier: Ignition → Sparkplug/Maglev → TurboFan JIT, Hidden Classes/IC, Orinoco GC, TypeScript 7 Native Go Compiler (tsgo), Standard Schema (Zod / Valibot), Vite 6 / Rolldown & Biome",
        "Modern Frontend & Local-First: React 19 (Compiler, Actions, RSC), Next.js PPR & 'use cache', Vue 3.5 Vapor, Svelte 5 Runes, SolidJS, Angular Zoneless Signals, Astro 5 Islands, View Transitions API, CRDT Yjs & SQLite WASM on OPFS",
        "Multi-Runtime Backend, Security & FinTech: Node.js 24 (node:sqlite, AsyncContextFrame, Permission Model, napi-rs Rust), Bun & Deno 2, Hono/Fastify/NestJS, Passkeys, WebCrypto E2EE, Trusted Types CSP, Double-Entry Ledger & EMVCo VietQR HMAC",
        "Media, GPU, Cross-Platform & Tooling: WebRTC SFU, OTT LL-HLS & EME DRM, Smart TV LRUD, WebCodecs, DuckDB-WASM/Apache Arrow, WebGPU WGSL Compute Shaders, Authoritative Netcode, React Native Fabric/JSI, Zalo/Telegram Mini Apps, Tauri v2, MV3 Extensions, VS Code LSP & GAS/Office.js/Figma",
        "AI, WebAssembly & Cryptography: WebLLM & Transformers.js v3 100% In-Browser WebGPU AI, Vercel AI SDK, Hybrid RRF RAG, LangGraph.js, Model Context Protocol (MCP), Rust WASM SIMD & ZK-SNARKs (Circom/SnarkJS)",
    ],
    "hardware_or_legal_notes": [
        "Mọi khóa học chạy mượt trên máy tính cá nhân phổ thông (RAM 8–16GB) với Node.js 24 LTS / Bun 1.2+ và trình duyệt Chromium hiện đại.",
        "Các bài IoT/WebSerial/BLE đi kèm bộ mô phỏng phần mềm tự kiểm thử an toàn (khi cắm mạch thật chỉ dùng mức điện một chiều 3.3V/5V qua cổng USB).",
        "Các bài Bảo mật OWASP và Blockchain/Web3 tuân thủ nghiêm ngặt góc độ phòng thủ chủ động và mạng thử nghiệm cục bộ miễn phí (localhost Hardhat/Anvil), tuyệt đối không áp dụng trái phép hay dùng tài sản thật.",
    ],
}

ALL_COURSES = [
    J1_SPEC,
    J2_SPEC,
    J3_SPEC,
    J4_SPEC,
    J5_SPEC,
    J6_SPEC,
    J7_SPEC,
    J8_SPEC,
    J9_SPEC,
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


def main() -> int:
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
        c_ok = (
            bool(c["pass_gate"])
            and c["audit_errors"] == 0
            and c["audit_warnings"] == 0
            and bool(md_check["ok"])
        )
        if not c_ok:
            all_ok = False
        print(
            f"  [{'PASS' if c_ok else 'FAIL'}] {c['course_id']:40s} | {c['total_days']:3d}d | "
            f"Health {c['health_score']:3d}/100 ({c['audit_errors']}E/{c['audit_warnings']}W) | "
            f"MD={md_check['days']}/{md_check['expected']} ok={md_check['ok']} mojibake={md_check['mojibake']} "
            f"size={md_check['bytes']/1024:.0f}KB"
        )
    if manifest.get("unified_course"):
        u = manifest["unified_course"]
        u_md = verify_markdown_integrity(out_dir / u["markdown_md"], u["total_days"])
        u_ok = (
            bool(u["pass_gate"])
            and u["audit_errors"] == 0
            and u["audit_warnings"] == 0
            and bool(u_md["ok"])
        )
        if not u_ok:
            all_ok = False
        print(
            f"  [{'PASS' if u_ok else 'FAIL'}] {u['course_id']:40s} | {u['total_days']:3d}d ({u['modules']} modules, {u['chapters']} ch) | "
            f"Health {u['health_score']:3d}/100 ({u['audit_errors']}E/{u['audit_warnings']}W) | "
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

    dldata_dir = next((p for p in (HERE / "Dldata", HERE / "DlData") if p.is_dir()), HERE / "Dldata")
    if dldata_dir.is_dir() and manifest.get("unified_course"):
        root_dir = HERE.parent
        if str(root_dir) not in sys.path:
            sys.path.insert(0, str(root_dir))
        import json as _json
        from curriculum_schema import flatten_days, save_curriculum
        from offline_exporter import export_offline_studio

        unified_json = out_dir / manifest["unified_course"]["v6_json"]
        unified_cur = _json.loads(unified_json.read_text(encoding="utf-8"))
        # Guard against silently drifting day/topic_id identity in existing Dldata canonical files
        days_dir = dldata_dir / "data" / "days"
        mismatches = 0
        if days_dir.is_dir():
            expected_by_day = {int(d["day"]): str(d.get("topic_id") or "") for d in flatten_days(unified_cur)}
            for jf in sorted(days_dir.glob("day_*.json")):
                try:
                    rec = _json.loads(jf.read_text(encoding="utf-8"))
                except Exception:
                    continue
                dnum = int(rec.get("day") or 0)
                rec_tid = str(rec.get("topic_id") or "")
                exp_tid = expected_by_day.get(dnum, "")
                if rec_tid and exp_tid and rec_tid != exp_tid:
                    mismatches += 1
        if mismatches > 0:
            all_ok = False
            print(f"  [FAIL] Dldata identity mismatch count={mismatches} — skipped overwriting curriculum.json!")
        else:
            save_curriculum(dldata_dir / "data" / "curriculum.json", unified_cur)
            studio_res = export_offline_studio(dldata_dir, curriculum=unified_cur)
            print(
                f"  [SYNC] Dldata Offline Studio synced -> {studio_res.get('total_days')} days "
                f"(generated={studio_res.get('generated_days', 0)}, identity_mismatches=0)"
            )

    print(f"\nOutput directory: {out_dir}")
    print(f"Overall Verification: {'ALL PASS' if all_ok else 'NEEDS FIX'}")
    return 0 if all_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
