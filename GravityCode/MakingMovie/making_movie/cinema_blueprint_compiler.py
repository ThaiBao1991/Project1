"""V5.4 Idea-to-14-Block Cinema Blueprint Compiler, Pre-Gen Mechanical Auditor,
and HappyWan Prime 15s / Google Flow Direct Pack Exporter.

Compiles a concise user core brief into dual-target multi-shot blocks matching
the 14-section Cinema Prompt structure (`Nano Banana 3` + `HappyWan Prime 15s` /
`Google Flow Direct 8-10s`):
  1. BOI CANH (BỐI CẢNH)
  2. REFERENCE
  3. SO DO BOI CANH (SƠ ĐỒ BỐI CẢNH)
  4. KHUNG HINH DAU (KHUNG HÌNH ĐẦU)
  5. CAU TRUC (CẤU TRÚC)
  6. ONG KINH (ỐNG KÍNH)
  7. MAY QUAY (MÁY QUAY)
  8. DIEN TIEN (DIỄN TIẾN)
  9. DIEN XUAT (DIỄN XUẤT)
  10. VAT LY (VẬT LÝ)
  11. ANH SANG (ÁNH SÁNG)
  12. AM THANH (ÂM THANH)
  13. PHONG CACH (PHONG CÁCH)
  14. THONG SO XUAT (THÔNG SỐ XUẤT)
  + GIU NGUYEN SUOT CLIP (GIỮ NGUYÊN SUỐT CLIP)

All outputs enforce zero em-dashes, PascalCase @Handles, ascending hard-cut
timestamps, single-age lock, and <= 2 spoken lines per block.
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any

from .models import (
    BlueprintCharacterSpec,
    CinemaBlueprint,
    EpisodePlan,
    MultiShotBlockSpec,
    MultiShotCutSpec,
    ProjectConfig,
    WorldBible,
    atomic_write_json,
    utc_now_iso,
)

CANONICAL_14_SECTIONS: tuple[str, ...] = (
    "BỐI CẢNH",
    "REFERENCE",
    "SƠ ĐỒ BỐI CẢNH",
    "KHUNG HÌNH ĐẦU",
    "CẤU TRÚC",
    "ỐNG KÍNH",
    "MÁY QUAY",
    "DIỄN TIẾN",
    "DIỄN XUẤT",
    "VẬT LÝ",
    "ÁNH SÁNG",
    "ÂM THANH",
    "PHONG CÁCH",
    "THÔNG SỐ XUẤT",
)

SENTINEL_KEEP_INVARIANT = "GIỮ NGUYÊN SUỐT CLIP"

STRAY_CROWD_TOKENS: tuple[str, ...] = (
    "someone",
    "another person",
    "bystander",
    "random villager",
    "stranger nearby",
    "mysterious man",
    "người lạ mặt",
    "người đàn ông lạ",
    "khách lạ",
)

AGE_CONFLICT_PATTERNS: tuple[tuple[str, tuple[int, int]], ...] = (
    (r"\b(?:sơ sinh|bế ngửa|infant|newborn)\b", (0, 2)),
    (r"\b(?:1\s*tuổi|2\s*tuổi|toddler|chập chững)\b", (1, 4)),
    (r"\b(?:7\s*tuổi|8\s*tuổi|9\s*tuổi|nhi đồng)\b", (6, 11)),
    (r"\b(?:16\s*tuổi|17\s*tuổi|18\s*tuổi|19\s*tuổi|20\s*tuổi|thiếu niên|thanh niên)\b", (14, 24)),
    (r"\b(?:60\s*tuổi|65\s*tuổi|70\s*tuổi|75\s*tuổi|bà lão|tóc bạc phơ|móm mém|elderly)\b", (58, 95)),
)


def _strip_em_dash(text: str) -> str:
    return (text or "").replace("\u2014", " - ").replace("\u2013", "-")


def _split_brief_beats(core_brief: str) -> list[str]:
    clean = _strip_em_dash(core_brief).strip()
    if not clean:
        return [
            "Mẹ đợi bên cửa gỗ lúc hoàng hôn",
            "Gióng đặt bó củi ngoài hiên và rửa tay bên chum nước gáo dừa",
            "Hai mẹ con vào bếp nhường cơm bẻ đôi củ khoai nóng",
        ]
    # Split on ->, →, newline, semicolon
    parts = re.split(r"(?:\s*->\s*|\s*→\s*|[\r\n;]+)", clean)
    beats = [re.sub(r"^\s*[-*•\d.)]+\s*", "", p).strip() for p in parts if p.strip()]
    return beats or [clean]


def _resolve_existing_portrait(data_root: str, project_slug: str, candidates: list[str]) -> str:
    base = Path(data_root) / project_slug / "characters"
    if not base.is_dir():
        return ""
    for name in candidates:
        p = base / name
        if p.is_file():
            return str(p)
    return ""


def _infer_cast_from_brief(
    core_brief: str,
    world_bible: WorldBible | None = None,
    config: ProjectConfig | None = None,
) -> list[BlueprintCharacterSpec]:
    low = core_brief.lower()
    data_root = config.data_root if config else "D:/AI/MakingMovieData"
    slug = config.project_slug if config else (world_bible.project_slug if world_bible else "thanh_giong_90m")

    cast: list[BlueprintCharacterSpec] = []

    # Case 1: Modern 3-gen family dinner sample ("bà nội", "cháu", "ba", "mẹ")
    if "bà nội" in low or ("cá kho" in low and "cháu" in low):
        cast.append(
            BlueprintCharacterSpec(
                handle="@BaNoi",
                character_id="ba_noi",
                display_name="Bà nội",
                role_summary="khoảng 75 tuổi, tóc bạc búi thấp, áo hoa nhí nền trầm, ngồi đầu bàn bên trái",
                voice_spec="giọng bà cụ ấm, nhẹ, hơi khàn, giọng Bắc chuẩn, chậm và trìu mến",
                age_years=75,
                gender="female",
                speaking_in_block=True,
            )
        )
        cast.append(
            BlueprintCharacterSpec(
                handle="@Chau8Tuoi",
                character_id="chau_trai",
                display_name="Cháu trai",
                role_summary="khoảng 8 tuổi, tóc đen ngắn có mái, áo phông xám nhạt, ngồi cạnh bên phải bà, cầm đũa gỗ",
                voice_spec="giọng bé trai trong, sáng, giọng Bắc chuẩn, lễ phép, cẩn thận",
                age_years=8,
                gender="male",
                speaking_in_block=True,
            )
        )
        if "ba" in low or "mẹ" in low:
            cast.append(
                BlueprintCharacterSpec(
                    handle="@BaMe",
                    character_id="ba_me",
                    display_name="Ba Mẹ",
                    role_summary="Ba cuối 30 tuổi sơ mi xám và Mẹ giữa 30 tuổi áo linen màu be ngồi đối diện bên phải; không nói, chỉ mỉm cười",
                    voice_spec="không thoại trong block",
                    age_years=36,
                    gender="mixed",
                    speaking_in_block=False,
                )
            )
        return cast

    # Case 2: Ancient Vietnam Giong / Me Do period brief (default hero workflow)
    if any(k in low for k in ("mẹ", "bà đỗ", "me_giong", "me")):
        p_me = _resolve_existing_portrait(data_root, slug, ["me_giong_portrait.png", "me_portrait.png"])
        cast.append(
            BlueprintCharacterSpec(
                handle="@MeDo",
                character_id="me_giong",
                display_name="Mẹ Đỗ",
                role_summary=(
                    "đúng 34 tuổi (trung niên rắn rỏi, tuyệt đối không hóa bà lão), "
                    "khăn vấn nâu sẫm, áo nâu vá nhẹ ở vai, váy đụp đen, ngồi bên khung cửa gỗ / bếp lửa bên trái"
                ),
                voice_spec="giọng phụ nữ Bắc Bộ 34 tuổi ấm trầm, nén âu lo, nói chậm và trìu mến",
                age_years=34,
                gender="female",
                portrait_path=p_me,
                speaking_in_block=True,
            )
        )

    # Determine single locked age for Giong in this brief
    giong_age = 8
    age_label = "8 tuổi"
    giong_handle = "@Giong8Tuoi"
    giong_candidates = ["giong_giong_young_child_portrait.png", "giong_portrait.png"]
    if any(k in low for k in ("3 tuổi", "nhỏ xíu", "địu", "cõng")):
        giong_age = 3
        age_label = "3 tuổi"
        giong_handle = "@Giong3Tuoi"
        giong_candidates = ["giong_giong_toddler_portrait.png", "giong_portrait.png"]
    elif any(k in low for k in ("18 tuổi", "trai tráng", "ra trận", "áo giáp", "tướng")):
        giong_age = 18
        age_label = "18 tuổi"
        giong_handle = "@Giong18Tuoi"
        giong_candidates = ["giong_giong_warrior_portrait.png", "giong_portrait.png"]

    p_giong = _resolve_existing_portrait(data_root, slug, giong_candidates)
    cast.append(
        BlueprintCharacterSpec(
            handle=giong_handle,
            character_id="giong",
            display_name=f"Gióng ({age_label})",
            role_summary=(
                f"đúng {age_label} (tỷ lệ cơ thể khớp chính xác lứa tuổi {age_label}, không biến thành trẻ sơ sinh hay thanh niên), "
                "tóc đen buộc chỏm gọn trên đỉnh đầu bằng dây cói, áo nâu sờn cổ chéo, bước vào từ phía phải khung hình"
            ),
            voice_spec=f"giọng bé trai Bắc Bộ {age_label} trong, chân thật, lễ phép, hiếu thảo",
            age_years=giong_age,
            gender="male",
            portrait_path=p_giong,
            speaking_in_block=True,
        )
    )
    return cast


def _allocate_dialogue_lines(
    beat_text: str,
    beat_idx: int,
    cast: list[BlueprintCharacterSpec],
) -> tuple[str, str, str, str]:
    """Return (speaker_1, line_1, speaker_2, line_2) capped at <= 2 short natural quotes."""
    speakers = [c for c in cast if c.speaking_in_block]
    h1 = speakers[0].handle if speakers else "@MeDo"
    h2 = speakers[1].handle if len(speakers) > 1 else h1

    low = beat_text.lower()
    if "cá kho" in low or h1 == "@BaNoi":
        return (
            "@Chau8Tuoi",
            "Con mời bà ăn cơm.",
            "@BaNoi",
            "Bà cảm ơn cháu ngoan của bà.",
        )
    if "rửa" in low or "chum" in low or "củi" in low or "hiên" in low or "đợi" in low or "cửa" in low or "hoàng hôn" in low:
        return (
            h1,
            "Tay trầy cả rồi kìa.",
            h2,
            "Chẳng đau đâu mẹ!",
        )
    if "khoai" in low or "cơm" in low or "bếp" in low:
        return (
            h1,
            "Con ăn cho mau lớn.",
            h2,
            "Mẹ cũng phải ăn chứ!",
        )
    if beat_idx == 0:
        return (h1, "Tay trầy cả rồi kìa.", h2, "Chẳng đau đâu mẹ!")
    return (h1, "Con ăn cho mau lớn.", h2, "Mẹ cũng phải ăn chứ!")


def _build_cuts_for_duration(
    beat_text: str,
    beat_idx: int,
    duration_sec: int,
    cast: list[BlueprintCharacterSpec],
    hero_handle: str,
    mother_handle: str,
) -> list[MultiShotCutSpec]:
    sp1, line1, sp2, line2 = _allocate_dialogue_lines(beat_text, beat_idx, cast)
    low = beat_text.lower()

    if "cửa" in low or "đợi" in low or "rửa" in low or "chum" in low or "gáo dừa" in low or "củi" in low:
        s1_act = (
            f"máy đẩy vào chậm 1 km/h. {hero_handle} đặt bó củi khô sát vách đất bên trái chum sành, "
            f"rồi múc gáo dừa dội nước rửa sạch bùn trên đôi tay."
        )
        s1_end = f"bó củi đặt gọn bên vách, nước bắn li ti quanh tay {hero_handle}."
        s2_act = (
            f"máy đứng yên. {mother_handle} ngước khỏi đường khâu, mắt chạm vết trầy đỏ trên mu bàn tay con, nói khẽ: "
            f'"{line1}"'
        )
        s2_end = f"{mother_handle} ánh mắt dịu lại, nén xót xa nhìn {hero_handle}."
        s3_act = (
            f"máy đặt sau vai {mother_handle} (vai mờ mép trái ~20% khung). {hero_handle} nét ở giữa, "
            f'vẩy nhẹ tay ướt, cười rắn rỏi đáp: "{line2}"'
        )
        s3_end = f"{hero_handle} mỉm cười hồn nhiên dưới ánh nắng cuối chiều."
        s4_act = (
            f"dolly out chậm 1.2 km/h, lộ toàn cảnh mái tranh, rặng tre và ánh đèn dầu ấm từ trong nhà hắt ra."
        )
        s4_end = f"hai mẹ con bước qua ngưỡng cửa gỗ vào bếp, máy dừng hẳn."
    else:
        s1_act = (
            f"máy đẩy vào chậm 1 km/h. Trong gian bếp ánh lửa rơm 3200K, {mother_handle} lặng lẽ đẩy bát cơm trắng "
            f"về phía {hero_handle}, tay cầm củ khoai nhỏ hơn."
        )
        s1_end = "bát cơm trắng đặt ngay trước mặt @Giong8Tuoi."
        s2_act = (
            f"máy đứng yên. {mother_handle} nhìn con trìu mến nói nhẹ: "
            f'"{line1}"'
        )
        s2_end = f"{mother_handle} nụ cười hiền hậu ánh lửa bếp."
        s3_act = (
            f"qua vai {mother_handle}, {hero_handle} giữ nhẹ tay mẹ, bẻ đôi củ khoai nóng bốc khói đặt phần vàng ươm vào tay mẹ đáp: "
            f'"{line2}"'
        )
        s3_end = f"{hero_handle} ánh mắt hiếu thảo và kiên cường nhìn mẹ."
        s4_act = (
            f"dolly out chậm 1.5 km/h về bố cục @Image 1, lộ cả bếp kiềng ba chân, khung cửa sổ tre ánh xanh 6500K "
            f"và dáng hai mẹ con ngồi cạnh nhau."
        )
        s4_end = "ánh lửa bếp hắt vàng lên nụ cười hiền của hai mẹ con, máy dừng hẳn."

    if duration_sec >= 14:
        # 15s 4-shot rhythm matching ThamKhao.mp4
        return [
            MultiShotCutSpec(1, 0.0, 4.0, "TRUNG CẢNH CHỦ THỂ", 47, "máy đẩy vào chậm 1 km/h", s1_act, end_shot_state=s1_end, hard_cut_after=True),
            MultiShotCutSpec(2, 4.0, 7.0, f"CẬN MẶT {sp1.lstrip('@').upper()}", 18, "máy đứng yên", s2_act, dialogue_line=line1, speaker_handle=sp1, end_shot_state=s2_end, hard_cut_after=True),
            MultiShotCutSpec(3, 7.0, 11.0, "QUA VAI ĐỐI THOẠI", 29, "máy cố định sau vai ~20% mép khung", s3_act, dialogue_line=line2, speaker_handle=sp2, end_shot_state=s3_end, hard_cut_after=True),
            MultiShotCutSpec(4, 11.0, float(duration_sec), "TOÀN CẢNH BỐI CẢNH", 63, "dolly out chậm 1.5 km/h về @Image 1", s4_act, end_shot_state=s4_end, hard_cut_after=False),
        ]

    # Google Flow Direct 8s (or 10s) 3-shot tight rhythm
    d = float(duration_sec)
    t1 = round(d * 0.32, 1)
    t2 = round(d * 0.68, 1)
    return [
        MultiShotCutSpec(1, 0.0, t1, "TRUNG CẢNH BẮT ĐẦU", 47, "máy đẩy nhẹ 1 km/h", s1_act, end_shot_state=s1_end, hard_cut_after=True),
        MultiShotCutSpec(2, t1, t2, f"CẬN MẶT {sp1.lstrip('@').upper()}", 18, "máy đứng yên khẩu hình rõ", s2_act, dialogue_line=line1, speaker_handle=sp1, end_shot_state=s2_end, hard_cut_after=True),
        MultiShotCutSpec(3, t2, d, "QUA VAI HOẶC TOÀN CẢNH", 29, "chuyển nhẹ ôm trọn 2 nhân vật", s3_act, dialogue_line=line2, speaker_handle=sp2, end_shot_state=s3_end, hard_cut_after=False),
    ]


def _render_14block_prompt_vi(block: MultiShotBlockSpec) -> str:
    ref_lines = ["@Image 1 = khung hình mở đầu và reference chính: khuôn mặt, tóc, trang phục, bối cảnh và ánh sáng khớp 100%."]
    for c in block.reference_cast:
        ref_lines.append(f"{c.handle}: {c.role_summary}. Giọng: {c.voice_spec}.")

    shot_lines: list[str] = []
    for idx, sh in enumerate(block.shots_dien_tien):
        shot_lines.append(
            f"{sh.start_sec:.1f}-{sh.end_sec:.1f}s - SHOT {sh.shot_index} - {sh.scale_label}, {sh.lens_deg}°: "
            f"{sh.action_description} KẾT SHOT: {sh.end_shot_state}"
        )
        if sh.hard_cut_after and idx < len(block.shots_dien_tien) - 1:
            shot_lines.append(f"{sh.end_sec:.1f}s CẮT CỨNG")

    inv_lines = "\n".join(block.invariants_giu_nguyen_suot_clip)

    sections = [
        f"BỐI CẢNH\n{block.context_boi_canh}",
        "REFERENCE\n" + "\n".join(ref_lines),
        f"SƠ ĐỒ BỐI CẢNH\n{block.scene_layout_so_do}",
        f"KHUNG HÌNH ĐẦU\n{block.opening_frame_khung_hinh_dau}",
        f"CẤU TRÚC\n{block.structure_cau_truc}",
        f"ỐNG KÍNH\n{block.lens_ong_kinh}",
        f"MÁY QUAY\n{block.camera_may_quay}",
        "DIỄN TIẾN\n" + "\n".join(shot_lines),
        f"DIỄN XUẤT\n{block.acting_dien_xuat}",
        f"VẬT LÝ\n{block.physics_vat_ly}",
        f"ÁNH SÁNG\n{block.lighting_anh_sang}",
        f"ÂM THANH\n{block.audio_am_thanh}",
        f"PHONG CÁCH\n{block.style_phong_cach}",
        f"THÔNG SỐ XUẤT\n{block.output_thong_so_xuat}",
        f"GIỮ NGUYÊN SUỐT CLIP\n{inv_lines}",
    ]
    return _strip_em_dash("\n".join(sections))


def _render_14block_prompt_en(block: MultiShotBlockSpec) -> str:
    """Compact English mirror for Google Flow Omni / Veo 3.1 execution."""
    cast_lines = [f"{c.handle}: {c.role_summary}" for c in block.reference_cast]
    shot_lines: list[str] = []
    for idx, sh in enumerate(block.shots_dien_tien):
        has_quote = bool(sh.dialogue_line and f'"{sh.dialogue_line}"' in (sh.action_description or ""))
        dlg_tag = f' Spoken Vietnamese dialogue by {sh.speaker_handle}: "{sh.dialogue_line}".' if (sh.dialogue_line and not has_quote) else ""
        shot_lines.append(
            f"{sh.start_sec:.1f}-{sh.end_sec:.1f}s SHOT {sh.shot_index} ({sh.lens_deg} deg): "
            f"{sh.action_description}.{dlg_tag} END SHOT: {sh.end_shot_state}."
        )
        if sh.hard_cut_after and idx < len(block.shots_dien_tien) - 1:
            shot_lines.append(f"{sh.end_sec:.1f}s HARD CUT")

    lines = [
        f"SCENE CONTEXT: {block.context_boi_canh}",
        "REFERENCE: @Image 1 = opening frame and exact identity/outfit/lighting lock. " + " | ".join(cast_lines),
        f"SPATIAL LAYOUT: {block.scene_layout_so_do}",
        f"OPENING FRAME: Match @Image 1 exactly.",
        f"STRUCTURE & TIMECODES: {len(block.shots_dien_tien)} shots, {block.duration_sec}s real speed, only cut on timestamps.",
        f"OPTICS & CAMERA: {block.lens_ong_kinh} | {block.camera_may_quay}",
        "PROGRESSION:\n" + "\n".join(shot_lines),
        f"ACTING & PHYSICS: Subtle natural Northern Vietnamese micro-expressions, crisp lip-sync, real weight, rising steam.",
        f"LIGHTING: {block.lighting_anh_sang}",
        f"AUDIO: {block.audio_am_thanh}",
        f"STYLE & OUTPUT: {block.style_phong_cach}, {block.aspect_ratio}, {block.duration_sec}s, {block.fps}fps.",
        "INVARIANT LOCK: " + " ".join(block.invariants_giu_nguyen_suot_clip),
    ]
    return _strip_em_dash("\n".join(lines))


def _build_single_block(
    beat_text: str,
    beat_idx: int,
    duration_sec: int,
    target_platform: str,
    cast: list[BlueprintCharacterSpec],
    era_setting: str,
    aspect_ratio: str = "16:9",
) -> MultiShotBlockSpec:
    block_id = f"{target_platform}_b{beat_idx + 1:02d}"
    hero = cast[-1] if cast else BlueprintCharacterSpec("@Giong8Tuoi", "giong", "Gióng (8 tuổi)", "8 tuổi")
    mother = cast[0] if len(cast) > 1 else hero

    low = beat_text.lower()
    if "rửa" in low or "chum" in low or "củi" in low or "hiên" in low:
        layout = (
            "Hiên nhà đất nện ở giữa: bên trái là vách đất và bó củi khô dựa vách; "
            "chính giữa là chum sành chứa nước mưa và gáo dừa nổi trên mặt nước; "
            "bên phải là hàng rào tre thưa nhìn ra đồng hoàng hôn 6500K."
        )
        loc_en = "earthen porch with bamboo wall left, clay rain jar + coconut shell dipper center, bamboo fence dusk right"
    elif "cửa" in low or "đợi" in low:
        layout = (
            "Khung cửa gỗ cũ mở sang bên trái: đứng ngay mép trái là @MeDo hướng mắt ra thềm; "
            "giữa khung là khoảng sân đất sạch dẫn từ đường làng; bên phải là rặng tre xanh sẫm dưới ánh hoàng hôn."
        )
        loc_en = "aged wooden cottage doorway on frame-left, dirt courtyard path center, bamboo grove dusk frame-right"
    else:
        layout = (
            "Gian bếp đất vách tre ánh lửa ấm 3200K: bếp kiềng ba chân và nồi đất bốc hơi mép trái; "
            "chiếu cói và mẹt tre đựng củ khoai nướng chính giữa; cửa sổ chấn song tre ánh xanh hoàng hôn 6500K ở hậu cảnh."
        )
        loc_en = "mud-and-bamboo rustic kitchen, hearth fire glowing on frame-left, woven mat + roasted sweet potato center, dusk barred window back"

    cuts = _build_cuts_for_duration(beat_text, beat_idx, duration_sec, cast, hero.handle, mother.handle)
    cut_marks = [f"{c.end_sec:.1f}s" for c in cuts[:-1]]
    cut_str = ", ".join(cut_marks) if cut_marks else "chỉ giữ các mốc đã chia"
    lens_str = " ".join(f"Shot {c.shot_index}: {c.scale_label.lower()}, góc {c.lens_deg}°." for c in cuts) + " Độ sâu trường ảnh xóa phông mềm hậu cảnh."

    ref_prompt_en = _strip_em_dash(
        f"Photorealistic live-action 35mm cinema still, {aspect_ratio}, {era_setting}. "
        f"Exact cast ({len(cast)} people, ZERO extra people): "
        + "; ".join(f"{c.handle} ({c.age_years}yo {c.gender}, {c.role_summary})" for c in cast)
        + f". Action moment: {beat_text}. Spatial setup: {loc_en}. "
        "Warm 3200K key light on faces, cool 6500K twilight rim light from exterior, natural pores, 35mm anamorphic bokeh, nobody looks at camera."
    )
    grid_prompt_en = _strip_em_dash(
        f"Clean 2x2 photographic storyboard contact sheet grid (4 equal panels, no borders, no text labels, no watermarks), "
        f"maintaining 100% identical faces, exact ages ({', '.join(f'{c.handle}={c.age_years}yo' for c in cast)}), brown rustic costumes, "
        f"and {loc_en} from @Image 1 across all 4 panels. "
        "Panel 1 (Top-Left): Medium establishing 47 deg view matching @Image 1. "
        f"Panel 2 (Top-Right): Tight close-up 18 deg reaction of {mother.handle} warm concerned eyes. "
        f"Panel 3 (Bottom-Left): Over-the-shoulder 29 deg view toward {hero.handle} clear facial features and age. "
        "Panel 4 (Bottom-Right): Wide 63 deg atmospheric room composition showing sunset blue dusk window vs warm 3200K hearth. "
        "GENERATE THE STORYBOARD IMAGE NOW."
    )

    quoted_lines = [f'"{c.dialogue_line}"' for c in cuts if c.dialogue_line]
    spk_summary = ", ".join(f"{c.speaker_handle}: {c.dialogue_line}" for c in cuts if c.dialogue_line)

    block = MultiShotBlockSpec(
        block_id=block_id,
        title=f"Cảnh {beat_idx + 1}: {beat_text}",
        duration_sec=duration_sec,
        target_platform=target_platform,
        aspect_ratio=aspect_ratio,
        fps=24,
        reference_image_prompt_vi=_strip_em_dash(
            f"Ảnh chụp điện ảnh chân thực {aspect_ratio}, {era_setting}. Nhân vật đúng {', '.join((c.display_name if f'{c.age_years} tuổi' in c.display_name else f'{c.display_name} ({c.age_years} tuổi)') for c in cast)}, "
            f"khoảnh khắc: {beat_text}. Bối cảnh: {layout} Ánh sáng 3200K ấm áp đối lập 6500K hoàng hôn, da chân thực."
        ),
        reference_image_prompt_en=ref_prompt_en,
        grid_2x2_prompt_en=grid_prompt_en,
        context_boi_canh=_strip_em_dash(f"{era_setting}. {beat_text}. {duration_sec} giây, {len(cuts)} shot nối mạch liên tục."),
        reference_cast=list(cast),
        scene_layout_so_do=_strip_em_dash(layout),
        opening_frame_khung_hinh_dau=_strip_em_dash(
            f"Đúng như @Image 1: {mother.handle} ở nửa trái khung hướng về {hero.handle} ở bên phải; vị trí đồ vật và ánh sáng trùng khớp hoàn toàn."
        ),
        structure_cau_truc=_strip_em_dash(
            f"{len(cuts)} shot có mốc giờ, chỉ cắt cứng ở {cut_str}; máy không tự cắt thêm. Tốc độ thực."
        ),
        lens_ong_kinh=_strip_em_dash(lens_str),
        camera_may_quay="Ngang tầm mắt người ngồi/đứng tự nhiên, khoảng 1.1 m. Chuyển động mượt, êm, nhẹ, da người chân thực.",
        shots_dien_tien=cuts,
        acting_dien_xuat="Ấm áp, tiết chế theo tính cách kiên cường Bắc Bộ; hít nhẹ trước mỗi câu thoại, khẩu hình khớp từng âm tiết tiếng Việt.",
        physics_vat_ly="Chuyển động có trọng lượng thật, giọt nước hoặc hơi khói bốc chậm tự nhiên, trang phục vải thô chuyển động mềm.",
        lighting_anh_sang="Nguồn chính: ánh lửa / đèn dầu vàng ấm 3200K. Ánh xanh hoàng hôn 6500K từ cửa sổ tạo viền tóc hậu cảnh. Cả block chung một logic ánh sáng.",
        audio_am_thanh=_strip_em_dash(
            f"Tiếng môi trường quê êm nhẹ, tiếng gỗ/nước khẽ. Lời thoại Bắc Bộ chuẩn tối đa {len(quoted_lines)} câu ({spk_summary}). Không nhạc sến to."
        ),
        style_phong_cach=f"Phim điện ảnh cổ trang Việt Nam chân thực như ảnh chụp, hạt phim 35mm mịn, {24} fps.",
        output_thong_so_xuat=f"{aspect_ratio}, {duration_sec} giây, tốc độ thực.",
        invariants_giu_nguyen_suot_clip=[
            f"Trong khung hình chỉ có đúng {len(cast)} nhân vật đã khai báo ({', '.join(c.handle for c in cast)}); KHÔNG thêm người lạ.",
            "Gương mặt, độ tuổi khóa cố định và trang phục giống @Image 1 ở mọi shot.",
            "Vị trí đứng/ngồi trái-phải trong SƠ ĐỒ BỐI CẢNH giữ nguyên, không nhảy trục 180 độ.",
            f"Chỉ có đúng {len(quoted_lines)} câu thoại tiếng Việt trong ngoặc kép được phát ra đúng người nói.",
        ],
    )
    block.rendered_14block_prompt_vi = _render_14block_prompt_vi(block)
    block.rendered_14block_prompt_en = _render_14block_prompt_en(block)
    return block


def audit_cinema_blueprint_prompts(
    blueprint: CinemaBlueprint,
    strict_portraits: bool = False,
) -> dict[str, Any]:
    """A1-A4 Pre-Generation Mechanical Audit on 14-block prompts.

    A1: Multi-cast isolation (zero stray-person terms; declared handles vs layout)
    A2: All 14 canonical headings + GIU NGUYEN SUOT CLIP, zero em-dash, KẾT SHOT, ascending cuts
    A3: Single-age lock per block (no conflicting age terms) + optional portrait file check
    A4: Dialogue budget (<= 2 spoken quotes per block, fit speech rate)
    """
    errors: list[str] = []
    warnings: list[str] = []
    a1_ok = True
    a2_ok = True
    a3_ok = True
    a4_ok = True

    all_blocks = list(blueprint.blocks_flow_8s) + list(blueprint.blocks_happywan_15s)
    if not all_blocks:
        return {
            "passed": False,
            "checks": {"A1": False, "A2": False, "A3": False, "A4": False},
            "errors": ["Blueprint contains zero MultiShotBlockSpec items."],
            "warnings": [],
        }

    # A3 portrait check
    for c in blueprint.characters:
        if not c.portrait_path or not Path(c.portrait_path).is_file():
            msg = f"A3: Portrait missing or not cached for {c.handle} ({c.portrait_path or 'empty'})"
            if strict_portraits:
                a3_ok = False
                errors.append(msg)
            else:
                warnings.append(msg)

    for blk in all_blocks:
        blk_issues: list[str] = []
        txt = blk.rendered_14block_prompt_vi or ""
        low = txt.lower()

        # A1: stray crowd tokens & undeclared handles
        for tok in STRAY_CROWD_TOKENS:
            if tok in low or tok in (blk.reference_image_prompt_en or "").lower():
                a1_ok = False
                blk_issues.append(f"A1: Stray multi-person token '{tok}' in {blk.block_id}")

        declared_handles = {c.handle for c in blk.reference_cast}
        used_handles = set(re.findall(r"@[A-Za-z][A-Za-z0-9_]*", txt)) - {"@Image"}
        undeclared = used_handles - declared_handles
        if undeclared:
            a1_ok = False
            blk_issues.append(f"A1: Undeclared handle(s) {sorted(undeclared)} in {blk.block_id}")

        # A2: em-dash forbidden, 14 headings present, GIU NGUYEN SUOT CLIP present, ascending timestamps
        if "\u2014" in txt or "\u2014" in blk.rendered_14block_prompt_en or "\u2014" in blk.grid_2x2_prompt_en:
            a2_ok = False
            blk_issues.append(f"A2: Forbidden em-dash found in {blk.block_id}")

        for sec in CANONICAL_14_SECTIONS + (SENTINEL_KEEP_INVARIANT,):
            if sec not in txt:
                a2_ok = False
                blk_issues.append(f"A2: Missing section '{sec}' in {blk.block_id}")

        if "GENERATE THE STORYBOARD IMAGE NOW." not in (blk.grid_2x2_prompt_en or ""):
            a2_ok = False
            blk_issues.append(f"A2: 2x2 grid prompt missing trigger phrase in {blk.block_id}")

        prev_end = 0.0
        for sh in blk.shots_dien_tien:
            if sh.start_sec < prev_end - 1e-6 or sh.end_sec <= sh.start_sec:
                a2_ok = False
                blk_issues.append(f"A2: Invalid shot timestamps {sh.start_sec}-{sh.end_sec} in {blk.block_id}")
            prev_end = sh.end_sec
            if not (sh.end_shot_state or "").strip():
                a2_ok = False
                blk_issues.append(f"A2: Missing KET SHOT end_shot_state in {blk.block_id} shot {sh.shot_index}")
        if blk.shots_dien_tien and abs(prev_end - float(blk.duration_sec)) > 0.25:
            a2_ok = False
            blk_issues.append(f"A2: Shot timeline ends at {prev_end}s != {blk.duration_sec}s in {blk.block_id}")

        # A3: single-age lock conflict check
        cast_ages = {c.age_years for c in blk.reference_cast}
        # Inspect DIEN TIEN + REFERENCE lines for accidental infant/elderly words if cast doesn't have that age
        action_text = " ".join(
            [blk.context_boi_canh, blk.opening_frame_khung_hinh_dau]
            + [s.action_description for s in blk.shots_dien_tien]
        ).lower()
        for pat, (lo_a, hi_a) in AGE_CONFLICT_PATTERNS:
            if re.search(pat, action_text):
                if not any(lo_a <= a <= hi_a for a in cast_ages):
                    a3_ok = False
                    blk_issues.append(
                        f"A3: Age-conflict phrase matching '{pat}' in {blk.block_id} despite locked cast ages {sorted(cast_ages)}"
                    )

        # A4: dialogue count & word budget
        spoken_shots = [s for s in blk.shots_dien_tien if (s.dialogue_line or "").strip()]
        if len(spoken_shots) > 2:
            a4_ok = False
            blk_issues.append(f"A4: Too many dialogue lines ({len(spoken_shots)} > 2) in {blk.block_id}")
        for sh in spoken_shots:
            dur = max(0.5, sh.end_sec - sh.start_sec)
            words = len(sh.dialogue_line.split())
            if words > int(dur * 4.5 + 3):
                a4_ok = False
                blk_issues.append(
                    f"A4: Line too long ({words} words in {dur:.1f}s window) in {blk.block_id} shot {sh.shot_index}"
                )

        if blk_issues:
            blk.audit_status = "FAIL"
            blk.audit_issues = blk_issues
            errors.extend(blk_issues)
        else:
            blk.audit_status = "PASS"
            blk.audit_issues = []

        # V5.5 single-shot check when block represents a locked single-shot clip
        if len(blk.shots_dien_tien) == 1 and getattr(blk.shots_dien_tien[0], "single_shot_mode", True):
            sh0 = blk.shots_dien_tien[0]
            if re.search(r"\b(?:cắt cứng|hard cut)\b", txt, flags=re.IGNORECASE):
                a2_ok = False
                err_cut = f"A2: Single-shot block {blk.block_id} contains forbidden internal cut token."
                blk_issues.append(err_cut)
                errors.append(err_cut)
            if not (sh0.location_id or "").strip():
                a1_ok = False
                err_loc = f"A1: Single-shot block {blk.block_id} missing location_id lock."
                blk_issues.append(err_loc)
                errors.append(err_loc)
            if not (sh0.actor_handle or "").strip():
                a1_ok = False
                err_act = f"A1: Single-shot block {blk.block_id} missing actor_handle assignment."
                blk_issues.append(err_act)
                errors.append(err_act)
            if blk_issues:
                blk.audit_status = "FAIL"
                blk.audit_issues = list(dict.fromkeys(blk_issues))

    passed = a1_ok and a2_ok and a3_ok and a4_ok and not errors
    return {
        "passed": passed,
        "checks": {"A1": a1_ok, "A2": a2_ok, "A3": a3_ok, "A4": a4_ok},
        "block_count": len(all_blocks),
        "errors": errors,
        "warnings": warnings,
    }


def compile_brief_to_14block_blueprint(
    core_brief: str,
    project_slug: str = "thanh_giong_90m",
    title: str = "",
    config: ProjectConfig | None = None,
    world_bible: WorldBible | None = None,
    episode_plan: EpisodePlan | None = None,
    flow_duration_sec: int | None = None,
) -> CinemaBlueprint:
    """Compile a concise user brief into dual Flow (8-10s) and HappyWan/Seedance (15s) 14-block specs."""
    beats = _split_brief_beats(core_brief)
    cast = _infer_cast_from_brief(core_brief, world_bible=world_bible, config=config)
    target_flow_sec = flow_duration_sec or (config.target_multi_shot_sec if config else 8)
    target_flow_sec = 10 if target_flow_sec >= 10 else 8
    aspect = "21:9" if (config and config.output_aspect_ratio >= 2.2) else "16:9"
    era = (
        getattr(world_bible, "era_setting", "")
        if world_bible and getattr(world_bible, "era_setting", "")
        else "Bắc Bộ Việt Nam cổ trang bình dị, làng Phù Đổng"
    )

    flow_blocks: list[MultiShotBlockSpec] = []
    hw_blocks: list[MultiShotBlockSpec] = []
    for idx, beat in enumerate(beats):
        flow_blocks.append(
            _build_single_block(
                beat_text=beat,
                beat_idx=idx,
                duration_sec=target_flow_sec,
                target_platform=f"flow_{target_flow_sec}s",
                cast=cast,
                era_setting=era,
                aspect_ratio="16:9",
            )
        )
        hw_blocks.append(
            _build_single_block(
                beat_text=beat,
                beat_idx=idx,
                duration_sec=15,
                target_platform="happywan_15s",
                cast=cast,
                era_setting=era,
                aspect_ratio=aspect,
            )
        )

    bp = CinemaBlueprint(
        project_slug=project_slug,
        title=title or f"Cinema Draft - {beats[0][:48]}",
        core_brief=_strip_em_dash(core_brief).strip(),
        era_setting=era,
        characters=cast,
        blocks_flow_8s=flow_blocks,
        blocks_happywan_15s=hw_blocks,
        draft_approved=False,
        created_at=utc_now_iso(),
    )
    return bp


def export_multishot_15s_pack(
    blueprint: CinemaBlueprint,
    out_dir: Path,
    audit_report: dict[str, Any] | None = None,
) -> Path:
    """Export both Google Flow 8-10s and HappyWan/Seedance 15s 14-block packs to out_dir."""
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    if audit_report is None:
        audit_report = audit_cinema_blueprint_prompts(blueprint, strict_portraits=False)

    atomic_write_json(out_dir / "blueprint.json", blueprint.to_dict())
    atomic_write_json(out_dir / "audit_report.json", audit_report)

    # Nano Banana Stage 1 (@Image 1 + 2x2 Multi-Angle Grid)
    nb_items = [
        {
            "block_id": b.block_id,
            "title": b.title,
            "image1_prompt_vi": b.reference_image_prompt_vi,
            "image1_prompt_en": b.reference_image_prompt_en,
            "grid_2x2_prompt_en": b.grid_2x2_prompt_en,
        }
        for b in blueprint.blocks_flow_8s
    ]
    atomic_write_json(out_dir / "NanoBanana_Image1_Prompts.json", {"prompts": nb_items})
    nb_txt = "\n\n" + ("=" * 60 + "\n").join(
        f"[{x['block_id']}] {x['title']}\n"
        f"@Image 1 (VI): {x['image1_prompt_vi']}\n"
        f"@Image 1 (EN): {x['image1_prompt_en']}\n"
        f"2x2 Grid (EN): {x['grid_2x2_prompt_en']}\n"
        for x in nb_items
    )
    (out_dir / "NanoBanana_Image1_Prompts.txt").write_text(nb_txt.strip() + "\n", encoding="utf-8")

    # Flow 8s/10s pack
    flow_json = {"blocks": [b.to_dict() for b in blueprint.blocks_flow_8s]}
    atomic_write_json(out_dir / "Flow_Direct_8s_Prompts.json", flow_json)
    flow_txt = ("\n\n" + "=" * 60 + "\n\n").join(
        f"### {b.block_id} - {b.title} ({b.duration_sec}s)\n{b.rendered_14block_prompt_en}\n\n[VIETNAMESE MIRROR]\n{b.rendered_14block_prompt_vi}"
        for b in blueprint.blocks_flow_8s
    )
    (out_dir / "Flow_Direct_8s_Prompts.txt").write_text(flow_txt + "\n", encoding="utf-8")

    # HappyWan 15s pack
    hw_json = {"blocks": [b.to_dict() for b in blueprint.blocks_happywan_15s]}
    atomic_write_json(out_dir / "HappyWan_15s_Prompts.json", hw_json)
    hw_txt = ("\n\n" + "=" * 60 + "\n\n").join(
        f"### {b.block_id} - {b.title} ({b.duration_sec}s)\n{b.rendered_14block_prompt_vi}"
        for b in blueprint.blocks_happywan_15s
    )
    (out_dir / "HappyWan_15s_Prompts.txt").write_text(hw_txt + "\n", encoding="utf-8")

    checks = audit_report.get("checks", {})
    readme = [
        f"# {blueprint.title}",
        "",
        f"- **Core Brief:** {blueprint.core_brief}",
        f"- **Pre-Gen Mechanical Audit:** `{'PASS' if audit_report.get('passed') else 'FAIL'}` "
        f"(A1={checks.get('A1')}, A2={checks.get('A2')}, A3={checks.get('A3')}, A4={checks.get('A4')})",
        f"- **Cast Locked:** {', '.join(f'{c.handle} ({c.age_years}yo)' for c in blueprint.characters)}",
        "",
        "## Output Files",
        "- `NanoBanana_Image1_Prompts.txt` - Stage 1 `@Image 1` & `2x2` Grid (0 credits on Google Flow Ultra)",
        "- `Flow_Direct_8s_Prompts.txt` - Stage 2 `Google Flow Omni Flash / Veo` 8-10s multi-shot blocks",
        "- `HappyWan_15s_Prompts.txt` - Full 14-section `HappyWan Prime / Seedance` 15s 4-shot blocks",
        "- `audit_report.json` & `blueprint.json`",
        "",
        "## Draft Blocks Summary",
    ]
    for b in blueprint.blocks_happywan_15s:
        readme.append(f"### {b.block_id}: {b.title}")
        for sh in b.shots_dien_tien:
            dlg = f' -> {sh.speaker_handle}: "{sh.dialogue_line}"' if sh.dialogue_line else ""
            readme.append(f"- `{sh.start_sec:.1f}-{sh.end_sec:.1f}s` ({sh.lens_deg}°): {sh.scale_label}{dlg}")
    (out_dir / "README_WORKFLOW.md").write_text("\n".join(readme) + "\n", encoding="utf-8")
    return out_dir


def compile_single_shot_scene_pack(
    shots: list[MultiShotCutSpec],
    *,
    cast: list[BlueprintCharacterSpec] | None = None,
    era_setting: str = "Bắc Bộ Việt Nam cổ trang bình dị, làng Phù Đổng",
    aspect_ratio: str = "16:9",
) -> dict[str, Any]:
    """V5.5 Single-Shot Single-Speaker compiler (1 Shot = 1 Camera Angle = <=1 Speaker).

    Prevents background teleport (mixing sunlit portraits into dark interiors),
    180-deg eyeline axis flips, wrong-speaker lip movement, and ghost morph dissolves
    by emitting:
      - Stage-1 room-locked keyframe prompts (EN)
      - Stage-2 frames_to_video delta prompts (VI & EN) with zero @Handles & zero internal cuts
    """
    cast_list = list(cast or [])
    cast_by_handle = {c.handle: c for c in cast_list}
    items: list[dict[str, Any]] = []
    audit_errors: list[str] = []

    for sh in shots:
        loc_id = (sh.location_id or "").strip()
        actor = (sh.actor_handle or "").strip()
        speaker = (sh.speaker_handle or "").strip()
        addressee = (sh.addressee_handle or "").strip()
        eyeline = (sh.eyeline_direction or "center").strip()
        dlg = (sh.dialogue_line or "").strip()
        is_indoor = loc_id.startswith("interior_")

        if not loc_id:
            audit_errors.append(f"shot {sh.shot_index}: missing location_id")
        if not actor:
            audit_errors.append(f"shot {sh.shot_index}: missing actor_handle")
        if dlg and not speaker:
            audit_errors.append(f"shot {sh.shot_index}: dialogue present without speaker_handle")
        if len(dlg.split()) > 10:
            audit_errors.append(f"shot {sh.shot_index}: single-shot dialogue too long ({len(dlg.split())} words > 10)")

        all_handles = [c.handle for c in cast_list]
        silent_list = list(sh.silent_handles or [])
        if not silent_list and all_handles:
            silent_list = [h for h in all_handles if (not dlg) or h != speaker]

        def _clean_name(h: str) -> str:
            c = cast_by_handle.get(h)
            if c is not None:
                return f"{c.display_name} ({c.age_years} tuổi)"
            return h.lstrip("@")

        lighting_clause_en = (
            "Strictly INSIDE dark 3200K warm clay hearth mud-and-bamboo kitchen, warm flickering firelight on faces, "
            "dark earthen mud walls and woven bamboo baskets behind; ZERO daylight, ZERO outdoor trees, ZERO blue sky, ZERO sunlit exterior."
            if is_indoor
            else "Dusk Vietnamese village earthen porch, warm 3200K oil/hearth doorway glow left, soft 6500K twilight exterior rim light, bamboo fence right."
        )
        lighting_clause_vi = (
            "Tuyệt đối TRONG GIAN BẾP ĐẤT tối ấm ánh lửa rơm 3200K (vách đất nện, nồi đất bốc khói, mẹt tre); "
            "TUYỆT ĐỐI KHÔNG ánh nắng ban ngày, KHÔNG cây xanh ngoài trời, KHÔNG nhảy ra ngoài hiên."
            if is_indoor
            else "Ngoài hiên nhà tranh đất nện lúc hoàng hôn dịu, ánh đèn bếp ấm từ khung cửa bên trái, hàng rào tre hoàng hôn bên phải."
        )

        eyeline_en = {
            "screen_right": "facing 3/4 toward screen-right keeping nose/eyes angled right across the entire shot",
            "screen_left": "facing 3/4 toward screen-left keeping nose/eyes angled left across the entire shot",
        }.get(eyeline, "natural eye-line matching opening frame")

        speaker_name = _clean_name(speaker) if speaker else ""
        actor_name = _clean_name(actor) if actor else "nhân vật chính"
        silent_names = ", ".join(_clean_name(h) for h in silent_list) if silent_list else "các nhân vật khác"

        stage1_prompt_en = _strip_em_dash(
            f"Photorealistic live-action 35mm cinema still, {aspect_ratio}, {era_setting}. "
            f"Camera setup: {sh.scale_label} ({sh.lens_deg}mm lens), single crisp composition matching attached room anchor image exactly. "
            f"Primary subject: {actor_name}, {eyeline_en}. "
            f"Lighting & background lock: {sh.lighting_lock or lighting_clause_en} "
            "Exact identical faces, ages, patched rustic brown outfits, natural skin pores, shallow depth of field, ZERO text, ZERO subtitles, ZERO watermarks."
        )

        if dlg:
            speech_vi = (
                f"NGƯỜI NÓI DUY NHẤT: {speaker_name} nhìn về phía {_clean_name(addressee) if addressee else 'người đối diện'} ({eyeline}), "
                f'khẩu hình mở tự nhiên phát âm rõ ràng từng tiếng Bắc Bộ câu: "{dlg}". '
                f"NGƯỜI CÂM / KHÔNG NÓI: {silent_names} tuyệt đối ngậm miệng yên lặng, không mở miệng phát tiếng."
            )
            speech_en = (
                f"SINGLE SPEAKER: {speaker.lstrip('@')} looking toward {(addressee or 'listener').lstrip('@')} ({eyeline_en}), "
                f'natural mouth articulation speaking clearly in Northern Vietnamese: "{dlg}". '
                f"SILENT CAST: {', '.join(h.lstrip('@') for h in silent_list) or 'others'} keep mouths closed and silent."
            )
        else:
            speech_vi = (
                "KHÔNG CÓ BẤT KỲ LỜI THOẠI NÀO: Cả hai nhân vật tuyệt đối ngậm miệng tự nhiên, không nói bất kỳ chữ nào. "
                "Âm thanh chỉ có tiếng động vật lý chân thực (tiếng củi, nước gáo dừa hoặc lửa bếp tí tách êm nhẹ)."
            )
            speech_en = (
                "ZERO SPOKEN DIALOGUE: All characters keep mouths calmly closed with zero speech syllables. "
                "Audio contains ONLY soft physical foley (firewood, water dipper, hearth crackle)."
            )

        stage2_vi = _strip_em_dash(
            f"CHẾ ĐỘ 1 SHOT ĐƠN - 1 GÓC MÁY DUY NHẤT (frames_to_video từ ảnh bắt đầu đính kèm).\n"
            f"KHÔNG GIAN & ÁNH SÁNG KHÓA CỨNG: {lighting_clause_vi}\n"
            f"GÓC MÁY & CHUYỂN ĐỘNG: {sh.scale_label} ({sh.lens_deg}°), {sh.camera_motion}. "
            "Tuyệt đối KHÔNG cắt góc, KHÔNG nhảy cảnh, KHÔNG hiệu ứng chuyển tiếp mờ.\n"
            f"HÀNH ĐỘNG CHÍNH ({actor_name}): {sh.action_description}. KẾT THÚC SHOT: {sh.end_shot_state or 'giữ vững tư thế cuối tự nhiên'}.\n"
            f"PHÂN VAI THOẠI & KHẨU HÌNH: {speech_vi}\n"
            "GIỮ NGUYÊN SUỐT CLIP: Khóa chặt khuôn mặt, độ tuổi, trục nhìn 180° không lật đầu trái/phải, trang phục khớp 100% khung đầu, "
            "tuyệt đối KHÔNG thêm người lạ, KHÔNG phụ đề, KHÔNG chữ viết trên màn hình."
        )
        stage2_en = _strip_em_dash(
            f"SINGLE LOCKED SHOT (frames_to_video continuing directly from attached start frame, ZERO internal cuts, ZERO transitions).\n"
            f"ROOM & LIGHTING LOCK: {lighting_clause_en}\n"
            f"OPTICS & MOTION: {sh.lens_deg}mm lens, {sh.camera_motion}, {eyeline_en}.\n"
            f"ACTION ({actor.lstrip('@')}): {sh.action_description}.\n"
            f"SPEAKER & MOUTH LOCK: {speech_en}\n"
            "INVARIANT: Zero strangers, zero head-flip across 180-deg axis, zero background drift, zero burned text or subtitles."
        )

        items.append(
            {
                "shot_index": sh.shot_index,
                "location_id": loc_id,
                "lighting_lock": sh.lighting_lock or ("indoor_3200k" if is_indoor else "exterior_dusk"),
                "speaker_handle": speaker,
                "addressee_handle": addressee,
                "actor_handle": actor,
                "silent_handles": silent_list,
                "eyeline_direction": eyeline,
                "dialogue_line": dlg,
                "single_shot_mode": True,
                "stage1_keyframe_prompt_en": stage1_prompt_en,
                "stage2_frames_to_video_prompt_vi": stage2_vi,
                "stage2_frames_to_video_prompt_en": stage2_en,
            }
        )

    return {
        "passed": len(audit_errors) == 0,
        "errors": audit_errors,
        "shot_count": len(items),
        "shots": items,
    }


__all__ = [
    "CANONICAL_14_SECTIONS",
    "SENTINEL_KEEP_INVARIANT",
    "compile_brief_to_14block_blueprint",
    "compile_single_shot_scene_pack",
    "audit_cinema_blueprint_prompts",
    "export_multishot_15s_pack",
]
