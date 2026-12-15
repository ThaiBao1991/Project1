"""Story continuity, WorldBible/StoryMemory management, and 0-Quota/Hybrid storyboard engine."""

from __future__ import annotations

import inspect
import json
import math
import re
import shutil
import unicodedata
from pathlib import Path
from typing import TYPE_CHECKING, Any, Callable

from making_movie.models import (
    IDENTITY_ANCHOR_KEYS,
    VISUAL_DNA_KEYS,
    WORKFLOW_STAGES,
    ActingBeat,
    BgmMood,
    CharacterProfile,
    DialoguePromptMode,
    DialogueTurn,
    EpisodePlan,
    InjuryRecord,
    LocationEpoch,
    PhysicalStateConflictError,
    ProjectConfig,
    QuotaMode,
    SceneCastContinuityError,
    SceneCastPresence,
    SceneSpec,
    SceneStateSnapshot,
    SceneTier,
    SfxTag,
    StoryMemory,
    TransitionKind,
    VoiceAgeGroup,
    VoiceRegion,
    VoiceRole,
    VoiceStateSnapshot,
    WorldBible,
    atomic_write_json,
    episode_dir,
    project_dir,
    read_json,
    utc_now_iso,
)
from making_movie.presets import (
    BUILTIN_PRESETS,
    get_choreography_spec,
    get_preset,
    resolve_style_profile,
)
from making_movie.prompt_director import (
    resolve_spatial_blocking,
    separate_paired_concepts,
)

if TYPE_CHECKING:
    from mywork_shared import SmartAIRouter


_CHAPTER_RE = re.compile(r"^(?:Chương|Chapter|Hồi)\s+\d+.*$", re.M | re.I)

_SETTING_ROTATION_BY_GENRE: dict[str, list[str]] = {
    "xianxia_3d_cg": ["spirit_tree", "ancestral_hall", "grand_palace", "rainy_sword_night"],
    "romance_urban_25d": ["sunset_classroom", "sunlit_cafe", "urban_skyline", "spirit_tree"],
    "historical_heroic": ["grand_palace", "ancestral_hall", "rainy_sword_night", "spirit_tree"],
    "scifi_apocalypse": ["rainy_sword_night", "neon_alley_rain", "grand_palace", "urban_skyline"],
    "horror_spiritual": ["ancestral_hall", "rainy_sword_night", "detective_office", "spirit_tree"],
    "urban_modern": ["urban_skyline", "neon_alley_rain", "sunlit_cafe", "sunset_classroom"],
    "action_martial": ["neon_alley_rain", "rainy_sword_night", "urban_skyline", "ancestral_hall"],
    "western_magic": ["arcane_library", "magic_observatory", "grand_palace", "rainy_sword_night"],
    "mystery_detective": ["detective_office", "neon_alley_rain", "ancestral_hall", "urban_skyline"],
    "slice_of_life_healing": ["sunlit_cafe", "sunset_classroom", "urban_skyline", "spirit_tree"],
}

_DEFAULT_LOCATIONS: dict[str, str] = {
    "spirit_tree": (
        "Cổ thụ Linh Thụ phát quang lam ngọc giữa thung lũng sương mù Thanh Vân Sơn, "
        "linh khí hóa thành đốm sáng xoay quanh thân cây ngàn năm."
    ),
    "ancestral_hall": (
        "Tổ Đường Thanh Vân Môn trầm mặc với hai hàng cột gỗ lim tách biệt: cột trái chạm khắc riêng "
        "hình rồng phương Đông thân dài không cánh, cột phải chạm khắc riêng hình chim phượng hoàng có lông vũ tách biệt hoàn toàn, "
        "đèn lồng hổ phách hắt sáng qua làn khói hương nghi ngút."
    ),
    "grand_palace": (
        "Thanh Vân Đại Điện mái ngói lưu ly nhiều tầng lơ lửng trên biển mây cuồn cuộn, "
        "bậc thềm ngọc thạch rực ánh kim quang lúc rạng đông."
    ),
    "rainy_sword_night": (
        "Đỉnh Đoạn Kiếm trong đêm mưa bão sấm chớp, vách đá dựng đứng hướng về vực sâu "
        "với kiếm khí xanh tím xé rách màn mưa."
    ),
    "sunset_classroom": (
        "Phòng học tầng thượng ngập nắng hoàng hôn cam ấm, tia nắng xiên qua khung cửa sổ "
        "cùng bụi phấn và cánh hoa bay lơ lửng."
    ),
    "urban_skyline": (
        "Sân thượng cao ốc giữa trung tâm đô thị hiện đại lúc chạng vạng, ánh đèn neon phản chiếu "
        "trên mặt kính tòa nhà chọc trời và dòng xe phía xa."
    ),
    "neon_alley_rain": (
        "Con hẻm đô thị ướt mưa đêm với bảng hiệu neon rực sáng, vũng nước phản chiếu ánh đèn "
        "và hơi nước bốc lên từ mặt đường."
    ),
    "arcane_library": (
        "Thư viện ma pháp cổ đại mái vòm đá gothic cao vút, giá sách lơ lửng và vòng tròn "
        "cổ ngữ ánh vàng lam tỏa sáng trên sàn cẩm thạch."
    ),
    "magic_observatory": (
        "Đài thiên văn ma thuật trên đỉnh tháp đá, tinh bàn bằng đồng xoay chậm dưới bầu trời "
        "đầy tinh vân và luồng ma lực rực rỡ."
    ),
    "detective_office": (
        "Văn phòng thám tử ánh sáng tương phản mạnh, rèm sáo gỗ hắt bóng xiên lên bàn hồ sơ cũ, "
        "bản đồ ghim chỉ đỏ và tách cà phê bốc khói."
    ),
    "sunlit_cafe": (
        "Quán cà phê nhỏ tràn ngập nắng sớm miền quê, bàn gỗ ấm áp bên cửa sổ mở rộng "
        "hướng ra vườn hoa và làn gió nhẹ thanh bình."
    ),
}


def _default_xianxia_characters() -> dict[str, CharacterProfile]:
    return {
        "narrator": CharacterProfile(
            char_id="narrator",
            name="Narrator",
            voice_role=VoiceRole.NARRATOR.value,
            appearance_locked="Invisible omniscient storyteller voice guiding the camera across Thanh Vân Sơn",
            outfit_locked="None (off-screen narrator)",
            accent_color_hex="#cdd6f4",
            seed=1001,
            notes="Giọng dẫn chuyện sử thi trầm ấm, mạch lạc.",
        ),
        "lam_hao": CharacterProfile(
            char_id="lam_hao",
            name="Lâm Hạo",
            voice_role=VoiceRole.MALE_LEAD.value,
            appearance_locked=(
                "Young East Asian male cultivator, 19yo, sharp phoenix eyes, jet-black hair tied in a high topknot "
                "with silver hairpin, calm resolute jawline, glowing cyan spirit aura around right hand"
            ),
            outfit_locked=(
                "Deep teal and white Thanh Vân Sect martial robe with gold cloud embroidery, "
                "dark leather bracers, jade waist pendant, Thanh Vân ancient straight sword on back"
            ),
            accent_color_hex="#72efdd",
            seed=2025,
            notes="Đệ tử nội môn mang Thanh Vân Cổ Kiếm, tâm tính kiên định.",
            visual_dna_en={
                "age_gender": "19-year-old East Asian young male cultivator",
                "face": "sharp sculpted jawline, calm resolute heroic expression",
                "eyes_brows": "piercing phoenix eyes, sharp sword-shaped dark eyebrows",
                "hair_ornament": "long jet-black hair tied in a high topknot secured by an engraved silver hairpin",
                "costume_layers": "layered deep-teal and crisp white martial Daoist robes with gold cloud embroidery, dark leather bracers, jade waist pendant",
                "weapon_artifact": "ancient straight spirit sword with cyan-inlaid bronze hilt strapped across back",
                "aura_color": "luminous cyan-teal spirit qi aura swirling around hand",
            },
        ),
        "to_linh_nhi": CharacterProfile(
            char_id="to_linh_nhi",
            name="Tô Linh Nhi",
            voice_role=VoiceRole.FEMALE_LEAD.value,
            appearance_locked=(
                "Young East Asian female immortal prodigy, 18yo, luminous amber-gold eyes, "
                "long flowing dark hair with lotus jade ornaments, graceful yet fierce expression"
            ),
            outfit_locked=(
                "Flowing ice-white and pale-jade silk cultivator dress with silver phoenix sash, "
                "floating silk ribbons, twin spirit-jade daggers at waist"
            ),
            accent_color_hex="#f9e2af",
            seed=3042,
            notes="Thánh nữ Linh Tuyền phong, tinh thông hộ pháp kết giới.",
            visual_dna_en={
                "age_gender": "18-year-old East Asian young female immortal prodigy",
                "face": "delicate oval face, serene yet fiercely determined expression",
                "eyes_brows": "luminous amber-gold eyes, slender arched willow eyebrows",
                "hair_ornament": "long silky raven hair half-pinned with pale-jade lotus hairpin ornaments",
                "costume_layers": "flowing ice-white and pale-jade layered silk immortal gown with silver phoenix waist sash and floating silk ribbons",
                "weapon_artifact": "twin translucent spirit-jade daggers at waist",
                "aura_color": "warm pale-gold and jade protective barrier luminescence",
            },
        ),
        "huyen_co": CharacterProfile(
            char_id="huyen_co",
            name="Trưởng Lão Huyền Cơ",
            voice_role=VoiceRole.ELDER.value,
            appearance_locked=(
                "Venerable Daoist sect elder, 70yo, long silver-white beard and eyebrows, "
                "deep wise eyes reflecting starlight, serene commanding posture"
            ),
            outfit_locked=(
                "Midnight-indigo and gold star-charted Daoist grand robe, bronze whisk, "
                "floating jade seal talismans orbiting shoulders"
            ),
            accent_color_hex="#89b4fa",
            seed=4088,
            notes="Chưởng tọa Tàng Kinh Các, nắm giữ bí mật Vạn Kiếm Trận.",
            visual_dna_en={
                "age_gender": "70-year-old venerable East Asian male Daoist sect elder",
                "face": "weathered noble face with long flowing silver-white beard, serene commanding dignity",
                "eyes_brows": "deep wise starlit eyes beneath long silver-white Daoist eyebrows",
                "hair_ornament": "silver-white hair bound in an antique lotus crown",
                "costume_layers": "midnight-indigo and gold star-charted grand Daoist ceremonial robes with wide embroidered sleeves",
                "weapon_artifact": "bronze-handled horsetail Daoist whisk and orbiting glowing jade seal talismans",
                "aura_color": "celestial sapphire-blue and golden starlight aura",
            },
        ),
        "huyet_anh": CharacterProfile(
            char_id="huyet_anh",
            name="Ma Tôn Huyết Ảnh",
            voice_role=VoiceRole.VILLAIN.value,
            appearance_locked=(
                "Tall menacing demonic sovereign, pale angular face, glowing crimson eyes, "
                "long windswept obsidian hair, dark blood-lightning aura swirling around silhouette"
            ),
            outfit_locked=(
                "Obsidian-black spiky armor layered over tattered crimson cape, "
                "bronze skull pauldrons, cursed Blood-Demon greatsword wreathed in red flames"
            ),
            accent_color_hex="#f38ba8",
            seed=6660,
            notes="Chủ nhân Huyết Ma Tông, âm mưu phá hủy phong ấn Linh Thụ.",
            visual_dna_en={
                "age_gender": "tall imposing 32-year-old East Asian male demonic sovereign",
                "face": "pale angular cheekbones, arrogant menacing sneer",
                "eyes_brows": "glowing crimson-red eyes, sharp slanted dark eyebrows",
                "hair_ornament": "long windswept obsidian-black hair crowned by a jagged dark-iron circlet",
                "costume_layers": "obsidian spiky demonic plate armor layered over tattered blood-crimson war cloak and bronze skull pauldrons",
                "weapon_artifact": "cursed Blood-Demon greatsword wreathed in crimson flames",
                "aura_color": "swirling dark crimson blood-lightning and shadow mist aura",
            },
        ),
    }


def _default_genre_characters(genre_id: str) -> dict[str, CharacterProfile]:
    if genre_id == "xianxia_3d_cg":
        return _default_xianxia_characters()
    if genre_id == "romance_urban_25d":
        return {
            "narrator": CharacterProfile(
                char_id="narrator",
                name="Narrator",
                voice_role=VoiceRole.NARRATOR.value,
                appearance_locked="Gentle narrative perspective framing urban twilight scenes",
                outfit_locked="None (off-screen narrator)",
                accent_color_hex="#cdd6f4",
                seed=1101,
            ),
            "male_lead": CharacterProfile(
                char_id="male_lead",
                name="Minh Triết",
                voice_role=VoiceRole.MALE_LEAD.value,
                appearance_locked="Tall young architect, 24yo, warm brown eyes, neat dark hair, gentle smile",
                outfit_locked="Charcoal tailored blazer over white crisp shirt, silver wristwatch",
                accent_color_hex="#89b4fa",
                seed=2102,
                visual_dna_en={
                    "age_gender": "24-year-old tall East Asian young male architect",
                    "face": "clean refined features, warm gentle smile",
                    "eyes_brows": "warm espresso-brown eyes, neat natural eyebrows",
                    "hair_ornament": "neatly styled short dark hair catching golden sunset rim light",
                    "costume_layers": "charcoal tailored blazer layered over crisp white button-down shirt, slim silver wristwatch",
                    "weapon_artifact": "rolled architectural blueprint tube and leather portfolio",
                    "aura_color": "warm amber-gold sunset rim glow",
                },
            ),
            "female_lead": CharacterProfile(
                char_id="female_lead",
                name="An Nhiên",
                voice_role=VoiceRole.FEMALE_LEAD.value,
                appearance_locked="Young illustrator, 22yo, expressive eyes, chestnut wavy hair in soft sunlight",
                outfit_locked="Cream knit cardigan over pastel coral midi dress, canvas sketchbook bag",
                accent_color_hex="#ffb5a7",
                seed=3103,
                visual_dna_en={
                    "age_gender": "22-year-old East Asian young female illustrator",
                    "face": "soft luminous complexion, tender expressive smile",
                    "eyes_brows": "bright expressive hazel eyes, delicate natural brows",
                    "hair_ornament": "shoulder-length chestnut wavy hair with small pearl hairclip",
                    "costume_layers": "cozy cream knit cardigan layered over pastel coral midi dress, canvas shoulder strap",
                    "weapon_artifact": "leather-bound watercolor sketchbook and fine drawing pen",
                    "aura_color": "soft rose-peach cherry blossom bokeh glow",
                },
            ),
            "elder": CharacterProfile(
                char_id="elder",
                name="Thầy Khải",
                voice_role=VoiceRole.ELDER.value,
                appearance_locked="Distinguished art professor, 58yo, silver-rimmed glasses, calm expression",
                outfit_locked="Warm tweed jacket with dark turtleneck",
                accent_color_hex="#f9e2af",
                seed=4104,
                visual_dna_en={
                    "age_gender": "58-year-old distinguished East Asian male art professor",
                    "face": "composed scholarly face with gentle laugh lines",
                    "eyes_brows": "calm perceptive eyes behind thin silver-rimmed glasses",
                    "hair_ornament": "neatly combed salt-and-pepper hair",
                    "costume_layers": "warm brown tweed jacket layered over charcoal-black turtleneck sweater",
                    "weapon_artifact": "vintage fountain pen and brass pocket watch",
                    "aura_color": "soft warm ivory studio backlight",
                },
            ),
            "villain": CharacterProfile(
                char_id="villain",
                name="Trần Phong",
                voice_role=VoiceRole.VILLAIN.value,
                appearance_locked="Sharp-featured corporate rival, 28yo, cold calculating gaze",
                outfit_locked="Jet-black slim suit with crimson tie",
                accent_color_hex="#f38ba8",
                seed=5105,
                visual_dna_en={
                    "age_gender": "28-year-old sharp-featured East Asian male corporate rival",
                    "face": "angular sculpted features, cold calculating expression",
                    "eyes_brows": "piercing cool slate eyes, sharp sculpted eyebrows",
                    "hair_ornament": "slicked-back jet-black hair",
                    "costume_layers": "tailored jet-black slim-fit suit over dark silk shirt with deep crimson tie",
                    "weapon_artifact": "luxury obsidian-and-gold fountain pen and silver cufflinks",
                    "aura_color": "cool steel-blue and muted crimson rim shadow",
                },
            ),
        }
    chars = _default_xianxia_characters()
    if genre_id == "scifi_apocalypse":
        chars["lam_hao"].name = "Chỉ Huy Lâm Hạo"
        chars["lam_hao"].outfit_locked = "Tactical slate-blue exo-armor with cyan HUD visor and plasma blade"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "24-year-old East Asian male tactical mech commander",
                "hair_ornament": "short windswept jet-black hair with tactical neural comms earpiece",
                "costume_layers": "segmented tactical slate-blue exo-armor over dark compression undersuit with glowing cyan HUD collar",
                "weapon_artifact": "high-frequency cyan plasma energy blade",
                "aura_color": "electric cyan holographic shield luminescence",
            }
        )
        chars["to_linh_nhi"].name = "Kỹ Sư Tô Linh Nhi"
        chars["to_linh_nhi"].outfit_locked = "Reinforced white-teal bio-suit with holographic wrist console"
        chars["to_linh_nhi"].visual_dna_en.update(
            {
                "age_gender": "22-year-old East Asian female cybernetic field engineer",
                "hair_ornament": "high dark ponytail with glowing teal tech hair clasp",
                "costume_layers": "reinforced pearl-white and teal armored bio-suit with glowing holographic wrist console",
                "weapon_artifact": "compact rail-pulse sidearm and holographic scanner drone",
                "aura_color": "cool neon-teal holographic projection glow",
            }
        )
        chars["huyet_anh"].visual_dna_en.update(
            {
                "costume_layers": "black cyber-demonic exoskeleton armor with torn crimson reactive cloak",
                "weapon_artifact": "superheated crimson plasma cleaver",
                "aura_color": "crackling crimson-violet electromagnetic storm aura",
            }
        )
    elif genre_id == "horror_spiritual":
        chars["lam_hao"].name = "Đạo Sĩ Lâm Hạo"
        chars["lam_hao"].visual_dna_en.update(
            {
                "costume_layers": "weathered indigo-and-black exorcist Daoist trench robe with yellow paper talismans",
                "weapon_artifact": "ancient peachwood spirit sword and brass exorcism bell",
                "aura_color": "pale eerie blue lantern-light aura",
            }
        )
        chars["huyet_anh"].name = "Ác Linh Huyết Ảnh"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "age_gender": "spectral ancient male vengeful spirit entity",
                "costume_layers": "tattered funerary obsidian-and-crimson ceremonial shroud",
                "weapon_artifact": "cursed spectral iron chains and blood-stained blade",
                "aura_color": "chilling violet-crimson spectral fog",
            }
        )
    elif genre_id == "historical_heroic":
        chars["lam_hao"].name = "Tướng Quân Lâm Hạo"
        chars["lam_hao"].outfit_locked = "Gilded bronze scale armor with crimson war cloak and long dragon spear"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "26-year-old East Asian male vanguard general",
                "hair_ornament": "dark hair bound in gilded bronze warrior topknot crown",
                "costume_layers": "gilded bronze lamellar scale armor layered over crimson silk tunic and billowing battle cloak",
                "weapon_artifact": "long gilded dragon-head war spear",
                "aura_color": "fiery amber-gold battle ember glow",
            }
        )
        chars["huyet_anh"].name = "Tướng Địch Huyết Ảnh"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "costume_layers": "heavy blackened-iron general armor with dark crimson war mantle",
                "weapon_artifact": "heavy jagged iron halberd",
                "aura_color": "smoldering crimson-orange battlefield smoke glow",
            }
        )
    elif genre_id == "urban_modern":
        chars["lam_hao"].name = "Hoàng Minh"
        chars["lam_hao"].appearance_locked = "26yo sharp-minded urban creative director, warm amber eyes, tailored charcoal coat"
        chars["lam_hao"].outfit_locked = "Charcoal trench coat over crisp slate turtleneck, minimalist titanium watch"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "26-year-old East Asian male urban creative director",
                "hair_ornament": "cleanly styled dark side-parted hair",
                "costume_layers": "tailored charcoal trench coat over slate turtleneck and dark slacks",
                "weapon_artifact": "sleek aluminum tablet and metallic stylus",
                "aura_color": "warm amber city-twilight rim light",
            }
        )
        chars["to_linh_nhi"].name = "Khánh Vy"
        chars["to_linh_nhi"].appearance_locked = "24yo modern investigative journalist, lively dark eyes, shoulder-length bob hair"
        chars["to_linh_nhi"].outfit_locked = "Camel tailored blazer over ivory silk blouse, leather crossbody bag"
        chars["to_linh_nhi"].visual_dna_en.update(
            {
                "age_gender": "24-year-old East Asian female urban journalist",
                "hair_ornament": "sleek shoulder-length dark hair tucked behind ear",
                "costume_layers": "camel tailored blazer over ivory silk blouse and dark trousers",
                "weapon_artifact": "compact mirrorless press camera and leather notebook",
                "aura_color": "soft warm neon-peach urban reflection",
            }
        )
        chars["huyen_co"].name = "Ông Bảo"
        chars["huyen_co"].visual_dna_en.update(
            {
                "age_gender": "60-year-old seasoned East Asian senior mentor",
                "hair_ornament": "neatly trimmed silver-grey hair",
                "costume_layers": "classic navy wool overcoat over crisp collared shirt",
                "weapon_artifact": "vintage brass fountain pen and leather briefcase",
                "aura_color": "warm golden desk-lamp highlight",
            }
        )
        chars["huyet_anh"].name = "Trần Khang"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "age_gender": "33-year-old cold East Asian corporate antagonist",
                "hair_ornament": "slicked-back jet-black hair",
                "costume_layers": "sharp obsidian three-piece suit with crimson silk pocket square",
                "weapon_artifact": "encrypted obsidian smartphone and gold signet ring",
                "aura_color": "cold steel-blue neon rim shadow",
            }
        )
    elif genre_id == "action_martial":
        chars["lam_hao"].name = "Long Vũ"
        chars["lam_hao"].outfit_locked = "Sleeveless charcoal tactical martial jacket, wrapped forearms, dark cargo trousers"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "25-year-old athletic East Asian martial fighter",
                "hair_ornament": "short windswept dark hair with sweat-dampened bangs",
                "costume_layers": "fitted charcoal tactical martial jacket with rolled sleeves and wrapped knuckles",
                "weapon_artifact": "dual carbon-steel short tonfa batons",
                "aura_color": "high-contrast amber spark and kinetic rain mist",
            }
        )
        chars["to_linh_nhi"].name = "Bạch Liên"
        chars["to_linh_nhi"].visual_dna_en.update(
            {
                "age_gender": "23-year-old agile East Asian female martial specialist",
                "hair_ornament": "high braided dark ponytail",
                "costume_layers": "sleek crimson-and-black fitted combat vest and flexible tactical trousers",
                "weapon_artifact": "twin weighted combat daggers in thigh holsters",
                "aura_color": "sharp crimson-gold rim highlights",
            }
        )
        chars["huyen_co"].name = "Sư Phụ Trần"
        chars["huyen_co"].visual_dna_en.update(
            {
                "age_gender": "65-year-old weathered East Asian grandmaster",
                "costume_layers": "traditional indigo cotton kung-fu tunic with canvas sash",
                "weapon_artifact": "seasoned ironwood quarterstaff",
                "aura_color": "warm lantern dust glow",
            }
        )
        chars["huyet_anh"].name = "Hắc Lang"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "age_gender": "31-year-old scarred East Asian syndicate enforcer",
                "costume_layers": "heavy matte-black leather trench coat over armored tactical vest",
                "weapon_artifact": "heavy serrated combat machete",
                "aura_color": "stormy crimson neon glare",
            }
        )
    elif genre_id == "western_magic":
        chars["lam_hao"].name = "Alaric"
        chars["lam_hao"].appearance_locked = "20yo European arcane apprentice, emerald eyes, windswept auburn hair, glowing sapphire rune staff"
        chars["lam_hao"].outfit_locked = "Midnight-navy velvet mage coat with silver filigree clasps and leather satchel"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "20-year-old European young male arcane apprentice",
                "face": "sharp youthful features, determined expression",
                "eyes_brows": "bright emerald-green eyes, expressive eyebrows",
                "hair_ornament": "windswept auburn hair",
                "costume_layers": "midnight-navy velvet mage coat with silver filigree clasps and brass buckle belt",
                "weapon_artifact": "carved oak arcane staff topped with glowing sapphire crystal",
                "aura_color": "luminous sapphire-blue arcane rune glow",
            }
        )
        chars["to_linh_nhi"].name = "Lyra"
        chars["to_linh_nhi"].visual_dna_en.update(
            {
                "age_gender": "19-year-old European young female celestial sorceress",
                "face": "refined features, calm focused gaze",
                "eyes_brows": "luminous violet-amber eyes, arched brows",
                "hair_ornament": "long braided silver-blonde hair with star-shaped brass hairpins",
                "costume_layers": "emerald-and-gold embroidered academy cloak over ivory linen tunic",
                "weapon_artifact": "floating golden astrolabe grimoire",
                "aura_color": "radiant warm gold and violet spell sparks",
            }
        )
        chars["huyen_co"].name = "Archmage Aldous"
        chars["huyen_co"].visual_dna_en.update(
            {
                "age_gender": "68-year-old venerable European archmage",
                "hair_ornament": "long silver-white hair and trimmed beard",
                "costume_layers": "crimson-and-gold velvet scholar robes with arcane constellation embroidery",
                "weapon_artifact": "antique brass armillary sphere and rune wand",
                "aura_color": "golden candlelight and astral blue glow",
            }
        )
        chars["huyet_anh"].name = "Lord Malakor"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "age_gender": "36-year-old imposing pale dark sorcerer",
                "hair_ornament": "long raven hair beneath obsidian circlet",
                "costume_layers": "ornate black-and-burgundy gothic warlock coat with spiked iron pauldrons",
                "weapon_artifact": "cursed obsidian runeblade crackling with violet lightning",
                "aura_color": "ominous dark violet and crimson arcane lightning",
            }
        )
    elif genre_id == "mystery_detective":
        chars["lam_hao"].name = "Thám Tử Hải Đăng"
        chars["lam_hao"].outfit_locked = "Weathered beige gabardine trench coat over charcoal vest and fedora-free neat hair"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "32-year-old sharp-eyed East Asian noir detective",
                "hair_ornament": "slightly damp dark combed hair",
                "costume_layers": "rain-damp beige gabardine trench coat over charcoal waistcoat and loosened tie",
                "weapon_artifact": "brass pocket flashlight and worn case dossier",
                "aura_color": "chiaroscuro amber streetlamp rim glow",
            }
        )
        chars["to_linh_nhi"].name = "Bác Sĩ Pháp Y Minh Châu"
        chars["to_linh_nhi"].visual_dna_en.update(
            {
                "age_gender": "28-year-old composed East Asian female forensic analyst",
                "hair_ornament": "sleek low dark chignon",
                "costume_layers": "crisp slate-grey wool coat over dark turtleneck",
                "weapon_artifact": "magnifying evidence lens and UV forensic lamp",
                "aura_color": "cool steel-blue shadows",
            }
        )
        chars["huyen_co"].name = "Thanh Tra Kỳ"
        chars["huyen_co"].visual_dna_en.update(
            {
                "age_gender": "58-year-old veteran East Asian police inspector",
                "costume_layers": "dark tweed jacket over white dress shirt",
                "weapon_artifact": "leather-bound case archive",
                "aura_color": "dim warm desk-lamp light",
            }
        )
        chars["huyet_anh"].name = "Bóng Đêm"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "age_gender": "elusive 35-year-old silhouetted mastermind",
                "costume_layers": "high-collared black wool overcoat and leather gloves",
                "weapon_artifact": "silver pocket watch and folded encrypted letter",
                "aura_color": "deep noir rain shadow",
            }
        )
    elif genre_id == "slice_of_life_healing":
        chars["lam_hao"].name = "Nhật Minh"
        chars["lam_hao"].outfit_locked = "Soft sage-green linen overshirt over white tee, canvas apron"
        chars["lam_hao"].visual_dna_en.update(
            {
                "age_gender": "23-year-old gentle East Asian countryside cafe barista",
                "hair_ornament": "soft natural dark wavy hair",
                "costume_layers": "sage-green linen overshirt over clean white tee with beige canvas barista apron",
                "weapon_artifact": "ceramic pour-over coffee kettle",
                "aura_color": "warm pastel morning sunlight glow",
            }
        )
        chars["to_linh_nhi"].name = "Thảo Nguyên"
        chars["to_linh_nhi"].visual_dna_en.update(
            {
                "age_gender": "21-year-old cheerful East Asian botanical illustrator",
                "hair_ornament": "loose chestnut hair with woven straw sunhat ribbon",
                "costume_layers": "soft cream cotton dress with pale-yellow knit cardigan",
                "weapon_artifact": "wooden watercolor palette and pressed wildflower journal",
                "aura_color": "soft peach-gold sunlight bokeh",
            }
        )
        chars["huyen_co"].name = "Ông Tư"
        chars["huyen_co"].visual_dna_en.update(
            {
                "age_gender": "66-year-old kindly East Asian village gardener",
                "costume_layers": "light beige cotton shirt and gardening vest",
                "weapon_artifact": "brass watering can and bamboo basket",
                "aura_color": "gentle golden garden sunlight",
            }
        )
        chars["huyet_anh"].name = "Quốc Anh"
        chars["huyet_anh"].visual_dna_en.update(
            {
                "age_gender": "27-year-old overworked city traveler visiting the village",
                "costume_layers": "rolled-sleeve Oxford blue shirt and tan messenger bag",
                "weapon_artifact": "vintage film camera",
                "aura_color": "soft warm afternoon breeze light",
            }
        )
    return chars


