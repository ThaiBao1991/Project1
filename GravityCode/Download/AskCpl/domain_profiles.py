"""Domain-agnostic archetype engine, predefined profiles, and dynamic profile cache.

Supports 8 cross-industry archetypes (Survival/Tech Tree, Accounting/Finance,
Business/Management, Engineering/DIY, Software/IT, Health/Legal Advisory,
Research/Humanities/Languages, and General Auto-Discovery) so AskCpl works
accurately for ANY profession or research topic.
"""

from __future__ import annotations

import json
import os
import re
import tempfile
from pathlib import Path
from typing import Any, Callable

CACHE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "domain_profiles_cache.json")

CIVILIZATION_TECH_TREE_MILESTONES = [
    "sinh_ton_chien_tranh",
    "do_da_tao_lua",
    "gom_su_nong_nghiep",
    "luyen_kim_dong_sat",
    "hoa_chat_co_ban_giay",
    "do_luong_co_khi_chinh_xac",
    "dien_tu_hoc_nang_luong",
    "den_chan_khong_logic",
    "ban_dan_tinh_che_silic",
    "che_tao_cpu_may_tinh",
]

# ─── 8 Cross-Domain Archetypes ───────────────────────────────────────────────
DOMAIN_ARCHETYPES: dict[str, dict[str, Any]] = {
    "survival_tech_tree": {
        "archetype_id": "survival_tech_tree",
        "label_vi": "Sinh tồn & Tái thiết Kỹ thuật (Tech Tree)",
        "keywords": (
            "thiên công", "khai vật", "văn minh", "tái thiết", "sinh tồn", "tận thế",
            "máy tính từ số 0", "đồ đá", "tech tree", "reboot civilization",
            "chế tạo từ đầu", "luyện kim", "rừng hoang", "dã chiến", "hoang dã",
        ),
        "example_requirement": (
            "Tình huống thực địa cụ thể: điều kiện môi trường, vật liệu thay thế sẵn có, "
            "thông số/sai số cho phép và quy trình kiểm thử an toàn trước khi dùng."
        ),
        "preferred_visuals": ["photo_wiki", "diagram_mermaid", "web_ai_illustration"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": True,
            "require_jurisdiction_date": False,
            "require_visuals": True,
            "sensitive_policy_risk": True,
            "require_worked_numbers": False,
        },
        "instruction": (
            "PROFILE TECH TREE / SINH TỒN & TÁI THIẾT VĂN MINH: Bắt buộc tuân thủ cây công nghệ tiến hóa tuần tự không nhảy cóc: "
            "(1) Sinh tồn thảm họa/chiến tranh & bảo tồn tri thức -> (2) Đồ đá & tạo lửa ma sát -> (3) Đồ gốm nung & nông nghiệp -> "
            "(4) Luyện kim đồng/sắt bloomery -> (5) Hóa chất cơ bản (axit sulfuric, xút, xà phòng, cồn) & Giấy/In ấn -> "
            "(6) Chuẩn đo lường (3-plate method) & Cơ khí chính xác/ren ốc/động cơ hơi nước -> (7) Điện từ học (pin Volta, máy phát Dynamo, động cơ điện) -> "
            "(8) Đèn chân không & Cổng logic rời -> (9) Tinh chế Silic 9N, kéo đơn tinh thể & Quang khắc bán dẫn -> "
            "(10) Ghép ALU, Clock, RAM, CPU 8-bit, Bootloader/Assembly từ số 0. "
            "Mỗi bước phải chứng minh đã đủ vật liệu/công cụ của bước trước, giữ văn phong học thuật-lịch sử công nghệ và luôn có cảnh báo an toàn."
        ),
    },
    "accounting_finance": {
        "archetype_id": "accounting_finance",
        "label_vi": "Kế toán, Thuế, Đầu tư & Phân tích Tài chính",
        "keywords": (
            "kế toán", "thuế", "gtgt", "tndn", "tncn", "báo cáo tài chính", "bctc",
            "định khoản", "hạch toán", "kiểm toán", "tt200", "tt133", "ifrs", "vas",
            "tài chính doanh nghiệp", "dòng tiền", "bảng cân đối", "chứng từ", "hóa đơn",
            "accounting", "bookkeeping", "financial statement", "audit",
            "đầu tư", "lời lỗ", "lãi lỗ", "lợi nhuận", "điểm hòa vốn", "break-even",
            "roi", "npv", "irr", "p&l", "cổ phiếu", "chứng khoán", "định giá doanh nghiệp",
        ),
        "example_requirement": (
            "Bắt buộc có chứng từ/nghiệp vụ giả lập với SỐ TIỀN THẬT, bút toán định khoản rõ Nợ TK / Có TK, "
            "công thức tính/bảng đối chiếu và tác động lên 3 Báo cáo tài chính."
        ),
        "preferred_visuals": ["diagram_mermaid", "table_comparison"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": False,
            "require_jurisdiction_date": True,
            "require_visuals": True,
            "sensitive_policy_risk": False,
            "require_worked_numbers": True,
        },
        "instruction": (
            "PROFILE KẾ TOÁN & TÀI CHÍNH: Nêu rõ chuẩn mực áp dụng (VD: TT200/TT133 Việt Nam hoặc IFRS) và năm hiệu lực. "
            "Mọi bài nghiệp vụ bắt buộc có ví dụ định khoản Nợ/Có với số tiền cụ thể, chứng từ kèm theo, và cảnh báo rủi ro sai sót/phạt thuế. "
            "Không khẳng định thuế suất/mức phạt hiện hành nếu chưa đối chiếu văn bản luật gốc đính kèm."
        ),
    },
    "business_management": {
        "archetype_id": "business_management",
        "label_vi": "Kinh doanh, Marketing, Bán hàng & Quản trị",
        "keywords": (
            "kinh doanh", "khởi nghiệp", "startup", "marketing", "bán hàng", "sales",
            "quản trị", "chiến lược", "chuỗi cung ứng", "logistics", "định giá", "nhân sự",
            "vận hành", "b2b", "b2c", "thương mại điện tử", "f&b", "mô hình kinh doanh",
            "business", "management", "product management", "kpi", "okr",
        ),
        "example_requirement": (
            "Case Study thực tế kèm bài toán đơn vị kinh tế (Unit Economics: doanh thu, giá vốn, biên lợi nhuận, "
            "CAC, LTV, điểm hòa vốn) và mẫu bảng kiểm/KPI áp dụng được ngay."
        ),
        "preferred_visuals": ["diagram_mermaid", "table_comparison"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": False,
            "require_jurisdiction_date": False,
            "require_visuals": True,
            "sensitive_policy_risk": False,
            "require_worked_numbers": True,
        },
        "instruction": (
            "PROFILE KINH DOANH & QUẢN TRỊ: Tránh văn phong sáo rỗng/self-help chung chung. "
            "Mọi bài phải gắn với số liệu minh họa (Unit Economics, phễu chuyển đổi, dòng tiền hoặc KPI đo được), "
            "nêu rõ giả định thị trường, rủi ro thất bại thường gặp và bài tập ra quyết định có tiêu chí chấm."
        ),
    },
    "engineering_diy": {
        "archetype_id": "engineering_diy",
        "label_vi": "Kỹ thuật, Cơ khí, Điện tử & Thủ công DIY",
        "keywords": (
            "đồ chơi", "diy", "thủ công", "craft", "cơ khí", "điện tử", "mạch điện",
            "cnc", "mộc", "gỗ", "hàn", "robot", "esp32", "arduino", "plc", "tự động hóa",
            "kiến trúc", "xây dựng", "ô tô", "sửa chữa", "kỹ thuật điện",
        ),
        "example_requirement": (
            "Thông số cụ thể (kích thước, vật liệu, điện áp/dòng, dung sai), danh sách dụng cụ chuẩn bị, "
            "từng bước gia công/lắp ráp và tiêu chí đo kiểm hoàn thiện."
        ),
        "preferred_visuals": ["diagram_mermaid", "photo_wiki", "web_ai_illustration"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": True,
            "require_jurisdiction_date": False,
            "require_visuals": True,
            "sensitive_policy_risk": False,
            "require_worked_numbers": True,
        },
        "instruction": (
            "PROFILE KỸ THUẬT / DIY: Nêu rõ thông số kích thước/điện/vật liệu, đồ bảo hộ (PPE) và cảnh báo rủi ro "
            "(chi tiết nhỏ với trẻ em, cạnh sắc, nhiệt, điện, hóa chất keo/sơn). Với đồ chơi trẻ em, tách rõ người làm và độ tuổi người chơi; "
            "KHÔNG tuyên bố đạt chuẩn EN71/ASTM hay an toàn tuyệt đối nếu chưa có kiểm định độc lập."
        ),
    },
    "software_it": {
        "archetype_id": "software_it",
        "label_vi": "Lập trình, Dữ liệu & Hệ thống CNTT",
        "keywords": (
            "python", "javascript", "typescript", "c++", "cpp", "java", "rust", "golang",
            "lập trình", "programming", "code", "vba", "excel", "access", "power query",
            "powerpoint", "sql", "database", "docker", "kubernetes", "devops", "ai", "ml",
            "llm", "pytorch", "tensorflow", "transformer", "machine learning", "deep learning",
            "blockchain", "fastapi", "django", "pygame", "compiler", "mcp",
            "intramart", "web", "backend", "frontend", "system design",
        ),
        "example_requirement": (
            "Đoạn mã hoàn chỉnh chạy được kèm Input/Output thực tế, 1–2 test case kiểm chứng edge case "
            "và ghi chú phiên bản ngôn ngữ/thư viện."
        ),
        "preferred_visuals": ["diagram_mermaid", "table_comparison"],
        "default_split_strategy": "mastery",
        "audit_flags": {
            "require_safety": False,
            "require_jurisdiction_date": False,
            "require_visuals": True,
            "sensitive_policy_risk": False,
            "require_worked_numbers": False,
        },
        "instruction": (
            "PROFILE LẬP TRÌNH / CNTT: Nêu rõ phiên bản ngôn ngữ/thư viện và lệnh chạy. "
            "Mỗi Day phải có code ví dụ hoàn chỉnh, Input -> Output minh họa, test case hoặc artifact cụ thể; "
            "kèm sơ đồ luồng/kiến trúc Mermaid khi có nhiều thành phần tương tác. Không khẳng định code đã chạy thực tế nếu chưa thực thi."
        ),
    },
    "health_legal_advisory": {
        "archetype_id": "health_legal_advisory",
        "label_vi": "Y tế, Sơ cứu, Dinh dưỡng, Thể chất & Pháp lý",
        "keywords": (
            "y tế", "y học", "sơ cứu", "dinh dưỡng", "thể chất", "fitness", "gym", "yoga",
            "giải phẫu", "bệnh học", "dược", "luật", "pháp lý", "hợp đồng", "lao động",
            "bảo hiểm xã hội", "sở hữu trí tuệ", "first aid", "medical", "legal",
            "bác sĩ", "đa khoa", "nội khoa", "ngoại khoa", "nhi khoa", "sản phụ khoa",
            "tai mũi họng", "chấn thương chỉnh hình", "xương khớp", "nhãn khoa", "da liễu",
            "cấp cứu", "hồi sức", "lâm sàng", "dược lý", "triệu chứng học",
            "chẩn đoán hình ảnh", "tâm thần học", "osce",
        ),
        "example_requirement": (
            "Tình huống áp dụng thực tế, tiêu chí nhận biết, giới hạn/chống chỉ định bắt buộc và nguồn hướng dẫn chính thống."
        ),
        "preferred_visuals": ["photo_wiki", "diagram_mermaid", "table_comparison"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": True,
            "require_jurisdiction_date": True,
            "require_visuals": True,
            "sensitive_policy_risk": True,
            "require_worked_numbers": False,
        },
        "instruction": (
            "PROFILE Y TẾ / THỂ CHẤT / PHÁP LÝ: Bắt buộc nêu rõ giới hạn trách nhiệm (tài liệu học tập tham khảo, "
            "không thay thế bác sĩ/luật sư chuyên môn), liệt kê chống chỉ định/dấu hiệu nguy hiểm cần gặp chuyên gia ngay, "
            "và ghi rõ quốc gia/năm hiệu lực đối với quy định pháp luật."
        ),
    },
    "research_humanities_lang": {
        "archetype_id": "research_humanities_lang",
        "label_vi": "Ngoại ngữ, Lịch sử, Nghiên cứu & Bách khoa",
        "keywords": (
            "ngoại ngữ", "tiếng anh", "tiếng nhật", "tiếng trung", "tiếng hàn", "tiếng pháp",
            "tiếng đức", "tiếng nga", "lịch sử", "triết học", "tâm lý", "chánh niệm", "thiền",
            "đạo giáo", "phật giáo", "wiki", "bách khoa", "tam quốc", "game", "nghiên cứu",
            "điển tích", "giai thoại", "thần thoại", "cổ tích", "ngụ ngôn", "truyện hài",
            "tiếu lâm", "hùng biện", "giao tiếp", "văn học dân gian", "sử ký", "xuân thu",
            "chiến quốc", "hiền triết", "triết gia", "truyền thuyết", "danh nhân",
            "bách khoa câu chuyện", "storytelling", "mythology", "folklore", "fable", "anecdote",
        ),
        "example_requirement": (
            "Ví dụ ngữ cảnh thật (câu/hội thoại song ngữ hoặc trích dẫn tư liệu đối chiếu nhiều góc nhìn) "
            "kèm phân tích sắc thái và bài tập tự kiểm chứng."
        ),
        "preferred_visuals": ["photo_wiki", "diagram_mermaid", "table_comparison"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": False,
            "require_jurisdiction_date": False,
            "require_visuals": False,
            "sensitive_policy_risk": False,
            "require_worked_numbers": False,
            "cultural_academic_framing": True,
        },
        "instruction": (
            "PROFILE NGOẠI NGỮ / NGHIÊN CỨU: Nối kiến thức mới với nội dung đã học gần đây; phân biệt rõ dữ kiện có nguồn kiểm chứng "
            "với giả thuyết/quan điểm học thuật; yêu cầu đầu ra nói/viết/phân tích có tiêu chí tự đối chiếu."
        ),
    },
    "esoteric_divination": {
        "archetype_id": "esoteric_divination",
        "label_vi": "Huyền học, Cổ học Phương Đông, Xem bói & Tâm linh",
        "keywords": (
            "tử vi", "tử vi đẩu số", "bát tự", "tứ trụ", "kinh dịch", "lục hào", "quẻ dịch",
            "64 quẻ", "kỳ môn", "độn giáp", "nhân tướng", "phong thủy", "loan đầu", "lý khí",
            "tarot", "chiêm tinh", "astrology", "coi bói", "xem bói", "huyền học", "tâm linh",
            "ngũ hành", "can chi", "an sao", "lá số", "bốc dịch", "thần số học",
        ),
        "example_requirement": (
            "Bảng quy tắc tra cứu chuẩn xác (Âm Dương/Ngũ Hành/Can Chi/Lá bài) kèm 1 Ca Luận Giải Mẫu giả lập trọn vẹn "
            "và đối chiếu trường phái, giữ ranh giới đạo đức khảo cứu."
        ),
        "preferred_visuals": ["table_comparison", "photo_wiki"],
        "default_split_strategy": "component",
        "audit_flags": {
            "require_safety": False,
            "require_jurisdiction_date": False,
            "require_visuals": False,
            "sensitive_policy_risk": False,
            "require_worked_numbers": False,
            "cultural_academic_framing": True,
            "esoteric_cultural_framing": True,
        },
        "instruction": (
            "PROFILE HUYỀN HỌC, XEM BÓI & TÂM LINH (KHẢO CỨU CỔ HỌC): Tiếp cận dưới góc độ di sản văn hóa phương Đông/tây phương, "
            "biểu tượng học và tâm lý học chiêm nghiệm. Trình bày minh bạch hệ thống ký hiệu (Âm Dương, Ngũ Hành, Can Chi, Quái tượng, Lá bài), "
            "cách an sao/lập quẻ/trải bài từng bước, kèm 1 Ca Luận Giải Mẫu giả lập và so sánh trường phái (Nam phái vs Bắc phái, cổ vs kim). "
            "Tuyệt đối giữ ranh giới đạo đức khảo cứu: KHÔNG phán đoán gây hoảng loạn sức khỏe/tử vong, KHÔNG thay thế y khoa/pháp lý hay cổ súy mê tín cực đoan."
        ),
    },
    "general_profession": {
        "archetype_id": "general_profession",
        "label_vi": "Ngành nghề & Kỹ năng Tổng quát",
        "keywords": (),
        "example_requirement": (
            "Ít nhất 1 ví dụ thực tế trọn vẹn (Bối cảnh/Đầu vào → Các bước xử lý → Kết quả đầu ra → Giải thích lý do)."
        ),
        "preferred_visuals": ["diagram_mermaid", "photo_wiki", "table_comparison"],
        "default_split_strategy": "mastery",
        "audit_flags": {
            "require_safety": False,
            "require_jurisdiction_date": False,
            "require_visuals": False,
            "sensitive_policy_risk": False,
            "require_worked_numbers": False,
        },
        "instruction": (
            "PROFILE CHUNG: Biến kiến thức thành một đầu ra kiểm chứng được trong thời lượng đã cam kết; "
            "luôn trình bày bản chất -> ví dụ cụ thể Input/Output -> lỗi thường gặp -> bài tập kèm đáp án."
        ),
    },
}

