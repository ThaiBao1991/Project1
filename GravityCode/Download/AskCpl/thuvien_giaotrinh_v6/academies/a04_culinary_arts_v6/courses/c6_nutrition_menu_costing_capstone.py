"""Course 6 (~50 ngày): Dinh Dưỡng Ẩm Thực, Meal-Prep Khoa Học, Định Lượng Công Thức Chuẩn, Tính Food Cost – Quản Trị Bếp & Đại Đồ Án."""

from __future__ import annotations

from thuvien_giaotrinh_v6.v6_library_builder import make_chapter, unit_from_rows

ARCH = "engineering_diy"
MATS = [
    "Cân điện tử nhà bếp, hộp thủy tinh chia ngăn bảo quản chân không/cấp đông, nhiệt kế kiểm tra tủ mát (<4°C) & tủ đông (-18°C)",
    "Bảng tính định lượng công thức chuẩn (Yield %, Food Cost %, Menu Engineering Matrix) & sơ đồ bố trí dây chuyền bếp một chiều",
]

CHAPTERS = [
    make_chapter(
        "cul6_ch01_culinary_nutrition_mealprep_preservation",
        "Chương 1: Dinh Dưỡng Ẩm Thực Theo Vòng Đời, Chế Biến Bảo Toàn Vitamin & Hệ Thống `Meal-Prep` Cấp Đông Khoa Học",
        "Nấu ngon đi đôi với nuôi dưỡng cơ thể bền vững: giữ trọn vi chất khi gia nhiệt, thiết kế mâm cơm theo từng lứa tuổi và chuẩn bị thực phẩm cả tuần vẫn tươi mới.",
        [
            unit_from_rows(
                "cul6_u01_nutrient_retention_lifecycle_menus",
                "Kỹ thuật nấu bảo toàn vi chất, thực đơn ít muối – kiểm soát đường huyết `GI` & Chế biến cho trẻ nhỏ – người cao tuổi – người tập luyện",
                "Biến kiến thức dinh dưỡng khô khan thành những mâm cơm gia đình đậm đà hương vị tự nhiên mà không lạm dụng đường tinh luyện hay muối.",
                [
                    ("cul6_vitamin_retention_cooking_methods", "Khoa Học Giữ Trọn Vi Chất Khi Chế Biến: Bảo Vệ Vitamin Tan Trong Nước (`B, C` Hấp Ngắn Thay Vì Luộc Ngập Nước) & Hấp Thu Nhóm Tan Trong Dầu (`A, D, E, K`)",
                     "Tại sao băm tỏi rồi để nghỉ 10 phút ngoài không khí trước khi phi giúp kích hoạt tối đa enzyme tạo Allicin có lợi, và xào cà chua chín với chút dầu giúp tăng hấp thu Lycopene gấp 4 lần.",
                     "Thực hiện mâm cơm 4 món tối ưu hóa bảo toàn hoạt chất sinh học tự nhiên không nêm bột ngọt công nghiệp",
                     ["nutrient_retention_steaming", "allicin_garlic_10min_rule", "fat_soluble_vitamins"], 2),
                    ("cul6_low_sodium_umami_low_gi_swaps", "Giảm `40% Natri` Mà Món Ăn Vẫn Đậm Đà Nhờ Cộng Hưởng `Umami + Axit Tự Nhiên + Thảo Mộc Thơm` & Kỹ Thuật Hạ Chỉ Số Đường Huyết `GI` Của Cơm Tinh Bột",
                     "Làm nguội cơm trắng/khoai tây trong tủ mát 12 giờ rồi hâm nóng lại để chuyển hóa một phần tinh bột thành Tinh bột kháng (Resistant Starch) nuôi lợi khuẩn đường ruột.",
                     "Chế biến thực đơn 3 bữa giàu chất xơ hòa tan, tinh bột kháng và đạm nạc thân thiện tim mạch (lưu ý tham khảo dinh dưỡng lành mạnh, không thay thế phác đồ bác sĩ)",
                     ["umami_salt_reduction", "resistant_starch_cooling", "low_glycemic_cooking"], 2),
                    ("cul6_toddler_elderly_texture_nutrition", "Thiết Kế Cấu Trúc Món Ăn Giàu Mật Độ Dinh Dưỡng Cho Trẻ Ăn Dặm (Không Nêm Mặn Dưới 1 Tuổi, Cắt Dài Chống Hóc) & Người Cao Tuổi Dễ Nhai Nuốt",
                     "Cảnh báo an toàn: tránh mật ong cho trẻ dưới 12 tháng tuổi do nguy cơ bào tử Clostridium botulinum và cắt dọc bốn quả nho/cà chua bi tránh hóc đường thở.",
                     "Thực hiện bộ thực đơn mềm giàu sắt–kẽm–canxi tự nhiên từ cá hồi, thịt bò băm hầm rau củ và cháo hạt sen ninh nhừ",
                     ["infant_botulism_honey_warning", "choking_hazard_food_cuts", "nutrient_dense_soft_meals"], 2),
                    ("cul6_Batch_mealprep_blast_chill_reheat", "Hệ Thống `Meal-Prep` Thông Minh 2 Giờ Cuối Tuần Cho 5 Ngày Bận Rộn: Làm Nguội Nhanh Qua Vùng Nguy Hiểm, Hút Chân Không & Cấp Đông Không Cháy Lạnh",
                     "Phân loại nhóm món cấp đông càng thấm ngon (món hầm, cà ri, thịt viên, cốt sốt) với nhóm rau lá phải sơ chế ráo nước lót giấy thấm giữ tươi giòn 6 ngày ở 2°C.",
                     "Sơ chế, chia khay nhãn ngày tháng và đóng gói hoàn chỉnh 15 hộp bữa ăn chuẩn vị mà khi hâm nóng không bị mùi tủ lạnh (Warmed-over Flavor)",
                     ["safe_cooling_two_hour_rule", "freezer_burn_prevention", "modular_component_mealprep"], 2),
                ],
                diff="intermediate", archetype=ARCH, materials=MATS,
            ),
        ],
    ),
    make_chapter(
        "cul6_ch02_kitchen_management_costing_mega_capstone",
        "Chương 2: Định Lượng Công Thức Chuẩn (`Yield %`), Tính Giá Vốn `Food Cost`, Vận Hành Bếp Một Chiều & Đại Đồ Án Tiệc 9 Món",
        "Làm chủ bài toán kinh tế sống còn của bếp nhà hàng – bếp trung tâm và tổ chức thực hiện trọn vẹn đại tiệc nhiều món ra đúng nhịp nóng hổi.",
        [
            unit_from_rows(
                "cul6_u02_yield_test_foodcost_menu_workflow",
                "Đo tỷ lệ hao hụt sơ chế `Butcher's Yield Test`, Lập thẻ công thức chuẩn `Standardized Recipe`, Tính `Food Cost %` & Điều phối `Mise en Place` giờ cao điểm",
                "Hiểu vì sao nhiều quán nấu rất ngon vẫn lỗ nặng do tính giá vốn theo giá mua thô thay vì giá thành phẩm sau lọc xương – gọt vỏ – hao ngót nhiệt.",
                [
                    ("cul6_butchers_yield_ap_vs_ep_cost", "Bài Đo Thực Nghiệm Hao Hụt Sơ Chế (`As-Purchased AP` vs `Edible Portion EP`): Tính Đúng Giá Vốn Thực Tế Sau Lọc Da Xương & Hao Ngót Khi Nướng/Hầm",
                     "Ví dụ thực tế: mua 1kg cá chẽm nguyên con 160.000đ, lọc phi-lê sạch còn 480g (`Yield = 48%`) thì giá vốn 1kg phi-lê thực chất là 333.333đ chứ không phải 160.000đ.",
                     "Thực hiện cân đo Butcher's Test thực tế trên 3 nhóm nguyên liệu (cá nguyên con, thăn bò, rau ăn lá) và lập bảng hệ số quy đổi giá thực",
                     ["ap_vs_ep_yield_test", "cooking_shrinkage_loss", "true_portion_costing"], 3),
                    ("cul6_standardized_recipe_menu_engineering", "Thiết Kế Thẻ Công Thức Chuẩn Hóa (`Standardized Recipe Card`), Định Giá Thực Đơn `Food Cost 28%–33%` & Ma Trận `Menu Engineering (Stars, Plowhorses, Puzzles, Dogs)`",
                     "Phân loại món ăn theo hai trục Độ phổ biến và Lợi nhuận gộp tuyệt đối (Contribution Margin) để tối ưu hóa cấu trúc thực đơn và kiểm soát thất thoát kho.",
                     "Bộ thẻ công thức chuẩn 10 món kèm bảng tính tự động cập nhật tỷ lệ giá vốn khi giá chợ biến động",
                     ["standardized_recipe_card", "food_cost_percentage", "menu_engineering_matrix"], 3),
                    ("cul6_mise_en_place_plating_timing_flow", "Nghệ Thuật Sắp Xếp Trạm Bếp `Mise en Place`, Nguyên Tắc Trình Bày Đĩa Hiện Đại (Độ Cao, Tương Phản Kết Cấu, Màu Sắc) & Biểu Đồ Ngược Giờ Ra Món (`Backwards Timing`)",
                     "Lập lịch lùi phút từ lúc đặt đĩa lên bàn để món súp đang bốc khói, miếng Steak vừa nghỉ đủ 5 phút ấm mọng và món tráng miệng lạnh đông chuẩn cấu trúc.",
                     "Sơ đồ điều phối thời gian ngược cho bữa tiệc 6 người ăn 5 món chỉ do 1 đầu bếp đứng bếp thực hiện ung dung",
                     ["mise_en_place_station", "modern_plating_geometry", "backwards_service_timing"], 3),
                    ("cul6_ch02_review", "Ôn Tập Khóa 6: Kiểm Chứng An Toàn Trữ Lạnh, Bảo Toàn Dinh Dưỡng, Tỷ Lệ Hao Hụt `EP/AP` & Lịch Điều Phối Ra Món",
                     "Tổng hợp toàn bộ tư duy tổ chức khoa học của một Bếp trưởng điều hành chuyên nghiệp.",
                     "Hồ sơ kế hoạch thực đơn tuần gia đình kết hợp bảng dự toán chi phí tiệc 10 khách chính xác từng nghìn đồng",
                     ["review", "yield_food_cost", "mealprep_haccp", "service_timing"], 3, "review"),
                ],
                diff="advanced", archetype=ARCH, materials=MATS,
            ),
            unit_from_rows(
                "cul6_u03_culinary_academy_mega_capstone",
                "Đại Đồ Án Tốt Nghiệp Đại Học Viện Ẩm Thực (8 Ngày): Thiết Kế, Định Giá & Trực Tiếp Chế Biến Đại Tiệc Giao Thoa Việt – Á – Âu 9 Món `Heritage Tasting Menu`",
                "Hợp nhất toàn bộ tinh hoa 6 khóa học từ khoa học thực phẩm, kỹ thuật dao/lửa, quốc hồn món Việt, tinh hoa Á – Âu đến bánh Pháp trong một thực đơn đẳng cấp.",
                [
                    ("cul6_cap_d1_concept_costing_prep_plan", "Đại Đồ Án (Ngày 1/8): Thiết Kế Thực Đơn Thưởng Thức 9 Món (`Tasting Menu`), Cân Bằng Đường Cong Vị Giác, Tính `Food Cost` & Lịch Sơ Chế 48 Giờ",
                     "Phối hợp nhịp nhàng từ món mở vị chua thanh giòn mát, tăng dần độ đậm Umami đến đỉnh cao đạm đỏ và kết thúc bằng vị ngọt thanh mát làm sạch vòm miệng.",
                     "Hồ sơ thực đơn, danh sách đi chợ phân nhóm nhiệt độ bảo quản và lịch sơ chế chi tiết theo giờ",
                     ["capstone", "tasting_menu_arc", "prep_schedule_48h"], 4, "capstone"),
                    ("cul6_cap_d2_stocks_tares_sourdough_starter", "Đại Đồ Án (Ngày 2/8): Giai Đoạn Nền Tảng Trước 24 Giờ — Ninh Nước Dùng Trong & Sốt `Demi-Glace`, Muối Đồ Chua Nhanh & Nhào Ủ Lạnh Bánh Mì `Sourdough`",
                     "Hoàn tất toàn bộ các cấu phần cần thời gian chiết xuất dài và lên men chậm để ngày chính tiệc hoàn toàn chủ động.",
                     "Bộ cốt nước dùng, sốt nền cô đặc, dầu thảo mộc xanh và khối bột bánh mì ủ lạnh sẵn sàng trong tủ mát",
                     ["capstone", "foundation_stocks_sauces", "cold_retard_dough"], 4, "capstone"),
                    ("cul6_cap_d3_cold_appetizers_knife_precision", "Đại Đồ Án (Ngày 3/8): Khai Vị Lạnh & Món Cuốn Tinh Xảo — Gỏi Hải Sản Bưởi Hồng Nước Mắm Cân Bằng Ngũ Vị & Cuốn Khai Vị Cắt Dao Chuẩn Mực",
                     "Thể hiện độ sắc nét của kỹ thuật dao thái sợi đều tăm tắp, xử lý hải sản săn giòn ngọt lịm và trình bày mở màn đầy màu sắc.",
                     "Hoàn thiện 2 món khai vị đầu tiệc cân bằng độ giòn, hương thảo mộc Việt và vị chua dịu kích thích vị giác",
                     ["capstone", "amuse_bouche_appetizer", "five_flavor_salad"], 4, "capstone"),
                    ("cul6_cap_d4_consomme_broth_soup_course", "Đại Đồ Án (Ngày 4/8): Món Súp Tinh Khiết — Nước Dùng Thanh Trong Như Hổ Phách Hoặc Súp Nấm Kem Nhũ Hóa Kèm Bánh Mì `Sourdough` Mới Ra Lò",
                     "Nướng ổ bánh mì Sourdough nở bung tai giòn rụm phục vụ nóng cùng chén súp trong vắt thơm nồng hương vị tự nhiên.",
                     "Hoàn thiện món súp nóng và rổ bánh mì nghệ nhân kèm bơ đánh bông muối biển thảo mộc",
                     ["capstone", "crystal_clear_soup", "fresh_baked_sourdough"], 4, "capstone"),
                    ("cul6_cap_d5_asian_umami_seafood_course", "Đại Đồ Án (Ngày 5/8): Món Chuyển Tiếp Châu Á — Phi-Lê Cá Da Giòn Rụm Trên Nền Cơm `Risotto / Dashi` Kết Hợp Kỹ Thuật Áp Chảo Không Cong",
                     "Chứng minh kỹ thuật kiểm soát chảo nóng giữ lớp da cá giòn tan như bánh quy trong khi thớ cá bên dưới mọng trắng mềm mại.",
                     "Hoàn thiện đĩa hải sản giao thoa Á – Âu kèm bọt sốt chanh vàng nhẹ thanh",
                     ["capstone", "crispy_skin_seafood", "east_west_umami_bridge"], 4, "capstone"),
                    ("cul6_cap_d6_signature_meat_main_course", "Đại Đồ Án (Ngày 6/8): Món Chính Đinh Của Bữa Tiệc — Thăn Bò / Ức Vịt `Reverse Sear` Tâm Hồng `54°C` Sốt `Demi-Glace` Rượu Vang & Khoai Tây Nghiền Mịn",
                     "Kiểm soát chuẩn xác nhiệt độ nghỉ của thịt, độ bóng gương của sốt cô đặc và bố cục trình bày ba chiều sang trọng trên đĩa nóng.",
                     "Hoàn thiện đĩa món chính đạm đỏ đạt chuẩn nhà hàng Fine-Dining từ độ chín đến nhiệt độ phục vụ",
                     ["capstone", "signature_steak_main", "fine_dining_plating"], 5, "capstone"),
                    ("cul6_cap_d7_vietnamese_heritage_highlight", "Đại Đồ Án (Ngày 7/8): Điểm Nhấn Quốc Hồn Việt Nam — Phiên Bản Tinh Tuyển Món Nước / Món Kho Truyền Thống Ninh Chuẩn Khoa Học",
                     "Tôn vinh bản sắc ẩm thực Việt bằng kỹ thuật kiểm soát nhiệt hiện đại: nước dùng trong ngọt xương tự nhiên, gia vị rang thơm và rau thơm tươi mát.",
                     "Hoàn thiện khẩu phần tinh tuyển ẩm thực truyền thống Việt Nam ấm áp cuối chặng mặn",
                     ["capstone", "vietnamese_culinary_crown", "clean_bone_broth"], 4, "capstone"),
                    ("cul6_cap_d8_patisserie_finale_audit", "Đại Đồ Án (Ngày 8/8): Tráng Miệng `Patisserie` Đa Kết Cấu (`Choux / Mousse / Chocolate`), Pha Chế Cà Phê Đặc Sản & Tổng Kết Kiểm Toán Giá Vốn Thực Tế",
                     "Khép lại đại tiệc bằng món tráng miệng hội tụ đủ 4 kết cấu (mềm mịn, giòn xốp, chua tươi, bóng mượt) và đối chiếu Food Cost thực tế sát dự toán dưới 2%.",
                     "Hoàn thành trọn vẹn thực đơn 9 món kèm sổ hồ sơ công thức chuẩn hóa và báo cáo giá vốn nghiệm thu",
                     ["capstone", "multi_texture_dessert", "full_banquet_audit"], 5, "capstone"),
                ],
                diff="advanced", archetype=ARCH, materials=MATS,
            ),
        ],
    ),
]