_DEFAULT_LOCATIONS_EN: dict[str, str] = {
    "spirit_tree": (
        "ancient bioluminescent spirit tree glowing cyan-jade inside misty Thanh Van Mountain valley, "
        "floating luminous spirit particles swirling around gnarled roots"
    ),
    "ancestral_hall": (
        "solemn ancient timber Daoist ancestral hall with two separate carved wooden pillars: "
        "the left pillar carved exclusively with an eastern sinuous wingless Chinese dragon motif "
        "(scales, whiskers, horns, NO wings, NO feathers), and the right pillar carved exclusively with "
        "a separate crowned phoenix bird motif (feathered wings, tail plumes, NO dragon scales); "
        "strictly distinct sculptures with zero hybrid chimera blending, warm amber lanterns illuminating rising incense smoke"
    ),
    "grand_palace": (
        "monumental multi-tiered glazed-tile xianxia grand palace floating above rolling cloud sea, "
        "jade stone stairs glowing in golden dawn light"
    ),
    "rainy_sword_night": (
        "storm-lashed jagged cliff peak at midnight with lightning bolts and torrential rain, "
        "cyan-violet sword qi slicing through dark tempest clouds"
    ),
    "sunset_classroom": (
        "rooftop studio classroom bathed in warm golden-orange sunset sunbeams, "
        "chalk dust and drifting petals in soft backlight"
    ),
    "urban_skyline": (
        "modern metropolitan glass skyscraper rooftop at twilight with glowing warm city lights "
        "and crisp evening horizon"
    ),
    "neon_alley_rain": (
        "rain-slicked midnight urban alleyway with glowing neon signs, shimmering puddle reflections, "
        "and rising steam mist"
    ),
    "arcane_library": (
        "gothic vaulted arcane academy library with towering bookshelves, floating spellbooks, "
        "and glowing golden rune circles on dark marble floor"
    ),
    "magic_observatory": (
        "ancient stone tower magic observatory with rotating brass celestial armillary sphere "
        "under swirling starlight nebulae"
    ),
    "detective_office": (
        "moody neo-noir detective office with slatted venetian-blind shadows falling across "
        "case files, pinned red-string city map, and warm desk lamp"
    ),
    "sunlit_cafe": (
        "warm sunlit countryside wooden cafe with open windows overlooking blooming garden flowers "
        "and gentle morning breeze"
    ),
    "rice_paddy_field": (
        "expansive ancient northern Vietnamese Phu Dong rice paddies shimmering emerald-green and warm golden sunlight, "
        "narrow earthen paddy dikes, white egrets gliding gently over swaying rice stalks, distant bamboo village grove and misty hills"
    ),
}


def _is_voice_only_character(prof: CharacterProfile) -> bool:
    return prof.char_id == "narrator" or prof.outfit_locked.strip().lower().startswith("none")


def ensure_character_visual_dna(
    prof: CharacterProfile,
    genre_id: str = "xianxia_3d_cg",
) -> CharacterProfile:
    """Backfill all 7 canonical VISUAL_DNA_KEYS in crisp English on a CharacterProfile."""
    if _is_voice_only_character(prof):
        return prof

    dna: dict[str, str] = dict(prof.visual_dna_en) if isinstance(prof.visual_dna_en, dict) else {}
    defaults_map = _default_genre_characters(genre_id)
    template = defaults_map.get(prof.char_id)
    template_dna = template.visual_dna_en if template is not None else {}

    role = prof.voice_role or VoiceRole.MALE_LEAD.value
    app_text = (prof.appearance_locked or "").strip()
    outfit_text = (prof.outfit_locked or "").strip()
    accent = (prof.accent_color_hex or "#72efdd").strip()

    role_age = {
        VoiceRole.MALE_LEAD.value: "young adult East Asian male protagonist",
        VoiceRole.FEMALE_LEAD.value: "young adult East Asian female protagonist",
        VoiceRole.ELDER.value: "venerable elder East Asian mentor",
        VoiceRole.VILLAIN.value: "imposing East Asian antagonist",
    }.get(role, "distinctive East Asian cinematic character")

    combined_outfit_low = f"{outfit_text} {app_text}".lower()
    if any(
        tok in combined_outfit_low
        for tok in ("empty hands", "empty bare hands", "without props", "no props", "no weapon", "unarmed")
    ):
        role_weapon = "empty bare hands without weapons or props"
    else:
        role_weapon = {
            VoiceRole.MALE_LEAD.value: "signature spirit weapon or focal prop",
            VoiceRole.FEMALE_LEAD.value: "graceful enchanted talisman or twin daggers",
            VoiceRole.ELDER.value: "antique ceremonial staff or jade seal",
            VoiceRole.VILLAIN.value: "ornate dark-forged blade or relic",
        }.get(role, "signature thematic artifact")

    fallback_by_key = {
        "age_gender": f"{role_age}, consistent proportions for {prof.name}",
        "face": app_text or f"expressive sculpted cinematic facial features for {prof.name}",
        "eyes_brows": f"sharp expressive eyes matching {prof.name} character model",
        "hair_ornament": (
            "styled dark hair with genre-consistent ornament"
            if genre_id != "romance_urban_25d"
            else "natural softly lit hair with subtle modern accessory"
        ),
        "costume_layers": outfit_text or f"consistent layered {genre_id.replace('_', ' ')} attire",
        "weapon_artifact": role_weapon,
        "aura_color": f"cinematic rim lighting and subtle aura tinted {accent}",
    }

    for key in VISUAL_DNA_KEYS:
        existing = str(dna.get(key) or "").strip()
        if existing:
            dna[key] = existing
            continue
        tmpl_val = str(template_dna.get(key) or "").strip()
        dna[key] = tmpl_val or fallback_by_key[key]

    prof.visual_dna_en = dna

    anchor: dict[str, str] = (
        dict(prof.identity_anchor_en) if isinstance(prof.identity_anchor_en, dict) else {}
    )
    anchor_defaults = {
        "age_gender": dna.get("age_gender", ""),
        "face": dna.get("face", ""),
        "eyes_brows": dna.get("eyes_brows", ""),
        "hair_ornament": dna.get("hair_ornament", ""),
        "permanent_marks": str(anchor.get("permanent_marks") or "").strip() or "no additional permanent facial marks",
    }
    for key in IDENTITY_ANCHOR_KEYS:
        existing_val = str(anchor.get(key) or "").strip()
        if existing_val:
            anchor[key] = existing_val
        else:
            anchor[key] = anchor_defaults[key]
    prof.identity_anchor_en = anchor
    return prof


def _is_3d_cg_style(style_prompt: str, genre_id: str = "") -> bool:
    low = str(style_prompt or "").strip().lower()
    if any(tok in low for tok in ("live-action", "live action", "photorealistic", "35mm film")):
        return False
    if any(tok in low for tok in ("3d cg", "donghua", "unreal engine", "cg render")):
        return True
    return str(genre_id or "").strip().lower() == "xianxia_3d_cg"


def _get_preset_safe(genre_id: str, config: ProjectConfig | None = None):
    from making_movie.presets import resolve_project_preset

    return resolve_project_preset(genre_id, config)


def _ensure_project_dirs(cfg: ProjectConfig) -> Path:
    pdir = project_dir(cfg)
    for sub in ("inbox_clips", "episodes", "marathon", "logs", "tmp"):
        (pdir / sub).mkdir(parents=True, exist_ok=True)
    return pdir


def init_project(
    config: ProjectConfig,
    title: str = "",
    idea_seed: str = "",
) -> tuple[ProjectConfig, WorldBible, StoryMemory]:
    """Initialize project folder structure, locked WorldBible, and StoryMemory on disk."""
    pdir = _ensure_project_dirs(config)
    final_title = title.strip() or config.title.strip() or config.project_slug.replace("_", " ").title()
    config.title = final_title
    if not config.created_at:
        config.created_at = utc_now_iso()

    preset = _get_preset_safe(config.genre_id, config=config)
    characters = _default_genre_characters(preset.preset_id)
    for prof in characters.values():
        ensure_character_visual_dna(prof, preset.preset_id)
    world_rules = [
        f"Thể loại chủ đạo: {preset.display_name}",
        "Nhân vật giữ nguyên tạo hình, trang phục và màu sắc nhận diện xuyên suốt mọi tập.",
        "Nhịp thoại tiếng Việt tự nhiên, cân đối giữa hành động cao trào và lắng đọng nội tâm.",
    ]
    if idea_seed.strip():
        world_rules.append(f"Hạt giống cốt truyện: {idea_seed.strip()}")

    bible = WorldBible(
        project_slug=config.project_slug,
        title=final_title,
        genre_id=preset.preset_id,
        world_rules=world_rules,
        locations=dict(_DEFAULT_LOCATIONS),
        characters=characters,
        locked_at=utc_now_iso(),
    )
    memory = StoryMemory(
        project_slug=config.project_slug,
        episode_summaries=[],
        active_threads=[idea_seed.strip()] if idea_seed.strip() else ["Khởi nguyên hành trình Thanh Vân Sơn"],
        character_states={
            cid: f"{prof.name} sẵn sàng bước vào hồi mở đầu."
            for cid, prof in characters.items()
            if cid != "narrator"
        },
        updated_at=utc_now_iso(),
    )

    atomic_write_json(pdir / "project.json", config.to_dict())
    atomic_write_json(pdir / "world_bible.json", bible.to_dict())
    atomic_write_json(pdir / "story_memory.json", memory.to_dict())
    return config, bible, memory


def load_storyboard(path: str | Path) -> EpisodePlan:
    """Load an EpisodePlan from storyboard.json."""
    target = Path(path)
    raw = read_json(target)
    return EpisodePlan.from_dict(raw if isinstance(raw, dict) else {})


def save_storyboard(plan: EpisodePlan, path: str | Path) -> Path:
    """Atomically save EpisodePlan to disk and eagerly ensure sibling inbox_clips/ exists."""
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    (target.parent / "inbox_clips").mkdir(parents=True, exist_ok=True)
    return atomic_write_json(target, plan.to_dict())


def load_story_memory(config: ProjectConfig) -> StoryMemory | None:
    """Load persisted StoryMemory from project_dir(config)/story_memory.json if present."""
    mem_path = project_dir(config) / "story_memory.json"
    if not mem_path.is_file():
        return None
    raw = read_json(mem_path)
    return StoryMemory.from_dict(raw if isinstance(raw, dict) else {})


def resolve_effective_tick(scene: SceneSpec, episode: EpisodePlan | None = None) -> int:
    """Return effective timeline tick, honoring flashback_target_tick over scene/episode timeline_tick."""
    if scene.flashback_target_tick is not None:
        return int(scene.flashback_target_tick)
    sc_tick = int(getattr(scene, "timeline_tick", 0) or 0)
    if sc_tick:
        return sc_tick
    return int(getattr(episode, "timeline_tick", 0) or 0) if episode is not None else 0


def resolve_character_state_at_tick(
    char_id: str,
    effective_tick: int,
    *,
    bible: WorldBible | None = None,
    memory: StoryMemory | None = None,
    genre_id: str = "xianxia_3d_cg",
) -> dict[str, Any]:
    """Read-only evaluation of character age stage, vocal params, and active injuries at effective_tick."""
    tick_val = int(effective_tick)
    prof = bible.characters.get(char_id) if bible is not None else None
    default_stage = VoiceAgeGroup.ADULT.value
    default_age = 30
    if prof is not None:
        if prof.voice_role == VoiceRole.ELDER.value:
            default_stage = VoiceAgeGroup.ELDER.value
            default_age = 70
        elif prof.voice_role in {VoiceRole.MALE_LEAD.value, VoiceRole.FEMALE_LEAD.value}:
            default_stage = VoiceAgeGroup.YOUNG.value
            default_age = 19

    timeline = bible.age_timelines.get(char_id) if bible is not None else None
    milestone = timeline.resolve_at_tick(tick_val) if timeline is not None else None
    if milestone is not None:
        age_stage = milestone.age_stage
        chronological_age = int(milestone.chronological_age)
        visual_age_delta_en = milestone.visual_age_delta_en
        vocal_pitch_semitones = float(milestone.vocal_pitch_semitones)
        vocal_cadence_rate = float(milestone.vocal_cadence_rate)
    else:
        age_stage = default_stage
        chronological_age = default_age
        visual_age_delta_en = ""
        vocal_pitch_semitones = 0.0
        vocal_cadence_rate = 1.0

    records = memory.physical_states.get(char_id, []) if memory is not None else []
    active_injuries = sorted(
        [rec for rec in records if rec.is_active_at(tick_val)],
        key=lambda r: (int(r.effective_from_tick), str(r.state_id)),
    )

    non_intact = [r for r in active_injuries if r.condition not in {"intact", "healed"}]
    if non_intact:
        raw_sig = "_".join(
            f"{re.sub(r'[^a-z0-9]+', '_', r.limb_or_region.lower()).strip('_')}_{r.condition}"
            for r in non_intact
        )
        physical_state_sig = raw_sig or "injured"
    else:
        physical_state_sig = "intact"

    prompt_overrides: list[str] = []
    forbidden_contradictions: list[str] = []
    for rec in active_injuries:
        ov = rec.visual_prompt_override_en.strip()
        if ov and ov not in prompt_overrides:
            prompt_overrides.append(ov)
        for forb in rec.forbidden_contradictions:
            f_clean = str(forb or "").strip()
            if f_clean and f_clean not in forbidden_contradictions:
                forbidden_contradictions.append(f_clean)

    return {
        "character_id": char_id,
        "effective_tick": tick_val,
        "age_stage": age_stage,
        "chronological_age": chronological_age,
        "visual_age_delta_en": visual_age_delta_en,
        "vocal_pitch_semitones": vocal_pitch_semitones,
        "vocal_cadence_rate": vocal_cadence_rate,
        "active_injuries": active_injuries,
        "physical_state_sig": physical_state_sig,
        "prompt_overrides": prompt_overrides,
        "forbidden_contradictions": forbidden_contradictions,
        "genre_limitation_policy": get_choreography_spec(genre_id).genre_limitation_policy,
    }