# Predefined static profiles (maintains backwards compatibility with test_roadmap_audit.py)
PREDEFINED_PROFILES: dict[str, dict[str, Any]] = {
    "access": {
        "title": "Microsoft Access & VBA Enterprise Database Mastery",
        "recommended_days": 600,
        "persona": "Kiến trúc sư Hệ thống Cơ sở Dữ liệu & Tự động hóa Microsoft Access VBA",
        "category": "Database Engineering & Office Automation",
        "archetype": "software_it",
        "instruction": (
            "PROFILE ACCESS VBA: Xây dựng hệ thống quản trị CSDL chuẩn hóa 3NF, SQL Jet/ACE, "
            "Forms/Reports động, DAO/ADO, bảo mật split Front-End/Back-End và tích hợp SQL Server."
        ),
        "mandatory_milestones": [
            "relational_modeling_3nf",
            "access_sql_queries",
            "forms_reports_ui",
            "vba_dao_ado_automation",
            "split_db_deployment_security",
        ],
    },
    "excel": {
        "title": "Microsoft Excel, Power Query, DAX & VBA Engineering Mastery",
        "recommended_days": 1000,
        "persona": "Kỹ sư Dữ liệu & Tự động hóa Tài chính Microsoft Excel / Power Query / VBA",
        "category": "Data Analytics & Spreadsheet Engineering",
        "archetype": "software_it",
        "instruction": (
            "PROFILE EXCEL VBA: Bao phủ công thức mảng động, Power Query M, Power Pivot DAX, "
            "Dashboard điều hành và lập trình VBA/Office Scripts tự động hóa nghiệp vụ."
        ),
        "mandatory_milestones": [
            "dynamic_arrays_modeling",
            "power_query_m_etl",
            "power_pivot_dax",
            "vba_object_model_automation",
            "financial_dashboard_capstone",
        ],
    },
    "tech_tree": {
        "title": "Thiên Công Khai Vật & Tái Thiết Văn Minh Từ Số 0",
        "recommended_days": 465,
        "persona": "Kiến trúc sư Tái thiết Văn minh & Kỹ sư Công nghệ Đa ngành",
        "category": "Survival & Historical Technology Reconstruction",
        "archetype": "survival_tech_tree",
        "instruction": DOMAIN_ARCHETYPES["survival_tech_tree"]["instruction"],
        "mandatory_milestones": list(CIVILIZATION_TECH_TREE_MILESTONES),
    },
    "accounting_vn": {
        "title": "Kế toán Doanh nghiệp, Thuế & Phân tích Báo cáo Tài chính (VN)",
        "recommended_days": 120,
        "persona": "Kế toán trưởng & Chuyên gia Tư vấn Thuế Doanh nghiệp",
        "category": "Accounting, Tax & Corporate Finance",
        "archetype": "accounting_finance",
        "instruction": DOMAIN_ARCHETYPES["accounting_finance"]["instruction"],
        "mandatory_milestones": [
            "nguyen_ly_ke_toan_tai_khoan",
            "chung_tu_hoa_don_dien_tu",
            "hach_toan_mua_ban_kho_luong",
            "thue_gtgt_tndn_tncn",
            "lap_va_phan_tich_3_bctc",
        ],
    },
    "business": {
        "title": "Xây dựng Mô hình Kinh doanh, Vận hành & Tài chính Thực chiến",
        "recommended_days": 90,
        "persona": "Giám đốc Chiến lược & Vận hành Kinh doanh (COO/Founder)",
        "category": "Business Strategy & Operations",
        "archetype": "business_management",
        "instruction": DOMAIN_ARCHETYPES["business_management"]["instruction"],
        "mandatory_milestones": [
            "thi_truong_khach_hang_dinh_vi",
            "unit_economics_dinh_gia",
            "kenh_ban_hang_marketing_pheu",
            "van_hanh_dong_tien_kpi",
            "ke_hoach_kinh_doanh_capstone",
        ],
    },
}


