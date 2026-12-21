"""Multi-voice regional Vietnamese TTS, raw Flow audio separation, procedural BGM/SFX, and FFmpeg sidechain audio mixer."""

from __future__ import annotations

import asyncio
import concurrent.futures
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile
import time
import wave
from pathlib import Path
from typing import Any, Iterable

import numpy as np
from mywork_shared import measure_duration_sec
from mywork_shared.media_waterfall import FFMPEG_BIN, FFPROBE_BIN

import making_movie.models as _mm_models
from making_movie.models import (
    BgmMood,
    SfxTag,
    VoiceAgeGroup,
    VoiceGender,
    VoiceProfile,
    VoiceRegion,
    VoiceRole,
)


ROLE_VOICE_CONFIG: dict[str, dict[str, str]] = {
    VoiceRole.NARRATOR.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "+0%",
        "pitch": "-2Hz",
    },
    VoiceRole.MALE_LEAD.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "+4%",
        "pitch": "+3Hz",
    },
    VoiceRole.FEMALE_LEAD.value: {
        "voice": "vi-VN-HoaiMyNeural",
        "rate": "+2%",
        "pitch": "+4Hz",
    },
    VoiceRole.ELDER.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "-10%",
        "pitch": "-12Hz",
    },
    VoiceRole.VILLAIN.value: {
        "voice": "vi-VN-NamMinhNeural",
        "rate": "-4%",
        "pitch": "-18Hz",
    },
}

_ROLE_BASE_FREQ: dict[str, float] = {
    VoiceRole.NARRATOR.value: 132.0,
    VoiceRole.MALE_LEAD.value: 148.0,
    VoiceRole.FEMALE_LEAD.value: 218.0,
    VoiceRole.ELDER.value: 112.0,
    VoiceRole.VILLAIN.value: 96.0,
}


# Curated Bắc / Trung / Nam × Nam / Nữ × Trẻ / Trung niên / Cao tuổi / Thiếu nhi presets (22 presets)
REGIONAL_VOICE_CATALOG: dict[str, VoiceProfile] = {
    # --- MIỀN BẮC (Hà Nội / Đồng Bằng Sông Hồng) ---
    "bac_nam_tre": VoiceProfile(
        profile_id="bac_nam_tre",
        display_name="Bắc — Nam Trẻ (Thanh niên hào sảng)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nam_tre|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=0,
        offline_speed=1.04,
        offline_pitch_semitones=0.5,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+4%",
        edge_pitch="+3Hz",
    ),
    "bac_nu_tre": VoiceProfile(
        profile_id="bac_nu_tre",
        display_name="Bắc — Nữ Trẻ (Trong trẻo, thanh thoát)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nu_tre|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=1,
        offline_speed=1.05,
        offline_pitch_semitones=4.2,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+2%",
        edge_pitch="+4Hz",
    ),
    "bac_nam_trung_nien": VoiceProfile(
        profile_id="bac_nam_trung_nien",
        display_name="Bắc — Nam Trung Niên (Trầm ấm, dẫn chuyện)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nam_trung_nien|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=2,
        offline_speed=1.0,
        offline_pitch_semitones=-0.5,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+0%",
        edge_pitch="-2Hz",
    ),
    "bac_nu_trung_nien": VoiceProfile(
        profile_id="bac_nu_trung_nien",
        display_name="Bắc — Nữ Trung Niên (Chững chạc, truyền cảm)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nu_trung_nien|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=3,
        offline_speed=0.98,
        offline_pitch_semitones=2.4,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-2%",
        edge_pitch="-2Hz",
    ),
    "bac_nam_cao_tuoi": VoiceProfile(
        profile_id="bac_nam_cao_tuoi",
        display_name="Bắc — Nam Cao Tuổi (Trưởng lão uy nghiêm)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nam_cao_tuoi|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=4,
        offline_speed=0.90,
        offline_pitch_semitones=-2.6,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-10%",
        edge_pitch="-12Hz",
    ),
    "bac_nu_cao_tuoi": VoiceProfile(
        profile_id="bac_nu_cao_tuoi",
        display_name="Bắc — Nữ Cao Tuổi (Hiền từ, điềm đạm)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nu_cao_tuoi|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=5,
        offline_speed=0.91,
        offline_pitch_semitones=1.2,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-9%",
        edge_pitch="-8Hz",
    ),
    "bac_nam_phan_dien": VoiceProfile(
        profile_id="bac_nam_phan_dien",
        display_name="Bắc — Nam Phản Diện (Trầm khàn, lạnh lẽo)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_nam_phan_dien|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=6,
        offline_speed=0.94,
        offline_pitch_semitones=-3.4,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-4%",
        edge_pitch="-18Hz",
    ),
    "bac_thieu_nhi": VoiceProfile(
        profile_id="bac_thieu_nhi",
        display_name="Bắc — Thiếu Nhi (Hồn nhiên, cao vút)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.NEUTRAL.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_thieu_nhi|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=7,
        offline_speed=1.08,
        offline_pitch_semitones=5.6,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+8%",
        edge_pitch="+12Hz",
    ),

    # --- MIỀN TRUNG (Huế / Đà Nẵng / Nghệ An) ---
    "trung_nam_tre": VoiceProfile(
        profile_id="trung_nam_tre",
        display_name="Trung — Nam Trẻ (Mộc mạc, chân thành)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_nam_tre",
        offline_speaker_id=10,
        offline_speed=0.99,
        offline_pitch_semitones=0.2,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-2%",
        edge_pitch="+1Hz",
    ),
    "trung_nu_tre": VoiceProfile(
        profile_id="trung_nu_tre",
        display_name="Trung — Nữ Trẻ (Ngọt dịu xứ Huế)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_nu_tre",
        offline_speaker_id=11,
        offline_speed=0.97,
        offline_pitch_semitones=3.8,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-3%",
        edge_pitch="+3Hz",
    ),
    "trung_nam_trung_nien": VoiceProfile(
        profile_id="trung_nam_trung_nien",
        display_name="Trung — Nam Trung Niên (Chậm rãi, sâu lắng)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_nam_trung_nien",
        offline_speaker_id=12,
        offline_speed=0.96,
        offline_pitch_semitones=-0.9,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-4%",
        edge_pitch="-4Hz",
    ),
    "trung_nu_trung_nien": VoiceProfile(
        profile_id="trung_nu_trung_nien",
        display_name="Trung — Nữ Trung Niên (Êm ái, sâu sắc)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_nu_trung_nien",
        offline_speaker_id=13,
        offline_speed=0.95,
        offline_pitch_semitones=2.0,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-5%",
        edge_pitch="-3Hz",
    ),
    "trung_nam_cao_tuoi": VoiceProfile(
        profile_id="trung_nam_cao_tuoi",
        display_name="Trung — Nam Cao Tuổi (Cố lão thâm trầm)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_nam_cao_tuoi",
        offline_speaker_id=14,
        offline_speed=0.88,
        offline_pitch_semitones=-2.9,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-12%",
        edge_pitch="-14Hz",
    ),
    "trung_nu_cao_tuoi": VoiceProfile(
        profile_id="trung_nu_cao_tuoi",
        display_name="Trung — Nữ Cao Tuổi (Từ ái, trầm ấm xứ Huế)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_nu_cao_tuoi",
        offline_speaker_id=16,
        offline_speed=0.89,
        offline_pitch_semitones=0.8,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-10%",
        edge_pitch="-9Hz",
    ),
    "trung_thieu_nhi": VoiceProfile(
        profile_id="trung_thieu_nhi",
        display_name="Trung — Thiếu Nhi (Trong trẻo, ngây thơ)",
        region=VoiceRegion.TRUNG.value,
        gender=VoiceGender.NEUTRAL.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/trung_thieu_nhi",
        offline_speaker_id=15,
        offline_speed=1.06,
        offline_pitch_semitones=5.2,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+6%",
        edge_pitch="+10Hz",
    ),

    # --- MIỀN NAM (Sài Gòn / Tây Nam Bộ) ---
    "nam_nam_tre": VoiceProfile(
        profile_id="nam_nam_tre",
        display_name="Nam — Nam Trẻ (Phóng khoáng, tự nhiên)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_nam_tre",
        offline_speaker_id=20,
        offline_speed=1.06,
        offline_pitch_semitones=0.8,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+6%",
        edge_pitch="+4Hz",
    ),
    "nam_nu_tre": VoiceProfile(
        profile_id="nam_nu_tre",
        display_name="Nam — Nữ Trẻ (Ngọt ngào, thân thiện)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_nu_tre",
        offline_speaker_id=21,
        offline_speed=1.05,
        offline_pitch_semitones=4.4,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+5%",
        edge_pitch="+6Hz",
    ),
    "nam_nam_trung_nien": VoiceProfile(
        profile_id="nam_nam_trung_nien",
        display_name="Nam — Nam Trung Niên (Chân chất, gần gũi)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_nam_trung_nien",
        offline_speaker_id=22,
        offline_speed=1.02,
        offline_pitch_semitones=-0.3,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+2%",
        edge_pitch="-1Hz",
    ),
    "nam_nu_trung_nien": VoiceProfile(
        profile_id="nam_nu_trung_nien",
        display_name="Nam — Nữ Trung Niên (Dịu dàng, ấm áp)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_nu_trung_nien",
        offline_speaker_id=23,
        offline_speed=1.01,
        offline_pitch_semitones=2.6,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+1%",
        edge_pitch="+0Hz",
    ),
    "nam_nam_cao_tuoi": VoiceProfile(
        profile_id="nam_nam_cao_tuoi",
        display_name="Nam — Nam Cao Tuổi (Hiền hậu, từng trải)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_nam_cao_tuoi",
        offline_speaker_id=24,
        offline_speed=0.92,
        offline_pitch_semitones=-2.3,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-8%",
        edge_pitch="-10Hz",
    ),
    "nam_nu_cao_tuoi": VoiceProfile(
        profile_id="nam_nu_cao_tuoi",
        display_name="Nam — Nữ Cao Tuổi (Đôn hậu, ấm áp)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_nu_cao_tuoi",
        offline_speaker_id=26,
        offline_speed=0.93,
        offline_pitch_semitones=1.4,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-7%",
        edge_pitch="-7Hz",
    ),
    "nam_thieu_nhi": VoiceProfile(
        profile_id="nam_thieu_nhi",
        display_name="Nam — Thiếu Nhi (Hoạt bát, hồn nhiên)",
        region=VoiceRegion.NAM.value,
        gender=VoiceGender.NEUTRAL.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="vieneu_onnx",
        offline_model_hint="vieneu_tts/nam_thieu_nhi",
        offline_speaker_id=25,
        offline_speed=1.10,
        offline_pitch_semitones=5.8,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+9%",
        edge_pitch="+13Hz",
    ),
}

# Northern Vietnamese (Phù Đổng / Gia Lâm, Hà Nội) character & age-differentiated NPC catalog.
# Kept separate from REGIONAL_VOICE_CATALOG to preserve len(REGIONAL_VOICE_CATALOG) == 22.
CHARACTER_NPC_VOICE_CATALOG: dict[str, VoiceProfile] = {
    "bac_sen_co_gai": VoiceProfile(
        profile_id="bac_sen_co_gai",
        display_name="Bắc — Sen (Cô gái Bắc Bộ dễ thương, chân chất)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_sen_co_gai|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=31,
        offline_speed=1.04,
        offline_pitch_semitones=4.5,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+3%",
        edge_pitch="+6Hz",
    ),
    "bac_me_giong_tre": VoiceProfile(
        profile_id="bac_me_giong_tre",
        display_name="Bắc — Mẹ Gióng Trẻ (Ấm áp, dịu dàng, vững vàng)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_me_giong_tre|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=32,
        offline_speed=0.99,
        offline_pitch_semitones=2.6,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-1%",
        edge_pitch="+0Hz",
    ),
    "bac_me_giong_chinh_chien": VoiceProfile(
        profile_id="bac_me_giong_chinh_chien",
        display_name="Bắc — Mẹ Gióng Chinh Chiến (Trầm lắng, nén cảm xúc)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_me_giong_chinh_chien|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=33,
        offline_speed=0.95,
        offline_pitch_semitones=2.0,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-4%",
        edge_pitch="-3Hz",
    ),
    "bac_me_giong_bac_dau": VoiceProfile(
        profile_id="bac_me_giong_bac_dau",
        display_name="Bắc — Mẹ Gióng Bạc Đầu (Hơi khàn mỏng, kiên định)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_me_giong_bac_dau|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=34,
        offline_speed=0.92,
        offline_pitch_semitones=1.4,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-7%",
        edge_pitch="-6Hz",
    ),
    "bac_me_giong_an_nhien": VoiceProfile(
        profile_id="bac_me_giong_an_nhien",
        display_name="Bắc — Mẹ Gióng An Nhiên (Nhẹ bẫng, hiền hậu, thanh thản)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_me_giong_an_nhien|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=35,
        offline_speed=0.89,
        offline_pitch_semitones=1.0,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-10%",
        edge_pitch="-8Hz",
    ),
    "bac_tre_em_khoc": VoiceProfile(
        profile_id="bac_tre_em_khoc",
        display_name="Bắc — Trẻ Em Khóc (Đói khát, run ngắt nhịp thở)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.NEUTRAL.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_tre_em_khoc|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=36,
        offline_speed=1.02,
        offline_pitch_semitones=6.0,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+2%",
        edge_pitch="+14Hz",
    ),
    "bac_tre_em_vui": VoiceProfile(
        profile_id="bac_tre_em_vui",
        display_name="Bắc — Trẻ Em Vui (Thanh bình, hồn nhiên rộn rã)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.NEUTRAL.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_tre_em_vui|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=37,
        offline_speed=1.10,
        offline_pitch_semitones=6.4,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+10%",
        edge_pitch="+15Hz",
    ),
    "bac_giong_au_tho": VoiceProfile(
        profile_id="bac_giong_au_tho",
        display_name="Bắc — Gióng Ấu Thơ (3–4 tuổi, non nớt trong trẻo)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_giong_au_tho|tts_vi/vi_VN-csa-voice-piper-v3-medium|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=2,
        offline_speed=0.98,
        offline_pitch_semitones=6.4,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+4%",
        edge_pitch="+18Hz",
    ),
    "bac_giong_thieu_nhi": VoiceProfile(
        profile_id="bac_giong_thieu_nhi",
        display_name="Bắc — Gióng Thiếu Nhi (7–8 tuổi, hồn nhiên sáng rõ)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_giong_thieu_nhi|tts_vi/vi_VN-csa-voice-piper-v3-medium|tts_vi/vi_VN-25hours_single-low",
        offline_speaker_id=1,
        offline_speed=1.07,
        offline_pitch_semitones=5.4,
        edge_voice="vi-VN-NamMinhNeural",
        # V5.4: +7% khiến bé 7–8 tuổi đọc 3.6–3.8 từ/giây → rubric A6 (>3.5) fail
        # và thoại bị "nuốt". Giọng trẻ em kể chuyện cần chậm, tự nhiên hơn.
        edge_rate="-7%",
        edge_pitch="+15Hz",
    ),
    "bac_giong_thieu_nien": VoiceProfile(
        profile_id="bac_giong_thieu_nien",
        display_name="Bắc — Gióng Thiếu Niên (13–15 tuổi, khỏe khoắn rắn rỏi)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_giong_thieu_nien|tts_vi/vi_VN-25hours_single-low|tts_vi/vi_VN-csa-voice-piper-v3-medium",
        offline_speaker_id=0,
        offline_speed=1.04,
        offline_pitch_semitones=2.1,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+4%",
        edge_pitch="+6Hz",
    ),
    "bac_giong_nho": VoiceProfile(
        profile_id="bac_giong_nho",
        display_name="Bắc — Gióng Nhỏ (8–10 tuổi, sáng rõ tự tin)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.CHILD.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_giong_nho|tts_vi/vi_VN-csa-voice-piper-v3-medium|tts_vi/vi_VN-25hours_single-low",
        offline_speaker_id=38,
        offline_speed=1.07,
        offline_pitch_semitones=5.2,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+6%",
        edge_pitch="+14Hz",
    ),
    "bac_giong_thanh_nien": VoiceProfile(
        profile_id="bac_giong_thanh_nien",
        display_name="Bắc — Gióng Thanh Niên (16–20 tuổi, trầm ấm chắc nịch)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_giong_thanh_nien|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=39,
        offline_speed=1.03,
        offline_pitch_semitones=0.4,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+3%",
        edge_pitch="+2Hz",
    ),
    "bac_giong_tuong": VoiceProfile(
        profile_id="bac_giong_tuong",
        display_name="Bắc — Gióng Chiến Tướng (21+ tuổi, uy nghiêm khàn trầm)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_giong_tuong|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=40,
        offline_speed=0.96,
        offline_pitch_semitones=-1.4,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-2%",
        edge_pitch="-5Hz",
    ),
    "bac_dan_binh_tre": VoiceProfile(
        profile_id="bac_dan_binh_tre",
        display_name="Bắc — Dân Binh Trẻ (Chân chất, đồng đội Phù Đổng)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.YOUNG.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_dan_binh_tre|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=41,
        offline_speed=1.05,
        offline_pitch_semitones=0.8,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+4%",
        edge_pitch="+3Hz",
    ),
    "bac_hang_xom_ba_tam": VoiceProfile(
        profile_id="bac_hang_xom_ba_tam",
        display_name="Bắc — Bà Tám Hàng Xóm (Thật thà, xởi lởi)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_hang_xom_ba_tam|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=42,
        offline_speed=0.97,
        offline_pitch_semitones=1.8,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-3%",
        edge_pitch="-4Hz",
    ),
    "bac_hang_xom_co_tu": VoiceProfile(
        profile_id="bac_hang_xom_co_tu",
        display_name="Bắc — Cô Tư Hàng Xóm (Nhanh nhẹn, thương người)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_hang_xom_co_tu|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=43,
        offline_speed=1.02,
        offline_pitch_semitones=2.9,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="+1%",
        edge_pitch="+2Hz",
    ),
    "bac_hang_xom_ba_bay": VoiceProfile(
        profile_id="bac_hang_xom_ba_bay",
        display_name="Bắc — Bà Bảy Hàng Xóm (Hiền trầm, từng trải)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_hang_xom_ba_bay|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=44,
        offline_speed=0.90,
        offline_pitch_semitones=1.1,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-8%",
        edge_pitch="-7Hz",
    ),
    "bac_me_doi_khat": VoiceProfile(
        profile_id="bac_me_doi_khat",
        display_name="Bắc — Mẹ Nghèo Đói Khát (Yếu nhỏ, hơi thở gấp)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.FEMALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_me_doi_khat|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=45,
        offline_speed=0.88,
        offline_pitch_semitones=1.9,
        edge_voice="vi-VN-HoaiMyNeural",
        edge_rate="-10%",
        edge_pitch="-3Hz",
    ),
    "bac_lao_nong_ong_tu": VoiceProfile(
        profile_id="bac_lao_nong_ong_tu",
        display_name="Bắc — Lão Nông Ông Tư (Khàn rát, phẫn uất)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_lao_nong_ong_tu|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=46,
        offline_speed=0.91,
        offline_pitch_semitones=-2.8,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-9%",
        edge_pitch="-12Hz",
    ),
    "bac_quan_tham_huyen": VoiceProfile(
        profile_id="bac_quan_tham_huyen",
        display_name="Bắc — Quan Tham Huyện (The thé, trịch thượng)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_quan_tham_huyen|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=47,
        offline_speed=1.01,
        offline_pitch_semitones=1.6,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="+2%",
        edge_pitch="+4Hz",
    ),
    "bac_tuong_dich": VoiceProfile(
        profile_id="bac_tuong_dich",
        display_name="Bắc — Tướng Địch (Trầm đục, lạnh lùng tàn bạo)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_tuong_dich|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=48,
        offline_speed=0.93,
        offline_pitch_semitones=-3.6,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-5%",
        edge_pitch="-16Hz",
    ),
    "bac_tuong_trieu_dinh": VoiceProfile(
        profile_id="bac_tuong_trieu_dinh",
        display_name="Bắc — Tướng Triều Đình (Vang rền, uy nghi)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ADULT.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_tuong_trieu_dinh|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=49,
        offline_speed=0.97,
        offline_pitch_semitones=-1.8,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-2%",
        edge_pitch="-7Hz",
    ),
    "bac_su_gia_trieu_dinh": VoiceProfile(
        profile_id="bac_su_gia_trieu_dinh",
        display_name="Bắc — Sứ Giả Triều Đình (Điềm đạm, chuẩn mực)",
        region=VoiceRegion.BAC.value,
        gender=VoiceGender.MALE.value,
        age_group=VoiceAgeGroup.ELDER.value,
        offline_backend="sherpa_onnx",
        offline_model_hint="vieneu_tts/bac_su_gia_trieu_dinh|tts_vi/vi_VN-vais1000-medium",
        offline_speaker_id=50,
        offline_speed=0.93,
        offline_pitch_semitones=-1.2,
        edge_voice="vi-VN-NamMinhNeural",
        edge_rate="-6%",
        edge_pitch="-6Hz",
    ),
}