def add_injury_record(
    memory: StoryMemory,
    record: InjuryRecord,
    *,
    genre_id: str = "xianxia_3d_cg",
) -> InjuryRecord:
    """Append an InjuryRecord enforcing genre_limitation_policy and closing prior open intervals."""
    spec = get_choreography_spec(genre_id)
    limb_norm = str(record.limb_or_region or "").strip().lower()
    char_records = memory.physical_states.setdefault(record.character_id, [])
    prior_same = [
        r for r in char_records if str(r.limb_or_region or "").strip().lower() == limb_norm
    ]

    if spec.genre_limitation_policy == "realistic_strict":
        if record.regenerated_at_tick is not None:
            raise PhysicalStateConflictError(
                f"Genre '{genre_id}' ({spec.genre_limitation_policy}) prohibits limb regeneration "
                f"for '{record.character_id}:{record.limb_or_region}'."
            )
        has_prior_severed = any(
            r.condition == "severed" and int(r.effective_from_tick) <= int(record.effective_from_tick)
            for r in prior_same
        )
        if has_prior_severed and (
            record.condition in {"healed", "intact"}
            or record.healed_at_tick is not None
            or record.regenerated_at_tick is not None
        ):
            raise PhysicalStateConflictError(
                f"Genre '{genre_id}' ({spec.genre_limitation_policy}) prohibits healing severed limb "
                f"'{record.limb_or_region}'; only 'prosthetic' is allowed."
            )
        if record.condition == "severed" and (
            record.healed_at_tick is not None or record.regenerated_at_tick is not None
        ):
            raise PhysicalStateConflictError(
                f"Genre '{genre_id}' ({spec.genre_limitation_policy}) prohibits healing/regenerating "
                f"severed limb '{record.limb_or_region}'."
            )

    for prev in prior_same:
        if prev.healed_at_tick is None and int(prev.effective_from_tick) < int(record.effective_from_tick):
            prev.healed_at_tick = int(record.effective_from_tick)

    char_records.append(record)
    memory.updated_at = utc_now_iso()
    return record


def _resolve_speaker_char_id(
    speaker_id: str,
    speaker_name: str,
    bible: WorldBible | None,
) -> str:
    sp_id = str(speaker_id or "").strip()
    if sp_id:
        if bible is None or sp_id in bible.characters or sp_id.lower() == "narrator":
            return sp_id
        sp_id_nfc = unicodedata.normalize("NFC", sp_id).lower()
        for cid, prof in bible.characters.items():
            if cid.lower() == sp_id_nfc or unicodedata.normalize("NFC", prof.name).strip().lower() == sp_id_nfc:
                return cid
        return sp_id
    sp_name = unicodedata.normalize("NFC", str(speaker_name or "").strip())
    if not sp_name or sp_name.lower() == "narrator":
        return ""
    if bible is not None:
        sp_low = sp_name.lower()
        for cid, prof in bible.characters.items():
            if cid.lower() == sp_low or unicodedata.normalize("NFC", prof.name).strip().lower() == sp_low:
                return cid
    return ""


def _is_rejoined_in_scene(cid: str, scene: SceneSpec) -> bool:
    for cp in scene.cast_presence or []:
        if str(cp.char_id or "").strip() != cid:
            continue
        sg = unicodedata.normalize("NFC", str(cp.squad_group or "")).lower()
        ec = unicodedata.normalize("NFC", str(cp.entrance_cue or "")).lower()
        if any(tok in sg or tok in ec for tok in ("rejoin", "hop_quan", "hợp quân", "return_to_front", "trở lại trận")):
            return True
    return False


def _is_flashback_scene(scene: SceneSpec, episode: EpisodePlan | None = None) -> bool:
    return (
        bool(getattr(episode, "is_flashback", False))
        or bool(getattr(scene, "is_flashback", False))
        or getattr(scene, "flashback_target_tick", None) is not None
    )


def _has_scene_cut_reset(scene: SceneSpec) -> bool:
    if bool(getattr(scene, "scene_cut_reset", False)):
        return True
    if scene.shots and bool(getattr(scene.shots[0], "scene_cut_reset", False)):
        return True
    return False


def resolve_scene_wardrobes(
    scene: SceneSpec,
    bible: WorldBible | None = None,
    memory: StoryMemory | None = None,
    *,
    running_daily_wardrobes: dict[str, str] | None = None,
) -> dict[str, str]:
    """Resolve effective wardrobe_state_id per character for a scene without leaking event-only outfits."""
    out: dict[str, str] = {}
    overrides = getattr(scene, "character_wardrobe_overrides", None) or {}
    daily_map = running_daily_wardrobes if running_daily_wardrobes is not None else (
        dict(getattr(memory, "wardrobe_states", None) or {}) if memory is not None else {}
    )
    is_fb = _is_flashback_scene(scene)
    cids = [str(c).strip() for c in (scene.characters_present or []) if str(c).strip() and str(c).strip().lower() != "narrator"]
    for extra_cid in overrides:
        e_str = str(extra_cid).strip()
        if e_str and e_str.lower() != "narrator" and e_str not in cids:
            cids.append(e_str)

    for cid in cids:
        prof = bible.characters.get(cid) if bible is not None else None
        event_only = set(getattr(prof, "event_only_wardrobes", None) or []) if prof is not None else set()
        prof_default = str(getattr(prof, "wardrobe_state_id", "default") or "default").strip() or "default"
        if prof_default in event_only:
            prof_default = "default"
        explicit = str(overrides.get(cid) or "").strip()
        if explicit:
            out[cid] = explicit
            if not is_fb and explicit not in event_only and running_daily_wardrobes is not None:
                running_daily_wardrobes[cid] = explicit
        else:
            sticky = "" if is_fb else str(daily_map.get(cid) or "").strip()
            if sticky and sticky not in event_only:
                out[cid] = sticky
            else:
                out[cid] = prof_default
    return out


def audit_episode_continuity(
    ep: EpisodePlan,
    bible: WorldBible | None = None,
    memory: StoryMemory | None = None,
    *,
    zero_narrator: bool = False,
) -> list[dict[str, str]]:
    """Audit Rules C1-C6 (speakers/cast_presence, no_silent_cast_teleport, spirit restraint, battlefield_squad_sync, wardrobe_guard, optional zero_narrator)."""
    issues: list[dict[str, str]] = []
    ep_num = int(getattr(ep, "episode_num", 0) or 0)

    def _add(rule: str, code: str, scene_id: str, char_id: str, message: str) -> None:
        issues.append(
            {
                "rule": rule,
                "code": code,
                "episode_num": str(ep_num),
                "scene_id": str(scene_id or ""),
                "char_id": str(char_id or ""),
                "message": str(message),
            }
        )

    # Seed C4 battlefield roster state from StoryMemory
    fallen_at: dict[str, int] = {}
    detached_set: set[str] = set()
    if memory is not None:
        for snap in (memory.scene_states or {}).values():
            for f_cid in getattr(snap, "battlefield_fallen_roster", []) or []:
                f_str = str(f_cid).strip()
                if not f_str:
                    continue
                t_val = int(getattr(snap, "timeline_tick", 0) or 0)
                if f_str not in fallen_at or t_val < fallen_at[f_str]:
                    fallen_at[f_str] = t_val
        roster_state = getattr(memory, "battlefield_roster_state", None) or {}
        for f_cid in roster_state.get("fallen", []) or []:
            f_str = str(f_cid).strip()
            if f_str:
                fallen_at.setdefault(f_str, 0)
        for d_cid in roster_state.get("detached", []) or []:
            d_str = str(d_cid).strip()
            if d_str and d_str not in fallen_at:
                detached_set.add(d_str)

    # Seed C5 wardrobe tracking from StoryMemory
    running_daily_wardrobes: dict[str, str] = {}
    prev_event_wardrobe_tick: dict[tuple[str, str], tuple[str, int]] = {}
    if memory is not None:
        for cid_k, w_val in (getattr(memory, "wardrobe_states", None) or {}).items():
            c_str = str(cid_k).strip()
            w_str = str(w_val).strip()
            if not c_str or not w_str:
                continue
            prof_m = bible.characters.get(c_str) if bible is not None else None
            ev_set_m = set(getattr(prof_m, "event_only_wardrobes", None) or []) if prof_m is not None else set()
            if w_str in ev_set_m:
                _add(
                    "C5",
                    "event_wardrobe_leak",
                    ep.scenes[0].scene_id if ep.scenes else "",
                    c_str,
                    f"Event-only wardrobe '{w_str}' leaked into StoryMemory.wardrobe_states for '{c_str}'.",
                )
            else:
                running_daily_wardrobes[c_str] = w_str
        for snap in (memory.scene_states or {}).values():
            s_tick = int(getattr(snap, "timeline_tick", 0) or 0)
            s_id = str(getattr(snap, "scene_id", "") or "")
            for cid_k, w_val in (getattr(snap, "active_wardrobes", None) or {}).items():
                prof_s = bible.characters.get(cid_k) if bible is not None else None
                if prof_s is not None and w_val in set(getattr(prof_s, "event_only_wardrobes", None) or []):
                    prev_event_wardrobe_tick[(str(cid_k), str(w_val))] = (s_id, s_tick)

    for sc in ep.scenes:
        present_list = [str(c).strip() for c in (sc.characters_present or []) if str(c).strip()]
        present_set = set(present_list)
        non_narr_present = {c for c in present_set if c.lower() != "narrator"}

        # Rule C1: speakers & cast_presence alignment
        for turn in sc.dialogue_turns or []:
            if not bool(getattr(turn, "speaking_in_reality", True)):
                continue
            sp_role = str(getattr(turn, "speaker_role", "") or "").strip()
            raw_sp_id = str(getattr(turn, "speaker_id", "") or "").strip()
            sp_name = str(getattr(turn, "speaker_name", "") or "").strip()
            resolved_sp = _resolve_speaker_char_id(raw_sp_id, sp_name, bible)
            if (
                resolved_sp
                and resolved_sp.lower() != "narrator"
                and sp_role != VoiceRole.NARRATOR.value
                and resolved_sp not in present_set
            ):
                _add(
                    "C1",
                    "missing_speaker_in_cast",
                    sc.scene_id,
                    resolved_sp,
                    f"Speaker '{resolved_sp}' in dialogue_turns is missing from characters_present.",
                )
        if not sc.dialogue_turns and sc.speaker_role != VoiceRole.NARRATOR.value:
            resolved_sc_sp = _resolve_speaker_char_id("", sc.speaker_name, bible)
            if resolved_sc_sp and resolved_sc_sp.lower() != "narrator" and resolved_sc_sp not in present_set:
                _add(
                    "C1",
                    "missing_speaker_in_cast",
                    sc.scene_id,
                    resolved_sc_sp,
                    f"Scene speaker '{resolved_sc_sp}' ({sc.speaker_name}) is missing from characters_present.",
                )

        if sc.cast_presence:
            cp_ids: set[str] = set()
            for cp in sc.cast_presence:
                cid = str(cp.char_id or "").strip()
                if not cid:
                    continue
                cp_ids.add(cid)
                role_in_sc = str(cp.role_in_scene or "active").strip().lower()
                if (
                    cid.lower() != "narrator"
                    and role_in_sc not in {"spirit_silent", "offscreen_flashback"}
                    and cid not in present_set
                ):
                    _add(
                        "C1",
                        "cast_presence_mismatch",
                        sc.scene_id,
                        cid,
                        f"cast_presence '{cid}' (role={role_in_sc}) is missing from characters_present.",
                    )
            for cid in sorted(non_narr_present):
                if cid not in cp_ids:
                    _add(
                        "C1",
                        "cast_presence_mismatch",
                        sc.scene_id,
                        cid,
                        f"characters_present '{cid}' is missing from cast_presence.",
                    )

        # Rule C3: spirit no_physical_interaction check
        if bible is not None:
            for turn in sc.dialogue_turns or []:
                if not bool(getattr(turn, "speaking_in_reality", True)):
                    continue
                sp_id = _resolve_speaker_char_id(turn.speaker_id, turn.speaker_name, bible)
                prof = bible.characters.get(sp_id) if sp_id else None
                if prof is not None and (
                    bool(getattr(prof, "no_physical_interaction", False))
                    or str(getattr(prof, "entity_type", "")).strip().lower() == "spirit"
                ):
                    _add(
                        "C3",
                        "no_physical_interaction",
                        sc.scene_id,
                        sp_id,
                        f"Spirit/non-physical character '{sp_id}' cannot have DialogueTurn with speaking_in_reality=True.",
                    )
            if not sc.dialogue_turns and sc.speaker_role != VoiceRole.NARRATOR.value:
                sp_id = _resolve_speaker_char_id("", sc.speaker_name, bible)
                prof = bible.characters.get(sp_id) if sp_id else None
                if prof is not None and (
                    bool(getattr(prof, "no_physical_interaction", False))
                    or str(getattr(prof, "entity_type", "")).strip().lower() == "spirit"
                ):
                    _add(
                        "C3",
                        "no_physical_interaction",
                        sc.scene_id,
                        sp_id,
                        f"Spirit/non-physical character '{sp_id}' cannot speak in reality.",
                    )

        # Rule C4: battlefield_squad_sync (non-flashback scenes only)
        if not _is_flashback_scene(sc, ep):
            eff_tick = resolve_effective_tick(sc, ep)
            alive_roster = [str(c).strip() for c in (sc.battlefield_alive_roster or []) if str(c).strip()]
            fallen_roster = [str(c).strip() for c in (sc.battlefield_fallen_roster or []) if str(c).strip()]
            detached_roster = [str(c).strip() for c in (sc.battlefield_detached_roster or []) if str(c).strip()]
            detached_in_scene = set(detached_roster)

            checked_front: list[str] = []
            seen_chk: set[str] = set()
            for cid in [*present_list, *alive_roster]:
                if cid and cid.lower() != "narrator" and cid not in seen_chk:
                    seen_chk.add(cid)
                    checked_front.append(cid)

            for cid in checked_front:
                if cid in fallen_at and eff_tick >= fallen_at[cid]:
                    _add(
                        "C4",
                        "fallen_character_reappeared",
                        sc.scene_id,
                        cid,
                        f"Fallen character '{cid}' (fallen at tick {fallen_at[cid]}) reappeared at tick {eff_tick}.",
                    )

            for cid in alive_roster:
                if cid in detached_in_scene:
                    _add(
                        "C4",
                        "battlefield_squad_sync",
                        sc.scene_id,
                        cid,
                        f"Character '{cid}' cannot be in both battlefield_alive_roster and battlefield_detached_roster.",
                    )
                elif cid in detached_set:
                    if _is_rejoined_in_scene(cid, sc):
                        detached_set.discard(cid)
                    else:
                        _add(
                            "C4",
                            "battlefield_squad_sync",
                            sc.scene_id,
                            cid,
                            f"Detached character '{cid}' reappeared in battlefield_alive_roster without explicit rejoin.",
                        )

            for d_cid in detached_roster:
                if d_cid not in fallen_at:
                    detached_set.add(d_cid)
            for f_cid in fallen_roster:
                if f_cid not in fallen_at:
                    fallen_at[f_cid] = eff_tick
                detached_set.discard(f_cid)

        # Rule C5: wardrobe_continuity_and_event_guard
        eff_tick_w = resolve_effective_tick(sc, ep)
        sc_overrides = getattr(sc, "character_wardrobe_overrides", None) or {}
        if bible is not None:
            for cid in sorted(non_narr_present | set(sc_overrides.keys())):
                if not cid or cid.lower() == "narrator":
                    continue
                prof_w = bible.characters.get(cid)
                if prof_w is None:
                    continue
                catalog_w = getattr(prof_w, "wardrobe_catalog", None) or {}
                event_only_w = set(getattr(prof_w, "event_only_wardrobes", None) or [])
                min_ticks_w = getattr(prof_w, "wardrobe_min_ticks", None) or {}
                prof_def_w = str(getattr(prof_w, "wardrobe_state_id", "default") or "default").strip() or "default"

                if prof_def_w in event_only_w:
                    _add(
                        "C5",
                        "event_wardrobe_leak",
                        sc.scene_id,
                        cid,
                        f"Character '{cid}' has event-only wardrobe '{prof_def_w}' set as default wardrobe_state_id.",
                    )

                explicit_w = str(sc_overrides.get(cid) or "").strip()
                if explicit_w:
                    if catalog_w and explicit_w != "default" and explicit_w != prof_def_w and explicit_w not in catalog_w:
                        _add(
                            "C5",
                            "unknown_wardrobe_state",
                            sc.scene_id,
                            cid,
                            f"Wardrobe '{explicit_w}' for '{cid}' is not registered in wardrobe_catalog.",
                        )
                    if explicit_w in min_ticks_w and eff_tick_w < int(min_ticks_w[explicit_w]):
                        _add(
                            "C5",
                            "premature_wardrobe_before_tick",
                            sc.scene_id,
                            cid,
                            f"Wardrobe '{explicit_w}' for '{cid}' requires tick >= {min_ticks_w[explicit_w]} (got {eff_tick_w}).",
                        )
                    if explicit_w in event_only_w and not _is_flashback_scene(sc, ep):
                        prior_ev = prev_event_wardrobe_tick.get((cid, explicit_w))
                        if prior_ev is not None and prior_ev[0] != sc.scene_id and eff_tick_w != prior_ev[1]:
                            _add(
                                "C5",
                                "event_wardrobe_leak",
                                sc.scene_id,
                                cid,
                                f"Event-only wardrobe '{explicit_w}' for '{cid}' leaked from '{prior_ev[0]}' (tick {prior_ev[1]}) to '{sc.scene_id}' (tick {eff_tick_w}).",
                            )
                        prev_event_wardrobe_tick[(cid, explicit_w)] = (sc.scene_id, eff_tick_w)

                # Also inspect shot-level wardrobe overrides for leaked event outfits or premature ticks
                for sh in sc.shots or []:
                    sh_w = str((getattr(sh, "character_wardrobe_overrides", None) or {}).get(cid) or "").strip()
                    if not sh_w:
                        continue
                    if catalog_w and sh_w != "default" and sh_w != prof_def_w and sh_w not in catalog_w:
                        _add(
                            "C5",
                            "unknown_wardrobe_state",
                            sc.scene_id,
                            cid,
                            f"Shot '{sh.shot_id}' uses unregistered wardrobe '{sh_w}' for '{cid}'.",
                        )
                    if sh_w in min_ticks_w and eff_tick_w < int(min_ticks_w[sh_w]):
                        _add(
                            "C5",
                            "premature_wardrobe_before_tick",
                            sc.scene_id,
                            cid,
                            f"Shot '{sh.shot_id}' uses wardrobe '{sh_w}' for '{cid}' before min tick {min_ticks_w[sh_w]} (got {eff_tick_w}).",
                        )
                    if sh_w in event_only_w and explicit_w != sh_w:
                        _add(
                            "C5",
                            "event_wardrobe_leak",
                            sc.scene_id,
                            cid,
                            f"Shot '{sh.shot_id}' leaked event-only wardrobe '{sh_w}' for '{cid}' without scene event override.",
                        )

        resolve_scene_wardrobes(
            sc,
            bible,
            memory,
            running_daily_wardrobes=running_daily_wardrobes,
        )

        # Rule C6 (V5.3): optional strict zero_narrator enforcement
        if zero_narrator:
            if any(c.lower() == "narrator" for c in present_list):
                _add(
                    "C6",
                    "zero_narrator_violation",
                    sc.scene_id,
                    "narrator",
                    f"Scene '{sc.scene_id}' lists 'narrator' in characters_present while zero_narrator=True.",
                )
            for turn in sc.dialogue_turns or []:
                sp_id_c6 = str(getattr(turn, "speaker_id", "") or "").strip().lower()
                sp_role_c6 = str(getattr(turn, "speaker_role", "") or "").strip().lower()
                if sp_id_c6 == "narrator" or sp_role_c6 == VoiceRole.NARRATOR.value:
                    _add(
                        "C6",
                        "zero_narrator_violation",
                        sc.scene_id,
                        "narrator",
                        f"Scene '{sc.scene_id}' contains narrator DialogueTurn while zero_narrator=True.",
                    )
            if not sc.dialogue_turns and (sc.narration_text or "").strip():
                if (
                    str(sc.speaker_role or "").strip().lower() == VoiceRole.NARRATOR.value
                    or str(sc.speaker_name or "").strip().lower() == "narrator"
                ):
                    _add(
                        "C6",
                        "zero_narrator_violation",
                        sc.scene_id,
                        "narrator",
                        f"Scene '{sc.scene_id}' uses narrator voiceover fallback while zero_narrator=True.",
                    )

    # Rule C2: no_silent_cast_teleport across consecutive non-flashback scenes
    if ep.scenes:
        first_sc = ep.scenes[0]
        if memory is not None and memory.scene_states and not _is_flashback_scene(first_sc, ep) and not _has_scene_cut_reset(first_sc):
            prior_snaps = [
                (int(getattr(s, "episode_num", 0) or 0), str(k), s)
                for k, s in memory.scene_states.items()
                if int(getattr(s, "episode_num", 0) or 0) < ep_num
            ]
            if prior_snaps:
                prior_snaps.sort(key=lambda item: (item[0], item[1]))
                prev_snap = prior_snaps[-1][2]
                prev_tick = int(getattr(prev_snap, "timeline_tick", 0) or 0)
                curr_tick = resolve_effective_tick(first_sc, ep)
                prev_setting = str(getattr(prev_snap, "setting_key", "") or "")
                curr_setting = str(first_sc.setting_key or "")
                same_epoch = str(getattr(prev_snap, "location_epoch_id", "") or "") == str(first_sc.location_epoch_id or "")
                same_setting = prev_setting == curr_setting
                village_cluster = (
                    prev_tick == curr_tick
                    and prev_setting in {"village_home", "banyan_gate"}
                    and curr_setting in {"village_home", "banyan_gate"}
                )
                if abs(curr_tick - prev_tick) <= 5 and same_epoch and (same_setting or village_cluster):
                    prev_chars = {
                        str(c).strip()
                        for c in (getattr(prev_snap, "active_characters", []) or [])
                        if str(c).strip() and str(c).strip().lower() != "narrator"
                    }
                    curr_chars = {
                        str(c).strip()
                        for c in (first_sc.characters_present or [])
                        if str(c).strip() and str(c).strip().lower() != "narrator"
                    }
                    curr_cues = {str(cp.char_id or "").strip(): cp for cp in (first_sc.cast_presence or [])}
                    for cid in sorted(curr_chars - prev_chars):
                        cp = curr_cues.get(cid)
                        if cp is None or not str(cp.entrance_cue or "").strip():
                            _add(
                                "C2",
                                "no_silent_cast_teleport",
                                first_sc.scene_id,
                                cid,
                                f"Character '{cid}' entered from prior episode scene '{prev_snap.scene_id}' without entrance_cue.",
                            )

        for prev_sc, curr_sc in zip(ep.scenes, ep.scenes[1:]):
            if _is_flashback_scene(prev_sc, ep) or _is_flashback_scene(curr_sc, ep):
                continue
            if _has_scene_cut_reset(curr_sc):
                continue
            prev_tick = resolve_effective_tick(prev_sc, ep)
            curr_tick = resolve_effective_tick(curr_sc, ep)
            if abs(curr_tick - prev_tick) > 5:
                continue
            if str(prev_sc.location_epoch_id or "") != str(curr_sc.location_epoch_id or ""):
                continue
            same_setting = str(prev_sc.setting_key or "") == str(curr_sc.setting_key or "")
            village_cluster = (
                prev_tick == curr_tick
                and prev_sc.setting_key in {"village_home", "banyan_gate"}
                and curr_sc.setting_key in {"village_home", "banyan_gate"}
            )
            if not (same_setting or village_cluster):
                continue

            prev_cues = {str(cp.char_id or "").strip(): cp for cp in (prev_sc.cast_presence or [])}
            curr_cues = {str(cp.char_id or "").strip(): cp for cp in (curr_sc.cast_presence or [])}
            prev_chars = {
                str(c).strip()
                for c in (prev_sc.characters_present or [])
                if str(c).strip() and str(c).strip().lower() != "narrator"
            }
            curr_chars = {
                str(c).strip()
                for c in (curr_sc.characters_present or [])
                if str(c).strip() and str(c).strip().lower() != "narrator"
            }

            for cid in sorted(prev_chars - curr_chars):
                cp = prev_cues.get(cid)
                if cp is None or not str(cp.exit_cue or "").strip():
                    _add(
                        "C2",
                        "no_silent_cast_teleport",
                        curr_sc.scene_id,
                        cid,
                        f"Character '{cid}' disappeared between {prev_sc.scene_id} and {curr_sc.scene_id} without exit_cue.",
                    )
            for cid in sorted(curr_chars - prev_chars):
                cp = curr_cues.get(cid)
                if cp is None or not str(cp.entrance_cue or "").strip():
                    _add(
                        "C2",
                        "no_silent_cast_teleport",
                        curr_sc.scene_id,
                        cid,
                        f"Character '{cid}' appeared in {curr_sc.scene_id} from {prev_sc.scene_id} without entrance_cue.",
                    )

    return issues