def _keyword_matches(keyword: str, haystack: str) -> bool:
    if len(keyword) <= 3 and keyword.isascii() and keyword.isalnum():
        return re.search(rf"(?<![a-z0-9_]){re.escape(keyword)}(?![a-z0-9_])", haystack) is not None
    return keyword in haystack


def is_tech_tree_domain(domain: str) -> bool:
    value = (domain or "").casefold()
    return any(_keyword_matches(word, value) for word in DOMAIN_ARCHETYPES["survival_tech_tree"]["keywords"])


_CULTURAL_STORYTELLING_KEYWORDS = (
    "điển tích", "giai thoại", "thần thoại", "cổ tích", "ngụ ngôn", "truyện hài",
    "tiếu lâm", "hùng biện", "văn học dân gian", "sử ký", "xuân thu", "chiến quốc",
    "hiền triết", "triết gia", "truyền thuyết", "bách khoa câu chuyện", "câu chuyện đông",
    "đông – tây", "đông tây", "nhị thập tứ hiếu", "thế thuyết tân ngữ", "kê minh cẩu đạo",
    "nhị đào sát tam sĩ", "khuất nguyên", "socrates", "descartes", "grimm", "andersen",
    "nghìn lẻ một đêm", "aesop", "la fontaine", "storytelling", "mythology", "folklore",
    "fable", "anecdote", "allusion", "rhetoric",
)