_ME_GIONG_STAGE_MAP: dict[str, tuple[str, float, float]] = {
    "me_giong_mother": ("bac_me_giong_tre", 0.0, 1.00),
    "me_giong_farewell": ("bac_me_giong_chinh_chien", -0.35, 0.96),
    "me_giong_grieving_wait": ("bac_me_giong_bac_dau", -0.70, 0.93),
    "me_giong_final_peace": ("bac_me_giong_an_nhien", -1.05, 0.90),
}

_STATIC_CHAR_TO_NPC_PRESET: dict[str, str] = {
    "co_gai": "bac_sen_co_gai",
    "sen": "bac_sen_co_gai",
    "ba_hang_xom": "bac_hang_xom_ba_tam",
    "ba_tam": "bac_hang_xom_ba_tam",
    "ba_tam_hang_xom": "bac_hang_xom_ba_tam",
    "co_tu_hang_xom": "bac_hang_xom_co_tu",
    "ba_bay_hang_xom": "bac_hang_xom_ba_bay",
    "tre_em_khoc_ba": "bac_tre_em_khoc",
    "dua_tre_luu_lac": "bac_tre_em_khoc",
    "tre_em_thanh_binh": "bac_tre_em_vui",
    "me_ngheo_doi_khat": "bac_me_doi_khat",
    "nguoi_cha_luu_lac": "bac_lao_nong_ong_tu",
    "nguoi_cha_lang_khac": "bac_lao_nong_ong_tu",
    "ong_tu": "bac_lao_nong_ong_tu",
    "quan_dia_phuong": "bac_quan_tham_huyen",
    "quan_tham_lieu": "bac_quan_tham_huyen",
    "tuong_dich": "bac_tuong_dich",
    "tuong_trieu_dinh": "bac_tuong_trieu_dinh",
    "su_gia_trieu_dinh": "bac_su_gia_trieu_dinh",
    "thieu_nu_phu_dong": "bac_nu_tre",
}

_ROLE_DEFAULT_ATTRIBUTES: dict[str, tuple[str, str]] = {
    VoiceRole.NARRATOR.value: (VoiceGender.MALE.value, VoiceAgeGroup.ADULT.value),
    VoiceRole.MALE_LEAD.value: (VoiceGender.MALE.value, VoiceAgeGroup.YOUNG.value),
    VoiceRole.FEMALE_LEAD.value: (VoiceGender.FEMALE.value, VoiceAgeGroup.YOUNG.value),
    VoiceRole.ELDER.value: (VoiceGender.MALE.value, VoiceAgeGroup.ELDER.value),
    VoiceRole.VILLAIN.value: (VoiceGender.MALE.value, VoiceAgeGroup.ADULT.value),
}

_REGION_CADENCE_MULT: dict[str, float] = {
    VoiceRegion.BAC.value: 1.00,
    VoiceRegion.TRUNG.value: 0.92,
    VoiceRegion.NAM.value: 1.08,
}

_REGION_FREQ_MULT: dict[str, float] = {
    VoiceRegion.BAC.value: 1.00,
    VoiceRegion.TRUNG.value: 0.96,
    VoiceRegion.NAM.value: 1.03,
}


def list_voice_profiles(
    region: str | None = None,
    gender: str | None = None,
    age_group: str | None = None,
    *,
    include_npc: bool = False,
) -> list[VoiceProfile]:
    """Return curated VoiceProfile presets filtered optionally by region, gender, and age_group."""
    reg_norm = str(region or "").strip().lower()
    gen_norm = str(gender or "").strip().lower()
    age_norm = str(age_group or "").strip().lower()

    catalogs = [REGIONAL_VOICE_CATALOG]
    if include_npc:
        catalogs.append(CHARACTER_NPC_VOICE_CATALOG)

    results: list[VoiceProfile] = []
    for cat in catalogs:
        for prof in cat.values():
            if reg_norm and prof.region.lower() != reg_norm:
                continue
            if gen_norm and prof.gender.lower() != gen_norm:
                continue
            if age_norm and prof.age_group.lower() != age_norm:
                continue
            results.append(VoiceProfile.from_dict(prof.to_dict()))
    return results


def _lookup_catalog_profile(profile_id: str) -> VoiceProfile | None:
    pid = str(profile_id or "").strip()
    if not pid:
        return None
    if pid in CHARACTER_NPC_VOICE_CATALOG:
        return VoiceProfile.from_dict(CHARACTER_NPC_VOICE_CATALOG[pid].to_dict())
    if pid in REGIONAL_VOICE_CATALOG:
        return VoiceProfile.from_dict(REGIONAL_VOICE_CATALOG[pid].to_dict())
    return None


def _resolve_char_default_preset_id(
    char_id: str,
    timeline_tick: int = 0,
    *,
    age_stage: str = "",
) -> tuple[str, str, float, float]:
    """Return (preset_id, resolved_stage, stage_pitch_delta, stage_speed_mult) for char_id at tick."""
    cid = str(char_id or "").strip().lower()
    tick = int(timeline_tick or 0)
    stage_norm = str(age_stage or "").strip().lower()

    if cid == "me_giong":
        if stage_norm in _ME_GIONG_STAGE_MAP:
            pid, p_delta, s_mult = _ME_GIONG_STAGE_MAP[stage_norm]
            return pid, stage_norm, p_delta, s_mult
        if tick >= 80:
            return "bac_me_giong_an_nhien", "me_giong_final_peace", -1.05, 0.90
        if tick >= 72:
            return "bac_me_giong_bac_dau", "me_giong_grieving_wait", -0.70, 0.93
        if tick >= 40:
            return "bac_me_giong_chinh_chien", "me_giong_farewell", -0.35, 0.96
        return "bac_me_giong_tre", "me_giong_mother", 0.0, 1.00

    if cid in {"giong", "giong_spirit"}:
        if stage_norm in {"giong_toddler", "toddler", "au_tho"} or (not stage_norm and 0 < tick <= 6):
            return "bac_giong_au_tho", "giong_toddler", 0.0, 1.00
        if stage_norm in {"giong_young_child", "young_child", "thieu_nhi"} or (not stage_norm and 7 <= tick <= 9):
            return "bac_giong_thieu_nhi", "giong_young_child", 0.0, 1.00
        if stage_norm in {"giong_hunter_teen", "teen", "thieu_nien"}:
            return "bac_giong_thieu_nien", "giong_hunter_teen", 0.0, 1.00
        if stage_norm == VoiceAgeGroup.CHILD.value or (not stage_norm and tick <= 15):
            return "bac_giong_nho", VoiceAgeGroup.CHILD.value, 0.0, 1.00
        if stage_norm == VoiceAgeGroup.YOUNG.value or (not stage_norm and tick <= 39):
            return "bac_giong_thanh_nien", VoiceAgeGroup.YOUNG.value, 0.0, 1.00
        return "bac_giong_tuong", VoiceAgeGroup.ADULT.value, 0.0, 1.00

    if cid in {"co_gai", "sen"}:
        eff_stage = stage_norm or (VoiceAgeGroup.ADULT.value if tick >= 75 else VoiceAgeGroup.YOUNG.value)
        return "bac_sen_co_gai", eff_stage, 0.0, 1.00

    if cid.startswith("peer_"):
        digest = hashlib.sha256(cid.encode("utf-8")).digest()
        unit = int.from_bytes(digest[:4], "little") / float(0xFFFFFFFF)
        micro_pitch = round(-1.0 + unit * 2.5, 3)  # deterministic [-1.0, +1.5]
        micro_speed = round(0.97 + unit * 0.07, 3)  # deterministic [0.97, 1.04]
        if stage_norm == VoiceAgeGroup.CHILD.value or (not stage_norm and 0 < tick <= 9):
            return "bac_tre_em_vui", VoiceAgeGroup.CHILD.value, round(micro_pitch * 0.6, 3), micro_speed
        if not stage_norm and 10 <= tick <= 15:
            return "bac_dan_binh_tre", VoiceAgeGroup.YOUNG.value, round(micro_pitch + 1.5, 3), round(min(1.08, micro_speed + 0.02), 3)
        return "bac_dan_binh_tre", stage_norm or VoiceAgeGroup.YOUNG.value, micro_pitch, micro_speed

    if cid in _STATIC_CHAR_TO_NPC_PRESET:
        pid = _STATIC_CHAR_TO_NPC_PRESET[cid]
        prof = _lookup_catalog_profile(pid)
        st = stage_norm or (prof.age_group if prof is not None else VoiceAgeGroup.ADULT.value)
        return pid, st, 0.0, 1.00

    return "", stage_norm, 0.0, 1.00


def resolve_voice_profile(
    role: str,
    *,
    profile_id: str = "",
    region: str = "",
    gender: str = "",
    age_group: str = "",
    char_id: str = "",
    timeline_tick: int | None = None,
) -> VoiceProfile:
    """Resolve a VoiceProfile from explicit profile_id, char_id (+tick), or role + region/gender/age_group."""
    found = _lookup_catalog_profile(profile_id)
    if found is not None:
        return found

    cid = str(char_id or "").strip().lower()
    reg_raw = str(region or "").strip().lower()
    if cid and (not reg_raw or reg_raw == VoiceRegion.BAC.value):
        npc_pid, _st, _pd, _sm = _resolve_char_default_preset_id(
            cid,
            int(timeline_tick or 0),
            age_stage=str(age_group or "").strip().lower(),
        )
        if npc_pid:
            npc_prof = _lookup_catalog_profile(npc_pid)
            if npc_prof is not None:
                return npc_prof

    role_norm = str(role or VoiceRole.NARRATOR.value).strip()
    reg_norm = reg_raw or VoiceRegion.BAC.value
    if reg_norm not in {r.value for r in VoiceRegion}:
        reg_norm = VoiceRegion.BAC.value

    gen_in = str(gender or "").strip().lower()
    age_in = str(age_group or "").strip().lower()
    if (
        role_norm == VoiceRole.VILLAIN.value
        and reg_norm == VoiceRegion.BAC.value
        and (not gen_in or gen_in == VoiceGender.MALE.value)
        and (not age_in or age_in == VoiceAgeGroup.ADULT.value)
    ):
        return VoiceProfile.from_dict(REGIONAL_VOICE_CATALOG["bac_nam_phan_dien"].to_dict())

    default_gender, default_age = _ROLE_DEFAULT_ATTRIBUTES.get(
        role_norm, (VoiceGender.MALE.value, VoiceAgeGroup.ADULT.value)
    )
    gen_norm = str(gender or default_gender).strip().lower()
    age_norm = str(age_group or default_age).strip().lower()

    # Exact match in requested region
    exact = list_voice_profiles(region=reg_norm, gender=gen_norm, age_group=age_norm)
    if exact:
        return exact[0]

    # Child presets are gender-neutral; check neutral child in region before relaxing age_group
    if age_norm == VoiceAgeGroup.CHILD.value:
        neutral_child = list_voice_profiles(
            region=reg_norm, gender=VoiceGender.NEUTRAL.value, age_group=VoiceAgeGroup.CHILD.value
        )
        if neutral_child:
            return neutral_child[0]

    # Relax age_group within requested region + gender
    by_reg_gen = list_voice_profiles(region=reg_norm, gender=gen_norm)
    if by_reg_gen:
        return by_reg_gen[0]

    # Relax gender within requested region
    by_reg = list_voice_profiles(region=reg_norm)
    if by_reg:
        return by_reg[0]

    # Final fallback: Bắc preset matching role
    fallback_id = "bac_nam_trung_nien"
    if gen_norm == VoiceGender.FEMALE.value:
        fallback_id = "bac_nu_tre"
    elif age_norm == VoiceAgeGroup.ELDER.value:
        fallback_id = "bac_nam_cao_tuoi"
    elif role_norm == VoiceRole.MALE_LEAD.value:
        fallback_id = "bac_nam_tre"
    return VoiceProfile.from_dict(REGIONAL_VOICE_CATALOG[fallback_id].to_dict())


def resolve_character_voice_at_tick(
    char_id: str,
    timeline_tick: int,
    *,
    bible: Any = None,
    config: Any = None,
) -> tuple[VoiceProfile, float, float, str]:
    """Resolve (VoiceProfile, pitch_delta, speed_mult, age_stage) for char_id at effective timeline_tick."""
    cid = str(char_id or "").strip() or "narrator"
    eff_tick = int(timeline_tick or 0)
    default_region = (
        str(getattr(config, "default_voice_region", VoiceRegion.BAC.value) or VoiceRegion.BAC.value)
        .strip()
        .lower()
    )

    cprof = None
    if bible is not None and isinstance(getattr(bible, "characters", None), dict):
        cprof = bible.characters.get(cid)
    role_val = str(getattr(cprof, "voice_role", "") or VoiceRole.NARRATOR.value)
    char_explicit_pid = str(getattr(cprof, "voice_profile_id", "") or "").strip()

    milestone = None
    ms_stage = ""
    ms_pitch = 0.0
    ms_cadence = 1.0
    if bible is not None and isinstance(getattr(bible, "age_timelines", None), dict):
        tl = bible.age_timelines.get(cid)
        if tl is not None and hasattr(tl, "resolve_at_tick"):
            milestone = tl.resolve_at_tick(eff_tick)
            if milestone is not None:
                ms_stage = str(getattr(milestone, "age_stage", "") or "").strip()
                ms_pitch = float(getattr(milestone, "vocal_pitch_semitones", 0.0) or 0.0)
                ms_cadence = float(getattr(milestone, "vocal_cadence_rate", 1.0) or 1.0)

    # Check explicit config.voice_profile_overrides (keyed by char_id, character name, or voice_role)
    overrides = getattr(config, "voice_profile_overrides", None)
    override_pid = ""
    if isinstance(overrides, dict):
        char_name = str(getattr(cprof, "name", "") or "").strip()
        for key in (cid, char_name, role_val):
            k_str = str(key or "").strip()
            if k_str and k_str in overrides and str(overrides[k_str]).strip():
                override_pid = str(overrides[k_str]).strip()
                break

    npc_pid, resolved_stage, stage_pitch, stage_speed = _resolve_char_default_preset_id(
        cid, eff_tick, age_stage=ms_stage
    )

    # For progressive aging (me_giong, giong, peers) or explicit character catalog match, prefer age-tracked preset unless manually overridden
    chosen_pid = ""
    if override_pid and _lookup_catalog_profile(override_pid) is not None:
        chosen_pid = override_pid
    elif (cid.lower() in {"me_giong", "giong"} or cid.lower().startswith("peer_")) and npc_pid:
        chosen_pid = npc_pid
    elif char_explicit_pid and _lookup_catalog_profile(char_explicit_pid) is not None:
        chosen_pid = char_explicit_pid
    elif npc_pid and (not default_region or default_region == VoiceRegion.BAC.value):
        chosen_pid = npc_pid

    if chosen_pid:
        prof = resolve_voice_profile(
            role_val,
            profile_id=chosen_pid,
            region=default_region,
            char_id=cid,
            timeline_tick=eff_tick,
        )
    else:
        prof = resolve_voice_profile(
            role_val,
            region=default_region,
            age_group=ms_stage if ms_stage in {a.value for a in VoiceAgeGroup} else "",
            char_id=cid,
            timeline_tick=eff_tick,
        )

    final_stage = resolved_stage or ms_stage or prof.age_group
    if milestone is not None:
        final_pitch = ms_pitch if abs(ms_pitch) >= 0.05 else stage_pitch
        final_speed = ms_cadence if abs(ms_cadence - 1.0) >= 0.01 else stage_speed
    else:
        final_pitch = stage_pitch
        final_speed = stage_speed

    return prof, float(final_pitch), float(final_speed), str(final_stage)


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "BELOW_NORMAL_PRIORITY_CLASS", 0) | getattr(
        subprocess, "CREATE_NO_WINDOW", 0
    )


def _clamp_threads(threads: int) -> int:
    return max(1, min(6, int(threads)))


def _write_pcm16_stereo_wav(
    out_wav: Path,
    left: np.ndarray,
    right: np.ndarray,
    sample_rate: int = 44100,
) -> Path:
    """Write float32/float64 stereo arrays in [-1, 1] to 16-bit PCM stereo WAV."""
    out_wav.parent.mkdir(parents=True, exist_ok=True)
    l_clipped = np.clip(left, -0.99, 0.99)
    r_clipped = np.clip(right, -0.99, 0.99)
    interleaved = np.empty(l_clipped.size * 2, dtype=np.int16)
    interleaved[0::2] = (l_clipped * 32767.0).astype(np.int16)
    interleaved[1::2] = (r_clipped * 32767.0).astype(np.int16)

    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(2)
        wf.setsampwidth(2)
        wf.setframerate(int(sample_rate))
        wf.writeframes(interleaved.tobytes())
    return out_wav


def _seed_from_key(key: str) -> int:
    digest = hashlib.sha256(key.encode("utf-8")).digest()
    return int.from_bytes(digest[:8], "little", signed=False)