def validate_episode_continuity(
    ep: EpisodePlan,
    bible: WorldBible | None = None,
    memory: StoryMemory | None = None,
    *,
    strict: bool = False,
    zero_narrator: bool = False,
) -> list[dict[str, str]]:
    """Validate Rules C1-C6 on an EpisodePlan; raises SceneCastContinuityError when strict=True."""
    issues = audit_episode_continuity(ep, bible, memory, zero_narrator=zero_narrator)
    if strict and issues:
        summary = "; ".join(f"[{it['rule']}:{it['scene_id']}] {it['message']}" for it in issues)
        raise SceneCastContinuityError(summary)
    return issues


_EXT_ZONE_RE = re.compile(r"\b(?:ext|porch|courtyard|lane|gate|paddy|field|yard|outside|outdoor)\b", re.IGNORECASE)
_INT_HEARTH_ZONE_RE = re.compile(r"\b(?:int|kitchen|hearth|indoor|room|house|cottage)\b", re.IGNORECASE)
_SEATED_OR_EATING_RE = re.compile(
    r"\b(?:sit|sits|seated|sitting|eat|eats|eating|bite|bites|chew|potato|porridge|rice\s+bowl|mending|stitching)\b",
    re.IGNORECASE,
)
_WASH_OR_THRESHOLD_RE = re.compile(
    r"\b(?:wash|washes|washing|water\s+jar|ladle|rinse|threshold|doorway|steps?\s+inside|enters?\s+kitchen)\b",
    re.IGNORECASE,
)
_UNSAFE_STOVE_BLOCK_RE = re.compile(
    r"\b(?:reach(?:es|ing)?\s+(?:over|across|through)\s+(?:the\s+)?(?:fire|flames?|burning\s+stove)|stove\s+between\s+.*\s+and\s+tray)\b",
    re.IGNORECASE,
)


def diagnose_causal_action_gaps(scene: SceneSpec) -> list[dict[str, Any]]:
    """Diagnose missing physical bridge steps or unsafe stove-arm geometry inside a scene (V5.3)."""
    gaps: list[dict[str, Any]] = []
    sub_zone_types: dict[str, str] = {
        str(sz.sub_zone_id): str(sz.zone_type or "").upper()
        for sz in (scene.sub_zones or [])
    }

    for cs in scene.camera_setups or []:
        if _UNSAFE_STOVE_BLOCK_RE.search(str(cs.framing_prompt_en or "")):
            gaps.append(
                {
                    "kind": "stove_blocks_arm_path",
                    "setup_id": cs.setup_id,
                    "message": f"Setup '{cs.setup_id}' places burning stove between actor and meal tray.",
                }
            )

    beats = list(scene.acting_beats or [])
    for idx in range(len(beats) - 1):
        b_cur = beats[idx]
        b_nxt = beats[idx + 1]
        z_cur = str(b_cur.sub_zone_id or "")
        z_nxt = str(b_nxt.sub_zone_id or "")
        t_cur = sub_zone_types.get(z_cur, "EXT" if _EXT_ZONE_RE.search(z_cur) else "")
        t_nxt = sub_zone_types.get(z_nxt, "INT" if _INT_HEARTH_ZONE_RE.search(z_nxt) else "")

        cur_act = f"{b_cur.action_delta_en} {b_cur.causal_postcondition}".strip()
        nxt_act = f"{b_nxt.action_delta_en} {b_nxt.dialogue_text} {b_nxt.causal_precondition}".strip()

        if (
            t_cur == "EXT"
            and t_nxt == "INT"
            and not _WASH_OR_THRESHOLD_RE.search(cur_act)
            and not _WASH_OR_THRESHOLD_RE.search(nxt_act)
            and b_cur.bridge_role != "causal_bridge"
            and b_nxt.bridge_role != "causal_bridge"
        ):
            gaps.append(
                {
                    "kind": "missing_ext_to_int_bridge",
                    "after_beat_index": idx,
                    "from_sub_zone": z_cur,
                    "to_sub_zone": z_nxt,
                    "actor_id": b_cur.speaker_id or b_nxt.speaker_id,
                }
            )
        elif (
            b_cur.causal_postcondition
            and b_nxt.causal_precondition
            and b_cur.causal_postcondition.strip().lower() != b_nxt.causal_precondition.strip().lower()
            and b_nxt.bridge_role != "causal_bridge"
        ):
            gaps.append(
                {
                    "kind": "unmet_causal_precondition",
                    "after_beat_index": idx,
                    "expected": b_nxt.causal_precondition,
                    "actual": b_cur.causal_postcondition,
                    "actor_id": b_nxt.speaker_id or b_cur.speaker_id,
                }
            )
    return gaps


def plan_causal_action_bridges(
    scene: SceneSpec,
    bible: WorldBible | None = None,
    *,
    include_hand_wash_at_courtyard: bool = True,
) -> list[ActingBeat]:
    """Insert missing physical causal bridge beats (e.g. courtyard water-jar hand wash -> crossing doorway -> sitting) so shots never jump abruptly."""
    beats = list(scene.acting_beats or [])
    if len(beats) < 2:
        return beats

    sub_zone_types: dict[str, str] = {
        str(sz.sub_zone_id): str(sz.zone_type or "").upper()
        for sz in (scene.sub_zones or [])
    }
    names = {cid: prof.name for cid, prof in (bible.characters if bible else {}).items()}
    vis_chars = [c for c in (scene.characters_present or []) if str(c).strip().lower() != "narrator"]
    default_actor = vis_chars[-1] if vis_chars else ""

    out: list[ActingBeat] = []
    for idx, b_cur in enumerate(beats):
        out.append(b_cur)
        if idx + 1 >= len(beats):
            continue
        b_nxt = beats[idx + 1]
        z_cur = str(b_cur.sub_zone_id or "")
        z_nxt = str(b_nxt.sub_zone_id or "")
        t_cur = sub_zone_types.get(z_cur, "EXT" if _EXT_ZONE_RE.search(z_cur) else "")
        t_nxt = sub_zone_types.get(z_nxt, "INT" if _INT_HEARTH_ZONE_RE.search(z_nxt) else "")
        combined = f"{b_cur.action_delta_en} {b_nxt.action_delta_en}".strip()

        if (
            t_cur == "EXT"
            and t_nxt == "INT"
            and b_cur.bridge_role != "causal_bridge"
            and b_nxt.bridge_role != "causal_bridge"
            and not _WASH_OR_THRESHOLD_RE.search(combined)
        ):
            actor_id = (
                b_cur.speaker_id
                if (b_cur.speaker_id and b_cur.speaker_id.lower() != "narrator")
                else (b_nxt.speaker_id if (b_nxt.speaker_id and b_nxt.speaker_id.lower() != "narrator") else default_actor)
            )
            actor_name = names.get(actor_id, actor_id or "The child")
            if include_hand_wash_at_courtyard and scene.setting_key == "village_home":
                out.append(
                    ActingBeat(
                        beat_id=f"{scene.scene_id}_bridge_wash_{idx + 1:02d}",
                        beat_index=0,
                        beat_kind="causal_bridge",
                        speaker_id=actor_id,
                        speaker_name=actor_name,
                        duration_sec=2.6,
                        sub_zone_id=z_cur,
                        transition_kind=TransitionKind.ANGLE_CUT.value,
                        prop_state="washing_hands_courtyard",
                        sfx_cues=["water_splash"],
                        foley_offset_ms=350,
                        camera_motion_style="slow_push_in",
                        causal_precondition="arrived_courtyard",
                        causal_postcondition="hands_washed_clean",
                        action_delta_en=(
                            f"{actor_name} bends beside the terracotta rainwater jar in the courtyard, "
                            f"scoops clear water with a coconut ladle, pours water washing mud off both hands, and shakes hands dry"
                        ),
                    )
                )
            out.append(
                ActingBeat(
                    beat_id=f"{scene.scene_id}_bridge_enter_{idx + 1:02d}",
                    beat_index=0,
                    beat_kind="causal_bridge",
                    speaker_id=actor_id,
                    speaker_name=actor_name,
                    duration_sec=2.4,
                    sub_zone_id=z_nxt,
                    transition_kind=TransitionKind.ANGLE_CUT.value,
                    prop_state="entered_kitchen",
                    sfx_cues=[SfxTag.HEARTH_FIRE_SOFT.value],
                    foley_offset_ms=220,
                    camera_motion_style="gentle_pan_follow",
                    causal_precondition="hands_washed_clean" if (include_hand_wash_at_courtyard and scene.setting_key == "village_home") else "at_threshold",
                    causal_postcondition="seated_hearth",
                    action_delta_en=(
                        f"{actor_name} steps cleanly across the low wooden doorway into the warm thatch kitchen "
                        f"and sits down on the low bamboo stool beside the hearth"
                    ),
                )
            )

    for new_idx, beat_item in enumerate(out):
        beat_item.beat_index = new_idx
    scene.acting_beats = out
    return out


# ── A6 — chất lượng kịch bản: spellcheck tiếng Việt + rubric thoại ──────────
# Từ lóng/mã viết tắt mạng xã hội được coi là lỗi chính tả khi xuất hiện trong
# lời thoại phim (không bao giờ tự sửa — chỉ BÁO để người viết quyết định).
_VN_TYPO_PATTERNS: tuple[tuple[str, str], ...] = (
    (r"\bko\b", "không"),
    (r"\bk\b", "không"),
    (r"\bkhum\b", "không"),
    (r"\bdc\b", "được"),
    (r"\bđc\b", "được"),
    (r"\bdang\b", "đang"),
    (r"\bđag\b", "đang"),
    (r"\bvs\b", "với"),
    (r"\bmk\b", "mình"),
    (r"\blm\b", "làm"),
    (r"\bj\b", "gì"),
    (r"\bwa\b", "quá"),
    (r"\bbthg\b", "bình thường"),
    (r"\bthik\b", "thích"),
)

# Từ trần độ (thiếu dấu) — chỉ bắt khi câu ĐÃ có dấu (nhiều dấu), nghĩa là người
# viết đang ghi có dấu nên các từ trần độ này gần như chắc chắn là lỗi gõ.
_BARE_SUSPECT_WORDS: dict[str, str] = {
    "khong": "không",
    "duoc": "được",
    "nhung": "nhưng",
    "thi": "thì",
    "troi": "trời",
    "giua": "giữa",
    "phai": "phải",
    "voi": "với",
    "luc": "lúc",
    "dang": "đang",
    "bi": "bị",
}

# Từ lặp vô hại (đệm mạnh) — không coi là lỗi chính tả
_DUP_WORD_WHITELIST = {"rất", "lại", "vẫn", "thật", "vâng"}


def spellcheck_vietnamese(text: str) -> list[str]:
    """A6 — soát lỗi chính tả/tỏng hợp tiếng Việt trong một dòng thoại.

    Trả về danh sách MÔ TẢ vấn đề (rỗng = sạch). **Không tự sửa** — chỉ báo để
    người viết/LLM sửa ở nguồn. Bao gồm: từ lóng mạng xã hội, từ thiếu dấu trong
    câu có dấu, khoảng trắng/dấu câu sai, xuống dòng trong thoại, từ lặp.
    """
    issues: list[str] = []
    raw = str(text or "")
    if not raw.strip():
        return issues

    if "\n" in raw:
        issues.append("chứa xuống dòng trong 1 dòng thoại")
    if "  " in raw:
        issues.append("có 2 khoảng trắng liền nhau")
    if re.search(r"\s+[,.;:!?]", raw):
        issues.append("khoảng trắng trước dấu câu")
    if re.search(r"[!?]{2,}", raw):
        issues.append("dấu !/? lặp liên tiếp")
    if re.search(r"\.{4,}", raw):
        issues.append("dấu chấm kéo dài quá 3 ký tự")
    for q_open, q_close in (('"', '"'), ("“", "”")):
        if raw.count(q_open) != raw.count(q_close):
            issues.append(f"nháy {q_open} không đóng")

    seen: set[str] = set()
    for pat, fix in _VN_TYPO_PATTERNS:
        m = re.search(pat, raw, flags=re.IGNORECASE)
        if m and m.group(0).lower() not in seen:
            seen.add(m.group(0).lower())
            issues.append(f"'{m.group(0)}' → '{fix}' (từ lóng viết tắt)")

    # Từ thiếu dấu — chỉ khi câu có >=2 ký tự dấu
    if len(re.findall(r"[ăâđêôơưĂÂĐÊÔƠƯ]", raw)) >= 2:
        tokens = set(re.findall(r"[A-Za-zÀ-ỹ]+", raw.lower()))
        for bare, fixed in _BARE_SUSPECT_WORDS.items():
            if bare in tokens and bare not in seen:
                seen.add(bare)
                issues.append(f"'{bare}' thiếu dấu → '{fixed}'")

    # Từ lặp liền nhau (trừ đệm mạnh)
    words = re.findall(r"[A-Za-zÀ-ỹ']+", raw.lower())
    for i in range(1, len(words)):
        if words[i] == words[i - 1] and words[i] not in _DUP_WORD_WHITELIST:
            issues.append(f"từ '{words[i]}' bị lặp")
            break
    return issues


def rubric_dialogue_lines(
    scenes: list[SceneSpec],
    *,
    max_words_per_sec: float = 3.5,
    min_words: int = 1,
) -> dict[str, Any]:
    """A6 — chấm rubric lời thoại: tốc độ đọc, độ dài, trùng lặp, chính tả.

    - ``max_words_per_sec``: lời thoại không được đọc nhanh hơn ngưỡng này trong
      thời lượng shot (mặc định 3.5 từ/giây — Vietnamese TTS/voice-over đọc ~3-4).
    - Trả ``ok`` khi không có lỗi (``errors``); ``warnings`` không chặn.
    """
    errors: list[str] = []
    warnings: list[str] = []
    checked = 0
    first_seen: dict[str, str] = {}

    for scene in list(scenes or []):
        sid = str(getattr(scene, "scene_id", "") or "")
        for shot in list(getattr(scene, "shots", None) or []):
            text = str(getattr(shot, "dialogue_text", "") or "").strip()
            if not text:
                continue
            checked += 1
            label = str(getattr(shot, "shot_id", "") or sid)
            words = [w for w in text.split() if w]
            if len(words) < int(min_words):
                errors.append(f"{label}: thoại rỗng/quá ngắn ({len(words)} từ)")
            dur = float(getattr(shot, "duration_sec", 0.0) or 0.0)
            if dur > 0 and words:
                wps = len(words) / dur
                if wps > float(max_words_per_sec):
                    errors.append(
                        f"{label}: đọc {wps:.1f} từ/giây > {max_words_per_sec} "
                        f"({len(words)} từ / {dur:.1f}s) — lời thoại sẽ bị nuốt"
                    )
            key = " ".join(text.lower().split())
            is_listener = (
                str(getattr(shot, "blocking_mode", "") or "").strip() == "listener_reaction"
            )
            prev = first_seen.get(key)
            # Shot listener lặp lại câu của người nói là CÓ CHỦ ĐÍCH — không cảnh báo
            if prev is not None and not is_listener and not prev[1]:
                warnings.append(
                    f"{label}: trùng nguyên văn câu thoại của {prev[0]}"
                )
            elif prev is None:
                first_seen[key] = (label, is_listener)
            for iss in spellcheck_vietnamese(text):
                errors.append(f"{label}: {iss}")

    score = max(0, min(100, 100 - 8 * len(errors) - 3 * len(warnings)))
    if checked == 0:
        return {
            "ok": True,
            "status": "skipped",
            "score": 100,
            "checked": 0,
            "errors": [],
            "warnings": [],
            "detail": "không có dòng thoại nào để chấm",
        }
    return {
        "ok": not errors,
        "status": "pass" if not errors else "fail",
        "score": score,
        "checked": checked,
        "errors": errors[:20],
        "warnings": warnings[:20],
        "detail": (
            f"{checked} dòng thoại, score {score}/100, "
            f"{len(errors)} lỗi, {len(warnings)} cảnh báo"
        ),
    }