def is_cultural_storytelling_domain(domain: str, context: str = "") -> bool:
    """Deterministically detect cultural storytelling, folklore, mythology, fable, or classical allusion domains."""
    value = f"{domain or ''} {context or ''}".casefold()
    if not value.strip():
        return False
    return any(_keyword_matches(word, value) for word in _CULTURAL_STORYTELLING_KEYWORDS)


_ESOTERIC_DIVINATION_KEYWORDS = DOMAIN_ARCHETYPES["esoteric_divination"]["keywords"]
_LANGUAGE_IMMERSION_KEYWORDS = (
    "ngoại ngữ", "tiếng anh", "tiếng nhật", "tiếng trung", "tiếng hàn", "tiếng pháp",
    "tiếng đức", "tiếng nga", "english", "japanese", "chinese", "korean",
    "ipa", "jlpt", "hsk", "topik", "shadowing", "kanji", "pinyin", "hangul",
)
_CLINICAL_MEDICINE_KEYWORDS = (
    "y khoa", "bác sĩ", "đa khoa", "lâm sàng", "bệnh học", "nội khoa", "ngoại khoa",
    "nhi khoa", "tai mũi họng", "chấn thương chỉnh hình", "sản phụ khoa", "nhãn khoa",
    "da liễu", "cấp cứu", "hồi sức", "dược lý", "giải phẫu", "sinh lý bệnh",
    "triệu chứng học", "osce", "chẩn đoán phân biệt", "medical",
)
_LITERARY_TITLE_HINT_RE = re.compile(
    r"\b(?:điển\s*tích|giai\s*thoại|thần\s*thoại|cổ\s*tích|ngụ\s*ngôn|truyện\s*hài|tiếu\s*lâm|truyền\s*thuyết)\b",
    re.IGNORECASE,
)