async def _edge_tts_save_async(
    text: str,
    voice: str,
    rate: str,
    pitch: str,
    out_mp3: Path,
    timeout_sec: float,
) -> None:
    import edge_tts  # type: ignore

    comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
    await asyncio.wait_for(comm.save(str(out_mp3)), timeout=float(timeout_sec))


def _run_coro_sync(coro_factory) -> None:
    try:
        asyncio.get_running_loop()
    except RuntimeError:
        asyncio.run(coro_factory())
        return
    with concurrent.futures.ThreadPoolExecutor(max_workers=1) as pool:
        pool.submit(lambda: asyncio.run(coro_factory())).result()


_SHERPA_TTS_CACHE: dict[tuple[str, str], object] = {}

_SHERPA_ROLE_SPEED: dict[str, float] = {
    VoiceRole.NARRATOR.value: 1.0,
    VoiceRole.MALE_LEAD.value: 1.04,
    VoiceRole.FEMALE_LEAD.value: 1.05,
    VoiceRole.ELDER.value: 0.90,
    VoiceRole.VILLAIN.value: 0.94,
}


def _apply_pitch_shift_samples(
    samples: np.ndarray,
    pitch_semitones: float,
    *,
    sample_rate: int = 22050,
) -> np.ndarray:
    """Pure-NumPy Hann-windowed WSOLA time-scale + resample pitch shift keeping exact duration."""
    semi = max(-12.0, min(12.0, float(pitch_semitones or 0.0)))
    arr = np.asarray(samples, dtype=np.float32)
    if abs(semi) < 0.05 or arr.size < 16:
        return arr
    if arr.ndim == 2:
        cols = [
            _apply_pitch_shift_samples(arr[:, ch], semi, sample_rate=sample_rate)
            for ch in range(arr.shape[1])
        ]
        return np.stack(cols, axis=1).astype(np.float32)

    ratio = 2.0 ** (semi / 12.0)
    n = arr.size
    sr = max(8000, int(sample_rate or 22050))

    win_len = max(256, min(2048, int(round(0.032 * sr)) & ~1))
    if n < win_len + 16:
        win_len = max(16, (n // 4) * 2)
    syn_hop = max(8, win_len // 2)
    search_r = max(4, min(win_len // 2, int(round(0.008 * sr))))

    work = arr.astype(np.float64)
    hann = 0.5 - 0.5 * np.cos(2.0 * np.pi * np.arange(win_len, dtype=np.float64) / float(win_len))

    m = max(win_len, int(round(n * ratio)))
    out = np.zeros(m + win_len, dtype=np.float64)
    norm = np.zeros(m + win_len, dtype=np.float64)

    prev_ana = 0
    syn_pos = 0
    max_ana_start = max(0, n - win_len)
    while syn_pos < m:
        nom_ana = int(round(syn_pos / ratio))
        nom_ana = max(0, min(max_ana_start, nom_ana))
        if syn_pos == 0 or n <= win_len:
            best_ana = nom_ana
        else:
            nat_pos = prev_ana + syn_hop
            if nat_pos + syn_hop <= n:
                ref = work[nat_pos : nat_pos + syn_hop]
                ref_energy = float(np.dot(ref, ref))
                if ref_energy > 1e-12:
                    lo = max(0, nom_ana - search_r)
                    hi = min(max_ana_start, nom_ana + search_r)
                    seg_slice = work[lo : hi + syn_hop]
                    if seg_slice.size >= syn_hop:
                        views = np.lib.stride_tricks.sliding_window_view(seg_slice, syn_hop)
                        dots = views @ ref
                        norms = np.sqrt(np.sum(views * views, axis=1) + 1e-12)
                        best_ana = lo + int(np.argmax(dots / norms))
                    else:
                        best_ana = nom_ana
                else:
                    best_ana = nom_ana
            else:
                best_ana = nom_ana

        chunk = work[best_ana : best_ana + win_len]
        if chunk.size < win_len:
            chunk = np.pad(chunk, (0, win_len - chunk.size))
        out[syn_pos : syn_pos + win_len] += chunk * hann
        norm[syn_pos : syn_pos + win_len] += hann
        prev_ana = best_ana
        syn_pos += syn_hop

    stretched = out[:m] / np.maximum(norm[:m], 1e-6)
    res_idx = np.linspace(0.0, float(m - 1), n, dtype=np.float64)
    return np.interp(res_idx, np.arange(m, dtype=np.float64), stretched).astype(np.float32)


def _probe_sample_rate(audio_path: Path) -> int:
    if audio_path.suffix.lower() == ".wav":
        try:
            with wave.open(str(audio_path), "rb") as wf:
                sr = int(wf.getframerate() or 0)
                if sr >= 8000:
                    return sr
        except Exception:
            pass
    try:
        proc = subprocess.run(
            [
                FFPROBE_BIN,
                "-v",
                "error",
                "-select_streams",
                "a:0",
                "-show_entries",
                "stream=sample_rate",
                "-of",
                "default=nw=1:nk=1",
                str(audio_path),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=15,
        )
        if proc.returncode == 0:
            raw = (proc.stdout or "").strip().splitlines()[0].strip()
            sr = int(float(raw))
            if sr >= 8000:
                return sr
    except Exception:
        pass
    return 24000 if audio_path.suffix.lower() == ".mp3" else 44100


def _build_atempo_chain(total_tempo: float) -> list[str]:
    t = max(0.125, min(8.0, float(total_tempo)))
    stages: list[float] = []
    while t < 0.5 - 1e-6:
        stages.append(0.5)
        t /= 0.5
    while t > 2.0 + 1e-6:
        stages.append(2.0)
        t /= 2.0
    if abs(t - 1.0) >= 1e-4 or not stages:
        stages.append(max(0.5, min(2.0, t)))
    return [f"atempo={s:.6f}" for s in stages]


def apply_ffmpeg_pitch_cadence(
    in_audio: Path | str,
    out_audio: Path | str,
    *,
    pitch_semitones: float = 0.0,
    speed_rate: float = 1.0,
) -> Path:
    """Shift pitch and cadence atomically via FFmpeg asetrate/aresample + chained atempo stages."""
    src = Path(in_audio).resolve()
    dst = Path(out_audio).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    if not src.is_file() or src.stat().st_size <= 0:
        raise FileNotFoundError(f"Input audio not found or empty: {src}")

    semi = max(-12.0, min(12.0, float(pitch_semitones or 0.0)))
    speed = max(0.125, min(8.0, float(speed_rate or 1.0)))

    if abs(semi) < 0.05 and abs(speed - 1.0) < 0.02:
        if src != dst:
            tmp_copy = dst.with_name(f".{dst.stem}.copytmp.{os.getpid()}{dst.suffix}")
            try:
                tmp_copy.write_bytes(src.read_bytes())
                os.replace(tmp_copy, dst)
            finally:
                _safe_unlink(tmp_copy)
        return dst

    sr = _probe_sample_rate(src)
    ratio = 2.0 ** (semi / 12.0)
    af_parts: list[str] = []
    if abs(semi) >= 0.05:
        new_sr = max(4000, int(round(sr * ratio)))
        af_parts.append(f"asetrate={new_sr}")
        af_parts.append(f"aresample={sr}")
        total_tempo = speed / ratio
    else:
        total_tempo = speed

    if abs(total_tempo - 1.0) >= 0.005:
        af_parts.extend(_build_atempo_chain(total_tempo))

    ext = dst.suffix.lower()
    if ext == ".wav":
        codec_args = ["-c:a", "pcm_s16le"]
    elif ext == ".mp3":
        codec_args = ["-c:a", "libmp3lame", "-b:a", "128k"]
    else:
        codec_args = ["-c:a", "aac", "-b:a", "192k"]

    tmp_out = dst.with_name(f".{dst.stem}.pitchtmp.{os.getpid()}{dst.suffix}")
    _safe_unlink(tmp_out)
    try:
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-i",
            str(src),
            "-vn",
            "-af",
            ",".join(af_parts),
            *codec_args,
            str(tmp_out),
        ]
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=120,
        )
        if proc.returncode == 0 and tmp_out.is_file() and tmp_out.stat().st_size > 44:
            os.replace(tmp_out, dst)
            return dst
        # Pure-NumPy WSOLA fallback for WAV when FFmpeg fails/unavailable
        if src.suffix.lower() == ".wav" and ext == ".wav":
            with wave.open(str(src), "rb") as wf:
                nch = wf.getnchannels()
                w_sr = wf.getframerate()
                pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
            if nch > 1:
                pcm = pcm.reshape(-1, nch)
            if abs(semi) >= 0.05:
                pcm = _apply_pitch_shift_samples(pcm, semi, sample_rate=w_sr)
            if abs(speed - 1.0) >= 0.02 and pcm.shape[0] >= 16:
                new_n = max(16, int(round(pcm.shape[0] / speed)))
                x_old = np.arange(pcm.shape[0], dtype=np.float64)
                x_new = np.linspace(0.0, float(pcm.shape[0] - 1), new_n, dtype=np.float64)
                if pcm.ndim == 2:
                    pcm = np.stack(
                        [np.interp(x_new, x_old, pcm[:, ch]) for ch in range(pcm.shape[1])],
                        axis=1,
                    ).astype(np.float32)
                else:
                    pcm = np.interp(x_new, x_old, pcm).astype(np.float32)
            if pcm.ndim == 1:
                _write_pcm16_stereo_wav(dst, pcm, pcm, sample_rate=w_sr)
            else:
                left = pcm[:, 0]
                right = pcm[:, 1] if pcm.shape[1] > 1 else pcm[:, 0]
                _write_pcm16_stereo_wav(dst, left, right, sample_rate=w_sr)
            return dst
        raise RuntimeError(
            f"FFmpeg pitch/cadence shift failed (rc={proc.returncode}): {proc.stderr[-600:]}"
        )
    finally:
        _safe_unlink(tmp_out)


_VIENEU_INSTANCE_CACHE: dict[str, Any] = {}


def _select_vieneu_voice_preset(engine: Any, profile: VoiceProfile | None) -> Any:
    """Select an authentic regional voice preset from VieNeu-TTS matching profile's region, gender & age."""
    list_fn = getattr(engine, "list_preset_voices", None)
    if not callable(list_fn):
        return None
    try:
        raw_voices = list_fn() or []
    except Exception:
        return None
    if not raw_voices:
        return None

    entries: list[tuple[str, Any]] = []
    for item in raw_voices:
        if isinstance(item, (list, tuple)) and len(item) >= 2:
            entries.append((str(item[0]), item[1]))
        else:
            entries.append((str(item), item))

    reg = (profile.region if profile is not None else VoiceRegion.BAC.value).lower()
    gen = (profile.gender if profile is not None else VoiceGender.MALE.value).lower()
    reg_kw = "bắc" if reg == "bac" else ("trung" if reg == "trung" else "nam")
    gen_kw = "nữ" if gen == "female" else "nam"

    scored: list[tuple[int, int, Any]] = []
    for idx_v, (desc, val) in enumerate(entries):
        d_low = desc.lower()
        score = 0
        if f"miền {reg_kw}" in d_low or f"({gen_kw} miền {reg_kw}" in d_low or reg_kw in d_low:
            score += 10
        if gen == "female" and "nữ" in d_low:
            score += 6
        elif gen != "female" and ("(nam " in d_low or d_low.startswith("nam ")):
            score += 6
        scored.append((score, -idx_v, val))
    scored.sort(reverse=True)
    best_pool = [v for sc, _i, v in scored if sc == scored[0][0]]
    sid = int(profile.offline_speaker_id or 0) if profile is not None else 0
    chosen_id = best_pool[sid % len(best_pool)] if best_pool else entries[0][1]
    get_fn = getattr(engine, "get_preset_voice", None)
    if callable(get_fn):
        try:
            return get_fn(chosen_id)
        except Exception:
            return chosen_id
    return chosen_id


def _try_vieneu_tts(
    text: str,
    vieneu_model_dir: Path,
    out_wav: Path,
    *,
    profile: VoiceProfile | None = None,
) -> Path | None:
    """Attempt offline synthesis with locally-installed VieNeu-TTS ONNX/GGUF weights (NEVER auto-downloads)."""
    model_dir = Path(vieneu_model_dir)
    if not model_dir.is_dir():
        return None

    has_local_weights = any(
        p.suffix.lower() in {".onnx", ".gguf", ".safetensors", ".bin"} and not p.name.endswith(".onnx.json")
        for p in model_dir.rglob("*")
        if p.is_file()
    )
    if not has_local_weights:
        return None

    # 1. Legacy / unit-test adapter hook (`vieneu_tts`)
    try:
        import vieneu_tts  # type: ignore

        synth_fn = getattr(vieneu_tts, "synthesize", None) or getattr(
            vieneu_tts, "synthesize_to_file", None
        )
        if callable(synth_fn):
            voice_hint = profile.profile_id if profile is not None else "bac_nam_tre"
            speed = float(profile.offline_speed) if profile is not None else 1.0
            out_wav.parent.mkdir(parents=True, exist_ok=True)
            synth_fn(
                text=text,
                model_dir=str(model_dir),
                out_path=str(out_wav),
                voice_id=voice_hint,
                speed=speed,
            )
            if out_wav.is_file() and out_wav.stat().st_size > 256:
                return out_wav
    except Exception:
        out_wav.unlink(missing_ok=True)

    # 2. Official pnnbao97/VieNeu-TTS SDK (`vieneu`, torch-free CPU ONNX / GGUF)
    try:
        import vieneu  # type: ignore

        cls_vn = getattr(vieneu, "Vieneu", None) or getattr(vieneu, "VieNeu", None)
        if cls_vn is None:
            return None
        key = str(model_dir.resolve())
        engine = _VIENEU_INSTANCE_CACHE.get(key)
        if engine is None:
            gguf_files = sorted(model_dir.rglob("*.gguf"))
            backbone_repo = str(gguf_files[0]) if gguf_files else str(model_dir)
            codec_dir = model_dir / "codec"
            init_kw: dict[str, Any] = {"backbone_repo": backbone_repo, "backbone_device": "cpu"}
            if codec_dir.is_dir():
                init_kw["codec_repo"] = str(codec_dir)
                init_kw["codec_device"] = "cpu"
            try:
                engine = cls_vn(**init_kw)
            except TypeError:
                engine = cls_vn()
            _VIENEU_INSTANCE_CACHE[key] = engine

        voice_data = _select_vieneu_voice_preset(engine, profile)
        infer_fn = getattr(engine, "infer", None)
        save_fn = getattr(engine, "save", None)
        if not callable(infer_fn):
            return None
        audio_arr = infer_fn(text=text, voice=voice_data) if voice_data is not None else infer_fn(text=text)
        out_wav.parent.mkdir(parents=True, exist_ok=True)
        if callable(save_fn):
            save_fn(audio_arr, str(out_wav))
        else:
            samples = np.asarray(audio_arr, dtype=np.float32).reshape(-1)
            if samples.size == 0:
                return None
            _write_pcm16_stereo_wav(out_wav, samples, samples, sample_rate=24000)
        if out_wav.is_file() and out_wav.stat().st_size > 256:
            return out_wav
    except Exception:
        out_wav.unlink(missing_ok=True)
    return None


def _encode_proto_varint(val: int) -> bytes:
    v = max(0, int(val))
    out = bytearray()
    while True:
        b = v & 0x7F
        v >>= 7
        if v:
            out.append(b | 0x80)
        else:
            out.append(b)
            break
    return bytes(out)


def _encode_onnx_metadata_entry(key: str, value: str) -> bytes:
    """Encode a single `onnx.ModelProto.metadata_props` (field 14, tag 0x72) StringStringEntryProto."""
    kb = str(key).encode("utf-8")
    vb = str(value).encode("utf-8")
    entry = b"\x0a" + _encode_proto_varint(len(kb)) + kb + b"\x12" + _encode_proto_varint(len(vb)) + vb
    return b"\x72" + _encode_proto_varint(len(entry)) + entry


def _ensure_piper_tokens_for_onnx(onnx_path: Path, model_dir: Path) -> tuple[Path | None, int]:
    """Ensure `<stem>.tokens.txt` and sherpa-onnx protobuf `metadata_props` exist from `<stem>.onnx.json`."""
    cfg_json = Path(f"{onnx_path}.json")
    num_speakers = 1
    per_model_tokens = onnx_path.with_suffix(".tokens.txt")
    if cfg_json.is_file():
        try:
            meta = json.loads(cfg_json.read_text(encoding="utf-8"))
            num_speakers = max(1, int(meta.get("num_speakers") or 1))
            # Stamp sherpa-onnx required VITS/Piper metadata_props into raw HuggingFace Piper .onnx if missing
            if onnx_path.is_file() and onnx_path.stat().st_size > 1024:
                with onnx_path.open("rb") as rf:
                    head_b = rf.read(4096)
                    rf.seek(max(0, onnx_path.stat().st_size - 8192))
                    tail_b = rf.read(8192)
                if b"\x0bsample_rate\x12" not in tail_b and b"\x0bsample_rate\x12" not in head_b:
                    sr_val = int((meta.get("audio") or {}).get("sample_rate") or 22050)
                    voice_code = str((meta.get("espeak") or {}).get("voice") or "vi")
                    inf_cfg = meta.get("inference") or {}
                    noise_s = float(inf_cfg.get("noise_scale", 0.667))
                    noise_w = float(inf_cfg.get("noise_w", inf_cfg.get("noise_scale_w", 0.8)))
                    len_s = float(inf_cfg.get("length_scale", 1.0))
                    props = [
                        ("model_type", "vits"),
                        ("comment", "piper"),
                        ("language", "Vietnamese"),
                        ("voice", voice_code),
                        ("has_espeak", "1"),
                        ("n_speakers", str(num_speakers)),
                        ("sample_rate", str(sr_val)),
                        ("noise_scale", f"{noise_s:.4f}"),
                        ("noise_scale_w", f"{noise_w:.4f}"),
                        ("length_scale", f"{len_s:.4f}"),
                    ]
                    appended = b"".join(_encode_onnx_metadata_entry(k, v) for k, v in props)
                    with onnx_path.open("ab") as af:
                        af.write(appended)

            if not per_model_tokens.is_file() or per_model_tokens.stat().st_size < 32:
                pid_map = meta.get("phoneme_id_map")
                if isinstance(pid_map, dict) and pid_map:
                    rows: list[tuple[int, str]] = []
                    for sym, id_list in pid_map.items():
                        if isinstance(id_list, list) and id_list:
                            rows.append((int(id_list[0]), str(sym)))
                        elif isinstance(id_list, int):
                            rows.append((int(id_list), str(sym)))
                    rows.sort(key=lambda item: item[0])
                    lines_out = [f"{sym} {idx_val}" for idx_val, sym in rows if sym not in {"\n", "\r"}]
                    per_model_tokens.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
            if per_model_tokens.is_file() and per_model_tokens.stat().st_size >= 32:
                return per_model_tokens, num_speakers
        except Exception:
            pass
    fallback_tokens = model_dir / "tokens.txt"
    if fallback_tokens.is_file():
        return fallback_tokens, num_speakers
    return None, num_speakers


def _pick_sherpa_onnx_for_profile(
    onnx_files: list[Path],
    profile: VoiceProfile | None,
    role: str,
) -> Path:
    """Choose the best matching Vietnamese ONNX checkpoint in model_dir for profile gender/hint."""
    if len(onnx_files) == 1:
        return onnx_files[0]
    hint_raw = str(getattr(profile, "offline_model_hint", "") or "").lower()
    for seg in [s.strip() for s in hint_raw.split("|") if s.strip()]:
        stem_hint = Path(seg).stem.lower()
        if not stem_hint:
            continue
        for cand in onnx_files:
            if stem_hint in cand.stem.lower():
                return cand

    gender = (
        str(profile.gender).lower()
        if profile is not None
        else ("female" if role == VoiceRole.FEMALE_LEAD.value else "male")
    )
    if gender == "male":
        for kw in ("25hours", "male", "nam", "csa-voice", "pgl"):
            for cand in onnx_files:
                if kw in cand.stem.lower():
                    return cand
    else:
        for kw in ("csa-voice", "pgl", "vais1000", "female", "nu", "vivos"):
            for cand in onnx_files:
                if kw in cand.stem.lower():
                    return cand
    return onnx_files[0]


def _try_sherpa_tts(
    text: str,
    sherpa_model_dir: Path,
    out_wav: Path,
    *,
    role: str = VoiceRole.NARRATOR.value,
    profile: VoiceProfile | None = None,
) -> Path | None:
    """Attempt offline synthesis with sherpa_onnx across multi-model Northern ONNX voices (NEVER auto-downloads)."""
    try:
        import sherpa_onnx  # type: ignore
    except Exception:
        return None

    model_dir = Path(sherpa_model_dir)
    if not model_dir.is_dir():
        return None

    onnx_files = [
        p for p in sorted(model_dir.glob("*.onnx")) if not p.name.endswith(".onnx.json")
    ]
    if not onnx_files:
        return None

    chosen_onnx = _pick_sherpa_onnx_for_profile(onnx_files, profile, role)
    tokens_file, num_speakers = _ensure_piper_tokens_for_onnx(chosen_onnx, model_dir)
    if tokens_file is None or not tokens_file.is_file():
        return None

    try:
        cache_key = (str(chosen_onnx.resolve()), str(tokens_file.resolve()))
        tts = _SHERPA_TTS_CACHE.get(cache_key)
        if tts is None:
            lexicon_file = model_dir / "lexicon.txt"
            espeak_dir = model_dir / "espeak-ng-data"
            if not espeak_dir.is_dir():
                pkg_espeak = Path(sherpa_onnx.__file__).resolve().parent / "espeak-ng-data"
                if pkg_espeak.is_dir():
                    espeak_dir = pkg_espeak
            vits_cfg = sherpa_onnx.OfflineTtsVitsModelConfig(
                model=str(chosen_onnx),
                lexicon=str(lexicon_file) if lexicon_file.is_file() else "",
                tokens=str(tokens_file),
                data_dir=str(espeak_dir) if espeak_dir.is_dir() else "",
            )
            model_cfg = sherpa_onnx.OfflineTtsModelConfig(vits=vits_cfg, num_threads=2)
            tts_cfg = sherpa_onnx.OfflineTtsConfig(model=model_cfg)
            tts = sherpa_onnx.OfflineTts(tts_cfg)
            _SHERPA_TTS_CACHE[cache_key] = tts

        speed = (
            float(profile.offline_speed)
            if profile is not None
            else _SHERPA_ROLE_SPEED.get(role, 1.0)
        )
        raw_sid = int(profile.offline_speaker_id) if profile is not None else 0
        sid = (raw_sid % max(1, num_speakers)) if num_speakers > 1 else 0
        try:
            audio = tts.generate(text, sid=sid, speed=speed)
        except Exception:
            audio = tts.generate(text, sid=0, speed=speed)
        samples = np.asarray(audio.samples, dtype=np.float32)
        if samples.size == 0:
            return None
        sr = int(getattr(audio, "sample_rate", 22050) or 22050)
        if profile is not None and abs(float(profile.offline_pitch_semitones or 0.0)) >= 0.05:
            samples = _apply_pitch_shift_samples(
                samples, float(profile.offline_pitch_semitones), sample_rate=sr
            )
        if profile is not None:
            samples = _apply_age_timbre_dsp(
                samples, sample_rate=sr, age_group=profile.age_group
            )
        samples = _insert_natural_breath_pauses(
            samples, sample_rate=sr, pause_ms=160, seed=_seed_from_key(text), trailing=True
        )
        _write_pcm16_stereo_wav(out_wav, samples, samples, sample_rate=sr)
        if out_wav.is_file() and out_wav.stat().st_size > 256:
            return out_wav
    except Exception:
        out_wav.unlink(missing_ok=True)
    return None


def _base_freq_for_profile(role: str, profile: VoiceProfile | None) -> tuple[float, float]:
    """Return (base_freq_hz, cadence_hz) reflecting role, region, gender, and age_group."""
    if profile is None:
        return _ROLE_BASE_FREQ.get(role, 132.0), 3.2

    if profile.gender == VoiceGender.FEMALE.value:
        base_f = 216.0
    elif profile.gender == VoiceGender.NEUTRAL.value:
        base_f = 260.0
    else:
        base_f = 136.0

    age_mult = {
        VoiceAgeGroup.CHILD.value: 1.28,
        VoiceAgeGroup.YOUNG.value: 1.06,
        VoiceAgeGroup.ADULT.value: 0.98,
        VoiceAgeGroup.ELDER.value: 0.84,
    }.get(profile.age_group, 1.0)

    reg_mult = _REGION_FREQ_MULT.get(profile.region, 1.0)
    semi_mult = 2.0 ** (float(profile.offline_pitch_semitones or 0.0) / 24.0)
    final_f = max(75.0, min(360.0, base_f * age_mult * reg_mult * semi_mult))

    cadence_hz = 3.2 * _REGION_CADENCE_MULT.get(profile.region, 1.0) * float(
        profile.offline_speed or 1.0
    )
    cadence_hz = max(2.2, min(4.6, cadence_hz))
    return final_f, cadence_hz


def _format_vietnamese_prosody_text(text: str) -> str:
    """Normalize Vietnamese punctuation & clause spacing for natural breath/cadence phrasing."""
    raw = str(text or "").strip()
    if not raw:
        return ""
    cleaned = re.sub(r"\s+", " ", raw)
    cleaned = cleaned.replace("…", "...")
    cleaned = re.sub(r"\s*\.\.\.\s*", "... ", cleaned)
    cleaned = re.sub(r"\s*[—–]\s*", ", ", cleaned)
    cleaned = re.sub(r"\s*;\s*", "; ", cleaned)
    cleaned = re.sub(r"\s*([,!?:.])\s*", r"\1 ", cleaned)
    cleaned = re.sub(r"\.\s+\.\s+\.", "...", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def _insert_natural_breath_pauses(
    samples: np.ndarray,
    sample_rate: int = 44100,
    *,
    pause_ms: int = 200,
    seed: int = 0,
    trailing: bool = True,
) -> np.ndarray:
    """Append or prepend a 140–320ms gentle pink-ish room-tone breath pause (never dead-zero)."""
    arr = np.asarray(samples, dtype=np.float32)
    ms = max(0, min(600, int(pause_ms or 0)))
    if ms <= 0:
        return arr
    sr = max(8000, int(sample_rate or 44100))
    n_pause = max(1, int(round((ms / 1000.0) * sr)))

    rng = np.random.default_rng(int(seed) & 0xFFFFFFFF)
    white = rng.normal(0.0, 1.0, n_pause).astype(np.float64)
    # 1-pole low-pass filter to shape soft pink-like room tone (pure NumPy, zero scipy)
    pink = np.empty_like(white)
    acc = 0.0
    alpha = 0.14
    for i in range(n_pause):
        acc = (1.0 - alpha) * acc + alpha * white[i]
        pink[i] = acc
    rms = float(np.sqrt(np.mean(np.square(pink)))) if pink.size else 1.0
    target_rms = 10.0 ** (-56.0 / 20.0)
    if rms > 1e-9:
        pink = pink * (target_rms / rms)

    fade_n = min(max(8, int(0.012 * sr)), n_pause // 2)
    if fade_n > 0:
        win = np.linspace(0.0, 1.0, fade_n, dtype=np.float64)
        pink[:fade_n] *= win
        pink[-fade_n:] *= win[::-1]

    if arr.ndim == 2:
        n_ch = arr.shape[1]
        pause_arr = np.stack([pink.astype(np.float32)] * n_ch, axis=1)
    else:
        pause_arr = pink.astype(np.float32)

    if arr.size == 0:
        return pause_arr
    return np.concatenate([arr, pause_arr], axis=0) if trailing else np.concatenate([pause_arr, arr], axis=0)


def _apply_age_timbre_dsp(
    samples: np.ndarray,
    sample_rate: int = 44100,
    *,
    age_group: str = "",
    emotion_tag: str = "",
) -> np.ndarray:
    """Apply pure-NumPy spectral tilt & warmth matching age_group and emotion_tag."""
    arr = np.asarray(samples, dtype=np.float32)
    if arr.size < 32:
        return arr
    sr = max(8000, int(sample_rate or 44100))
    age_norm = str(age_group or "").strip().lower()
    emo_norm = str(emotion_tag or "").strip().lower()

    is_elder_warm = age_norm in {
        VoiceAgeGroup.ELDER.value,
        "me_giong_grieving_wait",
        "me_giong_final_peace",
    } or emo_norm in {"restrained_grief", "exhausted", "grieving"}
    is_youth_bright = (not is_elder_warm) and (
        age_norm in {VoiceAgeGroup.CHILD.value, VoiceAgeGroup.YOUNG.value}
        or emo_norm in {"cute_rustic", "crying_child"}
    )
    is_fierce = emo_norm == "fierce"

    if not (is_elder_warm or is_youth_bright or is_fierce):
        return arr

    if arr.ndim == 2:
        cols = [
            _apply_age_timbre_dsp(
                arr[:, ch], sr, age_group=age_norm, emotion_tag=emo_norm
            )
            for ch in range(arr.shape[1])
        ]
        return np.stack(cols, axis=1).astype(np.float32)

    n = arr.shape[0]
    work = arr.astype(np.float64)
    freqs = np.fft.rfftfreq(n, 1.0 / float(sr))
    spec = np.fft.rfft(work)
    gain = np.ones_like(freqs)

    if is_elder_warm:
        # Soften high frequencies > 4.5 kHz for warm, gentle elder timbre
        over = np.maximum(0.0, freqs - 4500.0)
        gain *= 1.0 / (1.0 + (over / 3500.0) ** 2)
        gain *= 1.0 + 0.08 * np.exp(-((freqs - 240.0) / 140.0) ** 2)
    elif is_youth_bright:
        # Gentle presence clarity around 2.0-3.2 kHz without sibilant harshness (> 7.5 kHz)
        gain *= 1.0 + 0.12 * np.exp(-((freqs - 2400.0) / 900.0) ** 2)
        over = np.maximum(0.0, freqs - 7500.0)
        gain *= 1.0 / (1.0 + (over / 4000.0) ** 2)

    if is_fierce:
        gain *= 1.0 + 0.15 * np.exp(-((freqs - 1900.0) / 800.0) ** 2)

    shaped = np.fft.irfft(spec * gain, n=n)
    if is_fierce:
        shaped = np.tanh(shaped * 1.15) / 1.15

    peak = float(np.max(np.abs(shaped))) if shaped.size else 0.0
    if peak > 0.95:
        shaped = shaped * (0.95 / peak)
    return shaped.astype(np.float32)


def _decode_audio_to_stereo_f32(
    audio_path: Path,
    *,
    target_sr: int = 44100,
) -> tuple[np.ndarray, int]:
    """Decode WAV/MP3/M4A audio cleanly to float32 (N, 2) stereo samples at target_sr."""
    src = Path(audio_path)
    if src.suffix.lower() == ".wav":
        try:
            with wave.open(str(src), "rb") as wf:
                sr = int(wf.getframerate() or target_sr)
                nch = int(wf.getnchannels() or 1)
                pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
            if nch > 1:
                pcm = pcm.reshape(-1, nch)
                if nch > 2:
                    pcm = pcm[:, :2]
            else:
                pcm = np.stack([pcm, pcm], axis=1)
            if sr != target_sr and pcm.shape[0] >= 4:
                new_n = max(4, int(round(pcm.shape[0] * (float(target_sr) / float(sr)))))
                x_old = np.arange(pcm.shape[0], dtype=np.float64)
                x_new = np.linspace(0.0, float(pcm.shape[0] - 1), new_n, dtype=np.float64)
                pcm = np.stack(
                    [np.interp(x_new, x_old, pcm[:, ch]) for ch in range(2)],
                    axis=1,
                ).astype(np.float32)
                sr = target_sr
            return pcm, sr
        except Exception:
            pass

    with tempfile.TemporaryDirectory() as td:
        tmp_wav = Path(td) / "decoded.wav"
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-i",
            str(src),
            "-vn",
            "-ar",
            str(int(target_sr)),
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(tmp_wav),
        ]
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=60,
        )
        if proc.returncode != 0 or not tmp_wav.is_file():
            raise RuntimeError(f"Failed to decode audio {src}: {proc.stderr[-400:]}")
        with wave.open(str(tmp_wav), "rb") as wf:
            pcm = (
                np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
                .astype(np.float32)
                .reshape(-1, 2)
                / 32768.0
            )
            return pcm, int(wf.getframerate() or target_sr)


def _synthesize_offline_cadence_wav(
    text: str,
    role: str,
    out_wav: Path,
    *,
    sample_rate: int = 44100,
    profile: VoiceProfile | None = None,
    pitch_semitones: float = 0.0,
    speed_rate: float = 1.0,
    emotion_tag: str = "neutral",
) -> Path:
    """Synthesize a soft ~ -28 dBFS deterministic Vietnamese-cadence WAV fallback."""
    prosody_text = _format_vietnamese_prosody_text(text)
    words = [w for w in prosody_text.split() if w]
    eff_profile = profile
    semi_delta = float(pitch_semitones or 0.0)
    spd_delta = float(speed_rate or 1.0)
    if (abs(semi_delta) >= 0.05 or abs(spd_delta - 1.0) >= 0.02) and eff_profile is not None:
        eff_profile = VoiceProfile.from_dict(eff_profile.to_dict())
        eff_profile.offline_speed = max(0.5, min(2.0, eff_profile.offline_speed * spd_delta))
        eff_profile.offline_pitch_semitones = max(
            -12.0, min(12.0, eff_profile.offline_pitch_semitones + semi_delta)
        )

    speed = (
        float(eff_profile.offline_speed)
        if eff_profile is not None
        else max(0.5, min(2.0, spd_delta))
    )
    words_per_sec = max(2.0, 2.7 * max(0.75, min(1.35, speed)))
    duration_sec = max(2.5, len(words) / words_per_sec)
    n_samples = max(1, int(round(duration_sec * sample_rate)))
    t = np.arange(n_samples, dtype=np.float64) / float(sample_rate)

    base_f, base_cadence = _base_freq_for_profile(role, eff_profile)
    if eff_profile is None and abs(semi_delta) >= 0.05:
        base_f = max(75.0, min(480.0, base_f * (2.0 ** (semi_delta / 12.0))))
    prof_key = eff_profile.profile_id if eff_profile is not None else role
    rng = np.random.default_rng(_seed_from_key(f"{role}::{prof_key}::{prosody_text}"))

    cadence_hz = base_cadence + float(rng.uniform(-0.22, 0.22))
    syllable_env = 0.5 * (1.0 - np.cos(2.0 * np.pi * cadence_hz * t))
    syllable_env = np.power(syllable_env, 1.4)

    phrase_env = 0.65 + 0.35 * np.sin(2.0 * np.pi * 0.45 * t + float(rng.uniform(0, np.pi)))
    pitch_mod = 1.0 + 0.04 * np.sin(2.0 * np.pi * 0.85 * t)

    phase = 2.0 * np.pi * np.cumsum(base_f * pitch_mod) / float(sample_rate)
    carrier = (
        0.62 * np.sin(phase)
        + 0.25 * np.sin(2.0 * phase + 0.3)
        + 0.13 * np.sin(3.0 * phase + 0.7)
    )

    raw = carrier * syllable_env * phrase_env
    rms = float(np.sqrt(np.mean(np.square(raw)))) if raw.size else 1.0
    target_rms = 10.0 ** (-28.0 / 20.0)
    if rms > 1e-8:
        raw = raw * (target_rms / rms)

    fade_n = min(int(0.025 * sample_rate), n_samples // 4)
    if fade_n > 0:
        ramp = np.linspace(0.0, 1.0, fade_n)
        raw[:fade_n] *= ramp
        raw[-fade_n:] *= ramp[::-1]

    age_grp = eff_profile.age_group if eff_profile is not None else ""
    shaped = _apply_age_timbre_dsp(
        raw.astype(np.float32),
        sample_rate=sample_rate,
        age_group=age_grp,
        emotion_tag=emotion_tag,
    )
    if any(ch in prosody_text for ch in (".", "!", "?", "...")):
        shaped = _insert_natural_breath_pauses(
            shaped,
            sample_rate=sample_rate,
            pause_ms=160,
            seed=_seed_from_key(prosody_text),
            trailing=True,
        )

    left = shaped * 0.98
    right = shaped * 0.98
    return _write_pcm16_stereo_wav(out_wav, left, right, sample_rate=sample_rate)


def _safe_unlink(path: Path) -> None:
    try:
        path.unlink(missing_ok=True)
    except OSError:
        pass


def synthesize_scene_voice(
    text: str,
    role: str,
    out_audio: Path | str,
    *,
    allow_network_tts: bool = True,
    sherpa_model_dir: Path | str | None = None,
    tts_timeout_sec: float = 20.0,
    voice_profile: VoiceProfile | str | None = None,
    region: str = "",
    vieneu_model_dir: Path | str | None = None,
    notices_out: list[str] | None = None,
    pitch_semitones: float = 0.0,
    speed_rate: float = 1.0,
) -> tuple[Path, float, str]:
    """Synthesize Vietnamese scene dialogue/narration with regional profile support and offline fallbacks.

    Returns ``(actual_audio_path, measured_duration_sec, tts_backend)``.
    NEVER auto-downloads TTS or lip-sync model weights.
    """
    target = Path(out_audio).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    clean_text = _format_vietnamese_prosody_text(text or "")
    delta_pitch = float(pitch_semitones or 0.0)
    delta_speed = float(speed_rate or 1.0)
    has_incremental_delta = abs(delta_pitch) >= 0.05 or abs(delta_speed - 1.0) >= 0.02

    resolved_profile: VoiceProfile | None = None
    if isinstance(voice_profile, VoiceProfile):
        resolved_profile = voice_profile
    elif isinstance(voice_profile, str) and voice_profile.strip():
        resolved_profile = resolve_voice_profile(
            role, profile_id=voice_profile.strip(), region=region
        )
    elif str(region or "").strip():
        resolved_profile = resolve_voice_profile(role, region=region)

    if resolved_profile is not None:
        voice_cfg = {
            "voice": resolved_profile.edge_voice,
            "rate": resolved_profile.edge_rate,
            "pitch": resolved_profile.edge_pitch,
        }
    else:
        voice_cfg = ROLE_VOICE_CONFIG.get(role, ROLE_VOICE_CONFIG[VoiceRole.NARRATOR.value])

    resolved_vieneu_dir: Path | None = (
        Path(vieneu_model_dir)
        if vieneu_model_dir is not None
        else (
            Path(sherpa_model_dir).parent / "vieneu_tts"
            if sherpa_model_dir is not None
            else None
        )
    )

    out_wav = target.with_suffix(".wav")
    eff_region = (
        resolved_profile.region
        if resolved_profile is not None
        else str(region or VoiceRegion.BAC.value).strip().lower()
    )
    # V5.3: Always prefer authentic local VieNeu-TTS FIRST across ALL Vietnamese regions (including Northern `bac`)!
    if clean_text and resolved_vieneu_dir is not None:
        vn_out = _try_vieneu_tts(
            clean_text, resolved_vieneu_dir, out_wav, profile=resolved_profile
        )
        if vn_out is not None:
            prof_pitch = float(resolved_profile.offline_pitch_semitones or 0.0) if resolved_profile is not None else 0.0
            total_pitch = prof_pitch + delta_pitch
            if abs(total_pitch) >= 0.05 or abs(delta_speed - 1.0) >= 0.02:
                apply_ffmpeg_pitch_cadence(
                    vn_out, vn_out, pitch_semitones=total_pitch, speed_rate=delta_speed
                )
            return vn_out, measure_duration_sec(vn_out), "vieneu_onnx"

    # V5.4: `edge_tts` vi-VN (NamMinh/HoaiMy) là giọng BẮC neural — tự nhiên hơn Piper (sherpa) nhiều.
    # Thứ tự: VieNeu (local neural) -> edge_tts (network neural) -> sherpa_onnx Piper (chỉ khi OFFLINE
    # hoặc edge_tts thất bại) -> offline_cadence_wav. (V5.3 từng chặn edge_tts cho `bac` khi có local
    # dir, khiến render dùng giọng máy Piper => "âm thanh quá giả".)
    if (
        eff_region == VoiceRegion.BAC.value
        and sherpa_model_dir is not None
        and clean_text
        and not allow_network_tts
    ):
        sherpa_bac = _try_sherpa_tts(
            clean_text,
            Path(sherpa_model_dir),
            out_wav,
            role=role,
            profile=resolved_profile,
        )
        if sherpa_bac is not None:
            if has_incremental_delta:
                apply_ffmpeg_pitch_cadence(
                    sherpa_bac,
                    sherpa_bac,
                    pitch_semitones=delta_pitch,
                    speed_rate=delta_speed,
                )
            return sherpa_bac, measure_duration_sec(sherpa_bac), "sherpa_onnx"

    # V5.4: edge_tts neural được phép cho MỌI vùng (kể cả `bac`) khi có mạng — giọng vi-VN là giọng Bắc.
    allow_edge_for_region = bool(allow_network_tts and clean_text)
    if allow_edge_for_region:
        out_mp3 = target.with_suffix(".mp3")
        _safe_unlink(out_mp3)
        # V5.4: câu dài (29 từ ≈ 8–10s audio) cần timeout ≥20s — 12s khiến edge bị
        # TimeoutError rồi rớt về sherpa (giọng máy, 6 từ/giây → rubric fail).
        retry_tout = max(float(tts_timeout_sec), 20.0)
        # V5.4: backoff dài hơn — edge-tts hay throttle (401/NoAudioReceived) khi gọi liên tục.
        attempts = (
            (0.0, voice_cfg["voice"], voice_cfg["rate"], voice_cfg["pitch"], float(tts_timeout_sec)),
            (2.0, voice_cfg["voice"], voice_cfg["rate"], voice_cfg["pitch"], retry_tout),
            (4.5, voice_cfg["voice"], "+0%", "+0Hz", retry_tout),
        )
        last_edge_err = ""
        for attempt_idx, (delay_sec, voice_name, rate_val, pitch_val, attempt_timeout) in enumerate(
            attempts, start=1
        ):
            if delay_sec > 0.0:
                time.sleep(delay_sec)
            attempt_mp3 = out_mp3.with_name(f".{out_mp3.stem}.try{attempt_idx}.mp3")
            _safe_unlink(attempt_mp3)
            succeeded = False
            try:
                _run_coro_sync(
                    lambda v=voice_name, r=rate_val, p=pitch_val, dst=attempt_mp3, t=attempt_timeout: _edge_tts_save_async(
                        clean_text,
                        v,
                        r,
                        p,
                        dst,
                        t,
                    )
                )
                if attempt_mp3.is_file() and attempt_mp3.stat().st_size > 256:
                    dur = measure_duration_sec(attempt_mp3)
                    if dur > 0.1:
                        try:
                            os.replace(attempt_mp3, out_mp3)
                            succeeded = True
                        except OSError:
                            if attempt_mp3.is_file():
                                succeeded = True
                                out_mp3 = attempt_mp3
                        if succeeded:
                            if has_incremental_delta:
                                try:
                                    apply_ffmpeg_pitch_cadence(
                                        out_mp3,
                                        out_mp3,
                                        pitch_semitones=delta_pitch,
                                        speed_rate=delta_speed,
                                    )
                                    dur = measure_duration_sec(out_mp3)
                                except Exception:
                                    pass
                            if (
                                notices_out is not None
                                and eff_region in {VoiceRegion.TRUNG.value, VoiceRegion.NAM.value}
                            ):
                                notices_out.append(
                                    f"Vùng giọng '{eff_region}' đang dùng fallback online edge_tts "
                                    "(chưa có trọng số VieNeu-TTS cục bộ; điều chỉnh nhịp/cao độ)."
                                )
                            return out_mp3, dur, "edge_tts"
            except Exception as exc:
                last_edge_err = f"{type(exc).__name__}: {exc}"[:200]
            finally:
                if not succeeded:
                    _safe_unlink(attempt_mp3)
        _safe_unlink(out_mp3)
        if notices_out is not None:
            notices_out.append(
                f"edge_tts không dùng được cho vùng '{eff_region}' sau 3 lần thử "
                f"({last_edge_err or 'không rõ lỗi'}) → fallback local sherpa_onnx/vieneu "
                "(giọng máy hơn)."
            )

    if clean_text and resolved_vieneu_dir is not None:
        vn_out = _try_vieneu_tts(
            clean_text, resolved_vieneu_dir, out_wav, profile=resolved_profile
        )
        if vn_out is not None:
            prof_pitch = float(resolved_profile.offline_pitch_semitones or 0.0) if resolved_profile is not None else 0.0
            total_pitch = prof_pitch + delta_pitch
            if abs(total_pitch) >= 0.05 or abs(delta_speed - 1.0) >= 0.02:
                apply_ffmpeg_pitch_cadence(
                    vn_out, vn_out, pitch_semitones=total_pitch, speed_rate=delta_speed
                )
            return vn_out, measure_duration_sec(vn_out), "vieneu_onnx"

    if sherpa_model_dir is not None and clean_text:
        sherpa_out = _try_sherpa_tts(
            clean_text,
            Path(sherpa_model_dir),
            out_wav,
            role=role,
            profile=resolved_profile,
        )
        if sherpa_out is not None:
            if has_incremental_delta:
                apply_ffmpeg_pitch_cadence(
                    sherpa_out,
                    sherpa_out,
                    pitch_semitones=delta_pitch,
                    speed_rate=delta_speed,
                )
            return sherpa_out, measure_duration_sec(sherpa_out), "sherpa_onnx"

    _synthesize_offline_cadence_wav(
        clean_text or "Cảnh phim",
        role,
        out_wav,
        profile=resolved_profile,
        pitch_semitones=delta_pitch,
        speed_rate=delta_speed,
    )
    return out_wav, measure_duration_sec(out_wav), "offline_cadence_wav"


def _build_voice_snapshot(
    char_id: str,
    timeline_tick: int,
    profile: VoiceProfile,
    age_stage: str,
    pitch_semitones: float,
    cadence_rate: float,
    *,
    quality_tags: list[str] | None = None,
    episode_num: int = 0,
    scene_id: str = "",
) -> Any:
    snap_cls = getattr(_mm_models, "VoiceStateSnapshot", None)
    tags = list(quality_tags or [profile.region, profile.age_group])
    if snap_cls is not None:
        try:
            return snap_cls(
                char_id=str(char_id),
                timeline_tick=int(timeline_tick),
                voice_profile_id=str(profile.profile_id),
                region=str(profile.region),
                age_stage=str(age_stage),
                pitch_semitones=float(pitch_semitones),
                cadence_rate=float(cadence_rate),
                voice_quality_tags=tags,
                episode_num=int(episode_num),
                scene_id=str(scene_id),
            )
        except Exception:
            pass
    return {
        "char_id": str(char_id),
        "timeline_tick": int(timeline_tick),
        "voice_profile_id": str(profile.profile_id),
        "region": str(profile.region),
        "age_stage": str(age_stage),
        "pitch_semitones": float(pitch_semitones),
        "cadence_rate": float(cadence_rate),
        "voice_quality_tags": tags,
        "episode_num": int(episode_num),
        "scene_id": str(scene_id),
    }


def _synthesize_ambient_foley_segment(
    foley_tag: str,
    duration_sec: float,
    *,
    sample_rate: int = 44100,
    seed: int = 42,
) -> np.ndarray:
    """Synthesize a gentle stereo ambient foley bed (hearth fire crackle or bamboo wind) for Silent Acting Beats."""
    dur = max(0.35, float(duration_sec or 2.8))
    n = max(64, int(round(dur * sample_rate)))
    rng = np.random.default_rng(int(seed) & 0xFFFFFFFF)
    t = np.arange(n, dtype=np.float64) / float(sample_rate)
    tag = str(foley_tag or "hearth_fire_soft").strip().lower()

    if "bamboo" in tag or "wind" in tag:
        white_l = rng.normal(0.0, 1.0, n)
        white_r = rng.normal(0.0, 1.0, n)
        k_air = np.ones(96, dtype=np.float64) / 96.0
        breeze_l = np.convolve(white_l, k_air, mode="same")
        breeze_r = np.convolve(white_r, k_air, mode="same")
        swell = 0.55 + 0.45 * np.sin(2.0 * np.pi * 0.28 * t + 0.4) * np.sin(2.0 * np.pi * 0.11 * t + 1.1)
        leaf_rustle = 0.22 * np.convolve(rng.normal(0.0, 1.0, n), np.array([1.0, -0.85]), mode="same")
        left = 0.048 * (breeze_l * swell + leaf_rustle * swell)
        right = 0.048 * (breeze_r * np.roll(swell, min(n - 1, 800)) + np.roll(leaf_rustle, 45) * swell)
    else:
        # Warm hearth fire bed + sparse soft wood-ember crackle pops
        ember_noise = np.convolve(rng.normal(0.0, 1.0, n), np.ones(180, dtype=np.float64) / 180.0, mode="same")
        ember_breath = 0.7 + 0.3 * np.sin(2.0 * np.pi * 0.42 * t)
        crackle = np.zeros(n, dtype=np.float64)
        n_pops = max(2, int(round(dur * 3.8)))
        pop_positions = rng.integers(int(0.05 * n), max(int(0.06 * n) + 1, int(0.95 * n)), size=n_pops)
        pop_len = min(n // 4, int(0.028 * sample_rate))
        if pop_len > 8:
            pt = np.arange(pop_len, dtype=np.float64) / float(sample_rate)
            for pos in pop_positions:
                amp = float(rng.uniform(0.035, 0.095))
                burst = amp * np.exp(-135.0 * pt) * rng.normal(0.0, 1.0, pop_len)
                end_i = min(n, int(pos) + pop_len)
                crackle[int(pos) : end_i] += burst[: end_i - int(pos)]
        left = 0.042 * ember_noise * ember_breath + crackle
        right = 0.042 * np.roll(ember_noise, 64) * ember_breath + 0.88 * np.roll(crackle, 24)

    fade_n = min(int(0.06 * sample_rate), n // 4)
    if fade_n > 0:
        ramp = np.linspace(0.0, 1.0, fade_n)
        left[:fade_n] *= ramp
        right[:fade_n] *= ramp
        left[-fade_n:] *= ramp[::-1]
        right[-fade_n:] *= ramp[::-1]

    out = np.column_stack([left, right]).astype(np.float32)
    return np.clip(out, -0.35, 0.35)


def synthesize_scene_dialogue_turns(
    scene: Any,
    out_audio: Path | str,
    *,
    config: Any = None,
    bible: Any = None,
    memory: Any = None,
    episode_plan: Any = None,
    allow_network_tts: bool = True,
    sherpa_model_dir: Path | None = None,
    vieneu_model_dir: Path | None = None,
    tts_timeout_sec: float = 18.0,
    notices_out: list[str] | None = None,
) -> tuple[Path, float, str, list[dict[str, Any]]]:
    """Synthesize multi-turn scene dialogue sequentially with character/age resolution and crossfade."""
    target = Path(out_audio).resolve()
    target.parent.mkdir(parents=True, exist_ok=True)
    out_wav = target.with_suffix(".wav")

    fb_tick = getattr(scene, "flashback_target_tick", None)
    if fb_tick is not None:
        eff_tick = int(fb_tick)
    else:
        ep_tick = int(getattr(episode_plan, "timeline_tick", 0) or 0) if episode_plan is not None else 0
        eff_tick = int(getattr(scene, "timeline_tick", 0) or ep_tick or 0)

    ep_num = int(getattr(episode_plan, "episode_num", 0) or 0) if episode_plan is not None else 0
    scene_id = str(getattr(scene, "scene_id", "") or "")
    default_region = (
        str(getattr(config, "default_voice_region", VoiceRegion.BAC.value) or VoiceRegion.BAC.value)
        .strip()
        .lower()
    )

    raw_turns = list(getattr(scene, "dialogue_turns", None) or [])
    raw_beats = list(getattr(scene, "acting_beats", None) or [])
    speaking_turns = [
        t
        for t in raw_turns
        if bool(getattr(t, "speaking_in_reality", True))
        and str(getattr(t, "text", "") or "").strip()
    ]

    if not speaking_turns and not raw_beats:
        nar_text = str(getattr(scene, "narration_text", "") or "").strip()
        if raw_turns and not nar_text:
            # Pure silent / non-physical spirit scene -> gentle room tone matching target duration
            sr = 44100
            target_sec = max(1.5, float(getattr(scene, "target_duration_sec", 2.5) or 2.5))
            empty_buf = np.zeros((0, 2), dtype=np.float32)
            room = _insert_natural_breath_pauses(
                empty_buf,
                sample_rate=sr,
                pause_ms=min(600, int(round(target_sec * 100.0))),
                seed=_seed_from_key(f"{scene_id}::silent"),
            )
            reps = max(1, int(np.ceil((target_sec * sr) / max(1, room.shape[0]))))
            tiled = np.tile(room, (reps, 1))[: int(round(target_sec * sr))]
            _write_pcm16_stereo_wav(out_wav, tiled[:, 0], tiled[:, 1], sample_rate=sr)
            return out_wav, measure_duration_sec(out_wav), "silent_spirit_roomtone", []

        role = str(getattr(scene, "speaker_role", VoiceRole.NARRATOR.value) or VoiceRole.NARRATOR.value)
        actual_p, dur, backend = synthesize_scene_voice(
            nar_text or "Cảnh phim",
            role,
            out_audio,
            allow_network_tts=allow_network_tts,
            sherpa_model_dir=sherpa_model_dir,
            tts_timeout_sec=tts_timeout_sec,
            region=default_region,
            vieneu_model_dir=vieneu_model_dir,
            notices_out=notices_out,
        )
        return actual_p, dur, backend, []

    sr = 44100
    xfade_n = int(round(0.015 * sr))  # 15ms crossfade
    combined: np.ndarray | None = None
    turn_timings: list[dict[str, Any]] = []
    backends_seen: list[str] = []

    is_flashback = bool(
        getattr(scene, "is_flashback", False)
        or (episode_plan is not None and getattr(episode_plan, "is_flashback", False))
        or fb_tick is not None
    )

    persisted_voices = getattr(scene, "persisted_voice_states", None)
    persisted_ages = getattr(scene, "persisted_age_stages", None)

    tmp_dir = Path(tempfile.mkdtemp(prefix=".mm_turns_"))
    try:
        # Build execution sequence: either interleaved ActingBeats (dialogue + silent_acting) or legacy speaking_turns
        exec_items: list[tuple[str, Any, Any]] = []
        if raw_beats:
            turn_lookup: dict[int, Any] = {}
            for fallback_i, st in enumerate(speaking_turns):
                t_key = int(
                    getattr(st, "turn_index", fallback_i)
                    if getattr(st, "turn_index", None) is not None
                    else fallback_i
                )
                turn_lookup[t_key] = st
            used_turn_keys: set[int] = set()
            for beat in raw_beats:
                b_kind = str(
                    getattr(beat, "beat_kind", beat.get("beat_kind", "dialogue") if isinstance(beat, dict) else "dialogue")
                    or "dialogue"
                ).strip().lower()
                b_tidx = (
                    beat.get("turn_index", beat.get("dialogue_turn_index"))
                    if isinstance(beat, dict)
                    else (
                        getattr(beat, "turn_index", None)
                        if getattr(beat, "turn_index", None) is not None
                        else getattr(beat, "dialogue_turn_index", None)
                    )
                )
                if b_kind == "silent_acting" or b_tidx is None:
                    exec_items.append(("silent_acting", None, beat))
                else:
                    tk = int(b_tidx)
                    if tk in turn_lookup:
                        used_turn_keys.add(tk)
                        exec_items.append(("dialogue", turn_lookup[tk], beat))
            for tk, st in turn_lookup.items():
                if tk not in used_turn_keys:
                    exec_items.append(("dialogue", st, None))
        else:
            for st in speaking_turns:
                exec_items.append(("dialogue", st, None))

        for idx, (item_kind, turn, beat_obj) in enumerate(exec_items):
            def _battr(name: str, default: Any = "") -> Any:
                if beat_obj is None:
                    return default
                if isinstance(beat_obj, dict):
                    return beat_obj.get(name, default)
                return getattr(beat_obj, name, default)

            if item_kind == "silent_acting":
                b_id = str(_battr("beat_id", f"beat_{idx + 1:02d}") or f"beat_{idx + 1:02d}")
                b_dur = max(0.6, float(_battr("duration_sec", 2.8) or 2.8))
                raw_cues = _battr("sfx_cues", None) or []
                first_cue = str(raw_cues[0] if isinstance(raw_cues, (list, tuple)) and raw_cues else "")
                b_foley = str(_battr("foley_tag", "") or first_cue or "hearth_fire_soft")
                b_setup = str(_battr("setup_id", "") or "")
                b_actor = str(_battr("speaker_id", "") or _battr("actor_id", "") or "")
                b_listener = str(_battr("listener_id", "") or "")
                b_delta = str(_battr("action_delta_en", "") or "")

                # V5.3 Clean Sidechain Fix: keep the dialogue/voice stem free of loud foley bursts
                # (use ultra-quiet pink room tone rms ~ -48 dBFS << threshold=0.03) so sidechaincompress
                # NEVER pumps BGM during silent acting beats; timed foley & Veo ambience mix on separate stems!
                n_sil = max(64, int(round(b_dur * sr)))
                rng_sil = np.random.default_rng(_seed_from_key(f"{scene_id}::{b_id}::roomtone") & 0xFFFFFFFF)
                k_pink = np.ones(64, dtype=np.float64) / 64.0
                room_l = 0.0032 * np.convolve(rng_sil.normal(0.0, 1.0, n_sil), k_pink, mode="same")
                room_r = 0.0032 * np.convolve(rng_sil.normal(0.0, 1.0, n_sil), k_pink, mode="same")
                seg = np.column_stack([room_l, room_r]).astype(np.float32)
                if "ambient_foley" not in backends_seen:
                    backends_seen.append("ambient_foley")
                cursor_samples = 0 if combined is None else int(combined.shape[0])
                overlap = min(xfade_n, seg.shape[0] // 3, cursor_samples // 3) if combined is not None else 0
                start_sec = max(0.0, float(cursor_samples - overlap) / float(sr))
                end_sec = start_sec + (float(seg.shape[0]) / float(sr))
                if combined is None:
                    combined = seg
                elif overlap > 0:
                    fade_out = np.linspace(1.0, 0.0, overlap, dtype=np.float32)[:, None]
                    fade_in = np.linspace(0.0, 1.0, overlap, dtype=np.float32)[:, None]
                    blended = combined[-overlap:] * fade_out + seg[:overlap] * fade_in
                    combined = np.concatenate([combined[:-overlap], blended, seg[overlap:]], axis=0)
                else:
                    combined = np.concatenate([combined, seg], axis=0)

                b_bidx = int(_battr("beat_index", idx) if _battr("beat_index", None) is not None else idx)
                turn_timings.append(
                    {
                        "beat_kind": "silent_acting",
                        "beat_id": b_id,
                        "beat_index": b_bidx,
                        "setup_id": b_setup,
                        "turn_index": None,
                        "speaker_id": "",
                        "actor_id": b_actor,
                        "listener_id": b_listener,
                        "action_delta_en": b_delta,
                        "foley_tag": b_foley,
                        "start_sec": round(start_sec, 4),
                        "end_sec": round(end_sec, 4),
                        "backend": "ambient_foley",
                    }
                )
                continue

            speaker_id = str(getattr(turn, "speaker_id", "") or "").strip() or "narrator"
            speaker_role = str(
                getattr(turn, "speaker_role", VoiceRole.NARRATOR.value) or VoiceRole.NARRATOR.value
            )
            turn_idx = int(getattr(turn, "turn_index", idx) if getattr(turn, "turn_index", None) is not None else idx)
            emotion_tag = str(getattr(turn, "emotion_tag", "neutral") or "neutral")
            pause_ms = int(getattr(turn, "pause_after_ms", 200) or 0)
            turn_text = _format_vietnamese_prosody_text(str(getattr(turn, "text", "") or ""))

            prof, pitch_delta, speed_mult, age_stage = resolve_character_voice_at_tick(
                speaker_id, eff_tick, bible=bible, config=config
            )
            explicit_turn_pid = str(getattr(turn, "voice_profile_id", "") or "").strip()
            if explicit_turn_pid:
                explicit_prof = _lookup_catalog_profile(explicit_turn_pid)
                if explicit_prof is not None:
                    prof = explicit_prof

            slice_path = tmp_dir / f"turn_{idx:03d}_{speaker_id}.mp3"

            def _synth_turn(dst: Path) -> tuple[Path, float, str]:
                return synthesize_scene_voice(
                    turn_text,
                    speaker_role,
                    dst,
                    allow_network_tts=allow_network_tts,
                    sherpa_model_dir=sherpa_model_dir,
                    tts_timeout_sec=tts_timeout_sec,
                    voice_profile=prof,
                    region=prof.region or default_region,
                    vieneu_model_dir=vieneu_model_dir,
                    notices_out=notices_out,
                    pitch_semitones=pitch_delta,
                    speed_rate=speed_mult,
                )

            if allow_network_tts:
                # V5.4: giữ nhịp giữa các turn — edge-tts hay throttle (401/NoAudioReceived)
                # khi bắn liên tục quá nhanh.
                time.sleep(1.2)
            actual_slice, _slice_dur, backend = _synth_turn(slice_path)
            # V5.4: edge-tts chập chờn (NoAudioReceived/TimeoutError) — nếu rớt về giọng máy
            # cục bộ (sherpa/offline) thì thử lại tối đa 4 vòng với backoff tăng dần.
            # VieNeu cục bộ là giọng neural hợp lệ nên KHÔNG retry.
            _retry_round = 0
            _retry_waits = (3.0, 6.0, 10.0, 15.0)
            while (
                allow_network_tts
                and backend in {"sherpa_onnx", "offline_cadence_wav"}
                and _retry_round < len(_retry_waits)
            ):
                time.sleep(_retry_waits[_retry_round])
                _retry_round += 1
                actual_slice, _slice_dur, backend = _synth_turn(slice_path)
            if backend not in backends_seen:
                backends_seen.append(backend)

            seg, _ = _decode_audio_to_stereo_f32(actual_slice, target_sr=sr)
            seg = _apply_age_timbre_dsp(
                seg,
                sample_rate=sr,
                age_group=age_stage or prof.age_group,
                emotion_tag=emotion_tag,
            )

            cursor_samples = 0 if combined is None else int(combined.shape[0])
            overlap = min(xfade_n, seg.shape[0] // 3, cursor_samples // 3) if combined is not None else 0
            start_sec = max(0.0, float(cursor_samples - overlap) / float(sr))
            end_sec = start_sec + (float(seg.shape[0]) / float(sr))

            if combined is None:
                combined = seg
            elif overlap > 0:
                fade_out = np.linspace(1.0, 0.0, overlap, dtype=np.float32)[:, None]
                fade_in = np.linspace(0.0, 1.0, overlap, dtype=np.float32)[:, None]
                blended = combined[-overlap:] * fade_out + seg[:overlap] * fade_in
                combined = np.concatenate([combined[:-overlap], blended, seg[overlap:]], axis=0)
            else:
                combined = np.concatenate([combined, seg], axis=0)

            next_is_silent_beat = (
                idx + 1 < len(exec_items) and exec_items[idx + 1][0] == "silent_acting"
            )
            if idx < len(exec_items) - 1 and pause_ms > 0 and not next_is_silent_beat:
                clamped_pause = max(140, min(480, pause_ms))
                combined = _insert_natural_breath_pauses(
                    combined,
                    sample_rate=sr,
                    pause_ms=clamped_pause,
                    seed=_seed_from_key(f"{scene_id}::{turn_idx}::{speaker_id}"),
                    trailing=True,
                )
                end_sec = float(combined.shape[0]) / float(sr)

            eff_pitch = float(prof.offline_pitch_semitones) + float(pitch_delta)
            eff_rate = float(prof.offline_speed) * float(speed_mult)
            eff_region = prof.region or default_region
            eff_stage = str(age_stage or prof.age_group or "")
            quality_tags = [eff_region, prof.age_group, emotion_tag]

            timing_rec: dict[str, Any] = {
                "beat_kind": "dialogue",
                "turn_index": turn_idx,
                "speaker_id": speaker_id,
                "start_sec": round(start_sec, 4),
                "end_sec": round(end_sec, 4),
                "voice_profile_id": prof.profile_id,
                "backend": backend,
                "region": eff_region,
                "age_stage": eff_stage,
                "pitch_semitones": round(float(eff_pitch), 4),
                "cadence_rate": round(float(eff_rate), 4),
                "voice_quality_tags": list(quality_tags),
            }
            if beat_obj is not None:
                timing_rec["beat_id"] = str(_battr("beat_id", "") or "")
                timing_rec["beat_index"] = int(
                    _battr("beat_index", idx) if _battr("beat_index", None) is not None else idx
                )
                timing_rec["setup_id"] = str(_battr("setup_id", "") or "")
                timing_rec["actor_id"] = str(_battr("actor_id", speaker_id) or speaker_id)
                timing_rec["listener_id"] = str(_battr("listener_id", "") or "")
                timing_rec["action_delta_en"] = str(_battr("action_delta_en", "") or "")
            turn_timings.append(timing_rec)

            snap = _build_voice_snapshot(
                speaker_id,
                eff_tick,
                prof,
                eff_stage,
                eff_pitch,
                eff_rate,
                quality_tags=list(quality_tags),
                episode_num=ep_num,
                scene_id=scene_id,
            )
            if isinstance(persisted_voices, dict):
                persisted_voices[speaker_id] = snap
            if isinstance(persisted_ages, dict):
                persisted_ages[speaker_id] = str(age_stage)

            if memory is not None and not is_flashback:
                mem_vs = getattr(memory, "voice_states", None)
                if isinstance(mem_vs, dict):
                    mem_vs[speaker_id] = snap
                mem_vh = getattr(memory, "voice_history", None)
                if isinstance(mem_vh, list):
                    dedup_key = (ep_num, scene_id, speaker_id, eff_tick)
                    kept = [
                        item
                        for item in mem_vh
                        if (
                            int(getattr(item, "episode_num", item.get("episode_num", 0) if isinstance(item, dict) else 0)),
                            str(getattr(item, "scene_id", item.get("scene_id", "") if isinstance(item, dict) else "")),
                            str(getattr(item, "char_id", item.get("char_id", "") if isinstance(item, dict) else "")),
                            int(getattr(item, "timeline_tick", item.get("timeline_tick", 0) if isinstance(item, dict) else 0)),
                        )
                        != dedup_key
                    ]
                    kept.append(snap)
                    mem_vh[:] = kept
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    assert combined is not None and combined.shape[0] > 0
    _write_pcm16_stereo_wav(out_wav, combined[:, 0], combined[:, 1], sample_rate=sr)
    measured = measure_duration_sec(out_wav)
    backend_summary = "+".join(backends_seen) if backends_seen else "offline_cadence_wav"
    return out_wav, measured, backend_summary, turn_timings


def _probe_has_audio_stream(media_path: Path) -> tuple[bool, float]:
    """Return (has_audio_stream, duration_sec) using ffprobe."""
    import json as _json

    proc = subprocess.run(
        [
            FFPROBE_BIN,
            "-v",
            "error",
            "-show_format",
            "-show_streams",
            "-of",
            "json",
            str(media_path),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=30,
    )
    if proc.returncode != 0:
        return False, 0.0
    try:
        payload = _json.loads(proc.stdout or "{}")
    except ValueError:
        return False, 0.0
    streams = payload.get("streams") or []
    fmt = payload.get("format") or {}
    a_stream = next(
        (s for s in streams if isinstance(s, dict) and s.get("codec_type") == "audio"),
        None,
    )
    if a_stream is None:
        return False, 0.0
    dur_raw = a_stream.get("duration") or fmt.get("duration") or 0.0
    try:
        dur = max(0.0, float(dur_raw))
    except (TypeError, ValueError):
        dur = 0.0
    return True, dur


def extract_raw_flow_audio(
    src_mp4: Path | str,
    out_audio: Path | str,
    *,
    target_duration_sec: float | None = None,
) -> Path | None:
    """Extract and normalize raw Google Flow audio stream (44100Hz stereo) without altering voiceover.

    Returns ``None`` cleanly if ``src_mp4`` does not exist or has no audio stream.
    """
    src = Path(src_mp4)
    if not src.is_file() or src.stat().st_size <= 0:
        return None
    has_audio, _dur = _probe_has_audio_stream(src)
    if not has_audio:
        return None

    dst = Path(out_audio).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    af_parts = [
        "aresample=44100",
        "aformat=sample_fmts=fltp:channel_layouts=stereo",
    ]
    if target_duration_sec is not None and float(target_duration_sec) > 0.0:
        dur_exact = max(0.05, float(target_duration_sec))
        af_parts.append(f"apad=whole_dur={dur_exact:.6f}")
        af_parts.append(f"atrim=0:{dur_exact:.6f}")
        af_parts.append("asetpts=PTS-STARTPTS")

    codec_args = (
        ["-c:a", "pcm_s16le"]
        if dst.suffix.lower() == ".wav"
        else ["-c:a", "aac", "-b:a", "192k"]
    )
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-nostdin",
        "-i",
        str(src),
        "-vn",
        "-map",
        "0:a:0",
        "-af",
        ",".join(af_parts),
        *codec_args,
        "-ar",
        "44100",
        "-ac",
        "2",
        str(dst),
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=90,
    )
    if proc.returncode != 0 or not dst.is_file() or dst.stat().st_size <= 44:
        _safe_unlink(dst)
        return None
    return dst


def concat_raw_flow_audio_tracks(
    shot_audio_entries: list[tuple[Path | str | None, float]],
    out_m4a: Path | str,
    *,
    threads: int = 4,
    include_if_all_silent: bool = False,
) -> Path | None:
    """Concatenate per-shot raw Flow audio tracks aligned 1:1 to exact shot durations.

    Silent shots (``None`` or missing path) receive ``anullsrc=r=44100:cl=stereo``
    and every shot is frame-locked with ``apad=whole_dur=<dur>,atrim=0:<dur>,asetpts=PTS-STARTPTS``.
    Returns ``None`` if ``shot_audio_entries`` is empty or no shot has raw audio (unless ``include_if_all_silent=True``).
    """
    if not shot_audio_entries:
        return None

    normalized_entries: list[tuple[Path | None, float]] = []
    has_any_audio = False
    for path_raw, dur_raw in shot_audio_entries:
        dur = max(0.05, float(dur_raw))
        p: Path | None = None
        if path_raw is not None and str(path_raw).strip():
            cand = Path(path_raw)
            if cand.is_file() and cand.stat().st_size > 44:
                p = cand.resolve()
                has_any_audio = True
        normalized_entries.append((p, dur))

    if not has_any_audio and not include_if_all_silent:
        return None

    dst = Path(out_m4a).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)

    ffmpeg_inputs: list[str] = []
    filter_lines: list[str] = []
    labels: list[str] = []

    for idx, (audio_path, dur_exact) in enumerate(normalized_entries):
        if audio_path is not None:
            ffmpeg_inputs.extend(["-i", str(audio_path)])
            filter_lines.append(
                f"[{idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"apad=whole_dur={dur_exact:.6f},atrim=0:{dur_exact:.6f},asetpts=PTS-STARTPTS[rf{idx}]"
            )
        else:
            ffmpeg_inputs.extend(
                [
                    "-f",
                    "lavfi",
                    "-t",
                    f"{dur_exact:.6f}",
                    "-i",
                    "anullsrc=r=44100:cl=stereo",
                ]
            )
            filter_lines.append(
                f"[{idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
                f"atrim=0:{dur_exact:.6f},asetpts=PTS-STARTPTS[rf{idx}]"
            )
        labels.append(f"[rf{idx}]")

    n_tracks = len(normalized_entries)
    total_dur = sum(d for _, d in normalized_entries)
    filter_lines.append(
        f"{''.join(labels)}concat=n={n_tracks}:v=0:a=1,"
        f"atrim=0:{total_dur:.6f},asetpts=PTS-STARTPTS[rfout]"
    )

    script_content = ";\n".join(filter_lines) + "\n"
    codec_args = (
        ["-c:a", "pcm_s16le"]
        if dst.suffix.lower() == ".wav"
        else ["-c:a", "aac", "-b:a", "192k"]
    )
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        newline="\n",
        dir=str(dst.parent),
        prefix=".rawflow_fc_",
        suffix=".txt",
        delete=False,
    ) as tf:
        script_path = Path(tf.name)
        tf.write(script_content)

    try:
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-threads",
            str(_clamp_threads(threads)),
            *ffmpeg_inputs,
            "-filter_complex_script",
            str(script_path),
            "-map",
            "[rfout]",
            *codec_args,
            "-ar",
            "44100",
            "-ac",
            "2",
            str(dst),
        ]
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"FFmpeg raw Flow audio concat failed (rc={proc.returncode}): {proc.stderr[-1200:]}"
            )
    finally:
        script_path.unlink(missing_ok=True)

    return dst


def build_voice_only_track(
    scene_entries: list[tuple[Path | str, float, float, Iterable[str]]],
    out_m4a: Path | str,
    *,
    threads: int = 4,
) -> Path:
    """Concatenate padded Vietnamese scene voiceovers (no BGM/SFX) aligned 1:1 to episode timeline."""
    if not scene_entries:
        raise ValueError("scene_entries must not be empty")

    dst = Path(out_m4a).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)

    voice_inputs: list[str] = []
    filter_lines: list[str] = []
    n_scenes = len(scene_entries)
    total_dur = 0.0

    for idx, entry in enumerate(scene_entries):
        voice_path = Path(entry[0]).resolve()
        if not voice_path.is_file():
            raise FileNotFoundError(f"Scene voice audio not found: {voice_path}")
        voice_dur = max(0.05, float(entry[1]))
        scene_dur_exact = max(0.05, float(entry[2]))
        total_dur += scene_dur_exact
        voice_inputs.extend(["-i", str(voice_path)])

        effective_voice = min(voice_dur, scene_dur_exact)
        fade_d = min(0.03, effective_voice / 3.0)
        fade_out_st = max(0.0, effective_voice - fade_d)
        filter_lines.append(
            f"[{idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"atrim=0:{effective_voice:.6f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={fade_d:.4f},"
            f"afade=t=out:st={fade_out_st:.4f}:d={fade_d:.4f},"
            f"apad=whole_dur={scene_dur_exact:.6f},atrim=0:{scene_dur_exact:.6f},asetpts=PTS-STARTPTS"
            f"[vo{idx}]"
        )

    labels = "".join(f"[vo{i}]" for i in range(n_scenes))
    filter_lines.append(
        f"{labels}concat=n={n_scenes}:v=0:a=1,atrim=0:{total_dur:.6f},asetpts=PTS-STARTPTS[voout]"
    )
    script_content = ";\n".join(filter_lines) + "\n"
    codec_args = (
        ["-c:a", "pcm_s16le"]
        if dst.suffix.lower() == ".wav"
        else ["-c:a", "aac", "-b:a", "192k"]
    )
    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        newline="\n",
        dir=str(dst.parent),
        prefix=".voiceonly_fc_",
        suffix=".txt",
        delete=False,
    ) as tf:
        script_path = Path(tf.name)
        tf.write(script_content)

    try:
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-threads",
            str(_clamp_threads(threads)),
            *voice_inputs,
            "-filter_complex_script",
            str(script_path),
            "-map",
            "[voout]",
            *codec_args,
            "-ar",
            "44100",
            "-ac",
            "2",
            str(dst),
        ]
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"FFmpeg voice-only track failed (rc={proc.returncode}): {proc.stderr[-1200:]}"
            )
    finally:
        script_path.unlink(missing_ok=True)

    return dst


def _karplus_strong_pluck(
    freq_hz: float,
    n_samples: int,
    sample_rate: int,
    *,
    damping: float = 0.994,
    brightness: float = 0.55,
    seed: int = 101,
) -> np.ndarray:
    """Synthesize a realistic plucked Vietnamese Đàn Tranh zither string via Karplus-Strong waveguide."""
    if n_samples <= 0:
        return np.zeros(0, dtype=np.float64)
    period = max(8, int(round(float(sample_rate) / max(45.0, float(freq_hz)))))
    rng = np.random.default_rng(int(seed) & 0xFFFFFFFF)
    burst = rng.uniform(-1.0, 1.0, period).astype(np.float64)
    burst = np.convolve(burst, np.array([0.22, 0.56, 0.22], dtype=np.float64), mode="same")
    buf = np.zeros(n_samples + period + 2, dtype=np.float64)
    buf[:period] = burst
    b0 = float(np.clip(brightness, 0.25, 0.85))
    b1 = 1.0 - b0
    idx = period
    while idx < n_samples:
        end_i = min(n_samples, idx + period)
        span = end_i - idx
        buf[idx:end_i] = damping * (
            b0 * buf[idx - period : idx - period + span]
            + b1 * buf[idx - period + 1 : idx - period + 1 + span]
        )
        idx = end_i
    t_loc = np.arange(n_samples, dtype=np.float64) / float(sample_rate)
    attack = np.minimum(1.0, t_loc / 0.008)
    return buf[:n_samples] * attack


def _bamboo_flute_phrase(
    notes_hz: list[tuple[float, float, float]],
    total_samples: int,
    sample_rate: int,
    *,
    seed: int = 202,
) -> np.ndarray:
    """Synthesize a lyrical Vietnamese Sáo Trúc (bamboo flute) / Đàn Bầu glide melody with breath & vibrato."""
    out = np.zeros(total_samples, dtype=np.float64)
    rng = np.random.default_rng(int(seed) & 0xFFFFFFFF)
    cursor = 0
    prev_f = notes_hz[0][0] if notes_hz else 293.66
    note_idx = 0
    while cursor < total_samples and notes_hz:
        f_target, dur_s, rest_s = notes_hz[note_idx % len(notes_hz)]
        note_idx += 1
        n_len = min(total_samples - cursor, max(64, int(round(dur_s * sample_rate))))
        if n_len > 64:
            lt = np.arange(n_len, dtype=np.float64) / float(sample_rate)
            dur_actual = float(n_len) / float(sample_rate)
            glide = prev_f + (f_target - prev_f) * (1.0 - np.exp(-lt / 0.045))
            vib_depth = 0.009 * np.clip((lt - 0.18) / 0.25, 0.0, 1.0)
            f_inst = glide * (1.0 + vib_depth * np.sin(2.0 * np.pi * 5.1 * lt))
            phase = 2.0 * np.pi * np.cumsum(f_inst) / float(sample_rate)
            air = 0.045 * np.convolve(rng.normal(0.0, 1.0, n_len), np.ones(28) / 28.0, mode="same")
            env = (
                np.minimum(1.0, lt / 0.09)
                * np.minimum(1.0, np.maximum(0.0, dur_actual - lt) / 0.14)
                * (0.88 + 0.12 * np.sin(2.0 * np.pi * 0.7 * lt))
            )
            tone = env * (
                0.62 * np.sin(phase)
                + 0.19 * np.sin(2.0 * phase + 0.3)
                + 0.14 * np.sin(3.0 * phase)
                + 0.04 * np.sin(4.0 * phase)
                + air * np.exp(-2.0 * lt)
            )
            out[cursor : cursor + n_len] += tone
            prev_f = f_target
        cursor += n_len + max(0, int(round(rest_s * sample_rate)))
    return out


def synthesize_procedural_bgm(
    mood: str,
    duration_sec: float,
    out_wav: Path | str,
    *,
    sample_rate: int = 44100,
) -> Path:
    """Synthesize acoustic Vietnamese folk / cinematic BGM WAV (Sáo Trúc, Đàn Tranh, Đàn Bầu — zero electronic beep loops)."""
    dst = Path(out_wav).resolve()
    dur = max(0.5, float(duration_sec))
    n = max(1, int(round(dur * sample_rate)))
    t = np.arange(n, dtype=np.float64) / float(sample_rate)

    mood_norm = str(mood or BgmMood.XIANXIA_EPIC.value).strip()
    if mood_norm not in {m.value for m in BgmMood}:
        mood_norm = BgmMood.XIANXIA_EPIC.value

    if mood_norm == BgmMood.ROMANTIC_SOFT.value:
        flute_score = [
            (293.66, 1.65, 0.25),
            (349.23, 1.15, 0.15),
            (392.00, 1.85, 0.35),
            (440.00, 1.50, 0.20),
            (392.00, 1.10, 0.15),
            (349.23, 1.40, 0.25),
            (261.63, 1.35, 0.20),
            (293.66, 2.20, 0.65),
            (440.00, 1.45, 0.20),
            (523.25, 1.75, 0.30),
            (440.00, 1.35, 0.20),
            (349.23, 1.95, 0.55),
        ]
        flute = _bamboo_flute_phrase(flute_score, n, sample_rate, seed=305)
        zither_notes = [293.66, 440.00, 349.23, 523.25, 392.00, 587.33, 440.00, 349.23]
        zither_gaps = [1.45, 1.15, 1.75, 1.30, 1.60, 1.90, 1.25, 2.10]
        zither_l = np.zeros(n, dtype=np.float64)
        zither_r = np.zeros(n, dtype=np.float64)
        pos = int(round(0.18 * sample_rate))
        z_i = 0
        while pos < n:
            fz = zither_notes[z_i % len(zither_notes)]
            gap_s = zither_gaps[z_i % len(zither_gaps)]
            plen = min(n - pos, int(round(2.4 * sample_rate)))
            plk = _karplus_strong_pluck(fz, plen, sample_rate, damping=0.995, brightness=0.52, seed=700 + z_i)
            pan = 0.35 + 0.30 * ((z_i % 3) / 2.0)
            zither_l[pos : pos + plen] += (1.0 - pan) * plk
            zither_r[pos : pos + plen] += pan * plk
            pos += max(1, int(round(gap_s * sample_rate)))
            z_i += 1
        warm_drone = 0.08 * np.sin(2.0 * np.pi * 146.83 * t) * (0.82 + 0.18 * np.sin(2.0 * np.pi * 0.12 * t))
        echo_shift = min(n - 1, int(round(0.11 * sample_rate)))
        flute_echo = np.zeros_like(flute)
        if echo_shift > 0:
            flute_echo[echo_shift:] = 0.24 * flute[:-echo_shift]
        left = warm_drone + 0.52 * flute + 0.44 * zither_l + 0.5 * flute_echo
        right = warm_drone + 0.46 * flute + 0.44 * zither_r + flute_echo

    elif mood_norm == BgmMood.XIANXIA_EPIC.value:
        flute_epic = [
            (293.66, 1.40, 0.20),
            (392.00, 1.20, 0.15),
            (440.00, 1.80, 0.30),
            (523.25, 1.50, 0.25),
            (587.33, 2.00, 0.40),
            (440.00, 1.40, 0.20),
            (392.00, 1.85, 0.45),
        ]
        flute = _bamboo_flute_phrase(flute_epic, n, sample_rate, seed=409)
        zither = np.zeros(n, dtype=np.float64)
        e_notes = [146.83, 220.00, 293.66, 349.23, 392.00, 440.00, 293.66, 220.00]
        pos = 0
        e_i = 0
        while pos < n:
            plen = min(n - pos, int(round(1.9 * sample_rate)))
            zither[pos : pos + plen] += _karplus_strong_pluck(
                e_notes[e_i % len(e_notes)], plen, sample_rate, damping=0.994, brightness=0.58, seed=900 + e_i
            )
            pos += max(1, int(round((0.95 + 0.25 * (e_i % 3)) * sample_rate)))
            e_i += 1
        drone = 0.14 * np.sin(2.0 * np.pi * 73.42 * t) + 0.09 * np.sin(2.0 * np.pi * 146.83 * t)
        left = drone + 0.46 * flute + 0.42 * zither
        right = drone + 0.50 * np.roll(flute, min(n - 1, 1200)) + 0.38 * zither

    elif mood_norm == BgmMood.BATTLE_INTENSE.value:
        beat_sec = 60.0 / 130.0
        beat_t = np.mod(t, beat_sec)
        kick_f = 55.0 + 75.0 * np.exp(-26.0 * beat_t)
        kick = 0.45 * np.exp(-9.0 * beat_t) * np.sin(2.0 * np.pi * kick_f * beat_t)
        ost_notes = np.array([110.0, 110.0, 130.81, 146.83, 164.81, 146.83, 130.81, 98.0])
        sub_sec = beat_sec * 0.5
        sub_idx = (t / sub_sec).astype(np.int64) % len(ost_notes)
        sub_t = np.mod(t, sub_sec)
        f_ost = ost_notes[sub_idx]
        ost_env = np.exp(-5.0 * sub_t) * np.minimum(1.0, sub_t / 0.01)
        ost = ost_env * (
            0.28 * np.sin(2.0 * np.pi * f_ost * t)
            + 0.16 * np.sin(2.0 * np.pi * (f_ost * 1.5) * t)
        )
        left = kick + ost * 0.95
        right = kick + ost * 1.05

    else:  # mystery_dark
        sub = (
            0.30 * np.sin(2.0 * np.pi * 49.0 * t)
            + 0.18 * np.sin(2.0 * np.pi * 50.3 * t)
            + 0.12 * np.sin(2.0 * np.pi * 73.42 * t)
        ) * (0.75 + 0.25 * np.sin(2.0 * np.pi * 0.15 * t))
        chime_sec = 2.5
        lt = np.mod(t, chime_sec)
        chime_notes = np.array([311.13, 277.18, 246.94, 369.99])
        idx = (t / chime_sec).astype(np.int64) % len(chime_notes)
        fc = chime_notes[idx]
        chime_env = np.exp(-1.9 * lt) * np.minimum(1.0, lt / 0.02)
        chime = 0.16 * chime_env * (
            np.sin(2.0 * np.pi * fc * t) + 0.45 * np.sin(2.0 * np.pi * (fc * 2.756) * t)
        )
        left = sub + chime * 0.8
        right = sub + chime * 1.2

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-8)
    gain = 0.28 / peak
    left *= gain
    right *= gain

    fade_n = min(int(0.5 * sample_rate), n // 3)
    if fade_n > 0:
        ramp = np.linspace(0.0, 1.0, fade_n)
        left[:fade_n] *= ramp
        right[:fade_n] *= ramp
        left[-fade_n:] *= ramp[::-1]
        right[-fade_n:] *= ramp[::-1]

    return _write_pcm16_stereo_wav(dst, left, right, sample_rate=sample_rate)


def synthesize_procedural_sfx(
    sfx_tag: str,
    out_wav: Path | str,
    *,
    sample_rate: int = 44100,
) -> Path:
    """Synthesize deterministic procedural stereo SFX WAV for scene accent cues."""
    dst = Path(out_wav).resolve()
    tag = str(sfx_tag or "aura_burst").strip().lower()
    rng = np.random.default_rng(_seed_from_key(f"sfx::{tag}"))

    if tag == SfxTag.THUNDER.value:
        dur = 2.2
        n = int(round(dur * sample_rate))
        t = np.arange(n, dtype=np.float64) / float(sample_rate)
        noise = rng.normal(0.0, 1.0, n)
        kernel = np.ones(140, dtype=np.float64) / 140.0
        rumble = np.convolve(noise, kernel, mode="same")
        crack = np.exp(-28.0 * t) * rng.normal(0.0, 0.8, n)
        env = np.exp(-1.65 * t) * (1.0 + 0.35 * np.sin(2.0 * np.pi * 3.8 * t))
        mono = 2.4 * rumble * env + 0.45 * crack
        left = mono
        right = np.roll(mono, int(0.008 * sample_rate))

    elif tag == SfxTag.SWORD_SLASH.value:
        dur = 0.65
        n = int(round(dur * sample_rate))
        t = np.arange(n, dtype=np.float64) / float(sample_rate)
        freq = 2600.0 * np.exp(-7.5 * t) + 360.0
        phase = 2.0 * np.pi * np.cumsum(freq) / float(sample_rate)
        metal = np.exp(-7.0 * t) * (0.65 * np.sin(phase) + 0.35 * np.sin(2.3 * phase))
        whoosh_env = np.exp(-14.0 * (t - 0.12) ** 2)
        air = whoosh_env * np.convolve(rng.normal(0.0, 0.4, n), np.ones(18) / 18.0, mode="same")
        left = metal + air
        right = metal * 0.92 + np.roll(air, 60)

    elif tag == SfxTag.AURA_BURST.value:
        dur = 1.25
        n = int(round(dur * sample_rate))
        t = np.arange(n, dtype=np.float64) / float(sample_rate)
        freq = 110.0 + 340.0 * (1.0 - np.exp(-3.5 * t))
        phase = 2.0 * np.pi * np.cumsum(freq) / float(sample_rate)
        env = np.minimum(1.0, t / 0.08) * np.exp(-2.2 * np.maximum(0.0, t - 0.12))
        body = env * (
            0.55 * np.sin(phase)
            + 0.30 * np.sin(1.5 * phase)
            + 0.18 * np.sin(3.0 * phase)
        )
        shimmer = env * 0.18 * np.convolve(rng.normal(0.0, 1.0, n), np.ones(12) / 12.0, mode="same")
        left = body + shimmer
        right = body - shimmer * 0.7

    elif tag == SfxTag.WAR_DRUM.value:
        dur = 1.05
        n = int(round(dur * sample_rate))
        t = np.arange(n, dtype=np.float64) / float(sample_rate)
        freq = 46.0 + 105.0 * np.exp(-18.0 * t)
        phase = 2.0 * np.pi * np.cumsum(freq) / float(sample_rate)
        env = np.minimum(1.0, t / 0.008) * np.exp(-3.8 * t)
        hit = env * (0.85 * np.sin(phase) + 0.25 * np.sin(2.0 * phase))
        snap = np.exp(-55.0 * t) * rng.normal(0.0, 0.35, n)
        left = hit + snap
        right = hit + snap

    elif tag in {"water_splash", "hand_wash_water"}:
        dur = 1.9
        n = int(round(dur * sample_rate))
        t = np.arange(n, dtype=np.float64) / float(sample_rate)
        pour_env = np.minimum(1.0, t / 0.12) * np.exp(-1.8 * np.maximum(0.0, t - 0.35))
        stream = pour_env * np.convolve(rng.normal(0.0, 0.35, n), np.array([0.3, -0.5, 0.3]), mode="same")
        droplets = np.zeros(n, dtype=np.float64)
        for d_pos in rng.integers(int(0.08 * n), int(0.88 * n), size=14):
            d_len = min(n - int(d_pos), int(0.035 * sample_rate))
            if d_len > 12:
                dt = np.arange(d_len, dtype=np.float64) / float(sample_rate)
                f_drop = float(rng.uniform(620.0, 1450.0)) * (1.0 + 0.45 * dt / 0.035)
                droplets[int(d_pos) : int(d_pos) + d_len] += (
                    float(rng.uniform(0.08, 0.22)) * np.exp(-95.0 * dt) * np.sin(2.0 * np.pi * f_drop * dt)
                )
        left = stream + droplets
        right = np.roll(stream, 28) + 0.9 * np.roll(droplets, 19)

    elif tag in {"rain_thatch_soft", "paddy_breeze_birds", SfxTag.HEARTH_FIRE_SOFT.value, SfxTag.BAMBOO_WIND.value}:
        mapped_tag = "bamboo_wind" if tag in {"paddy_breeze_birds", "rain_thatch_soft"} else tag
        seg_f = _synthesize_ambient_foley_segment(
            mapped_tag,
            3.2,
            sample_rate=sample_rate,
            seed=_seed_from_key(f"sfx_bed::{tag}"),
        )
        return _write_pcm16_stereo_wav(dst, seg_f[:, 0], seg_f[:, 1], sample_rate=sample_rate)

    else:  # bell_chime or fallback
        dur = 2.0
        n = int(round(dur * sample_rate))
        t = np.arange(n, dtype=np.float64) / float(sample_rate)
        f0 = 440.0 if tag == SfxTag.BELL_CHIME.value else 330.0
        partials = [1.0, 2.0, 2.756, 4.07]
        amps = [0.55, 0.28, 0.18, 0.10]
        decays = [1.6, 2.3, 3.0, 4.0]
        sig = np.zeros(n, dtype=np.float64)
        for mult, amp, dec in zip(partials, amps, decays):
            sig += amp * np.exp(-dec * t) * np.sin(2.0 * np.pi * (f0 * mult) * t)
        sig *= np.minimum(1.0, t / 0.01)
        left = sig
        right = sig * 0.96

    peak = max(float(np.max(np.abs(left))), float(np.max(np.abs(right))), 1e-8)
    gain = 0.72 / peak
    left *= gain
    right *= gain

    fade_n = min(int(0.02 * sample_rate), left.size // 4)
    if fade_n > 0:
        ramp = np.linspace(0.0, 1.0, fade_n)
        left[:fade_n] *= ramp
        right[:fade_n] *= ramp
        left[-fade_n:] *= ramp[::-1]
        right[-fade_n:] *= ramp[::-1]

    return _write_pcm16_stereo_wav(dst, left, right, sample_rate=sample_rate)


# A4 — chuẩn loudness phim (EBU R128): âm lượng phát sóng, không "to mà nén"
TARGET_INTEGRATED_LUFS = -23.0
TARGET_TRUE_PEAK_DB = -2.0
TARGET_LOUDNESS_RANGE = 7.0
LUFS_TOLERANCE = 1.0


def measure_loudness(audio_path: Path | str) -> dict[str, float]:
    """Đo loudness EBU R128 (pass 1 của loudnorm) — trả input_i / input_tp / input_lra / input_thresh."""
    p = Path(audio_path)
    if not p.is_file():
        raise FileNotFoundError(f"Audio not found for loudness measure: {p}")
    cmd = [
        FFMPEG_BIN,
        "-hide_banner",
        "-nostdin",
        "-i",
        str(p),
        "-map",
        "0:a:0",
        "-af",
        (
            f"loudnorm=I={TARGET_INTEGRATED_LUFS}:TP={TARGET_TRUE_PEAK_DB}:"
            f"LRA={TARGET_LOUDNESS_RANGE}:print_format=json"
        ),
        "-f",
        "null",
        "-",
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=300,
    )
    err = proc.stderr or ""
    start = err.rfind("{")
    end = err.rfind("}")
    if proc.returncode != 0 or start < 0 or end <= start:
        raise RuntimeError(
            f"Loudness measurement failed (rc={proc.returncode}): {err[-800:]}"
        )
    try:
        data = json.loads(err[start : end + 1])
    except json.JSONDecodeError as exc:
        raise RuntimeError(f"Loudness JSON parse failed: {err[start : end + 1][:400]}") from exc

    def _f(key: str) -> float:
        try:
            return float(str(data.get(key, "nan")).replace("-inf", "nan"))
        except (TypeError, ValueError):
            return float("nan")

    return {
        "input_i": _f("input_i"),
        "input_tp": _f("input_tp"),
        "input_lra": _f("input_lra"),
        "input_thresh": _f("input_thresh"),
        "target_offset": _f("target_offset"),
    }


def normalize_loudness(
    audio_path: Path | str,
    *,
    target_i: float = TARGET_INTEGRATED_LUFS,
    target_tp: float = TARGET_TRUE_PEAK_DB,
    target_lra: float = TARGET_LOUDNESS_RANGE,
    threads: int = 4,
) -> dict[str, float]:
    """A4 — hai pass loudnorm về đích −23 LUFS / TP −2 dBTP / LRA 7 (EBU R128).

    Pass 1 đo, pass 2 encode lại tại chỗ với tham số measured (linear khi có thể).
    Trả về đo trước + đo sau để gate/log kiểm chứng.
    """
    p = Path(audio_path)
    measured = measure_loudness(p)
    if not all(np.isfinite(v) for v in measured.values()):
        raise RuntimeError(f"Invalid loudness measurement: {measured}")

    codec_args = (
        ["-c:a", "pcm_s16le"]
        if p.suffix.lower() == ".wav"
        else ["-c:a", "aac", "-b:a", "192k"]
    )
    tmp_out = p.with_name(f".{p.stem}__loudnorm{p.suffix}")
    loudnorm_filter = (
        f"loudnorm=I={target_i}:TP={target_tp}:LRA={target_lra}:"
        f"measured_I={measured['input_i']:.6f}:"
        f"measured_TP={measured['input_tp']:.6f}:"
        f"measured_LRA={measured['input_lra']:.6f}:"
        f"measured_thresh={measured['input_thresh']:.6f}:"
        f"offset={measured['target_offset']:.6f}:"
        f"linear=true:print_format=summary"
    )
    cmd = [
        FFMPEG_BIN,
        "-y",
        "-hide_banner",
        "-nostdin",
        "-threads",
        str(max(1, int(threads or 4))),
        "-i",
        str(p),
        "-map",
        "0:a:0",
        "-af",
        loudnorm_filter,
        *codec_args,
        "-ar",
        "44100",
        "-ac",
        "2",
        str(tmp_out),
    ]
    proc = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        creationflags=_creationflags(),
        timeout=600,
    )
    if proc.returncode != 0 or not tmp_out.is_file() or tmp_out.stat().st_size <= 0:
        tmp_out.unlink(missing_ok=True)
        raise RuntimeError(
            f"Loudness normalization failed (rc={proc.returncode}): {proc.stderr[-1200:]}"
        )
    tmp_out.replace(p)
    after = measure_loudness(p)
    return {
        "before_i": measured["input_i"],
        "before_tp": measured["input_tp"],
        "before_lra": measured["input_lra"],
        "after_i": after["input_i"],
        "after_tp": after["input_tp"],
        "after_lra": after["input_lra"],
        "target_i": float(target_i),
    }


def check_audio_loudness(
    audio_path: Path | str,
    *,
    target_i: float = TARGET_INTEGRATED_LUFS,
    tolerance: float = LUFS_TOLERANCE,
    max_true_peak: float = TARGET_TRUE_PEAK_DB + 0.5,
) -> dict[str, Any]:
    """A5 gate — kiểm tra file âm thanh có đạt đích loudness không (không chặn khi đo lỗi)."""
    try:
        m = measure_loudness(audio_path)
    except Exception as exc:  # gate phải luôn trả về dict, không ném lỗi
        return {"ok": True, "status": "skipped", "detail": f"measure_failed:{exc}"}
    i_val = m["input_i"]
    tp_val = m["input_tp"]
    if not np.isfinite(i_val):
        return {"ok": True, "status": "skipped", "detail": "no_audio_stream"}
    try:
        dur = float(measure_duration_sec(str(audio_path)) or 0.0)
    except Exception:
        dur = 0.0
    if dur < 3.0:
        # Đo loudness trên clip <3s không đáng tin (loudnorm gating) — không chặn
        return {
            "ok": True,
            "status": "skipped",
            "integrated_lufs": round(i_val, 2),
            "detail": f"too_short ({dur:.2f}s < 3s) — bỏ qua gate",
        }
    ok = abs(i_val - target_i) <= tolerance and (
        not np.isfinite(tp_val) or tp_val <= max_true_peak
    )
    return {
        "ok": bool(ok),
        "status": "pass" if ok else "fail",
        "integrated_lufs": round(i_val, 2),
        "true_peak_db": round(tp_val, 2) if np.isfinite(tp_val) else None,
        "target_lufs": float(target_i),
        "detail": (
            f"I={i_val:.2f} LUFS (đích {target_i:.1f}±{tolerance}), "
            f"TP={tp_val:.2f} dBTP (tối đa {max_true_peak:.1f})"
        ),
    }


def build_episode_audio_mix(
    scene_entries: list[tuple[Path | str, float, float, Iterable[str]]],
    bgm_path: Path | str,
    out_m4a: Path | str,
    *,
    sfx_dir: Path | str,
    threads: int = 4,
    timed_sfx_events: list[tuple[str, int, float]] | None = None,
    ambient_bed_entries: list[tuple[Path | str, int, float]] | None = None,
    normalize: bool = True,
) -> Path:
    """4-Layer Walter Murch Episode Audio Mix: Clean Dialogue Sidechain + Veo Ambient Bed + Timed Foley + Acoustic Folk BGM.

    A4 — ``normalize=True`` (mặc định) chạy loudnorm 2 pass về −23 LUFS /
    TP −2 dBTP / LRA 7 ngay sau khi mix xong.
    """
    if not scene_entries:
        raise ValueError("scene_entries must not be empty")

    dst = Path(out_m4a).resolve()
    dst.parent.mkdir(parents=True, exist_ok=True)
    sfx_root = Path(sfx_dir).resolve()
    sfx_root.mkdir(parents=True, exist_ok=True)

    bgm = Path(bgm_path).resolve()
    total_dur = sum(max(0.05, float(entry[2])) for entry in scene_entries)
    if not bgm.is_file():
        bgm = synthesize_procedural_bgm(BgmMood.XIANXIA_EPIC.value, max(2.0, total_dur), sfx_root / "_fallback_bgm.wav")

    voice_inputs: list[str] = []
    sfx_inputs: list[str] = []
    amb_inputs: list[str] = []
    filter_lines: list[str] = []

    n_scenes = len(scene_entries)
    cursor_sec = 0.0
    sfx_events: list[tuple[int, int, float]] = []  # (ev_idx, delay_ms, gain)
    sfx_cache: dict[str, Path] = {}
    use_explicit_timed_sfx = bool(timed_sfx_events)

    for idx, entry in enumerate(scene_entries):
        voice_path = Path(entry[0]).resolve()
        if not voice_path.is_file():
            raise FileNotFoundError(f"Scene voice audio not found: {voice_path}")
        voice_dur = max(0.05, float(entry[1]))
        scene_dur_exact = max(0.05, float(entry[2]))
        sfx_cues = list(entry[3] or [])

        voice_inputs.extend(["-i", str(voice_path)])

        effective_voice = min(voice_dur, scene_dur_exact)
        fade_d = min(0.03, effective_voice / 3.0)
        fade_out_st = max(0.0, effective_voice - fade_d)

        filter_lines.append(
            f"[{idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"atrim=0:{effective_voice:.6f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={fade_d:.4f},"
            f"afade=t=out:st={fade_out_st:.4f}:d={fade_d:.4f},"
            f"apad=whole_dur={scene_dur_exact:.6f},atrim=0:{scene_dur_exact:.6f},asetpts=PTS-STARTPTS"
            f"[v{idx}]"
        )

        if not use_explicit_timed_sfx:
            for cue_pos, tag_raw in enumerate(sfx_cues):
                tag = str(tag_raw or "").strip().lower()
                if not tag:
                    continue
                if tag not in sfx_cache:
                    sfx_wav = sfx_root / f"sfx_{tag}.wav"
                    if not sfx_wav.is_file():
                        synthesize_procedural_sfx(tag, sfx_wav)
                    sfx_cache[tag] = sfx_wav
                spread_offset_ms = int(round((cursor_sec + min(scene_dur_exact * 0.65, cue_pos * 2.4)) * 1000.0))
                sfx_events.append((len(sfx_events), spread_offset_ms, 0.45))
                sfx_inputs.extend(["-i", str(sfx_cache[tag])])

        cursor_sec += scene_dur_exact

    if use_explicit_timed_sfx:
        for tag_raw, delay_ms_raw, gain_raw in timed_sfx_events or []:
            tag = str(tag_raw or "").strip().lower()
            if not tag:
                continue
            if tag not in sfx_cache:
                sfx_wav = sfx_root / f"sfx_{tag}.wav"
                if not sfx_wav.is_file():
                    synthesize_procedural_sfx(tag, sfx_wav)
                sfx_cache[tag] = sfx_wav
            clamped_ms = max(0, min(int(round(total_dur * 1000.0)), int(delay_ms_raw)))
            sfx_events.append((len(sfx_events), clamped_ms, max(0.05, min(1.0, float(gain_raw or 0.45)))))
            sfx_inputs.extend(["-i", str(sfx_cache[tag])])

    amb_events: list[tuple[int, float]] = []
    for amb_path_raw, amb_delay_ms, amb_dur_sec in ambient_bed_entries or []:
        if not amb_path_raw:
            continue
        amb_p = Path(amb_path_raw)
        if not amb_p.is_file() or amb_p.stat().st_size <= 256:
            continue
        amb_inputs.extend(["-i", str(amb_p.resolve())])
        amb_events.append((max(0, int(amb_delay_ms)), max(0.2, float(amb_dur_sec))))

    ffmpeg_inputs: list[str] = [
        *voice_inputs,
        "-stream_loop",
        "-1",
        "-i",
        str(bgm),
        *sfx_inputs,
        *amb_inputs,
    ]
    bgm_idx = n_scenes
    sfx_base_idx = n_scenes + 1
    amb_base_idx = sfx_base_idx + len(sfx_events)

    voice_labels = "".join(f"[v{i}]" for i in range(n_scenes))
    filter_lines.append(
        f"{voice_labels}concat=n={n_scenes}:v=0:a=1,asetpts=PTS-STARTPTS,asplit=2[vsc][vmix]"
    )
    filter_lines.append(
        f"[{bgm_idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
        f"atrim=0:{total_dur:.6f},asetpts=PTS-STARTPTS,volume=0.22[bgm]"
    )
    filter_lines.append(
        "[bgm][vsc]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[duck]"
    )

    mix_labels = ["[vmix]", "[duck]"]
    for sfx_pos, (_ev_idx, delay_ms, gain_val) in enumerate(sfx_events):
        inp_idx = sfx_base_idx + sfx_pos
        delay_chain = f",adelay={delay_ms}|{delay_ms}" if delay_ms > 0 else ""
        filter_lines.append(
            f"[{inp_idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"volume={gain_val:.3f}{delay_chain}[sfx{sfx_pos}]"
        )
        mix_labels.append(f"[sfx{sfx_pos}]")

    for amb_pos, (amb_delay_ms, amb_dur) in enumerate(amb_events):
        inp_idx = amb_base_idx + amb_pos
        fade_a = min(0.12, amb_dur / 4.0)
        fade_a_out = max(0.0, amb_dur - fade_a)
        delay_chain = f",adelay={amb_delay_ms}|{amb_delay_ms}" if amb_delay_ms > 0 else ""
        filter_lines.append(
            f"[{inp_idx}:a]aresample=44100,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"highpass=f=90,lowpass=f=9500,atrim=0:{amb_dur:.6f},asetpts=PTS-STARTPTS,"
            f"afade=t=in:st=0:d={fade_a:.4f},afade=t=out:st={fade_a_out:.4f}:d={fade_a:.4f},"
            f"volume=0.26{delay_chain}[amb{amb_pos}]"
        )
        mix_labels.append(f"[amb{amb_pos}]")

    n_mix = len(mix_labels)
    filter_lines.append(
        f"{''.join(mix_labels)}amix=inputs={n_mix}:duration=first:normalize=0,"
        f"alimiter=limit=0.95:level=disabled,atrim=0:{total_dur:.6f},asetpts=PTS-STARTPTS[aout]"
    )

    script_content = ";\n".join(filter_lines) + "\n"
    codec_args = (
        ["-c:a", "pcm_s16le"]
        if dst.suffix.lower() == ".wav"
        else ["-c:a", "aac", "-b:a", "192k"]
    )

    with tempfile.NamedTemporaryFile(
        mode="w",
        encoding="utf-8",
        newline="\n",
        dir=str(dst.parent),
        prefix=".audio_fc_",
        suffix=".txt",
        delete=False,
    ) as tf:
        script_path = Path(tf.name)
        tf.write(script_content)

    try:
        cmd = [
            FFMPEG_BIN,
            "-y",
            "-hide_banner",
            "-nostdin",
            "-threads",
            str(_clamp_threads(threads)),
            *ffmpeg_inputs,
            "-filter_complex_script",
            str(script_path),
            "-map",
            "[aout]",
            *codec_args,
            "-ar",
            "44100",
            "-ac",
            "2",
            str(dst),
        ]
        proc = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=300,
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"FFmpeg audio mix failed (rc={proc.returncode}): {proc.stderr[-1200:]}"
            )
    finally:
        script_path.unlink(missing_ok=True)

    # A4 — đưa mix về chuẩn loudness phát sóng −23 LUFS / TP −2 dBTP / LRA 7
    if normalize:
        try:
            normalize_loudness(dst, threads=threads)
        except Exception:
            # Không chặn render vì loudness; gate check_audio_loudness sẽ báo lại ở QA
            pass

    return dst


def check_native_speech_energy(
    media_path: str | Path,
    min_mean_db: float = -32.0,
) -> dict[str, Any]:
    """A8 Native Speech Energy Gate: verify whether Flow/Veo video clip carries audible speech."""
    p = Path(media_path)
    if not p.is_file():
        return {
            "passed": False,
            "has_audio": False,
            "mean_db": None,
            "max_db": None,
            "threshold_db": float(min_mean_db),
            "reason": "file_missing",
        }
    proc = subprocess.run(
        [
            FFMPEG_BIN,
            "-hide_banner",
            "-nostdin",
            "-i",
            str(p),
            "-af",
            "volumedetect",
            "-f",
            "null",
            os.devnull,
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=30,
    )
    stderr = proc.stderr or ""
    mean_m = re.search(r"mean_volume:\s*(-?[\d.]+)\s*dB", stderr)
    max_m = re.search(r"max_volume:\s*(-?[\d.]+)\s*dB", stderr)
    if not mean_m:
        return {
            "passed": False,
            "has_audio": False,
            "mean_db": None,
            "max_db": float(max_m.group(1)) if max_m else None,
            "threshold_db": float(min_mean_db),
            "reason": "no_audio_stream",
        }
    mean_db = float(mean_m.group(1))
    max_db = float(max_m.group(1)) if max_m else mean_db
    passed = mean_db > float(min_mean_db)
    return {
        "passed": passed,
        "has_audio": True,
        "mean_db": round(mean_db, 2),
        "max_db": round(max_db, 2),
        "threshold_db": float(min_mean_db),
        "reason": "native_speech_detected" if passed else "below_speech_energy_threshold",
    }


def synthesize_gemini_flash_tts(
    text: str,
    out_path: str | Path,
    *,
    voice_name: str = "Kore",
    style_prompt: str = "",
    api_key: str = "",
    timeout_sec: int = 45,
) -> Path | None:
    """On-demand Gemini 2.5 Flash TTS adapter (returns None when offline or key missing)."""
    key = (api_key or os.environ.get("GEMINI_API_KEY") or "").strip()
    clean_text = (text or "").strip()
    if not key or not clean_text:
        return None
    import urllib.error
    import urllib.request

    full_prompt = f"{style_prompt.strip()}\n{clean_text}" if style_prompt.strip() else clean_text
    endpoint = (
        f"https://generativelanguage.googleapis.com/v1beta/models/"
        f"gemini-2.5-flash-preview-tts:generateContent?key={key}"
    )
    payload = {
        "contents": [{"parts": [{"text": full_prompt}]}],
        "generationConfig": {
            "responseModalities": ["AUDIO"],
            "speechConfig": {
                "voiceConfig": {
                    "prebuiltVoiceConfig": {"voiceName": voice_name}
                }
            },
        },
    }
    req = urllib.request.Request(
        endpoint,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout_sec) as resp:
            data = json.loads(resp.read().decode("utf-8", "replace"))
        parts = data["candidates"][0]["content"]["parts"]
        inline = next((pt.get("inlineData") for pt in parts if isinstance(pt, dict) and pt.get("inlineData")), None)
        if not inline or not inline.get("data"):
            return None
        raw_audio = base64.b64decode(inline["data"])
        dst = Path(out_path)
        dst.parent.mkdir(parents=True, exist_ok=True)
        mime = str(inline.get("mimeType") or "").lower()
        if "l16" in mime or "pcm" in mime:
            tmp_pcm = dst.with_suffix(".pcm")
            tmp_pcm.write_bytes(raw_audio)
            subprocess.run(
                [FFMPEG_BIN, "-y", "-f", "s16le", "-ar", "24000", "-ac", "1", "-i", str(tmp_pcm), str(dst)],
                capture_output=True,
                check=True,
            )
            tmp_pcm.unlink(missing_ok=True)
        else:
            tmp_in = dst.with_suffix(".raw_tts")
            tmp_in.write_bytes(raw_audio)
            if dst.suffix.lower() == ".wav":
                subprocess.run([FFMPEG_BIN, "-y", "-i", str(tmp_in), str(dst)], capture_output=True, check=True)
                tmp_in.unlink(missing_ok=True)
            else:
                tmp_in.replace(dst)
        return dst if dst.is_file() else None
    except Exception:
        return None


__all__ = [
    "CHARACTER_NPC_VOICE_CATALOG",
    "REGIONAL_VOICE_CATALOG",
    "ROLE_VOICE_CONFIG",
    "apply_ffmpeg_pitch_cadence",
    "build_episode_audio_mix",
    "build_voice_only_track",
    "check_audio_loudness",
    "check_native_speech_energy",
    "concat_raw_flow_audio_tracks",
    "extract_raw_flow_audio",
    "list_voice_profiles",
    "measure_loudness",
    "normalize_loudness",
    "resolve_character_voice_at_tick",
    "resolve_voice_profile",
    "synthesize_gemini_flash_tts",
    "synthesize_procedural_bgm",
    "synthesize_procedural_sfx",
    "synthesize_scene_dialogue_turns",
    "synthesize_scene_voice",
]