def update_story_memory(
    memory: StoryMemory,
    episode_plan: EpisodePlan,
    *,
    bible: WorldBible | None = None,
) -> StoryMemory:
    """Update StoryMemory with episode summary and scene/voice/age/roster states (flashback-safe)."""
    ep_num = int(episode_plan.episode_num)
    last_line = episode_plan.scenes[-1].narration_text if episode_plan.scenes else ""
    summary_text = episode_plan.synopsis.strip() or (
        f"Tập {ep_num} ({episode_plan.title}) gồm {len(episode_plan.scenes)} cảnh."
    )
    cliffhanger = last_line[:160] if last_line else f"Dư âm sau {episode_plan.title}"

    is_flashback_ep = bool(getattr(episode_plan, "is_flashback", False)) or (
        bool(episode_plan.scenes)
        and all(
            bool(getattr(sc, "is_flashback", False))
            or getattr(sc, "flashback_target_tick", None) is not None
            for sc in episode_plan.scenes
        )
    )

    new_entry: dict[str, Any] = {
        "episode_num": ep_num,
        "title": episode_plan.title,
        "summary": summary_text,
        "cliffhanger": cliffhanger,
    }
    if is_flashback_ep:
        new_entry["is_flashback"] = True

    filtered = [e for e in memory.episode_summaries if int(e.get("episode_num", -1)) != ep_num]
    filtered.append(new_entry)
    filtered.sort(key=lambda e: int(e.get("episode_num", 0)))
    memory.episode_summaries = filtered

    if is_flashback_ep:
        memory.updated_at = utc_now_iso()
        return memory

    thread = f"Tập {ep_num}: {episode_plan.title} — {cliffhanger[:80]}"
    if thread not in memory.active_threads:
        memory.active_threads.append(thread)
    if len(memory.active_threads) > 12:
        memory.active_threads = memory.active_threads[-12:]

    def _upsert_voice_history(snap: VoiceStateSnapshot) -> None:
        key = (int(snap.episode_num), str(snap.scene_id), str(snap.char_id), int(snap.timeline_tick))
        for idx, existing in enumerate(memory.voice_history):
            ex_key = (
                int(existing.episode_num),
                str(existing.scene_id),
                str(existing.char_id),
                int(existing.timeline_tick),
            )
            if ex_key == key:
                memory.voice_history[idx] = snap
                return
        memory.voice_history.append(snap)

    for sc in episode_plan.scenes:
        if bool(getattr(sc, "is_flashback", False)) or getattr(sc, "flashback_target_tick", None) is not None:
            continue

        eff_tick = resolve_effective_tick(sc, episode_plan)
        comp_key = f"ep_{ep_num:03d}::{sc.scene_id}"

        # Derive active speakers
        if sc.active_speakers:
            active_speakers = list(sc.active_speakers)
        elif sc.dialogue_turns:
            active_speakers = list(
                dict.fromkeys(
                    str(t.speaker_id).strip()
                    for t in sc.dialogue_turns
                    if bool(getattr(t, "speaking_in_reality", True)) and str(t.speaker_id or "").strip()
                )
            )
        else:
            sp_cid = _resolve_speaker_char_id("", sc.speaker_name, bible)
            if sp_cid:
                active_speakers = [sp_cid]
            elif sc.speaker_name and sc.speaker_name.strip().lower() != "narrator":
                active_speakers = [sc.speaker_name.strip()]
            else:
                active_speakers = []

        # 1. Resolve scene wardrobes (sticky daily vs event-only) & persist SceneStateSnapshot
        resolved_wardrobes = resolve_scene_wardrobes(
            sc,
            bible,
            memory,
            running_daily_wardrobes=memory.wardrobe_states,
        )
        memory.scene_states[comp_key] = SceneStateSnapshot(
            scene_id=sc.scene_id,
            episode_num=ep_num,
            timeline_tick=int(eff_tick),
            setting_key=sc.setting_key,
            location_epoch_id=sc.location_epoch_id,
            active_characters=list(sc.characters_present),
            active_speakers=active_speakers,
            battlefield_alive_roster=list(sc.battlefield_alive_roster),
            battlefield_fallen_roster=list(sc.battlefield_fallen_roster),
            battlefield_detached_roster=list(sc.battlefield_detached_roster),
            active_wardrobes=resolved_wardrobes,
        )

        # Collect scene character IDs (non-narrator)
        scene_cids: list[str] = []
        seen_cids: set[str] = set()
        for cid in [
            *(sc.characters_present or []),
            *list((sc.persisted_age_stages or {}).keys()),
            *list((sc.persisted_voice_states or {}).keys()),
        ]:
            c_str = str(cid or "").strip()
            if c_str and c_str.lower() != "narrator" and c_str not in seen_cids:
                seen_cids.add(c_str)
                scene_cids.append(c_str)

        for cid in scene_cids:
            if cid in (sc.characters_present or []):
                memory.character_states[cid] = (
                    f"Xuất hiện tại {sc.setting_key} trong Tập {ep_num} ({sc.scene_id})."
                )

            # 2. Age state persistence (age_stages + age_snapshots)
            prof = bible.characters.get(cid) if bible is not None else None
            tl = bible.age_timelines.get(cid) if bible is not None else None
            milestone = tl.resolve_at_tick(eff_tick) if tl is not None else None

            stage = ""
            pitch_semi = 0.0
            cadence_rate = 1.0
            if milestone is not None:
                stage = str(milestone.age_stage or "").strip()
                pitch_semi = float(milestone.vocal_pitch_semitones or 0.0)
                cadence_rate = float(milestone.vocal_cadence_rate or 1.0)
            elif sc.persisted_age_stages.get(cid):
                stage = str(sc.persisted_age_stages[cid]).strip()
            elif memory.age_stages.get(cid):
                stage = str(memory.age_stages[cid]).strip()
            elif prof is not None:
                if prof.voice_role == VoiceRole.ELDER.value:
                    stage = VoiceAgeGroup.ELDER.value
                elif prof.voice_role in {VoiceRole.MALE_LEAD.value, VoiceRole.FEMALE_LEAD.value}:
                    stage = VoiceAgeGroup.YOUNG.value
                else:
                    stage = VoiceAgeGroup.ADULT.value

            if stage:
                memory.age_stages[cid] = stage
                memory.age_snapshots.setdefault(cid, {})[int(eff_tick)] = stage
                sc.persisted_age_stages[cid] = stage

            # 3. Voice state persistence (voice_states + voice_history)
            existing_vs = (sc.persisted_voice_states or {}).get(cid)
            if existing_vs is not None:
                vs = VoiceStateSnapshot(
                    char_id=cid,
                    timeline_tick=int(existing_vs.timeline_tick or eff_tick),
                    voice_profile_id=existing_vs.voice_profile_id,
                    region=existing_vs.region or VoiceRegion.BAC.value,
                    age_stage=existing_vs.age_stage or stage,
                    pitch_semitones=float(existing_vs.pitch_semitones),
                    cadence_rate=float(existing_vs.cadence_rate),
                    voice_quality_tags=list(existing_vs.voice_quality_tags),
                    episode_num=ep_num,
                    scene_id=sc.scene_id,
                )
            else:
                turn_vp = ""
                turn_tags: list[str] = []
                for turn in sc.dialogue_turns or []:
                    if str(turn.speaker_id or "").strip() == cid:
                        if not turn_vp and turn.voice_profile_id:
                            turn_vp = str(turn.voice_profile_id).strip()
                        if turn.emotion_tag and turn.emotion_tag != "neutral" and turn.emotion_tag not in turn_tags:
                            turn_tags.append(str(turn.emotion_tag))
                vp_id = turn_vp or (str(prof.voice_profile_id).strip() if prof is not None else "")
                vs = VoiceStateSnapshot(
                    char_id=cid,
                    timeline_tick=int(eff_tick),
                    voice_profile_id=vp_id,
                    region=VoiceRegion.BAC.value,
                    age_stage=stage,
                    pitch_semitones=pitch_semi,
                    cadence_rate=cadence_rate,
                    voice_quality_tags=turn_tags,
                    episode_num=ep_num,
                    scene_id=sc.scene_id,
                )
            sc.persisted_voice_states[cid] = vs
            memory.voice_states[cid] = VoiceStateSnapshot.from_dict(vs.to_dict())
            _upsert_voice_history(VoiceStateSnapshot.from_dict(vs.to_dict()))

        # 4. Battlefield roster sync
        roster = memory.battlefield_roster_state if isinstance(memory.battlefield_roster_state, dict) else {}
        fallen_list = list(
            dict.fromkeys(
                [str(c).strip() for c in (roster.get("fallen") or []) if str(c).strip()]
                + [str(c).strip() for c in (sc.battlefield_fallen_roster or []) if str(c).strip()]
            )
        )
        fallen_lookup = set(fallen_list)

        detached_list: list[str] = []
        for c in roster.get("detached") or []:
            c_str = str(c).strip()
            if c_str and c_str not in fallen_lookup and not _is_rejoined_in_scene(c_str, sc) and c_str not in detached_list:
                detached_list.append(c_str)
        for c in sc.battlefield_detached_roster or []:
            c_str = str(c).strip()
            if c_str and c_str not in fallen_lookup and c_str not in detached_list:
                detached_list.append(c_str)
        detached_lookup = set(detached_list)

        if sc.battlefield_alive_roster:
            alive_list = [
                str(c).strip()
                for c in sc.battlefield_alive_roster
                if str(c).strip() and str(c).strip() not in fallen_lookup and str(c).strip() not in detached_lookup
            ]
        else:
            alive_list = [
                str(c).strip()
                for c in (roster.get("alive") or [])
                if str(c).strip() and str(c).strip() not in fallen_lookup and str(c).strip() not in detached_lookup
            ]
        memory.battlefield_roster_state = {
            "alive": list(dict.fromkeys(alive_list)),
            "fallen": fallen_list,
            "detached": detached_list,
        }

    memory.updated_at = utc_now_iso()
    return memory


def enforce_tier_distribution(scenes: list[SceneSpec]) -> list[SceneSpec]:
    """Normalize scene tiers to ~25% TIER_S, ~35% TIER_A, ~40% TIER_B for multi-scene episodes (>=4)."""
    n = len(scenes)
    if n == 0:
        return scenes
    if n < 4:
        for sc in scenes:
            if sc.scene_tier not in {SceneTier.TIER_S.value, SceneTier.TIER_A.value, SceneTier.TIER_B.value}:
                sc.scene_tier = SceneTier.TIER_A.value
        return scenes

    n_s = max(1, round(n * 0.25))
    n_a = max(1, round(n * 0.35))
    n_b = n - n_s - n_a
    if n_b < 1:
        if n_a > 1:
            n_a -= 1
            n_b += 1
        elif n_s > 1:
            n_s -= 1
            n_b += 1

    scored: list[tuple[float, int, SceneSpec]] = []
    for idx, sc in enumerate(scenes):
        score = 0.0
        if sc.scene_tier == SceneTier.TIER_S.value:
            score += 5.0
        elif sc.scene_tier == SceneTier.TIER_A.value:
            score += 2.5
        score += len(sc.sfx_cues) * 1.2
        if "camera_shake" in sc.vfx_effects or sc.camera_motion == "camera_shake":
            score += 2.0
        if "sword_aura" in sc.vfx_effects or "lightning" in sc.vfx_effects:
            score += 1.2
        if sc.speaker_role in {VoiceRole.MALE_LEAD.value, VoiceRole.FEMALE_LEAD.value, VoiceRole.VILLAIN.value}:
            score += 0.9
        # Slight preference for climax near end/middle
        if idx >= n - 2 or idx == n // 2:
            score += 0.6
        scored.append((score, -idx, sc))

    scored.sort(key=lambda item: (item[0], item[1]), reverse=True)
    for rank, (_, _, sc) in enumerate(scored):
        if rank < n_s:
            sc.scene_tier = SceneTier.TIER_S.value
        elif rank < n_s + n_a:
            sc.scene_tier = SceneTier.TIER_A.value
        else:
            sc.scene_tier = SceneTier.TIER_B.value
    return scenes


def _is_pilot_xianxia(config: ProjectConfig, idea_text: str) -> bool:
    low = idea_text.lower()
    if config.project_slug == "pilot_huyenhuyen":
        return True
    if any(kw in low for kw in ("thiên kiếp", "thanh vân", "vạn kiếm", "pilot", "huyền huyễn")):
        return True
    return config.genre_id == "xianxia_3d_cg" and not low.strip()


def _build_pilot_ep1_blueprint() -> tuple[str, str, str, list[dict[str, Any]]]:
    title = "Thiên Kiếp Thanh Vân Sơn"
    synopsis = (
        "Giữa đêm linh khí dị biến trên đỉnh Thanh Vân Sơn, Lâm Hạo và Tô Linh Nhi phát hiện "
        "phong ấn Linh Thụ rạn nứt khi Ma Tôn Huyết Ảnh dẫn huyết vụ tiến công."
    )
    bgm = BgmMood.XIANXIA_EPIC.value
    rows = [
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "spirit_tree",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "lam_hao"],
            "cam": "orbit_drift",
            "vfx": ["spirit_mist", "embers"],
            "sfx": [SfxTag.BELL_CHIME.value],
            "text": (
                "Ngàn năm qua, dãy Thanh Vân Sơn ẩn mình trong biển mây cuồn cuộn, nơi cổ thụ Linh Thụ "
                "lặng lẽ giữ vững long mạch thiên địa. Đêm nay, ánh sao bỗng đổi sắc đỏ sẫm, báo hiệu "
                "một hồi thiên kiếp chưa từng có sắp giáng xuống nhân gian."
            ),
            "prompt": "Wide cinematic 3D xianxia view of ancient bioluminescent spirit tree over misty Thanh Van mountain valley at midnight",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "spirit_tree",
            "role": VoiceRole.MALE_LEAD.value,
            "speaker": "Lâm Hạo",
            "chars": ["lam_hao"],
            "cam": "zoom_in",
            "vfx": ["spirit_mist", "sword_aura"],
            "sfx": [SfxTag.AURA_BURST.value],
            "text": (
                "Lâm Hạo đứng dưới tán cây cổ thụ, bàn tay khẽ siết chuôi Thanh Vân Cổ Kiếm khi luồng hàn khí "
                "từ lòng đất bốc lên cuồn cuộn. Chàng trầm giọng nói rằng mạch linh khí đang rạn vỡ, "
                "nếu chậm một khắc thì toàn bộ hộ sơn đại trận sẽ sụp đổ."
            ),
            "prompt": "Lam Hao standing beneath glowing spirit tree roots, cyan sword aura shimmering around his hand, determined expression",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "spirit_tree",
            "role": VoiceRole.FEMALE_LEAD.value,
            "speaker": "Tô Linh Nhi",
            "chars": ["to_linh_nhi", "lam_hao"],
            "cam": "pan_right",
            "vfx": ["spirit_mist", "petals_bokeh"],
            "sfx": [SfxTag.BELL_CHIME.value],
            "text": (
                "Tô Linh Nhi nhẹ bước qua màn sương bạc, dải lụa ngọc bích tung bay theo từng nhịp kết ấn "
                "trên đầu ngón tay. Nàng nhắc Lâm Hạo đừng khinh suất hành động, bởi dưới đáy vực Linh Tuyền "
                "vừa vang lên tiếng gầm của huyết ấn cổ xưa."
            ),
            "prompt": "To Linh Nhi casting pale-jade barrier sigils beside Lam Hao under glowing canopy, soft golden petals and mist",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "ancestral_hall",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "huyen_co"],
            "cam": "pan_left",
            "vfx": ["embers", "spirit_mist"],
            "sfx": [SfxTag.BELL_CHIME.value],
            "text": (
                "Trong Tổ Đường cổ kính của Thanh Vân Môn, hàng trăm ngọn trường minh đăng bỗng đồng loạt "
                "rung lắc dữ dội giữa làn khói trầm hương. Những bức phù điêu rồng phượng trên cột gỗ lim "
                "phát ra thanh âm rạn nứt lạnh lẽo như lời cảnh báo từ thượng cổ."
            ),
            "prompt": "Interior of ancient timber ancestral hall with flickering amber lanterns, rising incense haze, glowing dragon pillars",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "ancestral_hall",
            "role": VoiceRole.ELDER.value,
            "speaker": "Trưởng Lão Huyền Cơ",
            "chars": ["huyen_co", "lam_hao", "to_linh_nhi"],
            "cam": "zoom_in",
            "vfx": ["spirit_mist"],
            "sfx": [SfxTag.AURA_BURST.value],
            "text": (
                "Trưởng Lão Huyền Cơ phất nhẹ phất trần, ánh mắt thâm sâu nhìn thấu màn đêm ngoài điện. "
                "Lão truyền lệnh hai đệ tử lập tức khởi động Vạn Kiếm Trận Đồ, bởi Ma Tôn Huyết Ảnh "
                "đã phá vỡ tầng phong ấn thứ bảy ở Bắc Lĩnh."
            ),
            "prompt": "Elder Huyen Co in midnight-indigo star-charted Daoist robe holding whisk inside lantern-lit ancestral hall",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "grand_palace",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator"],
            "cam": "tilt_up",
            "vfx": ["spirit_mist", "embers"],
            "sfx": [SfxTag.WAR_DRUM.value],
            "text": (
                "Trên Thanh Vân Đại Điện cao vút tầng mây, chuông cảnh giới vang vọng chín hồi chấn động "
                "khắp bảy ngọn linh phong. Hàng trăm đệ tử áo xanh đồng loạt ngự kiếm phi hành, kết thành "
                "luồng lưu quang rực sáng giữa bầu trời đầy mây đen."
            ),
            "prompt": "Monumental multi-tiered xianxia palace rooftops above sea of clouds, golden rim light, disciples flying on swords",
        },
        {
            "tier": SceneTier.TIER_S.value,
            "setting": "rainy_sword_night",
            "role": VoiceRole.VILLAIN.value,
            "speaker": "Ma Tôn Huyết Ảnh",
            "chars": ["huyet_anh"],
            "cam": "camera_shake",
            "vfx": ["night_rain", "lightning", "embers", "camera_shake"],
            "sfx": [SfxTag.THUNDER.value, SfxTag.AURA_BURST.value],
            "text": (
                "Sấm sét xé toạc bầu trời đêm trên đỉnh Đoạn Kiếm, Ma Tôn Huyết Ảnh đạp sóng huyết vụ "
                "giáng lâm giữa cơn mưa xối xả. Hắn ngạo nghễ tuyên bố đêm nay Thanh Vân Môn sẽ hóa tro tàn, "
                "còn Linh Thụ ngàn năm phải thuộc về Ma Tông."
            ),
            "prompt": "Demon Lord Huyet Anh in spiked obsidian armor and crimson cape on jagged cliff in storm, red lightning and rain",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "rainy_sword_night",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "lam_hao", "huyet_anh"],
            "cam": "pan_right",
            "vfx": ["night_rain", "spirit_mist"],
            "sfx": [SfxTag.WAR_DRUM.value],
            "text": (
                "Mưa lớn trút xuống vách đá đen thẫm, hòa lẫn cùng tiếng gió rít qua khe núi như tiếng "
                "gào thét của hàng vạn oan hồn. Thế trận đối đầu giữa chính đạo Thanh Vân và huyết ma "
                "tức khắc bước vào khoảnh khắc sinh tử ngàn cân treo sợi tóc."
            ),
            "prompt": "Wide stormy cliffside standoff between cyan-glowing Thanh Van disciples and crimson demonic mist in pouring rain",
        },
        {
            "tier": SceneTier.TIER_S.value,
            "setting": "rainy_sword_night",
            "role": VoiceRole.MALE_LEAD.value,
            "speaker": "Lâm Hạo",
            "chars": ["lam_hao", "huyet_anh"],
            "cam": "camera_shake",
            "vfx": ["night_rain", "sword_aura", "lightning", "camera_shake"],
            "sfx": [SfxTag.SWORD_SLASH.value, SfxTag.THUNDER.value],
            "text": (
                "Lâm Hạo rút vỏ Thanh Vân Cổ Kiếm, một đạo kiếm quang thanh lam rực sáng xẻ đôi màn mưa "
                "lao thẳng về phía Ma Tôn. Tiếng kim khí va chạm vang dội như sấm nổ, đẩy lùi vòng huyết sát "
                "đang cuộn trào quanh đỉnh núi."
            ),
            "prompt": "Lam Hao unleashing radiant cyan sword aura arc against Huyet Anh blood-flame greatsword in stormy night",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "grand_palace",
            "role": VoiceRole.FEMALE_LEAD.value,
            "speaker": "Tô Linh Nhi",
            "chars": ["to_linh_nhi"],
            "cam": "zoom_in",
            "vfx": ["spirit_mist", "sword_aura"],
            "sfx": [SfxTag.AURA_BURST.value],
            "text": (
                "Phía sau trận tuyến, Tô Linh Nhi dốc toàn bộ chân nguyên rót vào Ngọc Ấn Linh Tuyền, "
                "dựng nên màn chắn ánh vàng bảo hộ Đại Điện. Nàng khẽ gọi tên Lâm Hạo, quyết không để "
                "huyết khí xâm thực vào trung tâm Linh Mạch."
            ),
            "prompt": "To Linh Nhi channeling golden-jade protective dome over Grand Palace courtyard, glowing runes floating",
        },
        {
            "tier": SceneTier.TIER_S.value,
            "setting": "spirit_tree",
            "role": VoiceRole.ELDER.value,
            "speaker": "Trưởng Lão Huyền Cơ",
            "chars": ["huyen_co", "huyet_anh"],
            "cam": "camera_shake",
            "vfx": ["embers", "lightning", "sword_aura", "camera_shake"],
            "sfx": [SfxTag.THUNDER.value, SfxTag.AURA_BURST.value],
            "text": (
                "Trưởng Lão Huyền Cơ kết hợp bảy đạo linh phù kim sắc trấn áp khe nứt dưới gốc Linh Thụ, "
                "đánh bật đòn ám chiêu của Huyết Ảnh. Thế nhưng luồng thiên kiếp từ trên không trung vẫn "
                "tụ lại thành vòng xoáy tím thẫm đầy uy hiếp."
            ),
            "prompt": "Elder Huyen Co summoning seven golden talisman seals over cracking spirit tree roots while purple storm vortex gathers",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "grand_palace",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "lam_hao", "to_linh_nhi"],
            "cam": "orbit_drift",
            "vfx": ["embers", "spirit_mist"],
            "sfx": [SfxTag.WAR_DRUM.value, SfxTag.THUNDER.value],
            "text": (
                "Đêm đầu tiên kết thúc trong ánh chớp rực trời khi Vạn Kiếm Trận chính thức thức tỉnh "
                "trên toàn đỉnh Thanh Vân. Lâm Hạo và Tô Linh Nhi sóng vai nhìn lên tầng mây huyết sắc, "
                "biết rằng trận huyết chiến thực sự chỉ vừa mới bắt đầu."
            ),
            "prompt": "Dramatic cliffhanger wide shot of Lam Hao and To Linh Nhi standing atop palace stairs facing crimson storm vortex",
        },
    ]
    return title, synopsis, bgm, rows