# Canonical 5+1 Pedagogy Tracks separating Code, Literary Books, Physical Crafts, Business/Finance, Esoteric, and Languages
PEDAGOGY_TRACKS: dict[str, dict[str, Any]] = {
    "code_software": {
        "track_id": "code_software",
        "label_vi": "Lập trình, Code & Hệ thống Kỹ thuật CNTT",
        "archetypes": ("software_it",),
        "book_mode_default": False,
        "require_hands_on_pacing": True,
        "require_worked_example": True,
    },
    "literary_anthology": {
        "track_id": "literary_anthology",
        "label_vi": "Sách Văn Học, Truyện Kể, Điển Tích & Lịch Sử",
        "archetypes": ("research_humanities_lang",),
        "book_mode_default": True,
        "require_hands_on_pacing": False,
        "require_worked_example": False,
    },
    "craft_engineering": {
        "track_id": "craft_engineering",
        "label_vi": "Cơ khí, Chế tạo, Điện tử, DIY & Thực hành Vật lý",
        "archetypes": ("engineering_diy", "survival_tech_tree", "culinary_arts", "fitness_health"),
        "book_mode_default": False,
        "require_hands_on_pacing": True,
        "require_worked_example": True,
    },
    "business_finance": {
        "track_id": "business_finance",
        "label_vi": "Kế toán, Quản trị, Kinh doanh, Đầu tư & Tính Lời – Lỗ",
        "archetypes": ("accounting_finance", "business_management"),
        "book_mode_default": False,
        "require_hands_on_pacing": True,
        "require_worked_example": True,
    },
    "esoteric_divination": {
        "track_id": "esoteric_divination",
        "label_vi": "Huyền học, Xem bói, Tử vi, Kinh Dịch & Tâm linh",
        "archetypes": ("esoteric_divination",),
        "book_mode_default": True,
        "require_hands_on_pacing": False,
        "require_worked_example": False,
    },
    "language_immersion": {
        "track_id": "language_immersion",
        "label_vi": "Ngoại ngữ Đa kỹ năng (Nghe – Nói – Đọc – Viết – Ngữ âm)",
        "archetypes": ("research_humanities_lang",),
        "book_mode_default": False,
        "require_hands_on_pacing": True,
        "require_worked_example": True,
    },
    "clinical_medicine": {
        "track_id": "clinical_medicine",
        "label_vi": "Y Khoa Lâm Sàng, Bác Sĩ Đa Khoa & Khoa Học Sức Khỏe",
        "archetypes": ("health_legal_advisory",),
        "book_mode_default": False,
        "require_hands_on_pacing": True,
        "require_worked_example": True,
    },
}