COURSE_SPEC = {
    "course_id": "cul6_nutrition_menu_costing_capstone",
    "title": "Khóa 6: Dinh Dưỡng Ẩm Thực, Meal-Prep Cấp Đông Khoa Học, Tính Giá Vốn Food Cost & Đại Đồ Án Tiệc 9 Món",
    "archetype": ARCH,
    "category": "frontier",
    "prerequisites_courses": ["cul1_food_science_knife_heat", "cul2_vietnamese_savory_heritage", "cul5_western_artisan_patisserie"],
    "minutes_per_day": 60,
    "domain": "Culinary Nutrition, Nutrient Retention, HACCP Meal-Prep, Butcher's Yield Test, Standardized Recipes, Food Costing, Menu Engineering & Tasting Menu",
    "summary": "Hoàn thiện mảnh ghép của người đầu bếp toàn diện: nấu ăn bảo toàn tối đa vitamin, giảm muối thông minh nhờ Umami, hệ thống Meal-Prep trữ đông khoa học không mùi tủ lạnh, đo tỷ lệ hao hụt sơ chế EP/AP, tính Food Cost – Menu Engineering và thực hiện Đại Đồ Án đại tiệc 9 món Việt – Á – Âu.",
    "learning_outcomes": [
        "Áp dụng đúng phương pháp gia nhiệt giữ trọn vitamin, giảm 40% muối mà vẫn đậm vị và chế biến an toàn cho trẻ nhỏ, người lớn tuổi.",
        "Tổ chức quy trình Meal-Prep làm nguội nhanh và bảo quản cấp đông giữ nguyên cấu trúc tươi ngon cả tuần.",
        "Thực hiện bài đo Butcher's Yield Test, lập thẻ công thức chuẩn và tính chính xác tỷ lệ Food Cost %.",
        "Lập lịch điều phối ngược giờ ra món và tự tay hoàn thành thực đơn đại tiệc thưởng thức 9 món chuẩn mực.",
    ],
    "hardware_notes": [
        "Thực hành hoàn toàn với thiết bị bếp gia đình, cân điện tử và bảng tính quản lý công thức.",
    ],
    "chapters": CHAPTERS,
}