def _build_pilot_ep2_blueprint(memory: StoryMemory) -> tuple[str, str, str, list[dict[str, Any]]]:
    prev_summary = ""
    if memory.episode_summaries:
        prev_summary = str(memory.episode_summaries[-1].get("title") or "Tập 1")
    title = "Huyết Chiến Vạn Kiếm Trận"
    synopsis = (
        f"Tiếp nối biến cố {prev_summary or 'Thiên Kiếp Thanh Vân Sơn'}, Vạn Kiếm Trận toàn khai "
        "khi Lâm Hạo, Tô Linh Nhi và Trưởng Lão Huyền Cơ hợp lực quyết chiến Ma Tôn Huyết Ảnh."
    )
    bgm = BgmMood.BATTLE_INTENSE.value
    rows = [
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "grand_palace",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "lam_hao"],
            "cam": "tilt_up",
            "vfx": ["embers", "spirit_mist"],
            "sfx": [SfxTag.WAR_DRUM.value],
            "text": (
                "Tiếp nối đêm Thiên Kiếp Thanh Vân Sơn chưa kịp lắng dịu, bình minh trên Đại Điện bị nhuộm đỏ "
                "bởi sát khí ngút trời. Hàng vạn thanh linh kiếm cổ từ kiếm trủng đồng loạt bay lên không trung, "
                "xoay tròn tạo thành thiên la địa võng rực sáng."
            ),
            "prompt": "Ten thousand glowing spirit swords rising above Thanh Van Grand Palace under crimson dawn clouds",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "ancestral_hall",
            "role": VoiceRole.ELDER.value,
            "speaker": "Trưởng Lão Huyền Cơ",
            "chars": ["huyen_co", "lam_hao"],
            "cam": "zoom_in",
            "vfx": ["spirit_mist", "embers"],
            "sfx": [SfxTag.BELL_CHIME.value],
            "text": (
                "Trước bàn thờ tổ sư trong Tổ Đường, Trưởng Lão Huyền Cơ trao tâm pháp Vạn Kiếm Quy Tông "
                "cho Lâm Hạo giữ làm trận nhãn. Lão dặn dò chàng phải giữ tâm cảnh thanh minh, dù huyết ma "
                "dùng huyễn thuật tấn công cũng tuyệt đối không được dao động."
            ),
            "prompt": "Elder Huyen Co passing ancient glowing scroll and jade seal to Lam Hao in incense-filled ancestral hall",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "spirit_tree",
            "role": VoiceRole.FEMALE_LEAD.value,
            "speaker": "Tô Linh Nhi",
            "chars": ["to_linh_nhi", "lam_hao"],
            "cam": "pan_left",
            "vfx": ["spirit_mist", "petals_bokeh"],
            "sfx": [SfxTag.AURA_BURST.value],
            "text": (
                "Dưới tán Linh Thụ đang hồi sinh từng tia sáng xanh biếc, Tô Linh Nhi truyền một nửa linh lực "
                "Thanh Liên vào thân kiếm của Lâm Hạo. Nàng mỉm cười kiên nghị khẳng định dù phải đối mặt "
                "với vạn ma đại quân, hai người vẫn sẽ cùng tiến cùng lui."
            ),
            "prompt": "To Linh Nhi channeling luminous lotus spirit light into Lam Hao's sword under bioluminescent spirit tree",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "rainy_sword_night",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "huyet_anh"],
            "cam": "pan_right",
            "vfx": ["night_rain", "lightning"],
            "sfx": [SfxTag.THUNDER.value, SfxTag.WAR_DRUM.value],
            "text": (
                "Phía bên kia hẻm núi Đoạn Kiếm, đại quân huyết ảnh gào thét tiến lên từng bước nặng nề "
                "làm rung chuyển cả sườn đá. Những cột khói đen bốc cao che khuất ánh mặt trời, biến cả "
                "thung lũng Thanh Vân thành chiến trường sinh tử khốc liệt."
            ),
            "prompt": "Dark demonic vanguard marching through stormy canyon beneath flashing crimson lightning",
        },
        {
            "tier": SceneTier.TIER_S.value,
            "setting": "rainy_sword_night",
            "role": VoiceRole.VILLAIN.value,
            "speaker": "Ma Tôn Huyết Ảnh",
            "chars": ["huyet_anh"],
            "cam": "camera_shake",
            "vfx": ["embers", "lightning", "camera_shake"],
            "sfx": [SfxTag.THUNDER.value, SfxTag.AURA_BURST.value],
            "text": (
                "Ma Tôn Huyết Ảnh gầm vang, vung đại đao Huyết Sát chém tan ba lớp kiếm ảnh đầu tiên "
                "của Thanh Vân Trận. Hắn phóng ra chín đầu huyết long gầm thét lao thẳng lên bậc ngọc, "
                "thề nghiền nát cả sư môn Thanh Vân ngay tại trận tiền."
            ),
            "prompt": "Huyet Anh unleashing nine crimson blood dragons from cursed greatsword amidst explosive sparks and storm",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "grand_palace",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "to_linh_nhi"],
            "cam": "orbit_drift",
            "vfx": ["embers", "spirit_mist"],
            "sfx": [SfxTag.WAR_DRUM.value],
            "text": (
                "Sóng xung kích từ đòn công phá làm mái ngói lưu ly rung chuyển, bụi đá bay mù mịt "
                "khắp quảng trường Đại Điện. Các trưởng lão và đệ tử đồng loạt dồn lực giữ vững trận kỳ, "
                "quyết không lùi nửa bước trước cơn cuồng phong huyết sát."
            ),
            "prompt": "Wide epic battle scene on Grand Palace plaza with disciples holding glowing formation banners amid flying embers",
        },
        {
            "tier": SceneTier.TIER_S.value,
            "setting": "grand_palace",
            "role": VoiceRole.MALE_LEAD.value,
            "speaker": "Lâm Hạo",
            "chars": ["lam_hao", "huyet_anh"],
            "cam": "camera_shake",
            "vfx": ["sword_aura", "embers", "lightning", "camera_shake"],
            "sfx": [SfxTag.SWORD_SLASH.value, SfxTag.AURA_BURST.value],
            "text": (
                "Lâm Hạo phi thân lên giữa tâm Vạn Kiếm Trận, hai tay kết ấn triệu hồi vạn đạo kiếm quang "
                "hội tụ thành một thanh cự kiếm thanh lam chọc thẳng trời xanh. Chàng hét lớn tên chiêu thức "
                "Thanh Vân Phá Thiên, giáng đòn sấm sét xuống Ma Tôn."
            ),
            "prompt": "Lam Hao airborne commanding massive radiant cyan giant spirit sword descending toward Huyet Anh",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "spirit_tree",
            "role": VoiceRole.FEMALE_LEAD.value,
            "speaker": "Tô Linh Nhi",
            "chars": ["to_linh_nhi", "huyet_anh"],
            "cam": "zoom_in",
            "vfx": ["sword_aura", "spirit_mist"],
            "sfx": [SfxTag.SWORD_SLASH.value],
            "text": (
                "Thấy Ma Tôn định đánh lén vào gốc Linh Thụ, Tô Linh Nhi tức khắc tung song dao Bích Ngọc "
                "cắt đứt đường rút lui của hắn. Nàng xoay chuyển liên hoàn bảy bước Liên Hoa Bộ, khóa chặt "
                "luồng huyết khí đang tìm cách thoát ra ngoài trận pháp."
            ),
            "prompt": "To Linh Nhi intercepting dark tendrils with twin jade daggers in agile mid-air lotus stance",
        },
        {
            "tier": SceneTier.TIER_A.value,
            "setting": "ancestral_hall",
            "role": VoiceRole.ELDER.value,
            "speaker": "Trưởng Lão Huyền Cơ",
            "chars": ["huyen_co"],
            "cam": "pan_right",
            "vfx": ["embers", "spirit_mist"],
            "sfx": [SfxTag.BELL_CHIME.value, SfxTag.AURA_BURST.value],
            "text": (
                "Tại Tổ Đường, Trưởng Lão Huyền Cơ điểm sáng tinh bàn thượng cổ, truyền toàn bộ hạo nhiên chính khí "
                "tiếp ứng cho hai hậu bối ngoài tiền tuyến. Vầng hào quang kim sắc từ mái điện phóng vút "
                "lên mây, phong tỏa hoàn toàn đường lui của Ma Tôn."
            ),
            "prompt": "Elder Huyen Co activating glowing golden celestial astrolabe sending pillar of light through hall roof",
        },
        {
            "tier": SceneTier.TIER_S.value,
            "setting": "rainy_sword_night",
            "role": VoiceRole.MALE_LEAD.value,
            "speaker": "Lâm Hạo",
            "chars": ["lam_hao", "to_linh_nhi", "huyet_anh"],
            "cam": "camera_shake",
            "vfx": ["sword_aura", "lightning", "embers", "camera_shake"],
            "sfx": [SfxTag.SWORD_SLASH.value, SfxTag.THUNDER.value, SfxTag.AURA_BURST.value],
            "text": (
                "Khoảnh khắc Vạn Kiếm hợp nhất, Lâm Hạo và Tô Linh Nhi đồng thời xuất chiêu đánh trúng "
                "hộ tâm kính của Huyết Ảnh trong tiếng nổ long trời lở đất. Bầu trời đêm nứt toác bởi "
                "ánh kiếm quang rực rỡ, xé tan màn huyết vụ bao phủ suốt nhiều canh giờ."
            ),
            "prompt": "Climactic explosion of cyan-gold sword light shattering Huyet Anh crimson shield in lightning storm",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "spirit_tree",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "huyet_anh"],
            "cam": "pan_left",
            "vfx": ["spirit_mist", "embers"],
            "sfx": [SfxTag.AURA_BURST.value],
            "text": (
                "Huyết Ảnh trọng thương hóa thành một tia huyết quang xuyên qua khe vực trốn thoát, "
                "để lại lời thề phục hận vang vọng giữa núi rừng. Dưới gốc Linh Thụ, những tán lá ngọc "
                "dần tỏa sáng ôn hòa trở lại khi trận pháp khép kín vết rạn."
            ),
            "prompt": "Crimson streak vanishing into distant abyss while bioluminescent spirit tree leaves glow peacefully",
        },
        {
            "tier": SceneTier.TIER_B.value,
            "setting": "grand_palace",
            "role": VoiceRole.NARRATOR.value,
            "speaker": "Narrator",
            "chars": ["narrator", "lam_hao", "to_linh_nhi", "huyen_co"],
            "cam": "orbit_drift",
            "vfx": ["spirit_mist", "petals_bokeh"],
            "sfx": [SfxTag.BELL_CHIME.value],
            "text": (
                "Ánh bình minh đầu tiên rọi xuống Thanh Vân Đại Điện sau đại chiến, phủ lên từng bậc ngọc "
                "một sắc vàng ấm áp. Lâm Hạo thu kiếm vào vỏ, cùng Tô Linh Nhi hướng mắt về phương bắc, "
                "sẵn sàng cho hành trình truy tìm bí mật ma ấn ở hồi tiếp theo."
            ),
            "prompt": "Golden sunrise over repaired Thanh Van Grand Palace, Lam Hao and To Linh Nhi looking toward northern horizon",
        },
    ]
    return title, synopsis, bgm, rows


def _scene_duration_floor(text: str, base_target: float) -> float:
    words = len(text.split())
    spoken_est = words / 3.9 + 0.8
    return round(max(11.5, base_target, spoken_est), 2)


def _rows_to_scenes(
    rows: list[dict[str, Any]],
    scenes_per_episode: int,
    target_episode_sec: float,
    default_bgm: str,
) -> list[SceneSpec]:
    total = max(1, int(scenes_per_episode))
    per_scene_target = max(11.5, float(target_episode_sec) / total)
    out: list[SceneSpec] = []
    for idx in range(1, total + 1):
        tpl = rows[(idx - 1) % len(rows)]
        text = str(tpl["text"]).strip()
        if idx > len(rows):
            text = f"{text} Khí thế chuyển mình sang hồi thứ {idx}, tiếp nối mạch truyện đang dâng cao."
        dur = _scene_duration_floor(text, per_scene_target)
        out.append(
            SceneSpec(
                scene_id=f"scene_{idx:03d}",
                scene_index=idx,
                scene_tier=str(tpl["tier"]),
                setting_key=str(tpl["setting"]),
                speaker_role=str(tpl["role"]),
                speaker_name=str(tpl["speaker"]),
                narration_text=text,
                subtitle_text=text,
                visual_prompt=str(tpl["prompt"]),
                characters_present=list(tpl["chars"]),
                camera_motion=str(tpl["cam"]),
                vfx_effects=list(tpl["vfx"]),
                sfx_cues=list(tpl["sfx"]),
                bgm_mood=default_bgm,
                target_duration_sec=dur,
            )
        )
    return enforce_tier_distribution(out)


def _build_generic_episode_plan(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    ep_num: int,
    seed_text: str,
    scenes_per_episode: int,
    target_episode_sec: float,
    *,
    ep_title_override: str = "",
) -> EpisodePlan:
    preset = _get_preset_safe(config.genre_id, config=config)
    settings = _SETTING_ROTATION_BY_GENRE.get(
        preset.preset_id, ["spirit_tree", "ancestral_hall", "grand_palace", "rainy_sword_night"]
    )
    char_list = [c for cid, c in bible.characters.items() if cid != "narrator"]
    if not char_list:
        char_list = list(_default_genre_characters(preset.preset_id).values())

    role_cycle = [
        VoiceRole.NARRATOR.value,
        VoiceRole.MALE_LEAD.value,
        VoiceRole.FEMALE_LEAD.value,
        VoiceRole.ELDER.value,
        VoiceRole.VILLAIN.value,
    ]
    cameras = ["orbit_drift", "zoom_in", "pan_right", "pan_left", "tilt_up", "camera_shake"]
    sfx_pool = [
        [SfxTag.BELL_CHIME.value],
        [SfxTag.AURA_BURST.value],
        [SfxTag.SWORD_SLASH.value],
        [SfxTag.WAR_DRUM.value],
        [SfxTag.THUNDER.value],
    ]

    clean_seed = " ".join(seed_text.split())
    seed_snippet = clean_seed[:180] if clean_seed else f"Hành trình mới tại {bible.title}"
    prev_ref = ""
    if memory.episode_summaries:
        last_ep = memory.episode_summaries[-1]
        prev_ref = f"Tiếp nối biến cố {last_ep.get('title', 'tập trước')}, "

    total = max(1, int(scenes_per_episode))
    per_scene = max(11.5, float(target_episode_sec) / total)
    scenes: list[SceneSpec] = []

    for idx in range(1, total + 1):
        role = role_cycle[(idx - 1) % len(role_cycle)]
        speaker_prof = next(
            (c for c in bible.characters.values() if c.voice_role == role),
            char_list[(idx - 1) % len(char_list)],
        )
        setting = settings[(idx - 1) % len(settings)]
        cam = cameras[(idx - 1) % len(cameras)]
        vfx = list(preset.default_vfx)
        if cam == "camera_shake" and "camera_shake" not in vfx:
            vfx.append("camera_shake")
        sfx = list(sfx_pool[(idx - 1) % len(sfx_pool)])

        if idx == 1:
            narration = (
                f"{prev_ref}tại bối cảnh {setting.replace('_', ' ')}, câu chuyện mở ra quanh {seed_snippet}. "
                f"Ánh sáng và không khí chuyển biến báo hiệu bước ngoặt quan trọng sắp diễn ra ngay trước mắt."
            )
        elif idx == total:
            narration = (
                f"{speaker_prof.name} khép lại hồi thứ {ep_num} trong dư âm căng thẳng và kỳ vọng lớn lao. "
                f"Mọi manh mối từ {seed_snippet[:80]} bắt đầu quy tụ, mở đường cho cao trào ở tập kế tiếp."
            )
        else:
            narration = (
                f"Trong khung cảnh {setting.replace('_', ' ')}, {speaker_prof.name} tiếp tục đối diện thử thách "
                f"liên quan đến {seed_snippet[:90]}. Từng câu nói và cử chỉ đều đẩy nhịp cảm xúc tiến gần "
                f"đến điểm bùng nổ của tập {ep_num}."
            )

        words = narration.split()
        if len(words) < 34:
            narration = (
                f"{narration} Dòng chảy thời gian không ngừng thúc giục từng nhân vật đưa ra lựa chọn dứt khoát."
            )
        dur = _scene_duration_floor(narration, per_scene)
        chars_present = [speaker_prof.char_id] if speaker_prof.char_id in bible.characters else []
        if role != VoiceRole.NARRATOR.value and char_list:
            lead_id = char_list[0].char_id
            if lead_id not in chars_present:
                chars_present.append(lead_id)

        scenes.append(
            SceneSpec(
                scene_id=f"scene_{idx:03d}",
                scene_index=idx,
                scene_tier=SceneTier.TIER_S.value if cam == "camera_shake" else SceneTier.TIER_A.value,
                setting_key=setting,
                speaker_role=role,
                speaker_name=speaker_prof.name,
                narration_text=narration,
                subtitle_text=narration,
                visual_prompt=(
                    f"{preset.visual_style_prompt}; setting {setting}; featuring {speaker_prof.name} "
                    f"({speaker_prof.appearance_locked})"
                ),
                characters_present=chars_present,
                camera_motion=cam,
                vfx_effects=vfx,
                sfx_cues=sfx,
                bgm_mood=preset.bgm_mood,
                target_duration_sec=dur,
            )
        )

    scenes = enforce_tier_distribution(scenes)
    ep_title = ep_title_override.strip() or f"Tập {ep_num}: {bible.title}"
    return EpisodePlan(
        episode_num=ep_num,
        episode_code=f"ep_{ep_num:03d}",
        title=ep_title,
        synopsis=f"{prev_ref}{seed_snippet}",
        bgm_mood=preset.bgm_mood,
        scenes=scenes,
        created_at=utc_now_iso(),
    )


def _extract_json_block(raw_text: str) -> Any:
    text = raw_text.strip()
    if "```" in text:
        match = re.search(r"```(?:json)?\s*([\s\S]*?)```", text, re.I)
        if match:
            text = match.group(1).strip()
    return json.loads(text)


def _normalize_episode_from_dict(
    raw_ep: dict[str, Any],
    ep_num: int,
    config: ProjectConfig,
    bible: WorldBible,
) -> EpisodePlan:
    preset = _get_preset_safe(config.genre_id, config=config)
    ep_data = dict(raw_ep)
    ep_data["episode_num"] = ep_num
    ep_data["episode_code"] = f"ep_{ep_num:03d}"
    ep_data.setdefault("bgm_mood", preset.bgm_mood)
    ep = EpisodePlan.from_dict(ep_data)

    for prof in bible.characters.values():
        ensure_character_visual_dna(prof, preset.preset_id)

    valid_roles = {r.value for r in VoiceRole}
    for i, sc in enumerate(ep.scenes, start=1):
        sc.scene_index = i
        if not sc.scene_id:
            sc.scene_id = f"scene_{i:03d}"
        if sc.speaker_role not in valid_roles:
            sc.speaker_role = VoiceRole.NARRATOR.value
        if not sc.subtitle_text:
            sc.subtitle_text = sc.narration_text
        if not sc.bgm_mood:
            sc.bgm_mood = ep.bgm_mood
        if sc.target_duration_sec <= 0.0:
            sc.target_duration_sec = 12.0
        # Map unknown characters into bible if possible
        normalized_chars: list[str] = []
        for cid in sc.characters_present:
            if cid in bible.characters:
                ensure_character_visual_dna(bible.characters[cid], preset.preset_id)
                normalized_chars.append(cid)
            else:
                matched = next(
                    (k for k, v in bible.characters.items() if v.name.lower() == cid.lower()),
                    None,
                )
                if matched:
                    ensure_character_visual_dna(bible.characters[matched], preset.preset_id)
                    normalized_chars.append(matched)
                else:
                    new_prof = CharacterProfile(
                        char_id=cid,
                        name=cid.replace("_", " ").title(),
                        voice_role=sc.speaker_role,
                        appearance_locked=f"Consistent character design for {cid}",
                        outfit_locked=f"Consistent {preset.display_name} costume",
                    )
                    ensure_character_visual_dna(new_prof, preset.preset_id)
                    bible.characters[cid] = new_prof
                    normalized_chars.append(cid)
        sc.characters_present = normalized_chars

    ep.scenes = enforce_tier_distribution(ep.scenes)
    _enrich_episode_prompts(ep, config, bible)
    validate_episode_continuity(ep, bible, strict=False)
    return ep


_CAMERA_MOTION_PROMPT_MAP: dict[str, str] = {
    "zoom_in": "slow cinematic camera push-in",
    "slow_push_in": "slow cinematic camera push-in",
    "tilt_up": "heroic upward crane reveal",
    "heroic_crane_up": "heroic upward crane reveal",
    "orbit_drift": "smooth lateral orbital camera drift",
    "lateral_orbit": "smooth lateral orbital camera drift",
    "pan_left": "smooth cinematic camera pan left",
    "pan_right": "smooth cinematic camera pan right",
    "camera_shake": "dynamic handheld combat camera shake, high-energy motion",
    "combat_shake": "dynamic handheld combat camera shake, high-energy motion",
}


def _enrich_scene_prompts(
    scene: SceneSpec,
    bible: WorldBible,
    style_prompt: str,
) -> SceneSpec:
    """Populate scene.image_prompt_en and scene.video_prompt_en from preset, location, and 7-key visual_dna_en."""
    genre_id = bible.genre_id or "xianxia_3d_cg"
    char_bits: list[str] = []
    lead_subject_name = "The protagonist"
    for cid in scene.characters_present:
        prof = bible.characters.get(cid)
        if prof is None or _is_voice_only_character(prof):
            continue
        if lead_subject_name == "The protagonist" and prof.name:
            lead_subject_name = prof.name
        ensure_character_visual_dna(prof, genre_id)
        dna_text = prof.visual_dna_prompt()
        if dna_text:
            char_bits.append(f"{prof.name} ({dna_text})")

    if lead_subject_name == "The protagonist" and scene.speaker_name and scene.speaker_name.lower() != "narrator":
        lead_subject_name = scene.speaker_name

    loc_raw = bible.locations.get(scene.setting_key, "")
    loc_en = _DEFAULT_LOCATIONS_EN.get(scene.setting_key, "")
    setting_desc = separate_paired_concepts(loc_en or loc_raw or scene.setting_key.replace("_", " "))
    if scene.location_epoch_id and bible.location_epochs.get(scene.setting_key):
        ep_match = next(
            (e for e in bible.location_epochs[scene.setting_key] if e.epoch_id == scene.location_epoch_id),
            None,
        )
        if ep_match is not None and ep_match.delta_prompt_en.strip():
            setting_desc = separate_paired_concepts(f"{setting_desc}; {ep_match.delta_prompt_en.strip()}")

    action = separate_paired_concepts(
        (scene.visual_prompt or "").strip() or f"dramatic scene in {scene.setting_key.replace('_', ' ')}"
    )
    vfx_list = [v.replace("_", " ") for v in (scene.vfx_effects or []) if v]
    vfx_desc = ", ".join(vfx_list)

    blocking = resolve_spatial_blocking(
        scene.narration_text,
        scene.visual_prompt,
        scene.setting_key,
        subject_name=lead_subject_name,
        characters_present=scene.characters_present,
    )

    if not scene.image_prompt_en.strip():
        parts = [
            separate_paired_concepts(style_prompt.strip()),
            f"Setting: {setting_desc}",
        ]
        if blocking.setting_directive:
            parts.append(blocking.setting_directive)
        if blocking.overrides_frontal_speaking and blocking.camera_directive:
            parts.append(f"Composition: {blocking.camera_directive}")
        parts.append(f"Scene: {action}")
        if blocking.overrides_frontal_speaking and blocking.actor_gaze_directive:
            parts.append(f"Blocking: {blocking.actor_gaze_directive}")
        if char_bits:
            parts.append("Characters: " + "; ".join(char_bits))
        if vfx_desc:
            parts.append(f"Atmospheric FX: {vfx_desc}")
        if _is_3d_cg_style(style_prompt):
            parts.append("cinematic composition, ultra detailed 3D CG render, volumetric lighting, no text, no watermark")
        else:
            parts.append("cinematic composition, photorealistic live-action film texture, natural lighting, no text, no watermark")
        scene.image_prompt_en = separate_paired_concepts(", ".join(p for p in parts if p))
    else:
        scene.image_prompt_en = separate_paired_concepts(scene.image_prompt_en)

    if not scene.video_prompt_en.strip():
        cam_phrase = (
            blocking.camera_directive
            if blocking.overrides_frontal_speaking and blocking.camera_directive
            else _CAMERA_MOTION_PROMPT_MAP.get(
                (scene.camera_motion or "").strip().lower(),
                "smooth cinematic camera motion",
            )
        )
        vparts = [
            cam_phrase,
            separate_paired_concepts(style_prompt.strip()),
            f"Setting: {setting_desc}",
        ]
        if blocking.setting_directive:
            vparts.append(blocking.setting_directive)
        vparts.append(f"Action: {action}")
        if blocking.overrides_frontal_speaking and blocking.actor_gaze_directive:
            vparts.append(f"Blocking: {blocking.actor_gaze_directive}")
        if char_bits:
            vparts.append("Characters: " + "; ".join(char_bits))
        if vfx_desc:
            vparts.append(f"Dynamic FX: {vfx_desc}")
        if _is_3d_cg_style(style_prompt):
            vparts.append("fluid temporal motion, 3D CG animation, no text, no watermark")
        else:
            vparts.append("fluid 24fps temporal motion, authentic live-action cinematography, no text, no watermark")
        scene.video_prompt_en = separate_paired_concepts(", ".join(p for p in vparts if p))
    else:
        scene.video_prompt_en = separate_paired_concepts(scene.video_prompt_en)

    return scene