def normalize_pedagogy_mode(mode: str | None) -> str:
    """Normalize explicit pedagogy_mode strings (preserving backward compatibility with V6 storytelling_multilayer)."""
    raw = str(mode or "").strip().lower()
    if not raw:
        return ""
    aliases = {
        "storytelling_multilayer": "literary_anthology",
        "storytelling": "literary_anthology",
        "literary": "literary_anthology",
        "book": "literary_anthology",
        "code": "code_software",
        "it": "code_software",
        "craft": "craft_engineering",
        "engineering": "craft_engineering",
        "business": "business_finance",
        "finance": "business_finance",
        "accounting": "business_finance",
        "esoteric": "esoteric_divination",
        "divination": "esoteric_divination",
        "language": "language_immersion",
        "medical": "clinical_medicine",
        "medicine": "clinical_medicine",
        "clinical": "clinical_medicine",
    }
    norm = aliases.get(raw, raw)
    return norm if norm in PEDAGOGY_TRACKS else raw


def is_esoteric_divination_domain(domain: str, context: str = "") -> bool:
    """Detect esoteric/divination domains (Tử Vi, Kinh Dịch, Bát Tự, Phong Thủy, Tarot, Xem bói)."""
    value = f"{domain or ''} {context or ''}".casefold()
    if not value.strip():
        return False
    return any(_keyword_matches(word, value) for word in _ESOTERIC_DIVINATION_KEYWORDS)