def _enrich_episode_prompts(
    ep: EpisodePlan,
    config: ProjectConfig,
    bible: WorldBible,
) -> EpisodePlan:
    preset = _get_preset_safe(config.genre_id or bible.genre_id, config=config)
    for sc in ep.scenes:
        _enrich_scene_prompts(sc, bible, preset.visual_style_prompt)
    return ep


def _try_router_plan(
    router: SmartAIRouter,
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    prompt_context: str,
    num_episodes: int,
    scenes_per_episode: int,
    target_episode_sec: float,
) -> list[EpisodePlan] | None:
    preset = _get_preset_safe(config.genre_id, config=config)
    chars_summary = ", ".join(f"{cid} ({c.name}, {c.voice_role})" for cid, c in bible.characters.items())
    mem_summary = json.dumps(memory.episode_summaries[-3:], ensure_ascii=False)
    prompt = (
        f"Generate a valid JSON object {{\"episodes\": [...]}} with {num_episodes} episodes, "
        f"each containing {scenes_per_episode} scenes for Vietnamese cinematic studio.\n"
        f"Title: {bible.title}; Genre: {preset.display_name}; Target episode sec: {target_episode_sec}.\n"
        f"Locked characters: {chars_summary}.\n"
        f"Prior memory: {mem_summary}.\n"
        f"Story source:\n{prompt_context[:3000]}\n"
        "Return ONLY JSON with fields: episode_num, title, synopsis, bgm_mood, scenes "
        "(scene_id, scene_index, scene_tier, setting_key, speaker_role, speaker_name, "
        "narration_text, visual_prompt, characters_present, camera_motion, vfx_effects, sfx_cues, target_duration_sec)."
    )
    try:
        res = router.generate(prompt, system="Return strict UTF-8 JSON only.", timeout=35.0)
        if not isinstance(res, dict) or not res.get("ok") or not res.get("text"):
            return None
        parsed = _extract_json_block(str(res["text"]))
        raw_eps = parsed.get("episodes") if isinstance(parsed, dict) else parsed
        if not isinstance(raw_eps, list) or not raw_eps:
            return None
        plans: list[EpisodePlan] = []
        for idx, item in enumerate(raw_eps[:num_episodes], start=1):
            if not isinstance(item, dict):
                return None
            raw_scenes = item.get("scenes")
            if not isinstance(raw_scenes, list) or not any(isinstance(s, dict) for s in raw_scenes):
                return None
            ep = _normalize_episode_from_dict(item, idx, config, bible)
            if not ep.scenes:
                return None
            plans.append(ep)
        return plans or None
    except Exception:
        return None


def _persist_episodes_and_state(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    plans: list[EpisodePlan],
) -> tuple[WorldBible, list[EpisodePlan], StoryMemory]:
    pdir = _ensure_project_dirs(config)
    genre_id = config.genre_id or bible.genre_id
    for prof in bible.characters.values():
        ensure_character_visual_dna(prof, genre_id)
    for ep in plans:
        _enrich_episode_prompts(ep, config, bible)
        update_story_memory(memory, ep, bible=bible)
        ep_dir = episode_dir(config, ep.episode_num)
        save_storyboard(ep, ep_dir / "storyboard.json")
    atomic_write_json(pdir / "world_bible.json", bible.to_dict())
    atomic_write_json(pdir / "story_memory.json", memory.to_dict())
    return bible, plans, memory


def _invoke_portrait_generator(
    image_generator: Callable[..., Any],
    prompt: str,
    out_png: Path,
    prof: CharacterProfile,
    *,
    width: int,
    height: int,
    negative_prompt: str = (
        "cropped head, cut off head, out of frame, blurry, distorted, "
        "flat vector, stick figure, watermark, text"
    ),
) -> Path | None:
    """Call an injected portrait generator supporting flexible positional/keyword signatures."""
    try:
        sig = inspect.signature(image_generator)
        params = sig.parameters
        accepts_kwargs = any(
            p.kind == inspect.Parameter.VAR_KEYWORD for p in params.values()
        )
        kw: dict[str, Any] = {}
        if accepts_kwargs or "seed" in params:
            kw["seed"] = int(prof.seed or 42)
        if accepts_kwargs or "width" in params:
            kw["width"] = width
        if accepts_kwargs or "height" in params:
            kw["height"] = height
        if accepts_kwargs or "char_profile" in params:
            kw["char_profile"] = prof
        if accepts_kwargs or "negative_prompt" in params:
            kw["negative_prompt"] = negative_prompt
        ret = image_generator(prompt, out_png, **kw)
    except (ValueError, TypeError):
        ret = image_generator(prompt, out_png)

    if ret is not None:
        ret_path = Path(ret)
        if ret_path.is_file():
            if ret_path.resolve() != out_png.resolve():
                out_png.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(ret_path, out_png)
            return out_png
    if out_png.is_file() and out_png.stat().st_size > 0:
        return out_png
    return None


def ensure_character_portraits(
    config: ProjectConfig,
    bible: WorldBible,
    *,
    force: bool = False,
    image_generator: Callable[..., Path | None] | None = None,
) -> dict[str, Path]:
    """Ensure 3D CG portrait PNGs exist for all on-screen characters, respecting quota_mode."""
    from making_movie import visual_qa_gate
    from making_movie.ai_media_clients import ZeroKeyMediaClient
    from making_movie.secrets_store import resolve_runtime_secrets

    pdir = project_dir(config)
    char_dir = pdir / "characters"
    char_dir.mkdir(parents=True, exist_ok=True)

    genre_id = config.genre_id or bible.genre_id
    preset = _get_preset_safe(genre_id, config=config)
    is_3d_style = _is_3d_cg_style(preset.visual_style_prompt, genre_id)
    is_zero_quota = config.quota_mode == QuotaMode.ZERO_QUOTA.value
    secrets = resolve_runtime_secrets(config.data_root)

    client_0k: ZeroKeyMediaClient | None = None
    portraits: dict[str, Path] = {}
    updated = False

    neg_prompt = (
        "cropped head, cut off head, out of frame, blurry, distorted, "
        "flat vector, stick figure, watermark, text"
    )
    portrait_w, portrait_h = 768, 1024

    for cid, prof in bible.characters.items():
        if _is_voice_only_character(prof):
            continue

        ensure_character_visual_dna(prof, genre_id)
        out_png = char_dir / f"{prof.char_id}_portrait.png"

        if not force:
            candidates: list[Path] = []
            if prof.portrait_path:
                candidates.append(Path(prof.portrait_path))
            if out_png not in candidates:
                candidates.append(out_png)
            reused = False
            for cand in candidates:
                if cand.is_file():
                    try:
                        visual_qa_gate.check_image_quality(
                            cand, context=f"portrait:{prof.char_id}"
                        )
                        if cand.resolve() != out_png.resolve():
                            shutil.copyfile(cand, out_png)
                        if prof.portrait_path != str(out_png):
                            prof.portrait_path = str(out_png)
                            updated = True
                        portraits[cid] = out_png
                        reused = True
                        break
                    except Exception:
                        continue
            if reused:
                continue

        if is_3d_style:
            dna_text = prof.visual_dna_prompt()
            style_tail = (
                "detailed ancient architectural and atmospheric lighting background, "
                "Unreal Engine 5 3D CG donghua masterpiece, crisp high detail"
            )
        else:
            # Prop-free clean live-action character portrait (exclude situational weapon_artifact bundles)
            clean_parts = [
                prof.identity_anchor_prompt(),
                prof.resolve_wardrobe_prompt(prof.wardrobe_state_id),
            ]
            dna_text = ", ".join(p for p in clean_parts if p)
            style_tail = (
                "clean neutral soft-focus rural background, empty hands without situational bundles, "
                "photorealistic live-action cinema portrait, natural skin texture, zero text, zero watermark"
            )
        clean_char_name = re.sub(r"\s*\([^)]*\)", "", prof.name).strip() or prof.name
        prompt = (
            f"{preset.visual_style_prompt}, {clean_char_name}, {dna_text}, "
            "centered head-and-shoulders portrait, full head and face inside frame with headroom, "
            "authentic garment fabric textures, sharp facial features, "
            f"{style_tail}"
        )

        generated_path: Path | None = None
        if image_generator is not None:
            generated_path = _invoke_portrait_generator(
                image_generator,
                prompt,
                out_png,
                prof,
                width=portrait_w,
                height=portrait_h,
                negative_prompt=neg_prompt,
            )

        if generated_path is None and not is_zero_quota:
            try:
                from making_movie import quota_bridge

                if secrets.gemini_api_keys:
                    model_used = quota_bridge._try_gemini_image(
                        prompt,
                        out_png,
                        api_keys=secrets.gemini_api_keys,
                    )
                    if model_used and out_png.is_file():
                        try:
                            visual_qa_gate.check_image_quality(
                                out_png, context=f"portrait_gemini:{prof.char_id}"
                            )
                            generated_path = out_png
                        except Exception:
                            out_png.unlink(missing_ok=True)

                if generated_path is None and secrets.cloudflare_account_id and secrets.cloudflare_api_token:
                    wf = quota_bridge.MediaWaterfall(
                        state_dir=Path(config.data_root) / "_shared_state"
                    )
                    if quota_bridge._run_cloudflare_flux_with_secrets(
                        wf, prompt, out_png, secrets
                    ):
                        try:
                            visual_qa_gate.check_image_quality(
                                out_png, context=f"portrait_cf:{prof.char_id}"
                            )
                            generated_path = out_png
                        except Exception:
                            out_png.unlink(missing_ok=True)
            except Exception:
                generated_path = None

        if generated_path is None:
            if client_0k is None:
                client_0k = ZeroKeyMediaClient(
                    data_root=config.data_root,
                    hf_token=secrets.hf_token,
                )
            generated_path, _src = client_0k.generate_image(
                prompt,
                out_png,
                width=portrait_w,
                height=portrait_h,
                seed=int(prof.seed or 42),
                negative_prompt=neg_prompt,
                force_reroll=force,
            )

        if generated_path is not None and generated_path.is_file():
            prof.portrait_path = str(generated_path)
            portraits[cid] = generated_path
            updated = True

    bible_path = pdir / "world_bible.json"
    if updated or bible_path.is_file():
        atomic_write_json(bible_path, bible.to_dict())

    return portraits


def plan_episodes_from_idea(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    idea_text: str,
    *,
    num_episodes: int = 2,
    scenes_per_episode: int = 12,
    target_episode_sec: float = 150.0,
    router: SmartAIRouter | None = None,
) -> tuple[WorldBible, list[EpisodePlan], StoryMemory]:
    """Plan episodes deterministically (or via SmartAIRouter in hybrid_quota mode) from a story idea."""
    n_eps = max(1, int(num_episodes))
    n_scenes = max(1, int(scenes_per_episode))

    # Strict 0-Quota guarantee: NEVER call router.generate when quota_mode == "zero_quota"
    if config.quota_mode != QuotaMode.ZERO_QUOTA.value and router is not None:
        llm_plans = _try_router_plan(
            router, config, bible, memory, idea_text, n_eps, n_scenes, target_episode_sec
        )
        if llm_plans:
            return _persist_episodes_and_state(config, bible, memory, llm_plans)

    # Ensure locked xianxia characters when running xianxia/pilot
    if _is_pilot_xianxia(config, idea_text):
        for cid, prof in _default_xianxia_characters().items():
            bible.characters.setdefault(cid, prof)

    plans: list[EpisodePlan] = []
    working_memory = StoryMemory.from_dict(memory.to_dict())

    for ep_idx in range(1, n_eps + 1):
        if _is_pilot_xianxia(config, idea_text) and ep_idx == 1:
            title, synopsis, bgm, rows = _build_pilot_ep1_blueprint()
            scenes = _rows_to_scenes(rows, n_scenes, target_episode_sec, bgm)
            ep = EpisodePlan(
                episode_num=1,
                episode_code="ep_001",
                title=title,
                synopsis=synopsis,
                bgm_mood=bgm,
                scenes=scenes,
                created_at=utc_now_iso(),
            )
        elif _is_pilot_xianxia(config, idea_text) and ep_idx == 2:
            title, synopsis, bgm, rows = _build_pilot_ep2_blueprint(working_memory)
            scenes = _rows_to_scenes(rows, n_scenes, target_episode_sec, bgm)
            ep = EpisodePlan(
                episode_num=2,
                episode_code="ep_002",
                title=title,
                synopsis=synopsis,
                bgm_mood=bgm,
                scenes=scenes,
                created_at=utc_now_iso(),
            )
        else:
            ep = _build_generic_episode_plan(
                config,
                bible,
                working_memory,
                ep_idx,
                idea_text or bible.title,
                n_scenes,
                target_episode_sec,
            )
        update_story_memory(working_memory, ep, bible=bible)
        plans.append(ep)

    memory.episode_summaries = working_memory.episode_summaries
    memory.active_threads = working_memory.active_threads
    memory.character_states = working_memory.character_states
    memory.scene_states = working_memory.scene_states
    memory.voice_states = working_memory.voice_states
    memory.voice_history = working_memory.voice_history
    memory.age_stages = working_memory.age_stages
    memory.age_snapshots = working_memory.age_snapshots
    memory.battlefield_roster_state = working_memory.battlefield_roster_state
    memory.updated_at = utc_now_iso()
    return _persist_episodes_and_state(config, bible, memory, plans)


def _split_novel_into_chunks(novel_text: str, max_episodes: int | None) -> list[tuple[str, str]]:
    text = novel_text.lstrip("\ufeff").strip()
    if not text:
        return [("Tập 1", "Khởi đầu câu chuyện mới.")]

    matches = list(_CHAPTER_RE.finditer(text))
    chunks: list[tuple[str, str]] = []
    if len(matches) >= 2:
        for i, m in enumerate(matches):
            ch_title = m.group(0).strip()
            start = m.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            body = text[start:end].strip() or ch_title
            chunks.append((ch_title, body))
    else:
        paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
        if not paragraphs:
            paragraphs = [text]
        target_eps = max_episodes if max_episodes is not None else max(1, min(8, math.ceil(len(text.split()) / 180)))
        target_eps = max(1, min(target_eps, len(paragraphs)))
        per_chunk = max(1, math.ceil(len(paragraphs) / target_eps))
        for i in range(0, len(paragraphs), per_chunk):
            ep_idx = len(chunks) + 1
            body = "\n\n".join(paragraphs[i : i + per_chunk])
            chunks.append((f"Hồi {ep_idx}", body))

    cap = max_episodes if max_episodes is not None else max(1, min(8, len(chunks)))
    if cap > 0 and len(chunks) > cap:
        chunks = chunks[:cap]
    return chunks


def _adapt_chunk_to_scenes(
    config: ProjectConfig,
    bible: WorldBible,
    chunk_title: str,
    chunk_body: str,
    ep_num: int,
    scenes_per_episode: int,
    target_episode_sec: float,
) -> EpisodePlan:
    preset = _get_preset_safe(config.genre_id, config=config)
    settings = _SETTING_ROTATION_BY_GENRE.get(
        preset.preset_id, ["spirit_tree", "ancestral_hall", "grand_palace", "rainy_sword_night"]
    )
    sentences = [s.strip() for s in re.split(r"(?<=[.!?。！？])\s+", chunk_body.replace("\n", " ")) if s.strip()]
    if not sentences:
        sentences = [chunk_body.strip() or chunk_title]

    n_scenes = max(1, int(scenes_per_episode))
    per_scene = max(11.5, float(target_episode_sec) / n_scenes)
    char_items = list(bible.characters.values())
    cameras = ["orbit_drift", "zoom_in", "pan_left", "pan_right", "tilt_up", "camera_shake"]
    sfx_pool = [
        [SfxTag.BELL_CHIME.value],
        [SfxTag.AURA_BURST.value],
        [SfxTag.SWORD_SLASH.value],
        [SfxTag.WAR_DRUM.value],
    ]

    visible_chars = [
        p
        for p in char_items
        if p.char_id != "narrator" and not p.outfit_locked.strip().lower().startswith("none")
    ]

    scenes: list[SceneSpec] = []
    for idx in range(1, n_scenes + 1):
        # Distribute source sentences across scenes
        s_start = ((idx - 1) * len(sentences)) // n_scenes
        s_end = max(s_start + 1, (idx * len(sentences)) // n_scenes)
        excerpt = " ".join(sentences[s_start:s_end]).strip()
        if not excerpt:
            excerpt = sentences[(idx - 1) % len(sentences)]

        excerpt_low = excerpt.lower()
        mentioned_chars: list[CharacterProfile] = []
        for p in visible_chars:
            if not p.name:
                continue
            pname_low = p.name.lower()
            core_tokens = p.name.split()
            core_tail = " ".join(core_tokens[-2:]).lower() if len(core_tokens) >= 2 else pname_low
            if pname_low in excerpt_low or (len(core_tail) >= 4 and core_tail in excerpt_low):
                mentioned_chars.append(p)
        has_direct_quote = any(q in excerpt for q in ('"', "“", "”", "«", "»"))
        has_pronoun_ref = bool(
            re.search(r"\b(hắn|nàng|ta|chàng|huynh|muội|sư phụ|đệ tử|hai người)\b", excerpt_low)
        )

        if mentioned_chars and has_direct_quote:
            lead_prof = mentioned_chars[0]
            speaker_role = lead_prof.voice_role
            speaker_name = lead_prof.name
            chars_present = [p.char_id for p in mentioned_chars[:2]]
            if "hai người" in excerpt_low and len(chars_present) == 1 and visible_chars:
                for vp in visible_chars:
                    if vp.char_id not in chars_present:
                        chars_present.append(vp.char_id)
                        break
            speaker_desc = f"{lead_prof.name} ({lead_prof.appearance_locked})"
        elif mentioned_chars:
            lead_prof = mentioned_chars[0]
            speaker_role = VoiceRole.NARRATOR.value
            speaker_name = "Narrator"
            chars_present = [p.char_id for p in mentioned_chars[:2]]
            if "hai người" in excerpt_low and len(chars_present) == 1 and visible_chars:
                for vp in visible_chars:
                    if vp.char_id not in chars_present:
                        chars_present.append(vp.char_id)
                        break
            speaker_desc = ", ".join(
                f"{p.name} ({p.appearance_locked})" for p in mentioned_chars[:2]
            )
        elif visible_chars and has_pronoun_ref:
            fallback_vis = visible_chars[(idx - 1) % len(visible_chars)]
            speaker_role = VoiceRole.NARRATOR.value
            speaker_name = "Narrator"
            chars_present = [fallback_vis.char_id]
            speaker_desc = f"{fallback_vis.name} ({fallback_vis.appearance_locked})"
        else:
            speaker_role = VoiceRole.NARRATOR.value
            speaker_name = "Narrator"
            chars_present = []
            speaker_desc = "pure atmospheric establishing landscape, no people in frame"

        if any(k in excerpt_low for k in ("tổ đường", "từ đường", "điện thờ")) and "ancestral_hall" in settings:
            setting = "ancestral_hall"
        elif any(k in excerpt_low for k in ("cổ thụ", "linh thụ", "ngàn năm")) and "spirit_tree" in settings:
            setting = "spirit_tree"
        elif any(k in excerpt_low for k in ("mưa đêm", "sấm sét", "hắc khí", "mây đen")) and "rainy_sword_night" in settings:
            setting = "rainy_sword_night"
        elif any(k in excerpt_low for k in ("bình minh", "sơn môn", "đại trận", "đại điện")) and "grand_palace" in settings:
            setting = "grand_palace"
        else:
            setting = settings[(idx - 1) % len(settings)]
        cam = cameras[(idx - 1) % len(cameras)]
        vfx = list(preset.default_vfx)
        if cam == "camera_shake" and "camera_shake" not in vfx:
            vfx.append("camera_shake")

        narration = excerpt
        natural_floor = min(per_scene, max(6.0, len(narration.split()) / 3.1 + 1.2))
        dur = max(6.0, round(max(len(narration.split()) / 3.9 + 0.8, natural_floor), 2))
        scenes.append(
            SceneSpec(
                scene_id=f"scene_{idx:03d}",
                scene_index=idx,
                scene_tier=SceneTier.TIER_S.value if cam == "camera_shake" else SceneTier.TIER_A.value,
                setting_key=setting,
                speaker_role=speaker_role,
                speaker_name=speaker_name,
                narration_text=narration,
                subtitle_text=narration,
                visual_prompt=f"{setting}; {speaker_desc}; context: {excerpt[:140]}",
                characters_present=chars_present,
                camera_motion=cam,
                vfx_effects=vfx,
                sfx_cues=list(sfx_pool[(idx - 1) % len(sfx_pool)]),
                bgm_mood=preset.bgm_mood,
                target_duration_sec=dur,
            )
        )

    scenes = enforce_tier_distribution(scenes)
    return EpisodePlan(
        episode_num=ep_num,
        episode_code=f"ep_{ep_num:03d}",
        title=chunk_title,
        synopsis=chunk_body[:240].replace("\n", " ").strip(),
        bgm_mood=preset.bgm_mood,
        scenes=scenes,
        created_at=utc_now_iso(),
    )


def plan_episodes_from_novel(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    novel_path: str | Path,
    *,
    max_episodes: int | None = None,
    scenes_per_episode: int = 12,
    target_episode_sec: float = 150.0,
    router: SmartAIRouter | None = None,
) -> tuple[WorldBible, list[EpisodePlan], StoryMemory]:
    """Adapt a UTF-8 .txt/.md novel into structured EpisodePlans with WorldBible & StoryMemory."""
    path = Path(novel_path)
    novel_text = path.read_text(encoding="utf-8").lstrip("\ufeff")
    chunks = _split_novel_into_chunks(novel_text, max_episodes)

    if config.quota_mode != QuotaMode.ZERO_QUOTA.value and router is not None:
        llm_plans = _try_router_plan(
            router,
            config,
            bible,
            memory,
            novel_text,
            len(chunks),
            scenes_per_episode,
            target_episode_sec,
        )
        if llm_plans:
            return _persist_episodes_and_state(config, bible, memory, llm_plans)

    plans: list[EpisodePlan] = []
    for ep_num, (ch_title, ch_body) in enumerate(chunks, start=1):
        ep = _adapt_chunk_to_scenes(
            config,
            bible,
            ch_title,
            ch_body,
            ep_num,
            scenes_per_episode,
            target_episode_sec,
        )
        plans.append(ep)

    return _persist_episodes_and_state(config, bible, memory, plans)


def import_storyboard_json(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    storyboard_path: str | Path,
    *,
    episode_num_override: int | None = None,
) -> tuple[WorldBible, list[EpisodePlan], StoryMemory]:
    """Import Mode 3 (--storyboard <json>) supporting single-episode, episodes-list, or raw scene-list JSON."""
    raw = read_json(Path(storyboard_path))
    raw_episodes: list[dict[str, Any]] = []

    if isinstance(raw, list):
        ep_num = int(episode_num_override) if episode_num_override is not None else 1
        raw_episodes = [
            {
                "episode_num": ep_num,
                "title": f"{bible.title or config.title or config.project_slug} — Tập {ep_num}",
                "scenes": raw,
            }
        ]
    elif isinstance(raw, dict) and isinstance(raw.get("episodes"), list):
        for idx, item in enumerate(raw["episodes"], start=1):
            if isinstance(item, dict):
                ep_num = (
                    int(episode_num_override) + idx - 1
                    if episode_num_override is not None
                    else int(item.get("episode_num") or idx)
                )
                merged = dict(item)
                merged["episode_num"] = ep_num
                raw_episodes.append(merged)
    elif isinstance(raw, dict):
        ep_num = (
            int(episode_num_override)
            if episode_num_override is not None
            else int(raw.get("episode_num") or 1)
        )
        merged = dict(raw)
        merged["episode_num"] = ep_num
        raw_episodes = [merged]
    else:
        raise ValueError(f"Unsupported storyboard JSON structure in {storyboard_path}")

    plans: list[EpisodePlan] = []
    for item in raw_episodes:
        ep_num = int(item.get("episode_num") or 1)
        plans.append(_normalize_episode_from_dict(item, ep_num, config, bible))

    return _persist_episodes_and_state(config, bible, memory, plans)


_WORKFLOW_STAGE_ORDER: dict[str, int] = {
    stage: idx for idx, stage in enumerate(WORKFLOW_STAGES, start=1)
}

_STRUCTURAL_BEATS: tuple[str, ...] = (
    "hook",
    "inciting_tension",
    "midpoint_turn",
    "escalation",
    "climax",
    "resolution_cliffhanger",
)

_WORKFLOW_TRANSITIONS: dict[str, str] = {
    "pass1_draft": "pass1_locked",
    "pass2_3_draft": "pass2_3_locked",
    "pass4_draft": "pass4_locked",
}


def load_workflow_plan(ep_dir: Path | str) -> EpisodePlan:
    """Load the most advanced existing stage file (storyboard/pass23/pass1) from ep_dir."""
    ep_path = Path(ep_dir)
    candidates = [
        ep_path / "storyboard.json",
        ep_path / "draft_pass23_scenes.json",
        ep_path / "draft_pass1_beats.json",
    ]
    loaded: list[tuple[int, int, EpisodePlan]] = []
    for prio, cand in enumerate(candidates):
        if not cand.is_file():
            continue
        try:
            raw = read_json(cand)
            if isinstance(raw, dict):
                plan = EpisodePlan.from_dict(raw)
                rank = _WORKFLOW_STAGE_ORDER.get(plan.workflow_stage, 6)
                loaded.append((rank, -prio, plan))
        except Exception:
            continue
    if not loaded:
        raise FileNotFoundError(f"No workflow plan or storyboard.json found in {ep_path}")
    loaded.sort(key=lambda item: (item[0], item[1]), reverse=True)
    return loaded[0][2]


def save_workflow_plan(ep_dir: Path | str, plan: EpisodePlan) -> Path:
    """Atomically persist stage-specific draft JSON and sync storyboard.json."""
    ep_path = Path(ep_dir)
    ep_path.mkdir(parents=True, exist_ok=True)
    (ep_path / "inbox_clips").mkdir(parents=True, exist_ok=True)
    payload = plan.to_dict()
    stage = str(plan.workflow_stage or "pass4_locked")
    if stage.startswith("pass1_"):
        atomic_write_json(ep_path / "draft_pass1_beats.json", payload)
        (ep_path / "draft_pass23_scenes.json").unlink(missing_ok=True)
    elif stage.startswith("pass2_3_"):
        atomic_write_json(ep_path / "draft_pass23_scenes.json", payload)
    return atomic_write_json(ep_path / "storyboard.json", payload)


def _assign_beat_labels(n_scenes: int) -> list[str]:
    if n_scenes <= 1:
        return ["hook"]
    if n_scenes == 2:
        return ["hook", "resolution_cliffhanger"]
    if n_scenes == 3:
        return ["hook", "climax", "resolution_cliffhanger"]
    labels: list[str] = []
    for idx in range(n_scenes):
        if idx == 0:
            labels.append("hook")
        elif idx == n_scenes - 1:
            labels.append("resolution_cliffhanger")
        elif idx == max(1, n_scenes - 2):
            labels.append("climax")
        else:
            mid_idx = 1 + min(2, ((idx - 1) * 3) // max(1, n_scenes - 3))
            labels.append(_STRUCTURAL_BEATS[mid_idx])
    return labels


def run_pass1_beat_sheet(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    idea_or_novel_text: str,
    *,
    episode_num: int = 1,
    target_runtime_sec: float = 150.0,
    video_type: str = "",
    router: SmartAIRouter | None = None,
    force: bool = False,
) -> EpisodePlan:
    """Pass 1: Build structural beat sheet & scene runtime budget in zero_quota or hybrid_quota."""
    ep_num = max(1, int(episode_num))
    ep_dir = episode_dir(config, ep_num)
    if not force:
        try:
            existing = load_workflow_plan(ep_dir)
            if existing.workflow_stage.endswith("_locked"):
                raise RuntimeError(
                    f"Episode {ep_num} is locked at stage '{existing.workflow_stage}'. "
                    "Pass force=True to overwrite."
                )
        except FileNotFoundError:
            pass

    genre_id = config.genre_id or bible.genre_id or "xianxia_3d_cg"
    preset = _get_preset_safe(genre_id, config=config)
    style_prof = resolve_style_profile(video_type or genre_id, data_root=config.data_root)
    avg_shot_sec = max(3.0, min(5.5, float(style_prof.avg_cut_interval_sec or 4.25)))

    runtime_sec = max(4.0, float(target_runtime_sec))
    n_shots_target = max(1, round(runtime_sec / avg_shot_sec))
    n_scenes = max(1, min(n_shots_target, max(3 if runtime_sec >= 24.0 else 1, round(n_shots_target / 3.0))))
    per_scene_sec = round(runtime_sec / n_scenes, 2)

    settings = _SETTING_ROTATION_BY_GENRE.get(
        preset.preset_id, ["spirit_tree", "ancestral_hall", "grand_palace", "rainy_sword_night"]
    )
    visible_chars = [c for cid, c in bible.characters.items() if cid != "narrator"]
    if not visible_chars:
        visible_chars = [
            c for cid, c in _default_genre_characters(preset.preset_id).items() if cid != "narrator"
        ]

    clean_seed = " ".join(str(idea_or_novel_text or "").split()) or f"Hành trình mới tại {bible.title}"
    beats = _assign_beat_labels(n_scenes)
    prev_ep_title = str(memory.episode_summaries[-1].get("title") or "") if memory.episode_summaries else ""
    ep_title = f"Tập {ep_num}: {bible.title or config.title or preset.display_name}"
    synopsis = clean_seed[:240]

    # Hybrid LLM beat enrichment (strictly forbidden in zero_quota mode)
    llm_beats: list[dict[str, Any]] = []
    if config.quota_mode != QuotaMode.ZERO_QUOTA.value and router is not None:
        prompt = (
            f"Create JSON {{\"title\": ..., \"synopsis\": ..., \"beats\": [...]}} with {n_scenes} scene beats "
            f"for Episode {ep_num} ({preset.display_name}), target_runtime_sec={runtime_sec:.1f}.\n"
            f"Prior memory: {prev_ep_title}\nStory seed: {clean_seed[:2400]}\n"
            "Each beat item: beat_type, setting_key, speaker_role, summary_vi, visual_prompt_en, scene_tier."
        )
        try:
            res = router.generate(prompt, system="Return strict UTF-8 JSON only.", timeout=30.0)
            if isinstance(res, dict) and res.get("ok") and res.get("text"):
                parsed = _extract_json_block(str(res["text"]))
                if isinstance(parsed, dict):
                    ep_title = str(parsed.get("title") or ep_title).strip()
                    synopsis = str(parsed.get("synopsis") or synopsis).strip()
                    raw_beats = parsed.get("beats")
                    if isinstance(raw_beats, list):
                        llm_beats = [b for b in raw_beats if isinstance(b, dict)]
        except Exception:
            llm_beats = []

    scenes: list[SceneSpec] = []
    for idx in range(1, n_scenes + 1):
        beat_type = beats[idx - 1]
        llm_row = llm_beats[idx - 1] if idx - 1 < len(llm_beats) else {}
        setting = str(llm_row.get("setting_key") or settings[(idx - 1) % len(settings)]).strip()
        lead_char = visible_chars[(idx - 1) % len(visible_chars)] if visible_chars else None
        if beat_type in {"hook", "resolution_cliffhanger"} and not bool(getattr(config, "zero_narrator_mode", False)):
            role = VoiceRole.NARRATOR.value
            speaker_name = "Narrator"
            chars = ["narrator", lead_char.char_id] if lead_char else ["narrator"]
            tier = SceneTier.TIER_B.value
        elif beat_type in {"hook", "resolution_cliffhanger"}:
            role = lead_char.voice_role if lead_char else VoiceRole.MALE_LEAD.value
            speaker_name = lead_char.name if lead_char else "Character"
            chars = [c.char_id for c in visible_chars[:2]] if len(visible_chars) >= 2 else ([lead_char.char_id] if lead_char else [])
            if lead_char and lead_char.char_id not in chars:
                chars.insert(0, lead_char.char_id)
            tier = SceneTier.TIER_B.value
        elif beat_type == "climax":
            role = lead_char.voice_role if lead_char else VoiceRole.MALE_LEAD.value
            speaker_name = lead_char.name if lead_char else "Narrator"
            chars = [c.char_id for c in visible_chars[:2]]
            tier = SceneTier.TIER_S.value
        else:
            role = lead_char.voice_role if lead_char else VoiceRole.MALE_LEAD.value
            speaker_name = lead_char.name if lead_char else "Narrator"
            chars = [lead_char.char_id] if lead_char else []
            tier = SceneTier.TIER_A.value

        raw_tier = str(llm_row.get("scene_tier") or tier).strip()
        if raw_tier in {t.value for t in SceneTier}:
            tier = raw_tier

        summary_vi = str(llm_row.get("summary_vi") or "").strip() or (
            f"[{beat_type}] Tại {setting.replace('_', ' ')}, mạch truyện triển khai quanh {clean_seed[:110]}."
        )
        vis_en = str(llm_row.get("visual_prompt_en") or "").strip() or (
            f"Beat {beat_type} in {setting.replace('_', ' ')}: {preset.visual_style_prompt}"
        )
        scenes.append(
            SceneSpec(
                scene_id=f"scene_{idx:03d}",
                scene_index=idx,
                scene_tier=tier,
                setting_key=setting,
                speaker_role=role,
                speaker_name=speaker_name,
                narration_text=summary_vi,
                subtitle_text=summary_vi,
                visual_prompt=vis_en,
                characters_present=chars,
                camera_motion="camera_shake" if beat_type == "climax" else "orbit_drift",
                vfx_effects=list(preset.default_vfx),
                sfx_cues=[SfxTag.THUNDER.value if beat_type == "climax" else SfxTag.BELL_CHIME.value],
                bgm_mood=preset.bgm_mood,
                target_duration_sec=per_scene_sec,
                timeline_tick=int(ep_num * 10 + idx),
            )
        )

    scenes = enforce_tier_distribution(scenes)
    plan = EpisodePlan(
        episode_num=ep_num,
        episode_code=f"ep_{ep_num:03d}",
        title=ep_title,
        synopsis=synopsis,
        bgm_mood=preset.bgm_mood,
        scenes=scenes,
        created_at=utc_now_iso(),
        workflow_stage="pass1_draft",
        timeline_tick=ep_num * 10,
    )
    save_workflow_plan(ep_dir, plan)
    return plan


def run_pass2_3_staging_and_dialogue(
    config: ProjectConfig,
    bible: WorldBible,
    memory: StoryMemory,
    plan: EpisodePlan,
    *,
    router: SmartAIRouter | None = None,
    force: bool = False,
    script_pilot: dict | None = None,
) -> EpisodePlan:
    """Pass 2–3; explicit script_pilot produces an isolated, unsaved preview."""
    if script_pilot is not None:
        from making_movie.script_development import build_preview

        return build_preview(
            plan, idea=script_pilot.get("idea", ""),
            scene_drafts=script_pilot.get("scene_drafts", {}),
        )
    stage = str(plan.workflow_stage or "pass1_draft")
    if stage == "pass1_draft" and not force:
        raise RuntimeError(
            "Pass 1 must be locked ('pass1_locked') before running Pass 2-3, or pass force=True."
        )
    if stage in {"pass2_3_locked", "pass4_locked"} and not force:
        raise RuntimeError(
            f"Episode plan is already locked at '{stage}'. Pass force=True to overwrite."
        )

    genre_id = config.genre_id or bible.genre_id or "xianxia_3d_cg"
    preset = _get_preset_safe(genre_id, config=config)
    choreo = get_choreography_spec(preset.preset_id)
    style_prof = resolve_style_profile(preset.preset_id, data_root=config.data_root)
    wpm = max(85.0, float(style_prof.dialogue_density_wpm or 135.0))

    settings = _SETTING_ROTATION_BY_GENRE.get(
        preset.preset_id, ["spirit_tree", "ancestral_hall", "grand_palace", "rainy_sword_night"]
    )
    for prof in bible.characters.values():
        ensure_character_visual_dna(prof, genre_id)

    prev_setting = ""
    for idx, sc in enumerate(plan.scenes):
        if len(settings) > 1 and sc.setting_key == prev_setting:
            alt = next((s for s in settings if s != prev_setting), sc.setting_key)
            sc.setting_key = alt
        prev_setting = sc.setting_key

        eff_tick = resolve_effective_tick(sc, plan)
        epochs = bible.location_epochs.get(sc.setting_key, [])
        epoch_delta = ""
        if epochs:
            chosen_ep: LocationEpoch | None = None
            if sc.location_epoch_id:
                chosen_ep = next((e for e in epochs if e.epoch_id == sc.location_epoch_id), None)
            if chosen_ep is None:
                ordered_ep = sorted(epochs, key=lambda e: int(e.epoch_idx))
                eligible_ep = [e for e in ordered_ep if int(e.epoch_idx) <= eff_tick]
                chosen_ep = eligible_ep[-1] if eligible_ep else ordered_ep[0]
                sc.location_epoch_id = chosen_ep.epoch_id
            if chosen_ep.delta_prompt_en.strip():
                epoch_delta = chosen_ep.delta_prompt_en.strip()

        state_notes: list[str] = []
        for cid in sc.characters_present:
            if not cid or cid == "narrator":
                continue
            st = resolve_character_state_at_tick(
                cid, eff_tick, bible=bible, memory=memory, genre_id=genre_id
            )
            if st["visual_age_delta_en"]:
                state_notes.append(f"{cid} age: {st['visual_age_delta_en']}")
            for ov in st["prompt_overrides"]:
                state_notes.append(ov)

        base_vis = separate_paired_concepts(sc.visual_prompt or f"Cinematic scene at {sc.setting_key}")
        if epoch_delta and epoch_delta not in base_vis:
            base_vis = f"{base_vis}; {epoch_delta}"
        if sc.scene_tier == SceneTier.TIER_S.value:
            scale_clause = (
                f"{choreo.foreground_anchor}; {choreo.midground_tactical}; "
                f"{choreo.deep_horizon_scale}; {choreo.combat_motion_grammar}"
            )
            if choreo.deep_horizon_scale not in base_vis:
                base_vis = f"{base_vis}; {scale_clause}"
        if state_notes:
            base_vis = f"{base_vis}; {'; '.join(state_notes)}"
        sc.visual_prompt = separate_paired_concepts(base_vis)

        # Pass 3: subtext-driven Vietnamese dialogue sized to wpm and DialoguePromptMode
        target_words = max(10, round(float(sc.target_duration_sec or 12.0) * (wpm / 60.0) * 0.75))
        raw_line = " ".join(str(sc.narration_text or "").split())
        # Strip Pass 1 bracket tag like "[hook]" if present
        cleaned_line = re.sub(r"^\[[a-z_]+\]\s*", "", raw_line).strip()
        if not cleaned_line:
            cleaned_line = f"Tại {sc.setting_key.replace('_', ' ')}, không khí căng thẳng dâng cao."

        if config.dialogue_prompt_mode == DialoguePromptMode.ALWAYS_SILENT.value:
            sc.speaker_role = VoiceRole.NARRATOR.value
            sc.speaker_name = "Narrator"

        if len(cleaned_line.split()) < target_words:
            if sc.speaker_name and sc.speaker_name != "Narrator":
                cleaned_line = (
                    f"{cleaned_line.rstrip('.!?')} "
                    f"{sc.speaker_name} khẽ nheo mắt quan sát biến động xung quanh, "
                    f"từng nhịp thở hòa cùng thế trận trước mặt."
                )
            else:
                cleaned_line = (
                    f"{cleaned_line.rstrip('.!?')} "
                    f"Ánh sáng và sương gió chuyển động không ngừng, "
                    f"báo hiệu bước ngoặt tiếp theo đang tới gần."
                )
        sc.narration_text = cleaned_line
        sc.subtitle_text = cleaned_line
        # Reset prompts so _enrich_episode_prompts rebuilds with spatial blocking + epochs + separation
        sc.image_prompt_en = ""
        sc.video_prompt_en = ""

    # Hybrid LLM dialogue polish (strictly forbidden in zero_quota)
    if config.quota_mode != QuotaMode.ZERO_QUOTA.value and router is not None and plan.scenes:
        scene_briefs = [
            {
                "scene_id": sc.scene_id,
                "speaker_name": sc.speaker_name,
                "setting_key": sc.setting_key,
                "draft_text": sc.narration_text,
            }
            for sc in plan.scenes
        ]
        prompt = (
            f"Polish Vietnamese subtext dialogue for {len(plan.scenes)} scenes "
            f"(genre={preset.display_name}, target_wpm={wpm:.0f}). "
            "Return strict JSON {\"lines\": [{\"scene_id\": ..., \"narration_text\": ...}]}.\n"
            f"Scenes: {json.dumps(scene_briefs, ensure_ascii=False)[:2800]}"
        )
        try:
            res = router.generate(prompt, system="Return strict UTF-8 JSON only.", timeout=30.0)
            if isinstance(res, dict) and res.get("ok") and res.get("text"):
                parsed = _extract_json_block(str(res["text"]))
                lines = parsed.get("lines") if isinstance(parsed, dict) else None
                if isinstance(lines, list):
                    by_id = {
                        str(row.get("scene_id")): str(row.get("narration_text") or "").strip()
                        for row in lines
                        if isinstance(row, dict) and row.get("scene_id")
                    }
                    for sc in plan.scenes:
                        polished = by_id.get(sc.scene_id)
                        if polished:
                            sc.narration_text = polished
                            sc.subtitle_text = polished
        except Exception:
            pass

    _enrich_episode_prompts(plan, config, bible)
    plan.workflow_stage = "pass2_3_draft"
    save_workflow_plan(episode_dir(config, plan.episode_num), plan)
    return plan


def lock_workflow_stage(
    plan: EpisodePlan,
    target_stage: str,
    *,
    ep_dir_path: Path | str | None = None,
) -> EpisodePlan:
    """Transition a workflow stage from *_draft -> *_locked with checkpoint guard."""
    target = str(target_stage or "").strip()
    if target not in WORKFLOW_STAGES or not target.endswith("_locked"):
        raise ValueError(f"Invalid lock target_stage: {target_stage!r}")
    cur = str(plan.workflow_stage or "")
    expected_target = _WORKFLOW_TRANSITIONS.get(cur)
    if cur == target:
        pass
    elif expected_target == target:
        plan.workflow_stage = target
    else:
        raise ValueError(
            f"Cannot lock workflow stage from '{cur}' to '{target}'. "
            f"Expected draft predecessor for '{target}'."
        )
    if ep_dir_path is not None:
        save_workflow_plan(ep_dir_path, plan)
    return plan


__all__ = [
    "init_project",
    "ensure_character_visual_dna",
    "ensure_character_portraits",
    "plan_episodes_from_idea",
    "plan_episodes_from_novel",
    "import_storyboard_json",
    "load_storyboard",
    "save_storyboard",
    "load_story_memory",
    "load_workflow_plan",
    "save_workflow_plan",
    "run_pass1_beat_sheet",
    "run_pass2_3_staging_and_dialogue",
    "lock_workflow_stage",
    "resolve_effective_tick",
    "resolve_character_state_at_tick",
    "add_injury_record",
    "audit_episode_continuity",
    "validate_episode_continuity",
    "diagnose_causal_action_gaps",
    "plan_causal_action_bridges",
    "rubric_dialogue_lines",
    "spellcheck_vietnamese",
    "update_story_memory",
    "enforce_tier_distribution",
]