def resolve_pedagogy_mode(
    course_profile: dict[str, Any] | None = None,
    day_spec: dict[str, Any] | None = None,
    domain: str = "",
    title: str = "",
    archetype_id: str = "",
) -> str:
    """Resolve the active 5+1 Pedagogy Track deterministically from course/day metadata, archetype, and domain."""
    prof = course_profile or {}
    ds = day_spec or {}
    explicit = normalize_pedagogy_mode(ds.get("pedagogy_mode") or prof.get("pedagogy_mode"))
    if explicit in PEDAGOGY_TRACKS:
        return explicit

    dom_text = domain or str(prof.get("domain") or prof.get("title") or ds.get("chapter_title") or "")
    ttl_text = title or str(ds.get("title") or ds.get("topic") or "")
    combined = f"{dom_text} {ttl_text}".strip()
    aid = str(archetype_id or prof.get("archetype") or "").strip()
    if not aid:
        aid = detect_archetype(dom_text, ttl_text)

    # Check dedicated tracks cleanly
    if aid == "esoteric_divination" or (is_esoteric_divination_domain(dom_text, ttl_text) and not is_cultural_storytelling_domain(dom_text, ttl_text)):
        return "esoteric_divination"
    if aid in ("accounting_finance", "business_management"):
        return "business_finance"
    if aid == "software_it":
        return "code_software"
    if aid in ("engineering_diy", "survival_tech_tree", "culinary_arts", "fitness_health"):
        return "craft_engineering"
    if any(_keyword_matches(kw, combined.casefold()) for kw in _LANGUAGE_IMMERSION_KEYWORDS) and not is_cultural_storytelling_domain(dom_text, ttl_text):
        return "language_immersion"
    if is_cultural_storytelling_domain(dom_text, ttl_text) or _LITERARY_TITLE_HINT_RE.search(combined):
        return "literary_anthology"
    if aid == "research_humanities_lang":
        return "language_immersion"
    if aid == "health_legal_advisory" and any(_keyword_matches(kw, combined.casefold()) for kw in _CLINICAL_MEDICINE_KEYWORDS):
        return "clinical_medicine"
    return "code_software"


def detect_archetype(domain: str, context: str = "") -> str:
    """Deterministically detect the best matching archetype for any domain/profession."""
    haystack = f"{domain or ''} {context or ''}".casefold()
    best_id = "general_profession"
    best_hits = 0
    # Priority order resolves ties cleanly (e.g., survival/accounting/health before general software;
    # research_humanities_lang before esoteric when explicit storytelling/allusion terms appear alongside Eastern heritage)
    is_story = is_cultural_storytelling_domain(domain, context)
    priority = (
        "survival_tech_tree",
        "accounting_finance",
        "health_legal_advisory",
        "business_management",
        "engineering_diy",
        "software_it",
        "research_humanities_lang" if is_story else "esoteric_divination",
        "esoteric_divination" if is_story else "research_humanities_lang",
    )
    for aid in priority:
        kws = DOMAIN_ARCHETYPES[aid]["keywords"]
        hits = sum(1 for kw in kws if _keyword_matches(kw, haystack))
        if hits > best_hits:
            best_hits = hits
            best_id = aid
    return best_id


def get_archetype_spec(archetype_id: str) -> dict[str, Any]:
    return dict(DOMAIN_ARCHETYPES.get(archetype_id, DOMAIN_ARCHETYPES["general_profession"]))


def instruction_for(domain: str, context: str = "") -> str:
    """Return domain guardrail instruction string (backward compatible with V5)."""
    aid = detect_archetype(domain, context)
    return DOMAIN_ARCHETYPES[aid]["instruction"]


def load_cached_profiles(cache_path: str | Path = CACHE_PATH) -> dict[str, Any]:
    p = Path(cache_path)
    if not p.is_file():
        return {}
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def save_cached_profiles(profiles: dict[str, Any], cache_path: str | Path = CACHE_PATH) -> None:
    target = Path(cache_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=".profiles_", suffix=".tmp", dir=target.parent, text=True)
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as handle:
            json.dump(profiles, handle, ensure_ascii=False, indent=2)
        os.replace(tmp_name, target)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def build_auto_profile_prompt(domain: str, context: str = "") -> str:
    """Build a compact prompt to discover a Domain Profile for any arbitrary profession."""
    return (
        f"Bạn là kiến trúc sư giáo trình đa ngành. Hãy phân tích lĩnh vực/nghề: '{domain}'.\n"
        f"Ngữ cảnh bổ sung: {context or 'Không có'}.\n"
        "Trả về DUY NHẤT 1 JSON object ngắn gọn:\n"
        '{"title":"Tên giáo trình chuẩn","recommended_days":N,"persona":"Chuyên gia...","category":"...",'
        '"archetype":"survival_tech_tree|accounting_finance|business_management|engineering_diy|software_it|health_legal_advisory|research_humanities_lang|general_profession",'
        '"instruction":"Quy tắc giảng dạy + chuẩn mực ngành + cảnh báo rủi ro bắt buộc",'
        '"example_requirement":"Loại ví dụ cụ thể bắt buộc cho từng bài",'
        '"mandatory_milestones":["snake_case_1","snake_case_2"],'
        '"custom_risk_notes":["Cảnh báo an toàn/pháp lý/thực tế đặc thù của ngành"]}\n'
        "Quy tắc: recommended_days phải phản ánh ĐÚNG độ rộng thật của ngành (không ép phồng số ngày), LUÔN dùng tiếng Việt."
    )


def get_or_create_domain_profile(
    domain: str,
    llm_callable: Callable[..., str] | None = None,
    context: str = "",
    cache_path: str | Path = CACHE_PATH,
) -> dict[str, Any]:
    """Resolve a domain profile from predefined packs -> local cache -> optional AI discovery -> archetype fallback."""
    key = (domain or "").strip().lower()
    if not key:
        return dict(DOMAIN_ARCHETYPES["general_profession"])

    # 1. Predefined shortcuts (exact or clear keyword match)
    if key in PREDEFINED_PROFILES:
        prof = dict(PREDEFINED_PROFILES[key])
        prof.setdefault("archetype", detect_archetype(domain, context))
        return prof
    if "access" in key and "vba" in key or key == "access":
        return dict(PREDEFINED_PROFILES["access"])
    if "excel" in key and ("vba" in key or "power" in key) or key == "excel":
        return dict(PREDEFINED_PROFILES["excel"])

    # 2. Local persistent cache
    cache = load_cached_profiles(cache_path)
    if key in cache and isinstance(cache[key], dict):
        prof = dict(cache[key])
        prof.setdefault("archetype", detect_archetype(domain, context))
        return prof

    # 3. Optional dynamic discovery via LLM / Web AI
    if llm_callable is not None:
        from roadmap_pipeline import load_json_response
        prompt = build_auto_profile_prompt(domain, context)
        raw = llm_callable(prompt, f"DomainProfile:{key[:24]}", json_mode=True)
        parsed = load_json_response(str(raw or ""))
        if isinstance(parsed, dict) and parsed.get("title"):
            parsed.setdefault("archetype", detect_archetype(domain, context))
            cache[key] = parsed
            save_cached_profiles(cache, cache_path)
            return parsed

    # 4. Deterministic archetype fallback (works 100% offline, 0 API)
    aid = detect_archetype(domain, context)
    spec = get_archetype_spec(aid)
    return {
        "title": domain.strip(),
        "recommended_days": 45,
        "persona": f"Chuyên gia {spec['label_vi']}",
        "category": spec["label_vi"],
        "archetype": aid,
        "instruction": spec["instruction"],
        "example_requirement": spec["example_requirement"],
        "preferred_visuals": list(spec["preferred_visuals"]),
        "audit_flags": dict(spec["audit_flags"]),
        "mandatory_milestones": [],
    }
