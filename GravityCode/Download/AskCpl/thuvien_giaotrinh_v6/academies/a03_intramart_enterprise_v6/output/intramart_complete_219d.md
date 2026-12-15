# Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến

> **Mã khóa:** `intramart_complete_219d` · **Tổng số ngày:** 219 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** Không (bắt đầu từ con số 0)
> **Mục tiêu:** Nâng cấp toàn diện lộ trình `roadmap_intramart_72.md` (169 ngày cũ lặp khung 1..15) thành Học viện Thực chiến V6 gồm 5 Khóa học độc lập liên thông (0% trùng lặp, 100% nguyên tử, Điểm sức khỏe 100/100) bao phủ trọn vẹn cả hệ thống bảo trì `WebPlatform / AppFramework Ver.7.2` lẫn nền tảng hiện hành `iAP Accel Platform 2025–2026`: từ kiến trúc 3 tầng, dựng môi trường Docker, cấu hình Logging/JIS2004, Portal/ViewCreator, Access Security và `Application Common Master` đa thời điểm – kiêm nhiệm, tiến lên `Script Development Model (SSJS)`, `JavaEE / SAStruts + S2JDBC`, `TERASOLUNA Spring MVC + MyBatis3`, `Jobnet`, trái tim phê duyệt `IM-Workflow` + Plugin + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`, giao diện đa tầng `iframe` chuẩn `CSP`, biểu mẫu chứng từ Nhật `Chohyo PDF / POI SXSSF`, `SSO (SAML/OIDC)`, kiểm thử `Playwright`, tối ưu `JVM/Deadlock`, đóng gói `.imm`, chiến lược di trú `Ver.7.2 → iAP` và Đại Đồ Án 10 ngày Hệ Thống Phê Duyệt Nhân Sự – Mua Sắm Đa Pháp Nhân.

> **Lưu ý môi trường / an toàn:** Thực hành mượt trên máy tính cá nhân phổ thông (RAM 8–16GB) qua môi trường Docker Compose mô phỏng cục bộ (Tomcat/Resin + PostgreSQL UTF-8 + Keycloak). | Không sử dụng địa chỉ máy chủ nội bộ hay tài khoản quản trị riêng của khách hàng; mọi cấu hình đều dùng biến môi trường và dữ liệu mẫu độc lập. | Các nghiệp vụ hợp đồng nhân sự, hóa đơn và lưu trữ chứng từ đối chiếu rõ quy định kiểm soát nội bộ và chuẩn mực kế toán hiệu lực 2025–2026. | Thực hành mượt trên máy tính cá nhân RAM 8–16GB qua Docker Compose cục bộ (Tomcat/Resin + PostgreSQL UTF-8) kèm eBuilder/Eclipse. | Thực hành trực tiếp trên eBuilder / Eclipse với JDK, PostgreSQL Docker cục bộ và bộ thư viện chuẩn của intra-mart. | Thực hành trực tiếp trên môi trường iAP Accel Platform (kèm IM-Workflow, Forma, BIS, LogicDesigner) trên Docker cục bộ. | Thực hành trọn vẹn trên máy cá nhân với Docker (iAP + Keycloak SSO + Mock ERP) và Node.js + Playwright. | Thực hành trọn vẹn trên máy tính cá nhân RAM 8–16GB với Docker Compose (mô phỏng cụm HA 2 nút + PostgreSQL + k6 + Playwright).

# Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành

## Day 1 — Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiến trúc chuẩn của NTT Data.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị (Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô-đun hóa trên iAP.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ kiến trúc thành phần & bảng ánh xạ cổng kết nối `im72_topology_blueprint.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ kiến trúc thành phần & bảng ánh xạ cổng kết nối `im72_topology_blueprint.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiến trúc chuẩn của NTT Data.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ kiến trúc thành phần & bảng ánh xạ cổng kết nối `im72_topology_blueprint.md`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ kiến trúc thành phần & bảng ánh xạ cổng kết nối `im72_topology_blueprint.md`

**Tags:** #intramart_complete_219d #day1 #intramart_v72 #webplatform_arch #service_platform

---

## Day 2 — Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô-đun hóa trên iAP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`): Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiến trú
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart` (Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Kiêm nhiệm và Lịch sử thế h)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu 40 mục cấu hình & thuật ngữ `v72_to_iap_rosetta_matrix.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu 40 mục cấu hình & thuật ngữ `v72_to_iap_rosetta_matrix.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô-đun hóa trên iAP.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu 40 mục cấu hình & thuật ngữ `v72_to_iap_rosetta_matrix.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu 40 mục cấu hình & thuật ngữ `v72_to_iap_rosetta_matrix.xlsx`

**Tags:** #intramart_complete_219d #day2 #iap_accel_platform #juggling_composer #version_mapping

---

## Day 3 — Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Kiêm nhiệm và Lịch sử thế hệ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`): Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiến trú; Day 2 (Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị): Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle (Kiểm tra phiên bản Java, bộ nhớ khởi tạo JVM và trình điều khiển JDBC tương thích cho cả môi trường bảo trì 7.2 lẫn phát)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tay tra cứu 120 thuật ngữ nghiệp vụ Nhật–Việt–Anh `im_kanji_glossary_pack.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tay tra cứu 120 thuật ngữ nghiệp vụ Nhật–Việt–Anh `im_kanji_glossary_pack.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Ki
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Kiêm nhiệm và Lịch sử thế hệ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tay tra cứu 120 thuật ngữ nghiệp vụ Nhật–Việt–Anh `im_kanji_glossary_pack.json`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tay tra cứu 120 thuật ngữ nghiệp vụ Nhật–Việt–Anh `im_kanji_glossary_pack.json`

**Tags:** #intramart_complete_219d #day3 #kanji_glossary #release_notes_v72 #japanese_enterprise

---

## Day 4 — Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kiểm tra phiên bản Java, bộ nhớ khởi tạo JVM và trình điều khiển JDBC tương thích cho cả môi trường bảo trì 7.2 lẫn phát triển iAP mới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`): Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiến trú; Day 2 (Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị): Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô; Day 3 (Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`): Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Kiêm nh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Giải Phẫu Cây Thư Mục Cài Đặt `imart`: Tách Biệt Cấu Hình `conf`, Mã Nguồn `pages/src` & Kho Tệp Chung `Public/Session Storage` (Hiểu rõ nơi đặt tệp cấu hình XML, nơi sinh mã biên dịch tạm và cơ chế đồng bộ tệp đính kèm giữa nhiều nút máy chủ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản kiểm tra tương thích môi trường tự động `check_im_prereqs.sh`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản kiểm tra tương thích môi trường tự động `check_im_prereqs.sh`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kiểm tra phiên bản Java, bộ nhớ khởi tạo JVM và trình điều khiển JDBC tương thích cho cả môi tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra phiên bản Java, bộ nhớ khởi tạo JVM và trình điều khiển JDBC tương thích cho cả môi trường bảo trì 7.2 lẫn phát triển iAP mới.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản kiểm tra tương thích môi trường tự động `check_im_prereqs.sh`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản kiểm tra tương thích môi trường tự động `check_im_prereqs.sh`

**Tags:** #intramart_complete_219d #day4 #caucho_resin #tomcat_servlet #jdbc_compatibility

---

## Day 5 — Giải Phẫu Cây Thư Mục Cài Đặt `imart`: Tách Biệt Cấu Hình `conf`, Mã Nguồn `pages/src` & Kho Tệp Chung `Public/Session Storage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu rõ nơi đặt tệp cấu hình XML, nơi sinh mã biên dịch tạm và cơ chế đồng bộ tệp đính kèm giữa nhiều nút máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`): Phân tích vai trò máy chủ Web/Servlet, tầng dịch vụ phân tán RMI và kho lưu trữ tệp ảo trên kiến trú; Day 2 (Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị): Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô; Day 3 (Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`): Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Kiêm nh; Day 4 (Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle): Kiểm tra phiên bản Java, bộ nhớ khởi tạo JVM và trình điều khiển JDBC tương thích cho cả môi trường 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Thiết Lập Phòng Thí Nghiệm Cục Bộ Bằng `Docker Compose`: Khởi Chạy `PostgreSQL` Chuẩn `UTF-8` + Máy Chủ Ứng Dụng `Resin`/Tomcat (Dựng môi trường thực hành tái tạo lại được trong 3 phút trên máy cá nhân phổ thông mà không làm bẩn hệ điều hành chính.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản đồ đường dẫn hệ thống và quy ước đặt tệp `imart_directory_inspector.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản đồ đường dẫn hệ thống và quy ước đặt tệp `imart_directory_inspector.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu rõ nơi đặt tệp cấu hình XML, nơi sinh mã biên dịch tạm và cơ chế đồng bộ tệp đính kèm giữa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Cây Thư Mục Cài Đặt `imart`: Tách Biệt Cấu Hình `conf`, Mã Nguồn `pages/src` & Kho Tệp Chung `Public/Session Storage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ nơi đặt tệp cấu hình XML, nơi sinh mã biên dịch tạm và cơ chế đồng bộ tệp đính kèm giữa nhiều nút máy chủ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản đồ đường dẫn hệ thống và quy ước đặt tệp `imart_directory_inspector.py`
- Sản phẩm đầu ra tự kiểm chứng: Bản đồ đường dẫn hệ thống và quy ước đặt tệp `imart_directory_inspector.py`

**Tags:** #intramart_complete_219d #day5 #imart_folders #virtual_storage #xml_conf_layout

---

## Day 6 — Thiết Lập Phòng Thí Nghiệm Cục Bộ Bằng `Docker Compose`: Khởi Chạy `PostgreSQL` Chuẩn `UTF-8` + Máy Chủ Ứng Dụng `Resin`/Tomcat
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dựng môi trường thực hành tái tạo lại được trong 3 phút trên máy cá nhân phổ thông mà không làm bẩn hệ điều hành chính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị): Xác định rõ các thành phần đã hợp nhất hoặc đổi tên khi chuyển từ bản 7.2 sang kiến trúc đơn khối mô; Day 3 (Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`): Nắm vững hệ thống thuật ngữ Kanji chuẩn của hãng như Tenant, Group, Role, Matter, Flow, Act, Kiêm nh; Day 4 (Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle): Kiểm tra phiên bản Java, bộ nhớ khởi tạo JVM và trình điều khiển JDBC tương thích cho cả môi trường ; Day 5 (Giải Phẫu Cây Thư Mục Cài Đặt `imart`: Tách Biệt Cấu Hình `conf`, Mã Nguồn `pages/src` & Kho Tệp Chung `Public/Session Storage`): Hiểu rõ nơi đặt tệp cấu hình XML, nơi sinh mã biên dịch tạm và cơ chế đồng bộ tệp đính kèm giữa nhiề
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tệp khởi tạo hạ tầng cục bộ `docker-compose.intramart-lab.yml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tệp khởi tạo hạ tầng cục bộ `docker-compose.intramart-lab.yml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dựng môi trường thực hành tái tạo lại được trong 3 phút trên máy cá nhân phổ thông mà không làm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Lập Phòng Thí Nghiệm Cục Bộ Bằng `Docker Compose`: Khởi Chạy `PostgreSQL` Chuẩn `UTF-8` + Máy Chủ Ứng Dụng `Resin`/Tomcat
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng môi trường thực hành tái tạo lại được trong 3 phút trên máy cá nhân phổ thông mà không làm bẩn hệ điều hành chính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tệp khởi tạo hạ tầng cục bộ `docker-compose.intramart-lab.yml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tệp khởi tạo hạ tầng cục bộ `docker-compose.intramart-lab.yml`

**Tags:** #intramart_complete_219d #day6 #docker_intramart #postgres_utf8_init #local_sandbox

---

## Day 7 — Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: worked_example (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng của các dịch vụ nền.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch` (Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển khai lên máy chủ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tệp cấu hình `http.xml` / `imart.xml` & kịch bản khởi tạo schema `init_tenant_db.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tệp cấu hình `http.xml` / `imart.xml` & kịch bản khởi tạo schema `init_tenant_db.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng của các dịch vụ nền.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tệp cấu hình `http.xml` / `imart.xml` & kịch bản khởi tạo schema `init_tenant_db.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tệp cấu hình `http.xml` / `imart.xml` & kịch bản khởi tạo schema `init_tenant_db.sql`

**Tags:** #intramart_complete_219d #day7 #server_manager #jndi_datasource #schema_bootstrap

---

## Day 8 — Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển khai lên máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống): Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng của c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8` (Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiểm thử tức thì trên trình )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ cấu hình gói triển khai chuẩn `project_juggling_profile.imj`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ cấu hình gói triển khai chuẩn `project_juggling_profile.imj`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển khai lên máy chủ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ cấu hình gói triển khai chuẩn `project_juggling_profile.imj`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ cấu hình gói triển khai chuẩn `project_juggling_profile.imj`

**Tags:** #intramart_complete_219d #day8 #appframework_setup #war_packaging #patch_management

---

## Day 9 — Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiểm thử tức thì trên trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống): Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng của c; Day 8 (Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`): Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy (Chuẩn bị khung dự án Java theo quy ước cấu hình tối thiểu của Seasar2 gắn liền với phiên đăng nhập của intra-mart.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ thiết lập chuẩn hóa không gian làm việc `ebuilder_workspace_prefs.epf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ thiết lập chuẩn hóa không gian làm việc `ebuilder_workspace_prefs.epf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiể
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiểm thử tức thì trên trình duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ thiết lập chuẩn hóa không gian làm việc `ebuilder_workspace_prefs.epf`
- Sản phẩm đầu ra tự kiểm chứng: Bộ thiết lập chuẩn hóa không gian làm việc `ebuilder_workspace_prefs.epf`

**Tags:** #intramart_complete_219d #day9 #ebuilder_ide #hot_sync_debug #eclipse_utf8

---

## Day 10 — Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuẩn bị khung dự án Java theo quy ước cấu hình tối thiểu của Seasar2 gắn liền với phiên đăng nhập của intra-mart.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống): Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng của c; Day 8 (Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`): Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển k; Day 9 (Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`): Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiểm thử
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Gỡ Bẫy Khởi Động Lần Đầu: Xung Đột Cổng `Port`, Sai Quyền Thư Mục `Storage`, Lỗi `OutOfMemory PermGen/Metaspace` & Sai Múi Giờ `JST` (Chẩn đoán nhanh 6 lỗi kinh điển khiến máy chủ treo lúc khởi động thông qua nhật ký console và tệp trạng thái tiến trình.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung dự án mẫu biên dịch sạch `im72_sastruts_skeleton`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung dự án mẫu biên dịch sạch `im72_sastruts_skeleton`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuẩn bị khung dự án Java theo quy ước cấu hình tối thiểu của Seasar2 gắn liền với phiên đăng n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuẩn bị khung dự án Java theo quy ước cấu hình tối thiểu của Seasar2 gắn liền với phiên đăng nhập của intra-mart.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung dự án mẫu biên dịch sạch `im72_sastruts_skeleton`
- Sản phẩm đầu ra tự kiểm chứng: Khung dự án mẫu biên dịch sạch `im72_sastruts_skeleton`

**Tags:** #intramart_complete_219d #day10 #sastruts_setup #s2jdbc_config #convention_dicon

---

## Day 11 — Gỡ Bẫy Khởi Động Lần Đầu: Xung Đột Cổng `Port`, Sai Quyền Thư Mục `Storage`, Lỗi `OutOfMemory PermGen/Metaspace` & Sai Múi Giờ `JST`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chẩn đoán nhanh 6 lỗi kinh điển khiến máy chủ treo lúc khởi động thông qua nhật ký console và tệp trạng thái tiến trình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống): Cấu hình tệp kết nối cơ sở dữ liệu hệ thống, nạp bộ bảng lõi và kiểm chứng trạng thái sẵn sàng của c; Day 8 (Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`): Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển k; Day 9 (Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`): Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiểm thử; Day 10 (Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy): Chuẩn bị khung dự án Java theo quy ước cấu hình tối thiểu của Seasar2 gắn liền với phiên đăng nhập c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Hệ Thống Hóa Chương 1: Kiểm Định Kiến Trúc `Ver.7.2` ↔ `iAP`, Luồng Khởi Động `Resin`/`Tomcat` & Môi Trường eBuilder (Tổng hợp quy trình dựng mới hoàn toàn một môi trường phát triển intra-mart sạch lỗi từ con số 0.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh sách kiểm tra tự động chẩn đoán lỗi cài đặt `im_boot_doctor.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh sách kiểm tra tự động chẩn đoán lỗi cài đặt `im_boot_doctor.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chẩn đoán nhanh 6 lỗi kinh điển khiến máy chủ treo lúc khởi động thông qua nhật ký console và t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Khởi Động Lần Đầu: Xung Đột Cổng `Port`, Sai Quyền Thư Mục `Storage`, Lỗi `OutOfMemory PermGen/Metaspace` & Sai Múi Giờ `JST`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chẩn đoán nhanh 6 lỗi kinh điển khiến máy chủ treo lúc khởi động thông qua nhật ký console và tệp trạng thái tiến trình.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh sách kiểm tra tự động chẩn đoán lỗi cài đặt `im_boot_doctor.py`
- Sản phẩm đầu ra tự kiểm chứng: Danh sách kiểm tra tự động chẩn đoán lỗi cài đặt `im_boot_doctor.py`

**Tags:** #intramart_complete_219d #day11 #startup_troubleshooting #metaspace_tuning #timezone_jst

---

## Day 12 — Hệ Thống Hóa Chương 1: Kiểm Định Kiến Trúc `Ver.7.2` ↔ `iAP`, Luồng Khởi Động `Resin`/`Tomcat` & Môi Trường eBuilder
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp quy trình dựng mới hoàn toàn một môi trường phát triển intra-mart sạch lỗi từ con số 0.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 8 (Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`): Chọn đúng tập mô-đun nghiệp vụ cần thiết, tích hợp thư viện JDBC và xuất tệp `.war` chuẩn để triển k; Day 9 (Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`): Thiết lập không gian làm việc chuẩn cho lập trình viên để sửa tệp kịch bản hoặc lớp Java và kiểm thử; Day 10 (Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy): Chuẩn bị khung dự án Java theo quy ước cấu hình tối thiểu của Seasar2 gắn liền với phiên đăng nhập c; Day 11 (Gỡ Bẫy Khởi Động Lần Đầu: Xung Đột Cổng `Port`, Sai Quyền Thư Mục `Storage`, Lỗi `OutOfMemory PermGen/Metaspace` & Sai Múi Giờ `JST`): Chẩn đoán nhanh 6 lỗi kinh điển khiến máy chủ treo lúc khởi động thông qua nhật ký console và tệp tr
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo nghiệm thu hạ tầng phát triển cục bộ `ch01_env_readiness_audit.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo nghiệm thu hạ tầng phát triển cục bộ `ch01_env_readiness_audit.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp quy trình dựng mới hoàn toàn một môi trường phát triển intra-mart sạch lỗi từ con số 0
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Hóa Chương 1: Kiểm Định Kiến Trúc `Ver.7.2` ↔ `iAP`, Luồng Khởi Động `Resin`/`Tomcat` & Môi Trường eBuilder
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình dựng mới hoàn toàn một môi trường phát triển intra-mart sạch lỗi từ con số 0.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo nghiệm thu hạ tầng phát triển cục bộ `ch01_env_readiness_audit.md`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo nghiệm thu hạ tầng phát triển cục bộ `ch01_env_readiness_audit.md`

**Tags:** #intramart_complete_219d #day12 #review #intramart_setup #ebuilder_env #v72_iap_arch

---

# Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`)

## Day 13 — Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm người dùng và tài nguyên máy chủ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID` (Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng để tra cứu sự cố tức )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ hồ sơ cấu hình tham chiếu môi trường Dev/Staging `im_platform_tuning_conf.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ hồ sơ cấu hình tham chiếu môi trường Dev/Staging `im_platform_tuning_conf.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm người dùng và tài nguyên máy chủ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ hồ sơ cấu hình tham chiếu môi trường Dev/Staging `im_platform_tuning_conf.xml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ hồ sơ cấu hình tham chiếu môi trường Dev/Staging `im_platform_tuning_conf.xml`

**Tags:** #intramart_complete_219d #day13 #session_timeout_im #upload_limit_conf #cache_settings

---

## Day 14 — Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng để tra cứu sự cố tức thì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm): Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm người
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên (Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội bộ doanh nghiệp Nhật.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình nhật ký phân tầng và công cụ lọc vết lỗi `im_log_analyzer.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình nhật ký phân tầng và công cụ lọc vết lỗi `im_log_analyzer.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng để tra cứu sự cố tức thì.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình nhật ký phân tầng và công cụ lọc vết lỗi `im_log_analyzer.py`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình nhật ký phân tầng và công cụ lọc vết lỗi `im_log_analyzer.py`

**Tags:** #intramart_complete_219d #day14 #im_log_config #request_id_mdc #log_rotation

---

## Day 15 — Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội bộ doanh nghiệp Nhật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm): Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm người; Day 14 (Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`): Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB (Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ sở dữ liệu cho họ tên Kan)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng phân tích nhật ký biến động dữ liệu danh mục `master_audit_parser.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng phân tích nhật ký biến động dữ liệu danh mục `master_audit_parser.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội bộ doanh nghiệp Nhật.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng phân tích nhật ký biến động dữ liệu danh mục `master_audit_parser.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bảng phân tích nhật ký biến động dữ liệu danh mục `master_audit_parser.sql`

**Tags:** #intramart_complete_219d #day15 #master_update_log #admin_audit_trail #compliance_logging

---

## Day 16 — Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ sở dữ liệu cho họ tên Kanji hiếm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm): Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm người; Day 14 (Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`): Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng đ; Day 15 (Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên): Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`) (Phân loại nhóm mã lỗi hệ thống `IM-xxx`, tùy biến trang thông báo lỗi thân thiện và bật kênh nhắc việc góc màn hình.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ dữ liệu kiểm thử 50 ký tự Kanji đặc biệt `jis2004_kanji_test_suite.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ dữ liệu kiểm thử 50 ký tự Kanji đặc biệt `jis2004_kanji_test_suite.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ sở dữ liệu cho họ tên Kanji hiếm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ dữ liệu kiểm thử 50 ký tự Kanji đặc biệt `jis2004_kanji_test_suite.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ dữ liệu kiểm thử 50 ký tự Kanji đặc biệt `jis2004_kanji_test_suite.sql`

**Tags:** #intramart_complete_219d #day16 #jis2004_surrogate #japanese_charset #utf8mb4_kanji

---

## Day 17 — Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân loại nhóm mã lỗi hệ thống `IM-xxx`, tùy biến trang thông báo lỗi thân thiện và bật kênh nhắc việc góc màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm): Thiết lập các thông số vận hành quan trọng trong thư mục cấu hình để cân bằng giữa trải nghiệm người; Day 14 (Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`): Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng đ; Day 15 (Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên): Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội b; Day 16 (Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB): Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ sở dữ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Cấu Hình Máy Chủ Gửi Thư `SMTP` Đa Ngôn Ngữ, Lịch Nghỉ Lễ Doanh Nghiệp (`Calendar`) & Danh Bạ Dịch Vụ Nội Bộ (Thiết lập kết nối gửi thư thông báo tự động không lỗi phông chữ tiếng Nhật/Việt và khai báo lịch làm việc chuẩn theo từn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tay tra cứu nhanh mã lỗi & cấu hình kênh nhắc việc `im_error_event_config.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tay tra cứu nhanh mã lỗi & cấu hình kênh nhắc việc `im_error_event_config.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân loại nhóm mã lỗi hệ thống `IM-xxx`, tùy biến trang thông báo lỗi thân thiện và bật kênh nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân loại nhóm mã lỗi hệ thống `IM-xxx`, tùy biến trang thông báo lỗi thân thiện và bật kênh nhắc việc góc màn hình.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tay tra cứu nhanh mã lỗi & cấu hình kênh nhắc việc `im_error_event_config.json`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tay tra cứu nhanh mã lỗi & cấu hình kênh nhắc việc `im_error_event_config.json`

**Tags:** #intramart_complete_219d #day17 #im_error_codes #event_navigator #client_notification

---

## Day 18 — Cấu Hình Máy Chủ Gửi Thư `SMTP` Đa Ngôn Ngữ, Lịch Nghỉ Lễ Doanh Nghiệp (`Calendar`) & Danh Bạ Dịch Vụ Nội Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập kết nối gửi thư thông báo tự động không lỗi phông chữ tiếng Nhật/Việt và khai báo lịch làm việc chuẩn theo từng năm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`): Tách riêng luồng nhật ký truy cập, nhật ký SQL và nhật ký lỗi ứng dụng kèm mã định danh người dùng đ; Day 15 (Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên): Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội b; Day 16 (Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB): Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ sở dữ; Day 17 (Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`)): Phân loại nhóm mã lỗi hệ thống `IM-xxx`, tùy biến trang thông báo lỗi thân thiện và bật kênh nhắc vi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Thực Hành Tổng Hợp Cấu Hình & Truy Vết Lỗi: Mô Phỏng 5 Sự Cố Môi Trường Và Khoanh Vùng Nguyên Nhân Qua `im_log` (Rèn phản xạ đọc dấu vết ngăn xếp kết hợp mã lỗi chuẩn của hãng để xử lý sự cố cấu hình mà không cần đoán mò.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu cấu hình máy chủ thư và lịch làm việc năm 2025–2026 `im_smtp_calendar_setup.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu cấu hình máy chủ thư và lịch làm việc năm 2025–2026 `im_smtp_calendar_setup.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập kết nối gửi thư thông báo tự động không lỗi phông chữ tiếng Nhật/Việt và khai báo lịc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Máy Chủ Gửi Thư `SMTP` Đa Ngôn Ngữ, Lịch Nghỉ Lễ Doanh Nghiệp (`Calendar`) & Danh Bạ Dịch Vụ Nội Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập kết nối gửi thư thông báo tự động không lỗi phông chữ tiếng Nhật/Việt và khai báo lịch làm việc chuẩn theo từng năm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu cấu hình máy chủ thư và lịch làm việc năm 2025–2026 `im_smtp_calendar_setup.xml`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu cấu hình máy chủ thư và lịch làm việc năm 2025–2026 `im_smtp_calendar_setup.xml`

**Tags:** #intramart_complete_219d #day18 #smtp_javamail_im #business_calendar #system_parameters

---

## Day 19 — Thực Hành Tổng Hợp Cấu Hình & Truy Vết Lỗi: Mô Phỏng 5 Sự Cố Môi Trường Và Khoanh Vùng Nguyên Nhân Qua `im_log`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rèn phản xạ đọc dấu vết ngăn xếp kết hợp mã lỗi chuẩn của hãng để xử lý sự cố cấu hình mà không cần đoán mò.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên): Đọc hiểu danh mục mã thông điệp khi thêm, sửa, xóa nhân sự hoặc quyền hạn để phục vụ kiểm toán nội b; Day 16 (Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB): Cấu hình đồng bộ bảng mã UTF-8 bốn byte trên trình duyệt, tầng Servlet, kết nối JDBC và cột cơ sở dữ; Day 17 (Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`)): Phân loại nhóm mã lỗi hệ thống `IM-xxx`, tùy biến trang thông báo lỗi thân thiện và bật kênh nhắc vi; Day 18 (Cấu Hình Máy Chủ Gửi Thư `SMTP` Đa Ngôn Ngữ, Lịch Nghỉ Lễ Doanh Nghiệp (`Calendar`) & Danh Bạ Dịch Vụ Nội Bộ): Thiết lập kết nối gửi thư thông báo tự động không lỗi phông chữ tiếng Nhật/Việt và khai báo lịch làm
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản diễn tập chẩn đoán 5 ca lỗi hệ thống `im_log_drill_report.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản diễn tập chẩn đoán 5 ca lỗi hệ thống `im_log_drill_report.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rèn phản xạ đọc dấu vết ngăn xếp kết hợp mã lỗi chuẩn của hãng để xử lý sự cố cấu hình mà không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Tổng Hợp Cấu Hình & Truy Vết Lỗi: Mô Phỏng 5 Sự Cố Môi Trường Và Khoanh Vùng Nguyên Nhân Qua `im_log`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rèn phản xạ đọc dấu vết ngăn xếp kết hợp mã lỗi chuẩn của hãng để xử lý sự cố cấu hình mà không cần đoán mò.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản diễn tập chẩn đoán 5 ca lỗi hệ thống `im_log_drill_report.md`
- Sản phẩm đầu ra tự kiểm chứng: Biên bản diễn tập chẩn đoán 5 ca lỗi hệ thống `im_log_drill_report.md`

**Tags:** #intramart_complete_219d #day19 #log_diagnostics #config_drill #incident_triage

---

## Day 20 — Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: concept (~60 phút · Độ khó 1/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân giao quyền quản trị cấp phòng ban.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP` (Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng theo từng nhóm nhân sự.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình vận hành chuẩn cho quản trị viên hệ thống `sysadmin_tenant_sop.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình vận hành chuẩn cho quản trị viên hệ thống `sysadmin_tenant_sop.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân giao quyền quản trị cấp phòng ban.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình vận hành chuẩn cho quản trị viên hệ thống `sysadmin_tenant_sop.md`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình vận hành chuẩn cho quản trị viên hệ thống `sysadmin_tenant_sop.md`

**Tags:** #intramart_complete_219d #day20 #system_admin_im #tenant_management #group_admin_ops

---

## Day 21 — Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng theo từng nhóm nhân sự.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế): Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân giao 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal` (Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp mỗi lần tải trang.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói cấu hình bố cục trang chủ doanh nghiệp `corporate_portal_layout.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói cấu hình bố cục trang chủ doanh nghiệp `corporate_portal_layout.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng theo từng nhóm nhân sự.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói cấu hình bố cục trang chủ doanh nghiệp `corporate_portal_layout.xml`
- Sản phẩm đầu ra tự kiểm chứng: Gói cấu hình bố cục trang chủ doanh nghiệp `corporate_portal_layout.xml`

**Tags:** #intramart_complete_219d #day21 #intramart_portal #portlet_layout #wsrp_portlet

---

## Day 22 — Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp mỗi lần tải trang.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế): Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân giao ; Day 21 (Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`): Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng the
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm (Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/ghi trên các bảng được phé)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tiện ích trang chủ hiển thị KPI cá nhân `pending_tasks_portlet`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tiện ích trang chủ hiển thị KPI cá nhân `pending_tasks_portlet`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp mỗi lần tải trang.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tiện ích trang chủ hiển thị KPI cá nhân `pending_tasks_portlet`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tiện ích trang chủ hiển thị KPI cá nhân `pending_tasks_portlet`

**Tags:** #intramart_complete_219d #day22 #custom_portlet_dev #async_portlet_load #portal_performance

---

## Day 23 — Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/ghi trên các bảng được phép.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế): Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân giao ; Day 21 (Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`): Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng the; Day 22 (Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`): Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel (Tạo nhanh màn hình báo cáo tổng hợp tình hình xử lý hồ sơ theo phòng ban có bộ lọc khoảng ngày và xuất tệp bảng tính sạc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ phân quyền công cụ bảo trì 5 bảng danh mục `table_maintenance_acl.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ phân quyền công cụ bảo trì 5 bảng danh mục `table_maintenance_acl.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/ghi trên các bảng được phép.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ phân quyền công cụ bảo trì 5 bảng danh mục `table_maintenance_acl.xml`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ phân quyền công cụ bảo trì 5 bảng danh mục `table_maintenance_acl.xml`

**Tags:** #intramart_complete_219d #day23 #table_maintenance #csv_data_import #admin_data_guard

---

## Day 24 — Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo nhanh màn hình báo cáo tổng hợp tình hình xử lý hồ sơ theo phòng ban có bộ lọc khoảng ngày và xuất tệp bảng tính sạch đẹp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 20 (Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế): Nắm rõ thao tác khởi tạo Tenant mới, nạp giấy phép License, quản lý trạng thái dịch vụ và phân giao ; Day 21 (Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`): Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng the; Day 22 (Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`): Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp ; Day 23 (Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm): Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/ghi tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Phòng Tránh Bẫy Quá Tải Trên `Portal` & `ViewCreator`: Truy Vấn Thiếu Chỉ Mục Khi Mở Trang Chủ & Lộ Dữ Liệu Chéo Phòng Ban (Áp dụng bộ lọc ngữ cảnh người dùng đăng nhập vào câu truy vấn ViewCreator và giới hạn số dòng kết xuất tối đa mỗi lần tả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định nghĩa truy vấn và màn hình báo cáo thống kê `dept_summary_viewcreator.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định nghĩa truy vấn và màn hình báo cáo thống kê `dept_summary_viewcreator.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo nhanh màn hình báo cáo tổng hợp tình hình xử lý hồ sơ theo phòng ban có bộ lọc khoảng ngày
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo nhanh màn hình báo cáo tổng hợp tình hình xử lý hồ sơ theo phòng ban có bộ lọc khoảng ngày và xuất tệp bảng tính sạch đẹp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định nghĩa truy vấn và màn hình báo cáo thống kê `dept_summary_viewcreator.xml`
- Sản phẩm đầu ra tự kiểm chứng: Định nghĩa truy vấn và màn hình báo cáo thống kê `dept_summary_viewcreator.xml`

**Tags:** #intramart_complete_219d #day24 #im_viewcreator #nocode_sql_view #dynamic_filter_report

---

## Day 25 — Phòng Tránh Bẫy Quá Tải Trên `Portal` & `ViewCreator`: Truy Vấn Thiếu Chỉ Mục Khi Mở Trang Chủ & Lộ Dữ Liệu Chéo Phòng Ban
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng bộ lọc ngữ cảnh người dùng đăng nhập vào câu truy vấn ViewCreator và giới hạn số dòng kết xuất tối đa mỗi lần tải.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`): Xây dựng trang chủ làm việc hiển thị danh sách việc cần duyệt, bảng tin nội bộ và lịch họp riêng the; Day 22 (Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`): Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp ; Day 23 (Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm): Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/ghi tr; Day 24 (Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel): Tạo nhanh màn hình báo cáo tổng hợp tình hình xử lý hồ sơ theo phòng ban có bộ lọc khoảng ngày và xu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cấu Hình `Logging`, Mã Hóa `JIS2004`, Bố Cục `Portal` & Báo Cáo `ViewCreator` (Tổng hợp kỹ năng quản trị vận hành hàng ngày và xây dựng nhanh cổng tra cứu nội bộ chuẩn doanh nghiệp Nhật.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh sách rà soát hiệu năng & bảo mật truy vấn ViewCreator `viewcreator_audit_rules.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh sách rà soát hiệu năng & bảo mật truy vấn ViewCreator `viewcreator_audit_rules.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng bộ lọc ngữ cảnh người dùng đăng nhập vào câu truy vấn ViewCreator và giới hạn số dòng k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Tránh Bẫy Quá Tải Trên `Portal` & `ViewCreator`: Truy Vấn Thiếu Chỉ Mục Khi Mở Trang Chủ & Lộ Dữ Liệu Chéo Phòng Ban
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng bộ lọc ngữ cảnh người dùng đăng nhập vào câu truy vấn ViewCreator và giới hạn số dòng kết xuất tối đa mỗi lần tải.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh sách rà soát hiệu năng & bảo mật truy vấn ViewCreator `viewcreator_audit_rules.sql`
- Sản phẩm đầu ra tự kiểm chứng: Danh sách rà soát hiệu năng & bảo mật truy vấn ViewCreator `viewcreator_audit_rules.sql`

**Tags:** #intramart_complete_219d #day25 #viewcreator_security #portal_n_plus_1 #row_filter_context

---

## Day 26 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cấu Hình `Logging`, Mã Hóa `JIS2004`, Bố Cục `Portal` & Báo Cáo `ViewCreator`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp kỹ năng quản trị vận hành hàng ngày và xây dựng nhanh cổng tra cứu nội bộ chuẩn doanh nghiệp Nhật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`): Tạo hộp tiện ích thống kê nhanh số lượng hồ sơ chờ xử lý kèm bộ nhớ đệm ngắn hạn tránh truy vấn lặp ; Day 23 (Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm): Cấu hình công cụ bảo trì dữ liệu danh mục phụ trợ cho đội vận hành kèm giới hạn quyền chỉ đọc/ghi tr; Day 24 (Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel): Tạo nhanh màn hình báo cáo tổng hợp tình hình xử lý hồ sơ theo phòng ban có bộ lọc khoảng ngày và xu; Day 25 (Phòng Tránh Bẫy Quá Tải Trên `Portal` & `ViewCreator`: Truy Vấn Thiếu Chỉ Mục Khi Mở Trang Chủ & Lộ Dữ Liệu Chéo Phòng Ban): Áp dụng bộ lọc ngữ cảnh người dùng đăng nhập vào câu truy vấn ViewCreator và giới hạn số dòng kết xu
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói cấu hình cổng nội bộ và bộ truy vấn mẫu `ch02_portal_ops_bundle`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói cấu hình cổng nội bộ và bộ truy vấn mẫu `ch02_portal_ops_bundle`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp kỹ năng quản trị vận hành hàng ngày và xây dựng nhanh cổng tra cứu nội bộ chuẩn doanh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cấu Hình `Logging`, Mã Hóa `JIS2004`, Bố Cục `Portal` & Báo Cáo `ViewCreator`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp kỹ năng quản trị vận hành hàng ngày và xây dựng nhanh cổng tra cứu nội bộ chuẩn doanh nghiệp Nhật.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói cấu hình cổng nội bộ và bộ truy vấn mẫu `ch02_portal_ops_bundle`
- Sản phẩm đầu ra tự kiểm chứng: Gói cấu hình cổng nội bộ và bộ truy vấn mẫu `ch02_portal_ops_bundle`

**Tags:** #intramart_complete_219d #day26 #review #im_portal #viewcreator_ops #jis2004_logging

---

# Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`)

## Day 27 — Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm công khai của người đăng nhập.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng (Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân bản màn hình.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ thực thể bảo mật và ma trận phân quyền mẫu `im_security_rbac_model.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ thực thể bảo mật và ma trận phân quyền mẫu `im_security_rbac_model.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm công khai của người đăng nhập.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ thực thể bảo mật và ma trận phân quyền mẫu `im_security_rbac_model.md`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ thực thể bảo mật và ma trận phân quyền mẫu `im_security_rbac_model.md`

**Tags:** #intramart_complete_219d #day27 #access_security_im #rbac_authorization #security_subjects

---

## Day 28 — Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân bản màn hình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission): Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm công 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu (Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tầng máy chủ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tệp định nghĩa cây thực đơn 3 ngôn ngữ `multilang_menu_tree.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tệp định nghĩa cây thực đơn 3 ngôn ngữ `multilang_menu_tree.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân bản màn hình.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tệp định nghĩa cây thực đơn 3 ngôn ngữ `multilang_menu_tree.xml`
- Sản phẩm đầu ra tự kiểm chứng: Tệp định nghĩa cây thực đơn 3 ngôn ngữ `multilang_menu_tree.xml`

**Tags:** #intramart_complete_219d #day28 #im_menu_config #multilang_labels #menu_visibility

---

## Day 29 — Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tầng máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission): Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm công ; Day 28 (Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng): Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn (Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển không phải sửa mã nguồn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập quy tắc khóa đường dẫn tài nguyên ứng dụng `url_resource_policies.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập quy tắc khóa đường dẫn tài nguyên ứng dụng `url_resource_policies.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật củ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tầng máy chủ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập quy tắc khóa đường dẫn tài nguyên ứng dụng `url_resource_policies.xml`
- Sản phẩm đầu ra tự kiểm chứng: Tập quy tắc khóa đường dẫn tài nguyên ứng dụng `url_resource_policies.xml`

**Tags:** #intramart_complete_219d #day29 #url_access_guard #service_authorization #broken_access_fix

---

## Day 30 — Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển không phải sửa mã nguồn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission): Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm công ; Day 28 (Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng): Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân; Day 29 (Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu): Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tần
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản (Truy vấn trực tiếp các bảng định nghĩa quyền để xuất báo cáo rà soát tài khoản dư thừa quyền hạn định kỳ hàng quý.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thiết kế phân nhóm vai trò cho doanh nghiệp 500 nhân sự `role_public_group_matrix.xlsx`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thiết kế phân nhóm vai trò cho doanh nghiệp 500 nhân sự `role_public_group_matrix.xlsx`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển không phải sửa mã nguồn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thiết kế phân nhóm vai trò cho doanh nghiệp 500 nhân sự `role_public_group_matrix.xlsx`
- Sản phẩm đầu ra tự kiểm chứng: Thiết kế phân nhóm vai trò cho doanh nghiệp 500 nhân sự `role_public_group_matrix.xlsx`

**Tags:** #intramart_complete_219d #day30 #im_role_design #public_group_im #dynamic_membership

---

## Day 31 — Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truy vấn trực tiếp các bảng định nghĩa quyền để xuất báo cáo rà soát tài khoản dư thừa quyền hạn định kỳ hàng quý.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 27 (Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission): Hiểu cách hệ thống đánh giá quyền truy cập tại thời điểm thực thi dựa trên tập vai trò và nhóm công ; Day 28 (Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng): Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân; Day 29 (Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu): Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tần; Day 30 (Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn): Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển không p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Gỡ Bẫy Phân Quyền Thực Tế: Quên Xóa Bộ Nhớ Đệm Quyền Sau Khi Cập Nhật DB, Xung Đột Quyền Cấm `Deny` & Tài Khoản Nghỉ Việc Còn Phiên (Xử lý đúng quy trình làm tươi bộ nhớ đệm phân quyền và thu hồi phiên hoạt động ngay khi khóa tài khoản nhân sự.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ câu lệnh SQL kiểm toán quyền truy cập toàn hệ thống `security_permission_audit.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ câu lệnh SQL kiểm toán quyền truy cập toàn hệ thống `security_permission_audit.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truy vấn trực tiếp các bảng định nghĩa quyền để xuất báo cáo rà soát tài khoản dư thừa quyền hạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truy vấn trực tiếp các bảng định nghĩa quyền để xuất báo cáo rà soát tài khoản dư thừa quyền hạn định kỳ hàng quý.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ câu lệnh SQL kiểm toán quyền truy cập toàn hệ thống `security_permission_audit.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ câu lệnh SQL kiểm toán quyền truy cập toàn hệ thống `security_permission_audit.sql`

**Tags:** #intramart_complete_219d #day31 #im_sec_tables #permission_sql_audit #quarterly_access_review

---

## Day 32 — Gỡ Bẫy Phân Quyền Thực Tế: Quên Xóa Bộ Nhớ Đệm Quyền Sau Khi Cập Nhật DB, Xung Đột Quyền Cấm `Deny` & Tài Khoản Nghỉ Việc Còn Phiên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý đúng quy trình làm tươi bộ nhớ đệm phân quyền và thu hồi phiên hoạt động ngay khi khóa tài khoản nhân sự.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 28 (Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng): Tổ chức hệ thống thực đơn phân cấp rõ ràng cho nhân viên, trưởng phòng và kế toán mà không phải nhân; Day 29 (Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu): Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tần; Day 30 (Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn): Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển không p; Day 31 (Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản): Truy vấn trực tiếp các bảng định nghĩa quyền để xuất báo cáo rà soát tài khoản dư thừa quyền hạn địn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Bài Thực Hành Tổng Hợp Bảo Mật: Thiết Lập Ma Trận 4 Cấp Quyền (Nhân Viên, Trưởng Bộ Phận, Nhân Sự, Kiểm Toán) & Kiểm Chứng Chặn URL (Cấu hình trọn vẹn từ cây Menu tới khóa URL và xác minh từng tài khoản chỉ nhìn thấy đúng phạm vi nghiệp vụ được giao.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản kiểm thử xâm nhập phân quyền hợp lệ/bị từ chối `access_control_verify.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản kiểm thử xâm nhập phân quyền hợp lệ/bị từ chối `access_control_verify.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý đúng quy trình làm tươi bộ nhớ đệm phân quyền và thu hồi phiên hoạt động ngay khi khóa tà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Phân Quyền Thực Tế: Quên Xóa Bộ Nhớ Đệm Quyền Sau Khi Cập Nhật DB, Xung Đột Quyền Cấm `Deny` & Tài Khoản Nghỉ Việc Còn Phiên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý đúng quy trình làm tươi bộ nhớ đệm phân quyền và thu hồi phiên hoạt động ngay khi khóa tài khoản nhân sự.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản kiểm thử xâm nhập phân quyền hợp lệ/bị từ chối `access_control_verify.py`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản kiểm thử xâm nhập phân quyền hợp lệ/bị từ chối `access_control_verify.py`

**Tags:** #intramart_complete_219d #day32 #security_cache_flush #deny_precedence #session_revocation

---

## Day 33 — Bài Thực Hành Tổng Hợp Bảo Mật: Thiết Lập Ma Trận 4 Cấp Quyền (Nhân Viên, Trưởng Bộ Phận, Nhân Sự, Kiểm Toán) & Kiểm Chứng Chặn URL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình trọn vẹn từ cây Menu tới khóa URL và xác minh từng tài khoản chỉ nhìn thấy đúng phạm vi nghiệp vụ được giao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 29 (Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu): Đăng ký đầy đủ mẫu đường dẫn trang màn hình và điểm cuối Ajax vào danh mục kiểm soát bảo mật của tần; Day 30 (Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn): Tách biệt rõ cơ cấu tổ chức hành chính với nhóm quyền chức năng để khi nhân viên luân chuyển không p; Day 31 (Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản): Truy vấn trực tiếp các bảng định nghĩa quyền để xuất báo cáo rà soát tài khoản dư thừa quyền hạn địn; Day 32 (Gỡ Bẫy Phân Quyền Thực Tế: Quên Xóa Bộ Nhớ Đệm Quyền Sau Khi Cập Nhật DB, Xung Đột Quyền Cấm `Deny` & Tài Khoản Nghỉ Việc Còn Phiên): Xử lý đúng quy trình làm tươi bộ nhớ đệm phân quyền và thu hồi phiên hoạt động ngay khi khóa tài kho
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ cấu hình & biên bản kiểm chứng 4 vai trò `four_tier_security_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ cấu hình & biên bản kiểm chứng 4 vai trò `four_tier_security_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình trọn vẹn từ cây Menu tới khóa URL và xác minh từng tài khoản chỉ nhìn thấy đúng phạm v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bài Thực Hành Tổng Hợp Bảo Mật: Thiết Lập Ma Trận 4 Cấp Quyền (Nhân Viên, Trưởng Bộ Phận, Nhân Sự, Kiểm Toán) & Kiểm Chứng Chặn URL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình trọn vẹn từ cây Menu tới khóa URL và xác minh từng tài khoản chỉ nhìn thấy đúng phạm vi nghiệp vụ được giao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ cấu hình & biên bản kiểm chứng 4 vai trò `four_tier_security_pack`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ cấu hình & biên bản kiểm chứng 4 vai trò `four_tier_security_pack`

**Tags:** #intramart_complete_219d #day33 #rbac_verification #menu_url_lock #four_role_lab

---

## Day 34 — Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm hỏng các đơn từ đang chạy ở kỳ hiện tại.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty (Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Kacho, Nhân viên).)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ dòng thời gian thế hệ tổ chức và kịch bản chuyển kỳ `master_timeslice_model.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ dòng thời gian thế hệ tổ chức và kịch bản chuyển kỳ `master_timeslice_model.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm hỏng các đơn từ đang chạy ở kỳ hiện tại.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ dòng thời gian thế hệ tổ chức và kịch bản chuyển kỳ `master_timeslice_model.md`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ dòng thời gian thế hệ tổ chức và kịch bản chuyển kỳ `master_timeslice_model.md`

**Tags:** #intramart_complete_219d #day34 #common_master_im #temporal_term_span #org_restructuring

---

## Day 35 — Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Kacho, Nhân viên).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?): Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm hỏng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ) (Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng duyệt tự nhận diện )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ dữ liệu cấu trúc tổ chức mẫu 3 pháp nhân `multi_company_org_seed.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ dữ liệu cấu trúc tổ chức mẫu 3 pháp nhân `multi_company_org_seed.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Buch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Kacho, Nhân viên).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ dữ liệu cấu trúc tổ chức mẫu 3 pháp nhân `multi_company_org_seed.xml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ dữ liệu cấu trúc tổ chức mẫu 3 pháp nhân `multi_company_org_seed.xml`

**Tags:** #intramart_complete_219d #day35 #company_department_tree #japanese_post_ranks #org_hierarchy_im

---

## Day 36 — Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng duyệt tự nhận diện đúng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?): Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm hỏng ; Day 35 (Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty): Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Ka
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại (Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ → Gán người dùng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản cấu hình và kiểm tra nhân sự kiêm nhiệm `concurrent_post_scenarios.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản cấu hình và kiểm tra nhân sự kiêm nhiệm `concurrent_post_scenarios.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng duyệt tự nhận diện đúng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản cấu hình và kiểm tra nhân sự kiêm nhiệm `concurrent_post_scenarios.sql`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản cấu hình và kiểm tra nhân sự kiêm nhiệm `concurrent_post_scenarios.sql`

**Tags:** #intramart_complete_219d #day36 #imm_user_profile #concurrent_affiliation #shumu_kenmu

---

## Day 37 — Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ → Gán người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?): Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm hỏng ; Day 35 (Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty): Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Ka; Day 36 (Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)): Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn (Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều kiện thế hệ thời gian.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống chuẩn hóa tệp CSV nạp dữ liệu nhân sự `common_master_importer.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống chuẩn hóa tệp CSV nạp dữ liệu nhân sự `common_master_importer.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chứ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ → Gán người dùng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống chuẩn hóa tệp CSV nạp dữ liệu nhân sự `common_master_importer.py`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống chuẩn hóa tệp CSV nạp dữ liệu nhân sự `common_master_importer.py`

**Tags:** #intramart_complete_219d #day37 #master_import_export #batch_hr_sync #xml_csv_loader

---

## Day 38 — Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều kiện thế hệ thời gian.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?): Hiểu cách intra-mart cho phép khai báo trước đợt tái cơ cấu phòng ban đầu quý mới mà không làm hỏng ; Day 35 (Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty): Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Ka; Day 36 (Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)): Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng; Day 37 (Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại): Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd (Hiểu rõ khóa chính kép chứa mã thế hệ thời gian trong các bảng danh mục gốc để viết báo cáo nhân sự không bao giờ bị nhâ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tiện ích tra cứu cấp trên trực tiếp theo ngày hiệu lực `OrgLookupHelper.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tiện ích tra cứu cấp trên trực tiếp theo ngày hiệu lực `OrgLookupHelper.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều kiện thế hệ thời gian.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tiện ích tra cứu cấp trên trực tiếp theo ngày hiệu lực `OrgLookupHelper.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tiện ích tra cứu cấp trên trực tiếp theo ngày hiệu lực `OrgLookupHelper.java`

**Tags:** #intramart_complete_219d #day38 #common_master_api #master_search_dialog #effective_date_lookup

---

## Day 39 — Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu rõ khóa chính kép chứa mã thế hệ thời gian trong các bảng danh mục gốc để viết báo cáo nhân sự không bao giờ bị nhân đôi dòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty): Khai báo cấu trúc tập đoàn gồm công ty mẹ và các chi nhánh kèm mã chức vụ chuẩn (Giám đốc, Bucho, Ka; Day 36 (Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)): Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng; Day 37 (Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại): Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ ; Day 38 (Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn): Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều kiện 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Gỡ Bẫy Vận Hành `IM-共通マスタ`: Đứt Gãy Thế Hệ Ngày Hiệu Lực, Nhân Viên Mồ Côi Phòng Ban & Quên Đồng Bộ `Public Group` Tự Động (Phát hiện sớm các khoảng trống ngày hiệu lực khiến nhân sự không đăng nhập hoặc không nộp đơn được vào ngày đầu tháng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập truy vấn mẫu tra cứu sơ đồ tổ chức chuẩn xác 0 trùng dòng `imm_temporal_queries.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập truy vấn mẫu tra cứu sơ đồ tổ chức chuẩn xác 0 trùng dòng `imm_temporal_queries.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu rõ khóa chính kép chứa mã thế hệ thời gian trong các bảng danh mục gốc để viết báo cáo nhâ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ khóa chính kép chứa mã thế hệ thời gian trong các bảng danh mục gốc để viết báo cáo nhân sự không bao giờ bị nhân đôi dòng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập truy vấn mẫu tra cứu sơ đồ tổ chức chuẩn xác 0 trùng dòng `imm_temporal_queries.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tập truy vấn mẫu tra cứu sơ đồ tổ chức chuẩn xác 0 trùng dòng `imm_temporal_queries.sql`

**Tags:** #intramart_complete_219d #day39 #imm_master_tables #term_cd_join #duplicate_row_prevention

---

## Day 40 — Gỡ Bẫy Vận Hành `IM-共通マスタ`: Đứt Gãy Thế Hệ Ngày Hiệu Lực, Nhân Viên Mồ Côi Phòng Ban & Quên Đồng Bộ `Public Group` Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện sớm các khoảng trống ngày hiệu lực khiến nhân sự không đăng nhập hoặc không nộp đơn được vào ngày đầu tháng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)): Cấu hình một trưởng phòng vừa nắm chức vụ chính tại trụ sở vừa kiêm nhiệm quản lý chi nhánh để luồng; Day 37 (Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại): Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ ; Day 38 (Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn): Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều kiện ; Day 39 (Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd): Hiểu rõ khóa chính kép chứa mã thế hệ thời gian trong các bảng danh mục gốc để viết báo cáo nhân sự 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Tổng Hợp & Kiểm Định Chương 3: Kết Hợp `Access Security` Với `Application Common Master` Đa Thế Hệ Và Đa Pháp Nhân (Xác nhận sự ăn khớp giữa sơ đồ tổ chức kiêm nhiệm theo thời gian với quyền truy cập thực đơn và dữ liệu nghiệp vụ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ kiểm tra tính liên tục thời gian của dữ liệu gốc `master_timespan_validator.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ kiểm tra tính liên tục thời gian của dữ liệu gốc `master_timespan_validator.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện sớm các khoảng trống ngày hiệu lực khiến nhân sự không đăng nhập hoặc không nộp đơn đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Vận Hành `IM-共通マスタ`: Đứt Gãy Thế Hệ Ngày Hiệu Lực, Nhân Viên Mồ Côi Phòng Ban & Quên Đồng Bộ `Public Group` Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện sớm các khoảng trống ngày hiệu lực khiến nhân sự không đăng nhập hoặc không nộp đơn được vào ngày đầu tháng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ kiểm tra tính liên tục thời gian của dữ liệu gốc `master_timespan_validator.sql`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ kiểm tra tính liên tục thời gian của dữ liệu gốc `master_timespan_validator.sql`

**Tags:** #intramart_complete_219d #day40 #timespan_gap_bug #orphan_user_check #master_data_hygiene

---

## Day 41 — Tổng Hợp & Kiểm Định Chương 3: Kết Hợp `Access Security` Với `Application Common Master` Đa Thế Hệ Và Đa Pháp Nhân
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác nhận sự ăn khớp giữa sơ đồ tổ chức kiêm nhiệm theo thời gian với quyền truy cập thực đơn và dữ liệu nghiệp vụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại): Chuẩn bị tệp dữ liệu định kỳ từ phần mềm nhân sự, kiểm tra thứ tự nạp Công ty → Phòng ban → Chức vụ ; Day 38 (Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn): Gọi đúng API chính thức có truyền ngày tham chiếu hiệu lực thay vì viết SQL thô dễ bỏ sót điều kiện ; Day 39 (Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd): Hiểu rõ khóa chính kép chứa mã thế hệ thời gian trong các bảng danh mục gốc để viết báo cáo nhân sự ; Day 40 (Gỡ Bẫy Vận Hành `IM-共通マスタ`: Đứt Gãy Thế Hệ Ngày Hiệu Lực, Nhân Viên Mồ Côi Phòng Ban & Quên Đồng Bộ `Public Group` Tự Động): Phát hiện sớm các khoảng trống ngày hiệu lực khiến nhân sự không đăng nhập hoặc không nộp đơn được v
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tích hợp phân quyền & lịch sử tổ chức `ch03_security_master_suite`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tích hợp phân quyền & lịch sử tổ chức `ch03_security_master_suite`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác nhận sự ăn khớp giữa sơ đồ tổ chức kiêm nhiệm theo thời gian với quyền truy cập thực đơn và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổng Hợp & Kiểm Định Chương 3: Kết Hợp `Access Security` Với `Application Common Master` Đa Thế Hệ Và Đa Pháp Nhân
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác nhận sự ăn khớp giữa sơ đồ tổ chức kiêm nhiệm theo thời gian với quyền truy cập thực đơn và dữ liệu nghiệp vụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tích hợp phân quyền & lịch sử tổ chức `ch03_security_master_suite`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tích hợp phân quyền & lịch sử tổ chức `ch03_security_master_suite`

**Tags:** #intramart_complete_219d #day41 #review #access_security #common_master #multi_company

---

# Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1

## Day 42 — Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát nội bộ doanh nghiệp.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage` (Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng tệp cấu hình và đính kèm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản chuẩn hóa dữ liệu biến động nhân sự hàng tháng `hr_lifecycle_sync_pack.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản chuẩn hóa dữ liệu biến động nhân sự hàng tháng `hr_lifecycle_sync_pack.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát nội bộ doanh nghiệp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản chuẩn hóa dữ liệu biến động nhân sự hàng tháng `hr_lifecycle_sync_pack.py`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản chuẩn hóa dữ liệu biến động nhân sự hàng tháng `hr_lifecycle_sync_pack.py`

**Tags:** #intramart_complete_219d #day42 #account_lifecycle #quarterly_transfer #internal_control_jsox

---

## Day 43 — Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng tệp cấu hình và đính kèm bị lệch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026): Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát nội 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa (Kích hoạt chế độ hiển thị gọn nhẹ cho lãnh đạo xem thông báo và tra cứu danh bạ an toàn trên điện thoại thông minh.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản sao lưu & kiểm chứng tính nhất quán DB–Storage `tenant_consistent_backup.sh`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản sao lưu & kiểm chứng tính nhất quán DB–Storage `tenant_consistent_backup.sh`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng tệp cấu hình và đính kèm bị lệch.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản sao lưu & kiểm chứng tính nhất quán DB–Storage `tenant_consistent_backup.sh`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản sao lưu & kiểm chứng tính nhất quán DB–Storage `tenant_consistent_backup.sh`

**Tags:** #intramart_complete_219d #day43 #tenant_backup #storage_db_sync #restore_verification

---

## Day 44 — Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kích hoạt chế độ hiển thị gọn nhẹ cho lãnh đạo xem thông báo và tra cứu danh bạ an toàn trên điện thoại thông minh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026): Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát nội ; Day 43 (Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`): Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng tệp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Xây Dựng Cẩm Nang Xử Lý Sự Cố Cấp 1 (`L1/L2 Admin Runbook`): Khóa Tài Khoản Do Nhập Sai Mật Khẩu, Lệch Quyền Menu & Treo Dịch Vụ (Chuẩn hóa bảng chẩn đoán triệu chứng – nguyên nhân – câu lệnh kiểm tra giúp kỹ sư trực vận hành xử lý gọn trong 10 phút.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình nhận diện thiết bị và giao diện di động `smartphone_portal_conf.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình nhận diện thiết bị và giao diện di động `smartphone_portal_conf.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kích hoạt chế độ hiển thị gọn nhẹ cho lãnh đạo xem thông báo và tra cứu danh bạ an toàn trên đi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kích hoạt chế độ hiển thị gọn nhẹ cho lãnh đạo xem thông báo và tra cứu danh bạ an toàn trên điện thoại thông minh.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình nhận diện thiết bị và giao diện di động `smartphone_portal_conf.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình nhận diện thiết bị và giao diện di động `smartphone_portal_conf.xml`

**Tags:** #intramart_complete_219d #day44 #im_mobile_view #smartphone_operation #remote_session_guard

---

## Day 45 — Xây Dựng Cẩm Nang Xử Lý Sự Cố Cấp 1 (`L1/L2 Admin Runbook`): Khóa Tài Khoản Do Nhập Sai Mật Khẩu, Lệch Quyền Menu & Treo Dịch Vụ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuẩn hóa bảng chẩn đoán triệu chứng – nguyên nhân – câu lệnh kiểm tra giúp kỹ sư trực vận hành xử lý gọn trong 10 phút.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026): Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát nội ; Day 43 (Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`): Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng tệp ; Day 44 (Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa): Kích hoạt chế độ hiển thị gọn nhẹ cho lãnh đạo xem thông báo và tra cứu danh bạ an toàn trên điện th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Hệ Thống Hóa Toàn Khóa 1: Kiểm Tra Tổng Thể Hạ Tầng, `Logging`, `Portal`, `Access Security` & `Common Master` Trước Đồ Án (Rà soát toàn bộ danh mục kiến thức nền tảng trước khi bước vào 4 ngày xây dựng đồ án quản trị tập đoàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tay trực vận hành kèm truy vấn chẩn đoán nhanh `im_admin_l1_runbook.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tay trực vận hành kèm truy vấn chẩn đoán nhanh `im_admin_l1_runbook.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuẩn hóa bảng chẩn đoán triệu chứng – nguyên nhân – câu lệnh kiểm tra giúp kỹ sư trực vận hành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Cẩm Nang Xử Lý Sự Cố Cấp 1 (`L1/L2 Admin Runbook`): Khóa Tài Khoản Do Nhập Sai Mật Khẩu, Lệch Quyền Menu & Treo Dịch Vụ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuẩn hóa bảng chẩn đoán triệu chứng – nguyên nhân – câu lệnh kiểm tra giúp kỹ sư trực vận hành xử lý gọn trong 10 phút.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tay trực vận hành kèm truy vấn chẩn đoán nhanh `im_admin_l1_runbook.md`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tay trực vận hành kèm truy vấn chẩn đoán nhanh `im_admin_l1_runbook.md`

**Tags:** #intramart_complete_219d #day45 #admin_runbook #account_lockout_fix #operational_triage

---

## Day 46 — Hệ Thống Hóa Toàn Khóa 1: Kiểm Tra Tổng Thể Hạ Tầng, `Logging`, `Portal`, `Access Security` & `Common Master` Trước Đồ Án
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rà soát toàn bộ danh mục kiến thức nền tảng trước khi bước vào 4 ngày xây dựng đồ án quản trị tập đoàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026): Thiết lập danh mục kiểm tra và kịch bản cập nhật hiệu lực tài khoản tuân thủ quy định kiểm soát nội ; Day 43 (Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`): Đảm bảo khi khôi phục môi trường sau sự cố không xảy ra tình trạng bản ghi trong bảng còn nhưng tệp ; Day 44 (Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa): Kích hoạt chế độ hiển thị gọn nhẹ cho lãnh đạo xem thông báo và tra cứu danh bạ an toàn trên điện th; Day 45 (Xây Dựng Cẩm Nang Xử Lý Sự Cố Cấp 1 (`L1/L2 Admin Runbook`): Khóa Tài Khoản Do Nhập Sai Mật Khẩu, Lệch Quyền Menu & Treo Dịch Vụ): Chuẩn hóa bảng chẩn đoán triệu chứng – nguyên nhân – câu lệnh kiểm tra giúp kỹ sư trực vận hành xử l
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tự đánh giá năng lực quản trị nền tảng `im1_pre_capstone_checklist.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tự đánh giá năng lực quản trị nền tảng `im1_pre_capstone_checklist.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rà soát toàn bộ danh mục kiến thức nền tảng trước khi bước vào 4 ngày xây dựng đồ án quản trị t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Hóa Toàn Khóa 1: Kiểm Tra Tổng Thể Hạ Tầng, `Logging`, `Portal`, `Access Security` & `Common Master` Trước Đồ Án
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát toàn bộ danh mục kiến thức nền tảng trước khi bước vào 4 ngày xây dựng đồ án quản trị tập đoàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tự đánh giá năng lực quản trị nền tảng `im1_pre_capstone_checklist.md`
- Sản phẩm đầu ra tự kiểm chứng: Bảng tự đánh giá năng lực quản trị nền tảng `im1_pre_capstone_checklist.md`

**Tags:** #intramart_complete_219d #day46 #review #tenant_governance #backup_restore #im1_summary

---

## Day 47 — Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn tất môi trường chạy ổn định với cơ sở dữ liệu chuẩn UTF-8 bốn byte, cấu hình SMTP nội bộ và xoay vòng nhật ký tự động.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới (Thiết lập trọn vẹn hai thế hệ thời gian (kỳ hiện hành và kỳ tái cơ cấu đầu quý sau) và kiểm chứng bằng truy vấn không tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hạ tầng máy chủ Tenant Tập đoàn vận hành sạch lỗi `cap1_infra_tenant_stack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hạ tầng máy chủ Tenant Tập đoàn vận hành sạch lỗi `cap1_infra_tenant_stack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn tất môi trường chạy ổn định với cơ sở dữ liệu chuẩn UTF-8 bốn byte, cấu hình SMTP nội bộ v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất môi trường chạy ổn định với cơ sở dữ liệu chuẩn UTF-8 bốn byte, cấu hình SMTP nội bộ và xoay vòng nhật ký tự động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hạ tầng máy chủ Tenant Tập đoàn vận hành sạch lỗi `cap1_infra_tenant_stack`
- Sản phẩm đầu ra tự kiểm chứng: Hạ tầng máy chủ Tenant Tập đoàn vận hành sạch lỗi `cap1_infra_tenant_stack`

**Tags:** #intramart_complete_219d #day47 #tenant_infra_build #jis2004_verified #structured_im_logs

---

## Day 48 — Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập trọn vẹn hai thế hệ thời gian (kỳ hiện hành và kỳ tái cơ cấu đầu quý sau) và kiểm chứng bằng truy vấn không trùng dòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng): Hoàn tất môi trường chạy ổn định với cơ sở dữ liệu chuẩn UTF-8 bốn byte, cấu hình SMTP nội bộ và xoa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Capstone Khóa 1 (Ngày 3/4): Thiết Kế Cây `Menu` Tam Ngữ (Nhật–Việt–Anh), 6 `Role`, 4 `Public Group` & Khóa Cứng Tài Nguyên `URL` (Đảm bảo mỗi pháp nhân và mỗi cấp bậc chỉ truy cập đúng màn hình được phép, chặn hoàn toàn mọi truy cập chéo công ty trái)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói dữ liệu tổ chức nhân sự đa thời điểm `cap1_holding_common_master`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói dữ liệu tổ chức nhân sự đa thời điểm `cap1_holding_common_master`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập trọn vẹn hai thế hệ thời gian (kỳ hiện hành và kỳ tái cơ cấu đầu quý sau) và kiểm chứ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập trọn vẹn hai thế hệ thời gian (kỳ hiện hành và kỳ tái cơ cấu đầu quý sau) và kiểm chứng bằng truy vấn không trùng dòng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói dữ liệu tổ chức nhân sự đa thời điểm `cap1_holding_common_master`
- Sản phẩm đầu ra tự kiểm chứng: Gói dữ liệu tổ chức nhân sự đa thời điểm `cap1_holding_common_master`

**Tags:** #intramart_complete_219d #day48 #holding_org_seed #two_period_master #concurrent_managers

---

## Day 49 — Capstone Khóa 1 (Ngày 3/4): Thiết Kế Cây `Menu` Tam Ngữ (Nhật–Việt–Anh), 6 `Role`, 4 `Public Group` & Khóa Cứng Tài Nguyên `URL`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo mỗi pháp nhân và mỗi cấp bậc chỉ truy cập đúng màn hình được phép, chặn hoàn toàn mọi truy cập chéo công ty trái phép.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng): Hoàn tất môi trường chạy ổn định với cơ sở dữ liệu chuẩn UTF-8 bốn byte, cấu hình SMTP nội bộ và xoa; Day 48 (Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới): Thiết lập trọn vẹn hai thế hệ thời gian (kỳ hiện hành và kỳ tái cơ cấu đầu quý sau) và kiểm chứng bằ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Capstone Khóa 1 (Ngày 4/4): Hoàn Thiện Cổng `Portal` Theo Vai Trò, Báo Cáo Nhân Sự `ViewCreator` & Hồ Sơ Bàn Giao Vận Hành (Trang bị bảng thông tin trang chủ riêng cho Lãnh đạo/Nhân sự/Nhân viên, màn hình tra cứu danh bạ tổ chức và kịch bản sao)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ cấu hình phân quyền đa pháp nhân đã kiểm thử `cap1_rbac_security_bundle`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ cấu hình phân quyền đa pháp nhân đã kiểm thử `cap1_rbac_security_bundle`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo mỗi pháp nhân và mỗi cấp bậc chỉ truy cập đúng màn hình được phép, chặn hoàn toàn mọi t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 3/4): Thiết Kế Cây `Menu` Tam Ngữ (Nhật–Việt–Anh), 6 `Role`, 4 `Public Group` & Khóa Cứng Tài Nguyên `URL`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mỗi pháp nhân và mỗi cấp bậc chỉ truy cập đúng màn hình được phép, chặn hoàn toàn mọi truy cập chéo công ty trái phép.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ cấu hình phân quyền đa pháp nhân đã kiểm thử `cap1_rbac_security_bundle`
- Sản phẩm đầu ra tự kiểm chứng: Bộ cấu hình phân quyền đa pháp nhân đã kiểm thử `cap1_rbac_security_bundle`

**Tags:** #intramart_complete_219d #day49 #multilang_rbac_menu #cross_company_isolation #url_guard_verified

---

## Day 50 — Capstone Khóa 1 (Ngày 4/4): Hoàn Thiện Cổng `Portal` Theo Vai Trò, Báo Cáo Nhân Sự `ViewCreator` & Hồ Sơ Bàn Giao Vận Hành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trang bị bảng thông tin trang chủ riêng cho Lãnh đạo/Nhân sự/Nhân viên, màn hình tra cứu danh bạ tổ chức và kịch bản sao lưu định kỳ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng): Hoàn tất môi trường chạy ổn định với cơ sở dữ liệu chuẩn UTF-8 bốn byte, cấu hình SMTP nội bộ và xoa; Day 48 (Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới): Thiết lập trọn vẹn hai thế hệ thời gian (kỳ hiện hành và kỳ tái cơ cấu đầu quý sau) và kiểm chứng bằ; Day 49 (Capstone Khóa 1 (Ngày 3/4): Thiết Kế Cây `Menu` Tam Ngữ (Nhật–Việt–Anh), 6 `Role`, 4 `Public Group` & Khóa Cứng Tài Nguyên `URL`): Đảm bảo mỗi pháp nhân và mỗi cấp bậc chỉ truy cập đúng màn hình được phép, chặn hoàn toàn mọi truy c
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản bàn giao nền tảng cổng nội bộ Tập đoàn hoàn chỉnh `cap1_intramart_foundation_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản bàn giao nền tảng cổng nội bộ Tập đoàn hoàn chỉnh `cap1_intramart_foundation_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trang bị bảng thông tin trang chủ riêng cho Lãnh đạo/Nhân sự/Nhân viên, màn hình tra cứu danh b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 1 (Ngày 4/4): Hoàn Thiện Cổng `Portal` Theo Vai Trò, Báo Cáo Nhân Sự `ViewCreator` & Hồ Sơ Bàn Giao Vận Hành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trang bị bảng thông tin trang chủ riêng cho Lãnh đạo/Nhân sự/Nhân viên, màn hình tra cứu danh bạ tổ chức và kịch bản sao lưu định kỳ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản bàn giao nền tảng cổng nội bộ Tập đoàn hoàn chỉnh `cap1_intramart_foundation_v1`
- Sản phẩm đầu ra tự kiểm chứng: Bản bàn giao nền tảng cổng nội bộ Tập đoàn hoàn chỉnh `cap1_intramart_foundation_v1`

**Tags:** #intramart_complete_219d #day50 #executive_portal_ui #hr_directory_view #tenant_handover_pack

---

# Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API

## Day 51 — Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên trình duyệt (`CSJS`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động (Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự HTML đặc biệt.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên trình duyệt (`CSJS`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng tra cứu thông tin phiên đăng nhập đầu tiên `hello_jssp_inspector`

**Tags:** #intramart_complete_219d #day51 #script_dev_model #rhino_ssjs #jssp_init_lifecycle

---

## Day 52 — Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự HTML đặc biệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình (Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghiệm phần mềm Nhật Bản)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự HTML đặc biệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình danh sách thông báo nội bộ có lọc phân trang `jssp_notice_board`

**Tags:** #intramart_complete_219d #day52 #imart_html_tags #xss_escaped_binding #presentation_page

---

## Day 53 — Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghiệm phần mềm Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr; Day 52 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax (Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạch sẽ dễ bảo trì.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghiệm phần mềm Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`
- Sản phẩm đầu ra tự kiểm chứng: Luồng đăng ký văn phòng phẩm có bước xác nhận `jssp_confirm_wizard`

**Tags:** #intramart_complete_219d #day53 #imart_form_submit #japanese_confirm_screen #action_routing_jssp

---

## Day 54 — Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạch sẽ dễ bảo trì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr; Day 52 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự ; Day 53 (Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình): Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager` (Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người đăng nhập.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạch sẽ dễ bảo trì.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`
- Sản phẩm đầu ra tự kiểm chứng: Gói tiện ích kiểm tra đầu vào và trả về JSON chuẩn `ssjs_common_validators.js`

**Tags:** #intramart_complete_219d #day54 #ssjs_modulization #json_ajax_endpoint #code_reuse_jssp

---

## Day 55 — Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người đăng nhập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Kiến Trúc `Script Development Model`: Máy Thực Thi `Rhino` Server-Side JS, Ánh Xạ Đường Dẫn `.jssp` & Vòng Đời Hàm `init(request)`): Phân biệt rạch ròi mã JavaScript chạy trên máy chủ (`SSJS`) sinh HTML với mã JavaScript chạy trên tr; Day 52 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự ; Day 53 (Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình): Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghi; Day 54 (Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax): Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino (Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai phép so sánh `===`.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người đăng nhập.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun quản lý ngữ cảnh phiên & đa ngôn ngữ `ssjs_context_i18n_demo`

**Tags:** #intramart_complete_219d #day55 #account_context_im #client_session_scope #message_manager_i18n

---

## Day 56 — Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Kiến trúc Server-Side JS (Rhino), Cặp tệp .html + .js trong Presentation Page, Hàm init(request), Thẻ <imart:...> & Module require/Debug | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai phép so sánh `===`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 52 (Làm Chủ Hệ Thống Thẻ Giao Diện `<imart:string>`, `<imart:condition>`, `<imart:loop>` & `<imart:select>` Chống Lỗi XSS Tự Động): Gắn dữ liệu từ biến đối tượng trong tệp `.js` sang khuôn mẫu `.html` an toàn có bật cờ mã hóa ký tự ; Day 53 (Điều Hướng Trang & Xử Lý Biểu Mẫu Với `<imart:form>`, `<imart:submit>`, `URL` Action Động & Truyền Tham Số Giữa Các Màn Hình): Xây dựng luồng nhập liệu hai bước (Màn hình nhập → Màn hình xác nhận → Lưu trữ) đúng chuẩn trải nghi; Day 54 (Tổ Chức Thư Viện Hàm Dùng Chung Trong `SSJS`: Nạp Mô-đun Với `Web.load` / `require`, Chuẩn Hóa Phản Hồi `JSON` Cho Lời Gọi Ajax): Tách toàn bộ quy tắc kiểm tra nghiệp vụ và định dạng ngày giờ tiền tệ sang các tệp hàm dùng chung sạ; Day 55 (Quản Lý Trạng Thái Phiên `Client.get/set`, Ngữ Cảnh Người Dùng `Contexts.getAccountContext` & Đa Ngôn Ngữ `MessageManager`): Lấy chính xác mã Tenant, mã nhân viên, múi giờ và chuỗi thông báo theo ngôn ngữ đang chọn của người 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Gỡ Lỗi Trực Tiếp `SSJS` Trên `eBuilder`: Đặt Điểm Dừng `Breakpoint`, Soi Biến `Scope` & Bẫy Chuyển Đổi Kiểu Số/Chuỗi Trong Rhino
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát hiện lỗi ngầm khi nối đối tượng Java `java.lang.String` với chuỗi gốc JavaScript làm sai phép so sánh `===`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ bài tập gỡ 5 lỗi tương tác kiểu Java–Rhino `rhino_type_trap_fixes.js`

**Tags:** #intramart_complete_219d #day56 #ssjs_remote_debug #java_js_string_trap #rhino_pitfalls

---

## Day 57 — Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào của trình duyệt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết (Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòng chi tiết nào vi ph)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào của trình duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`
- Sản phẩm đầu ra tự kiểm chứng: Tầng truy xuất kho dữ liệu danh mục thiết bị an toàn `ssjs_asset_dao.js`

**Tags:** #intramart_complete_219d #day57 #tenant_database_api #parameterized_sql_ssjs #resultset_mapping

---

## Day 58 — Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòng chi tiết nào vi phạm ràng buộc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn (Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu dài khi người dùng bấ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòng chi tiết nào vi phạm ràng buộc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun lưu phiếu mượn thiết bị nhiều dòng nguyên tử `ssjs_atomic_voucher.js`

**Tags:** #intramart_complete_219d #day58 #ssjs_transaction_api #master_detail_commit #rollback_safety

---

## Day 59 — Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu dài khi người dùng bấm xác nhận.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào; Day 58 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi (Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát khi cần.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu dài khi người dùng bấm xác nhận.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tải lên và tải xuống chứng từ đính kèm `ssjs_secure_attachment.js`

**Tags:** #intramart_complete_219d #day59 #public_storage_api #session_storage_temp #safe_file_upload

---

## Day 60 — Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát khi cần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào; Day 58 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn; Day 59 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally` (Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài nguyên tệp/kết nối mọi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát khi cần.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ gửi thư thông báo tự động có lưu nhật ký `ssjs_mail_dispatcher.js`

**Tags:** #intramart_complete_219d #day60 #im_mail_sender #bilingual_mail_tpl #delivery_audit_log

---

## Day 61 — Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài nguyên tệp/kết nối mọi nhánh lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Truy Xuất Cơ Sở Dữ Liệu An Toàn Trong `SSJS` Với `TenantDatabase` / `DatabaseManager` & Tham Số Hóa Chống Tiêm Mã `SQL`): Thực thi câu truy vấn có mảng tham số định kiểu rõ ràng thay vì ghép chuỗi trực tiếp từ biến đầu vào; Day 58 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn; Day 59 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d; Day 60 (Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi): Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu (Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy hoàn chỉnh.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài nguyên tệp/kết nối mọi nhánh lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung kiểm định an toàn trang kịch bản `ssjs_csrf_resource_guard.js`

**Tags:** #intramart_complete_219d #day61 #onetime_token_csrf #connection_leak_ssjs #defensive_jssp

---

## Day 62 — Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy hoàn chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 58 (Kiểm Soát Giao Dịch `Transaction.begin / commit / rollback` Trong `SSJS`: Đảm Bảo Toàn Vẹn Khi Ghi Đồng Thời Bảng Cha Và Bảng Chi Tiết): Bọc khối cập nhật nhiều bảng trong cấu trúc `try / catch` để tự động hoàn tác sạch sẽ nếu bất kỳ dòn; Day 59 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d; Day 60 (Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi): Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát ; Day 61 (Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`): Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài ng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF (Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối cơ sở dữ liệu.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy hoàn chỉnh.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng đặt phòng họp nội bộ viết bằng `SSJS` `ssjs_meeting_room_app`

**Tags:** #intramart_complete_219d #day62 #room_booking_jssp #schedule_conflict_sql #ssjs_fullstack_lab

---

## Day 63 — Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 5: Mô Hình Phát Triển Kịch Bản Phía Máy Chủ (`Script Development Model`) — Presentation Page, Thẻ `<imart>`, Session/Storage & Database API | Unit: Truy xuất CSDL TenantDatabase trong SSJS, Xử lý tệp VirtualFile/PublicStorage, Gửi thư MailSender & Phòng chống truy cập giả mạo CSRF | Loại bài: review (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối cơ sở dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 59 (Quản Lý Tệp Tải Lên Với `SessionScopeStorage` → `PublicStorage`: Kiểm Tra Đuôi Tệp, Giới Hạn Dung Lượng & Chống Ghi Đè Đường Dẫn): Lưu tạm tệp đính kèm ở bước xem trước trong kho phiên làm việc rồi mới chuyển sang kho lưu trữ lâu d; Day 60 (Tự Động Kết Xuất Khuôn Mẫu Thư & Gửi Thông Báo Qua `MailSender` API Kèm Xử Lý Lỗi Hộp Thư Đích Không Phản Hồi): Trộn dữ liệu phiếu nghiệp vụ vào mẫu thư song ngữ Nhật–Việt và ghi nhận lịch sử gửi thư để đối soát ; Day 61 (Gỡ Bẫy Nghiêm Trọng Trong `SSJS`: Quên Kiểm Tra Mã Chống Giả Mạo `One-Time Token (CSRF)` & Rò Rỉ Kết Nối Do Thiếu Khối `finally`): Tích hợp cơ chế kiểm tra thẻ phiên một lần cho mọi thao tác ghi dữ liệu và đảm bảo giải phóng tài ng; Day 62 (Thực Hành Tổng Hợp `Script Model`: Xây Dựng Ứng Dụng Quản Lý Đăng Ký Phòng Họp Có Kiểm Tra Trùng Lịch & Đính Kèm Tài Liệu): Phối hợp trọn bộ thẻ giao diện, Ajax JSON, giao dịch CSDL và kho lưu trữ tệp trong một mô-đun chạy h
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Hệ Thống Hóa Vòng Đời `JSSP`, Thẻ `<imart>`, `TenantDatabase`, `PublicStorage` & Chống Lỗi CSRF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng kết phương pháp viết mã kịch bản máy chủ gọn sạch, dễ gỡ lỗi và quản lý chặt chẽ kết nối cơ sở dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`
- Sản phẩm đầu ra tự kiểm chứng: Khung mẫu phát triển nhanh mô-đun kịch bản `ch01_ssjs_starter_kit`

**Tags:** #intramart_complete_219d #day63 #review #jssp_ssjs #tenant_database #public_storage

---

# Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts`

## Day 64 — Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp xử lý nghiệp vụ Java.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 65: Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton` (Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn dữ liệu giữa hai ngư)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp xử lý nghiệp vụ Java.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tra cứu danh mục nhà cung cấp theo chuẩn `im-JavaEE` `vendor_javaee_module`

**Tags:** #intramart_complete_219d #day64 #im_javaee_framework #service_controller #jsp_view_helper

---

## Day 65 — Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn dữ liệu giữa hai người dùng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 64 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 66: Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào (Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL và xác thực bằng chú)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn dữ liệu giữa hai người dùng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`
- Sản phẩm đầu ra tự kiểm chứng: Bộ cấu hình `Seasar2` và bài kiểm chứng cô lập trạng thái đa luồng `s2container_scope_lab`

**Tags:** #intramart_complete_219d #day65 #seasar2_dicon #smart_deploy #singleton_thread_safety

---

## Day 66 — Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL và xác thực bằng chú thích.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 64 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp ; Day 65 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 67: Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2` (Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặc thêm trường vào hệ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL và xác thực bằng chú thích.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ quản lý phiếu yêu cầu mua hàng trên `SAStruts` `purchase_req_sastruts`

**Tags:** #intramart_complete_219d #day66 #sastruts_action #execute_annotation #actionform_validation

---

## Day 67 — Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặc thêm trường vào hệ thống lâu năm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 64 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp ; Day 65 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn ; Day 66 (Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào): Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 68: Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`) (Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau trong cơ sở dữ liệu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặc thêm trường vào hệ thống lâu năm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`
- Sản phẩm đầu ra tự kiểm chứng: Sổ tay tra cứu và bản vá mẫu cho mô-đun `Struts` di sản `legacy_struts_patch_lab`

**Tags:** #intramart_complete_219d #day67 #struts_integration_im #mascot_ui_bridge #legacy_java_maint

---

## Day 68 — Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau trong cơ sở dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 64 (Kiến Trúc `im-JavaEE Framework` Chuẩn: Phân Tách Trách Nhiệm Giữa `Service Controller`, `Bean`, `Helper` & Trang Hiển Thị JSP): Theo dõi trọn vẹn luồng đi của một yêu cầu HTTP qua bộ điều phối trung tâm của intra-mart xuống lớp ; Day 65 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn ; Day 66 (Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào): Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL ; Day 67 (Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`): Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 69: Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ (Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài khoản khi tách tác vụ xử lý)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau trong cơ sở dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lọc kiểm soát trình tự màn hình & chống gửi trùng `im72_token_sequence_guard`

**Tags:** #intramart_complete_219d #day68 #double_submit_guard #screen_transition_check #unauthorized_access_spec

---

## Day 69 — Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Kiến trúc im-JavaEE Framework (Controller / Service / Helper / Bean), Tích hợp Seasar2 DI Container, Hotdeploy & Vòng đời Component | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài khoản khi tách tác vụ xử lý.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 65 (Tích Hợp Khung Tiêm Phụ Thuộc `Seasar2`: Cấu Hình `app.dicon`, Tự Động Quét Gói (`SMART deploy`) & Quản Lý Phạm Vi `Request/Singleton`): Khai báo đúng vòng đời các lớp dịch vụ để tránh tai nạn dùng biến thực thể trong Singleton gây trộn ; Day 66 (Lập Trình Tầng Web Gọn Sạch Với `Super Agile Struts (SAStruts)`: Quy Ước Đường Dẫn `@Execute`, `ActionForm` & Kiểm Tra Dữ Liệu Đầu Vào): Xóa bỏ gánh nặng tệp XML cấu hình khổng lồ nhờ cơ chế ánh xạ trực tiếp từ tên lớp `Action` sang URL ; Day 67 (Đọc Hiểu & Bảo Trì An Toàn Các Mô-đun Di Sản Dùng `Apache Struts 1.x` Hoặc `Mascot` Liên Kết Trong Dự Án `intra-mart Ver.7.2`): Nắm cách lần theo `struts-config.xml` và cầu nối phiên đăng nhập của intra-mart khi phải sửa lỗi hoặ; Day 68 (Cấu Hình Chức Năng Chống Truy Cập Bất Hợp Pháp (`不正アクセス防止機能`): Kiểm Tra Tuần Tự Màn Hình & Khóa Nhấn Đôi Nút Lưu (`Double Submit`)): Ngăn chặn người dùng bấm nút quay lui trình duyệt hoặc nhấn đúp chuột tạo ra hai chứng từ trùng nhau
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `SAStruts` & `Seasar2`: Lỗi `ClassCastException` Khi `Hotdeploy`, Lệch Tên Thuộc Tính camelCase & Mất Ngữ Cảnh Tenant Trong Luồng Phụ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình đúng ranh giới nạp lớp trong quá trình phát triển và truyền tường minh ngữ cảnh tài khoản khi tách tác vụ xử lý.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`
- Sản phẩm đầu ra tự kiểm chứng: Tập tình huống tái hiện và khắc phục lỗi nạp lớp `s2_hotdeploy_troubleshooter`

**Tags:** #intramart_complete_219d #day69 #hotdeploy_classloader #property_naming_s2 #tenant_context_thread

---

## Day 70 — Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi đè đồng thời.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 71: Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn (Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghép điều kiện tìm kiếm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chốn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi đè đồng thời.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`
- Sản phẩm đầu ra tự kiểm chứng: Lớp kho lưu trữ danh mục hợp đồng viết bằng `S2JDBC` `ContractJdbcService.java`

**Tags:** #intramart_complete_219d #day70 #s2jdbc_manager #optimistic_version_lock #fluent_java_query

---

## Day 71 — Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghép điều kiện tìm kiếm động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 70 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 72: Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi (Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (`iterate`).)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghép điều kiện tìm kiếm động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 8 tệp truy vấn báo cáo động chuẩn `Two-Way SQL` `vendor_search_2waysql`

**Tags:** #intramart_complete_219d #day71 #twoway_sql_japan #s2dao_sql_files #safe_bind_comments

---

## Day 72 — Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (`iterate`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 70 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi; Day 71 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 73: Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn (Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết nối an toàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (`iterate`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kết xuất và cập nhật lô 50.000 dòng `S2BatchChunkProcessor.java`

**Tags:** #intramart_complete_219d #day72 #s2jdbc_batch_ops #cursor_iteration #server_pagination_im

---

## Day 73 — Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết nối an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 70 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi; Day 71 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé; Day 72 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 74: Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test (Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để lại rác.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết nối an toàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ đồng bộ tỷ giá và danh mục vật tư qua `SOAP` `im72_soap_sync_service`

**Tags:** #intramart_complete_219d #day73 #im_webservice_guide #axis2_soap_wsdl #ws_timeout_handling

---

## Day 74 — Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để lại rác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 70 (Truy Vấn An Toàn Kiểu Với `S2JDBC` (`JdbcManager`): Thao Tác `from().innerJoin().where()`, Khóa Lạc Quan `@Version` & Đổ Dữ Liệu Tốc Độ Cao): Viết các thao tác thêm, sửa, xóa và kết nối bảng chuẩn mực tự động gắn điều kiện phiên bản chống ghi; Day 71 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé; Day 72 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (; Day 73 (Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn): Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 75: Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp (Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và chuẩn hóa cột sắp xế)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để lại rác.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động tầng truy xuất dữ liệu `ContractServiceS2Test.java`

**Tags:** #intramart_complete_219d #day74 #s2junit4_testing #transactional_test_rollback #twoway_sql_verify

---

## Day 75 — Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và chuẩn hóa cột sắp xếp an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 71 (Kỹ Nghệ Viết `Two-Way SQL` (`.sql` Chạy Trực Tiếp Được Trên Công Cụ DB Lẫn Trong `S2JDBC`/`S2Dao`): Nhánh Điều Kiện /*IF*/ & Tham Số An Toàn): Giữ nguyên câu lệnh SQL thuần có thể chạy thử ngay trên DBeaver/pgAdmin trong khi vẫn hỗ trợ lắp ghé; Day 72 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (; Day 73 (Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn): Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết ; Day 74 (Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test): Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 76: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL (Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7.2.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và chuẩn hóa cột sắp xếp an toàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ quét kiểm định an toàn tệp `Two-Way SQL` `scan_2waysql_safety.py`

**Tags:** #intramart_complete_219d #day75 #twoway_dollar_hazard #s2jdbc_n_plus_1 #timestamp_mapping_fix

---

## Day 76 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 6: Mô Hình `JavaEE Framework` Trên `Ver.7.2` — Kiến Trúc Service/Helper, `Seasar2 DI`, `SAStruts`, `S2JDBC` / `S2Dao` & `Struts` | Unit: Truy xuất dữ liệu với S2JDBC Fluent API, S2Dao Two-Way SQL (.sql), Ánh xạ quan hệ 1-N, Phân trang lớn & Kiểm thử S2Unit | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7.2.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 72 (Xử Lý Phân Trang Phía Máy Chủ (`limit`/`offset` Kèm Đếm Tổng Tối Ưu) & Ghi Hàng Loạt `insertBatch` / `updateBatch` Trên Hàng Vạn Bản Ghi): Giữ mức tiêu thụ bộ nhớ JVM phẳng khi duyệt bảng lịch sử giao dịch lớn bằng con trỏ đọc từng chặng (; Day 73 (Xây Dựng & Tiêu Thụ `Web Service` (`SOAP` / `Apache Axis2`) Theo Tài Liệu Chuẩn `Ver.7.2` Để Liên Thông Hệ Thống Nội Bộ Tập Đoàn): Phát sinh mã khung từ tệp đặc tả `WSDL`, gắn xác thực tiêu đề bảo mật và cấu hình thời gian chờ kết ; Day 74 (Kiểm Thử Tự Động Tầng Dịch Vụ & Truy Vấn Bằng `S2JUnit4`: Tự Nạp Dữ Liệu Mẫu Excel/CSV Và Hoàn Tác (`Rollback`) Sạch Sau Mỗi Ca Test): Đảm bảo mọi câu lệnh Two-Way SQL phức tạp đều được xác minh trên cơ sở dữ liệu kiểm thử mà không để ; Day 75 (Gỡ Bẫy `Two-Way SQL` & `S2JDBC`: Nguy Cơ Lộ Tiêm Mã Qua Nhúng Chuỗi `/*$...*/`, Lỗi `N+1` Khi Left Outer Join & Lệch Kiểu Timestamp): Rà soát tự động toàn bộ kho tệp `.sql` để cấm dùng ký hiệu ghép chuỗi thô cho dữ liệu người dùng và 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `im-JavaEE`, `Seasar2 DI`, `SAStruts`, `S2JDBC` & Quy Chuẩn Two-Way SQL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa trọn bộ kỹ năng bảo trì và phát triển ứng dụng Java trên nền tảng intra-mart Ver.7.2.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`
- Sản phẩm đầu ra tự kiểm chứng: Khung mô-đun nghiệp vụ chuẩn `SAStruts + S2JDBC` `ch02_im72_java_reference`

**Tags:** #intramart_complete_219d #day76 #review #im_javaee #sastruts_s2jdbc #twoway_sql

---

# Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API

## Day 77 — Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `Spring IoC`.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 78: Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường (Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn ngữ chính xác từng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `Spring IoC`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`
- Sản phẩm đầu ra tự kiểm chứng: Khung dự án phân tầng chuẩn `TERASOLUNA` trên `iAP` `iap_terasoluna_blueprint`

**Tags:** #intramart_complete_219d #day77 #terasoluna_gfw #spring_ioc_iap #layered_domain_arch

---

## Day 78 — Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn ngữ chính xác từng ô nhập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 77 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 79: Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA` (Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm trọng (ghi nhật ký v)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn ngữ chính xác từng ô nhập.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều khiển và kiểm tra hợp lệ hồ sơ ngân sách `BudgetRequestController.java`

**Tags:** #intramart_complete_219d #day78 #spring_mvc_iap #jakarta_bean_validation #cross_field_validator

---

## Day 79 — Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm trọng (ghi nhật ký và chuyển trang lỗi).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 77 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S; Day 78 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 80: Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI` (Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn vào nền tảng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm trọng (ghi nhật ký và chuyển trang lỗi).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`
- Sản phẩm đầu ra tự kiểm chứng: Cơ chế bắt ngoại lệ toàn cục & bảng mã lỗi nghiệp vụ `GlobalExceptionResolverConfig.java`

**Tags:** #intramart_complete_219d #day79 #business_exception_gfw #result_messages_iap #central_error_handling

---

## Day 80 — Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn vào nền tảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 77 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S; Day 78 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn; Day 79 (Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`): Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 81: Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider) (Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Oracle trong dự án lớn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an to
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn vào nền tảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ API quản lý danh mục dự án kèm đặc tả OpenAPI `ProjectRestApiController.java`

**Tags:** #intramart_complete_219d #day80 #iap_rest_api #openapi_contract_iap #token_auth_filter

---

## Day 81 — Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Oracle trong dự án lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 77 (Kiến Trúc Ba Tầng Của `TERASOLUNA` Trên `iAP Accel Platform`: Tách Biệt Tuyệt Đối `Application` (`Controller/Form`), Domain (Service/Repository) & Infra): Hiểu cách khung ứng dụng kết nối bối cảnh bảo mật và phiên người dùng của iAP thẳng vào vùng chứa `S; Day 78 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn; Day 79 (Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`): Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm ; Day 80 (Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`): Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 82: Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành (Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Oracle trong dự án lớn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ `MyBatis3 Mapper` quản lý sổ cái chi phí phòng ban `ExpenseLedgerMapper.xml`

**Tags:** #intramart_complete_219d #day81 #mybatis3_iap #dynamic_xml_mapper #database_id_provider

---

## Day 82 — Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Kiến trúc App – Domain – Infra trong TERASOLUNA trên iAP, Spring MVC Controller, Bean Validation, Xử lý ngoại lệ tập trung & Đa ngôn ngữ | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 78 (Lập Trình `Spring MVC Controller` Trên `iAP`: Ánh Xạ `Form` ↔ `Entity` Bằng MapStruct, Kiểm Tra Ràng Buộc Bean Validation & Ràng Buộc Chéo Trường): Xác thực chặt chẽ định dạng mã số, khoảng ngày hiệu lực và hạn mức tiền tệ kèm thông báo lỗi đa ngôn; Day 79 (Quản Lý Ngoại Lệ Nghiệp Vụ Tập Trung (`BusinessException`, `ResourceNotFoundException`) & Mã Thông Báo Chuẩn Trên `TERASOLUNA`): Tách biệt lỗi do người dùng nhập sai nghiệp vụ (hiển thị lại trên màn hình) với lỗi hệ thống nghiêm ; Day 80 (Thiết Kế `RESTful API` Nội Bộ Trên `iAP`: Xác Thực Phiên / `Bearer Token`, Chuẩn Hóa Khung Đáp Trả Phân Trang & Tài Liệu `OpenAPI`): Cung cấp điểm cuối JSON sạch chuẩn cho cả giao diện hiện đại lẫn ứng dụng di động kết nối an toàn và; Day 81 (Truy Xuất CSDL Với `MyBatis3` Trên `iAP`: Giao Diện `Mapper`, Cấu Trúc `<where>/<if>/<foreach>` An Toàn & Phân Loại SQL Theo Loại DB (DatabaseIdProvider)): Viết tầng ánh xạ dữ liệu vừa tường minh từng câu SQL vừa chạy tương thích trên cả PostgreSQL và Orac
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Đơn Vị & Tích Hợp Trên `iAP`: Kết Hợp `JUnit 5`, `Mockito` Cho `Domain Service` & Kiểm Chứng MyBatis Mapper Trên DB Thực Hành
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng lưới an toàn kiểm thử tự động chạy dưới 10 giây trước mỗi lần đóng gói mô-đun bàn giao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động tầng Domain & Mapper `ExpenseDomainServiceTest.java`

**Tags:** #intramart_complete_219d #day82 #junit5_mockito_iap #mybatis_slice_test #domain_service_verify

---

## Day 83 — Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác nhau.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 84: Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version` (Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dưới cơ sở dữ liệu.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác nhau.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chặn tự động đóng dấu kiểm toán bản ghi `IapAuditColumnsInterceptor.java`

**Tags:** #intramart_complete_219d #day83 #mybatis_interceptor #audit_columns_auto #iap_account_context

---

## Day 84 — Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dưới cơ sở dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 83 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 85: Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant (Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu giữa hai Tenant.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dưới cơ sở dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun duyệt ngân sách chống gửi đúp và chống sửa đè `SafeBudgetApprovalService.java`

**Tags:** #intramart_complete_219d #day84 #transaction_token_gfw #optimistic_locking_sql #concurrent_edit_guard

---

## Day 85 — Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu giữa hai Tenant.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 83 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n; Day 84 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 86: Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn (Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `readOnly = true`.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu giữa hai Tenant.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`
- Sản phẩm đầu ra tự kiểm chứng: Lớp dịch vụ bộ nhớ đệm an toàn đa Tenant `TenantScopedCacheService.java`

**Tags:** #intramart_complete_219d #day85 #iap_cache_manager #tenant_isolated_cache #cache_invalidation

---

## Day 86 — Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `readOnly = true`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 83 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n; Day 84 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ; Day 85 (Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant): Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 87: Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`) (Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án mới lẫn dự án nâng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `readOnly = true`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản kiểm chứng và tối ưu bộ nhớ `MyBatisStreamingExportService.java`

**Tags:** #intramart_complete_219d #day86 #mybatis_l1_cache_bug #spring_tx_boundary #streaming_result_handler

---

## Day 87 — Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án mới lẫn dự án nâng cấp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 83 (Tự Động Gắn Thông Tin Kiểm Toán (`record_user_cd`, `record_date`, `tenant_id`) Ở Tầng Hạ Tầng `MyBatis Interceptor` Từ Contexts Của iAP): Loại bỏ hoàn toàn việc phải gán thủ công người sửa và giờ sửa ở hàng trăm phương thức dịch vụ khác n; Day 84 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ; Day 85 (Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant): Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu; Day 86 (Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn): Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `r
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 88: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP (Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền tảng iAP Accel Platform.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án mới lẫn dự án nâng cấp.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`
- Sản phẩm đầu ra tự kiểm chứng: Cặp mã nguồn song song 7.2 và iAP cho cùng bài toán `dual_stack_voucher_kata`

**Tags:** #intramart_complete_219d #day87 #sastruts_to_spring #s2jdbc_to_mybatis #framework_comparison

---

## Day 88 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 7: Phát Triển Hiện Đại Trên `iAP Accel Platform` — `TERASOLUNA Server Framework` (`Spring MVC` + `MyBatis3`) & REST API | Unit: Tích hợp AccountContext / Access Security trong Spring, Tự động điền cột Audit (người tạo/ngày sửa), Chống ghi đè & Bẫy hiệu năng MyBatis | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền tảng iAP Accel Platform.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 84 (Chống Gửi Trùng Biểu Mẫu Trên `Spring MVC` Bằng `@TransactionTokenCheck` Của `TERASOLUNA` Kết Hợp Khóa Lạc Quan Cột `lock_version`): Bảo vệ kép ở cả tầng giao diện trình duyệt lẫn tầng câu lệnh `UPDATE ... WHERE lock_version = ?` dướ; Day 85 (Sử Dụng Bộ Nhớ Đệm Phân Tán Chuẩn Của `iAP` (`CacheManager`) Cho Danh Mục Tra Cứu Tần Suất Cao Có Hủy Đệm Theo Tenant): Giảm 90% tải truy vấn lặp vào các bảng tỷ giá và tham số hệ thống mà không bao giờ làm rò rỉ dữ liệu; Day 86 (Gỡ Bẫy `TERASOLUNA + MyBatis3`: Quên Chú Thích `@Transactional`, Bẫy Bộ Nhớ Đệm Cấp 1 (`Local Cache`) Của MyBatis & Tràn Bộ Nhớ Khi `SELECT` Lớn): Dùng `ResultHandler` xử lý dòng dữ liệu lớn theo luồng và cấu hình đúng phạm vi giao dịch chỉ đọc `r; Day 87 (Thực Hành Đối Chiếu Trực Tiếp: Chuyển Đổi Một Chức Năng Từ `SAStruts + S2JDBC` (`Ver.7.2`) Sang `Spring MVC + MyBatis3` (`iAP`)): Nắm vững quy tắc ánh xạ từng thành phần giữa hai thế hệ khung phát triển để tự tin tham gia cả dự án
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Kiến Trúc `TERASOLUNA`, `Spring MVC`, `MyBatis3`, `REST API` & Kiểm Soát Đồng Thời Trên iAP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp chuẩn mực viết mã Java doanh nghiệp sạch, an toàn kiểu và có kiểm thử tự động trên nền tảng iAP Accel Platform.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu khung dự án chuẩn `TERASOLUNA` sẵn sàng nhân bản `ch03_iap_spring_template`

**Tags:** #intramart_complete_219d #day88 #review #terasoluna_spring #mybatis3_mapper #iap_rest_api

---

# Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2

## Day 89 — Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục bộ để tránh khóa chéo kéo dài.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 90: Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn (Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vận hành của trình lập)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục bộ để tránh khóa chéo kéo dài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun đồng bộ bút toán sang CSDL kế toán phụ trợ (chuẩn TT200 năm 2025–2026) `MultiDbOutboxRelay.java`

**Tags:** #intramart_complete_219d #day89 #multi_datasource_im #transactional_outbox #jta_distributed_tx

---

## Day 90 — Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vận hành của trình lập lịch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 89 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 91: Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị (Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm bảo bước trước thành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vận hành của trình lập lịch.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`
- Sản phẩm đầu ra tự kiểm chứng: Tác vụ tổng hợp doanh số và công nợ cuối ngày `NightlyReceivableSummaryJob.java`

**Tags:** #intramart_complete_219d #day90 #im_job_scheduler #cron_batch_job #job_execution_log

---

## Day 91 — Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm bảo bước trước thành công mới chạy bước sau.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 89 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b; Day 90 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 92: Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu (Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi trường cụm đa máy chủ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm bảo bước trước thành công mới chạy bước sau.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`
- Sản phẩm đầu ra tự kiểm chứng: Định nghĩa mạng lưới tác vụ chạy đêm và kịch bản cảnh báo `closing_jobnet_pipeline.xml`

**Tags:** #intramart_complete_219d #day91 #im_jobnet_dag #batch_dependency_flow #failure_alert_hook

---

## Day 92 — Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi trường cụm đa máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 89 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b; Day 90 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ; Day 91 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 93: Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL (Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi giao dịch ghi lô lớn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi trường cụm đa máy chủ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`
- Sản phẩm đầu ra tự kiểm chứng: Khung thực thi lô dữ liệu lớn có điểm lưu phục hồi `ResumableChunkJobRunner.java`

**Tags:** #intramart_complete_219d #day92 #idempotent_batch #chunk_checkpoint #cluster_job_mutex

---

## Day 93 — Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi giao dịch ghi lô lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 89 (Cấu Hình Đa Nguồn Dữ Liệu (`Tenant DB` + `External Legacy DB`) & Quản Lý Ranh Giới Giao Dịch (`JTA` vs `Transactional Outbox`)): Hiểu rõ khi nào bắt buộc dùng giao dịch phân tán hai pha và khi nào dùng bảng hàng đợi sự kiện cục b; Day 90 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ; Day 91 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm ; Day 92 (Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu): Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 94: Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn (Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – sản xuất Nhật Bản.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi giao dịch ghi lô lớn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản tái hiện và khử khóa chờ trong tác vụ lô `batch_lock_contention_fix.java`

**Tags:** #intramart_complete_219d #day93 #batch_lock_ordering #long_tx_timeout #job_window_planning

---

## Day 94 — Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – sản xuất Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 90 (Lập Trình Tác Vụ Ngầm Với `JobScheduler` Của `intra-mart`: Giao Diện Thực Thi `Job`, Nhận Tham Số Cấu Hình & Trả Mã Kết Quả Chuẩn): Viết tác vụ tổng hợp số liệu tự động chạy theo biểu thức `Cron`, ghi tiến độ chi tiết vào nhật ký vậ; Day 91 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm ; Day 92 (Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu): Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi tr; Day 93 (Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL): Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi gi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 95: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng (Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Spring/MyBatis và Batch.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chín
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – sản xuất Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình & kịch bản chạy bù tác vụ đối soát `jobnet_recovery_drill_pack`

**Tags:** #intramart_complete_219d #day94 #job_rerun_recovery #batch_monitoring_ui #reconciliation_check

---

## Day 95 — Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Cấu hình Multi-DataSource (Tenant DB + External ERP DB), Quản lý giao dịch JTA / Chained / Outbox, Lập trình JobScheduler & Điều phối chuỗi Jobnet | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Spring/MyBatis và Batch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 91 (Thiết Kế Chuỗi Tác Vụ Phụ Thuộc `Jobnet`: Điều Phối Luồng Song Song – Tuần Tự, Rẽ Nhánh Khi Lỗi & Gửi Cảnh Báo Tức Thì Cho Quản Trị): Ghép nối chuỗi 4 bước (Thu thập tệp → Kiểm tra hợp lệ → Hạch toán CSDL → Xuất báo cáo đối soát) đảm ; Day 92 (Kỹ Nghệ Thiết Kế `Batch Job` Lũy Đẳng (`Idempotent`) & Chia Lô `Chunk Commit`: Chạy Lại Từ Đúng Điểm Dừng Không Nhân Đôi Dữ Liệu): Ghi dấu mốc lô đã xử lý và khóa chống hai nút máy chủ cùng kích hoạt một tác vụ định kỳ trong môi tr; Day 93 (Gỡ Bẫy Giao Dịch & `Jobnet` Chạy Đêm: Treo Khóa Bảng Do Giao Dịch Quá Dài, Vượt Ngưỡng `Lock Timeout` & Đụng Giờ Sao Lưu CSDL): Sắp xếp thứ tự khóa bản ghi nhất quán theo khóa chính tăng dần và tách giao dịch đọc báo cáo khỏi gi; Day 94 (Thực Hành Vận Hành & Cứu Hộ `Jobnet`: Mô Phỏng Đứt Kết Nối Giữa Chừng, Tra Cứu Nhật Ký Tác Vụ Và Kích Hoạt Chạy Bù An Toàn): Thực hiện trọn vẹn quy trình xử lý sự cố ca đêm theo đúng tiêu chuẩn vận hành hệ thống tài chính – s
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Sp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đa Nguồn Dữ Liệu, Giao Dịch An Toàn & Điều Phối `Jobnet` Lũy Đẳng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa năng lực lập trình phía máy chủ từ Script Model, SAStruts/S2JDBC tới TERASOLUNA Spring/MyBatis và Batch.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung chuẩn phát triển dịch vụ nền và tác vụ lô `ch04_backend_batch_kit`

**Tags:** #intramart_complete_219d #day95 #review #multi_datasource #im_jobnet #idempotent_batch

---

## Day 96 — Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều kiện hiệu năng cao.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 97: Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp (Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập theo phòng ban trên `A)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều kiện hiệu năng cao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`
- Sản phẩm đầu ra tự kiểm chứng: Lược đồ CSDL và tầng kho lưu trữ `cap2_contract_ledger_repo`

**Tags:** #intramart_complete_219d #day96 #contract_db_schema #optimistic_version_col #ledger_mybatis_repo

---

## Day 97 — Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập theo phòng ban trên `Access Security`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 96 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 98: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage` (Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc song song với dữ liệu s)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập theo phòng ban trên `Access Security`.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ ứng dụng quản lý hợp đồng trực tuyến `cap2_contract_web_service`

**Tags:** #intramart_complete_219d #day97 #contract_lifecycle_svc #token_guarded_forms #dept_scoped_access

---

## Day 98 — Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc song song với dữ liệu số.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 96 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều ; Day 97 (Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp): Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 99: Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số (Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòng, tự phục hồi nếu n)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc song song với dữ liệu số.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun xem chứng từ PDF & tra cứu nhanh `cap2_ssjs_voucher_viewer`

**Tags:** #intramart_complete_219d #day98 #ssjs_voucher_portal #pdf_public_storage #hybrid_ssjs_java

---

## Day 99 — Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòng, tự phục hồi nếu ngắt quãng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 96 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều ; Day 97 (Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp): Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập th; Day 98 (Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`): Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc son
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 100: Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2 (Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất hồ sơ bàn giao kỹ thuật.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.00
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòng, tự phục hồi nếu ngắt quãng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi tác vụ đối soát công nợ tự động `cap2_nightly_reconcile_jobnet`

**Tags:** #intramart_complete_219d #day99 #receivable_reconcile #chunked_outbox_sync #discrepancy_mailer

---

## Day 100 — Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 8: Quản Lý `Transaction` Đa Nguồn Dữ Liệu, Lập Lịch Tác Vụ Ngầm `Batch / Jobnet` & Đồ Án Tốt Nghiệp Khóa 2 | Unit: Đồ án Cuối Khóa 2 (5 ngày): Phân hệ Quản lý Hợp đồng Mua bán & Đối soát Công nợ Đêm Đa Nguồn Dữ liệu trên iAP / JavaEE | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất hồ sơ bàn giao kỹ thuật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 96 (Capstone Khóa 2 (Ngày 1/5): Thiết Kế Lược Đồ CSDL Hợp Đồng – Hóa Đơn – Bút Toán Đối Soát (Chuẩn TT200/IFRS 2025–2026) & Tầng `MyBatis3`): Khởi tạo hệ thống bảng có cột kiểm toán tự động, khóa phiên bản lạc quan và bộ truy vấn lọc đa điều ; Day 97 (Capstone Khóa 2 (Ngày 2/5): Xây Dựng Tầng Nghiệp Vụ `TERASOLUNA Spring MVC` & `REST API` Quản Lý Vòng Đời Hợp Đồng Có Chống Gửi Đúp): Hoàn thiện các màn hình đăng ký, điều chỉnh phụ lục, kiểm tra chéo hạn mức và khóa quyền truy cập th; Day 98 (Capstone Khóa 2 (Ngày 3/5): Phát Triển Bảng Điều Khiển Tra Cứu Nhanh & Tải Lên Hồ Sơ Scan PDF Bằng `Script Model (SSJS)` + `PublicStorage`): Kết hợp linh hoạt thế mạnh dựng trang nhanh của SSJS để cung cấp màn hình đối chiếu chứng từ gốc son; Day 99 (Capstone Khóa 2 (Ngày 4/5): Lập Trình Chuỗi `Jobnet` Chạy Đêm Đối Soát Công Nợ Đa Nguồn Dữ Liệu Lũy Đẳng & Gửi Thư Cảnh Báo Lệch Số): Tự động khớp dữ liệu thanh toán từ CSDL ngân hàng mô phỏng với hóa đơn nội bộ theo từng lô 1.000 dòn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 2 (Ngày 5/5): Kiểm Thử Tự Động `JUnit 5` Toàn Luồng, Kiểm Toán Rò Rỉ Kết Nối & Đóng Gói Bàn Giao Phân Hệ Khóa 2
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh 100% ca kiểm thử nghiệp vụ, kiểm tra không còn câu lệnh ghép chuỗi nguy hiểm và xuất hồ sơ bàn giao kỹ thuật.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`
- Sản phẩm đầu ra tự kiểm chứng: Gói sản phẩm hoàn chỉnh đã kiểm thử tự động `cap2_enterprise_contract_v1`

**Tags:** #intramart_complete_219d #day100 #e2e_service_tests #sql_safety_verified #module_release_pack

---

# Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền

## Day 101 — Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Active Matter`) và hồ sơ đã hoàn tất (`Archived Matter`).
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 102: Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận) (Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau khi lãnh đạo ký duyệt)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Active Matter`) và hồ sơ đã hoàn tất (`Archived Matter`).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ vòng đời trạng thái hồ sơ & từ điển thực thể `im_workflow_domain_map.md`

**Tags:** #intramart_complete_219d #day101 #im_workflow_engine #flow_route_matter #versioned_workflow

---

## Day 102 — Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau khi lãnh đạo ký duyệt cuối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 101 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 103: Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định (Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước khi chuyển lên Tổng g)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau khi lãnh đạo ký duyệt cuối.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`
- Sản phẩm đầu ra tự kiểm chứng: Định nghĩa tuyến phê duyệt đơn nghỉ phép/công tác chuẩn `standard_approval_route.xml`

**Tags:** #intramart_complete_219d #day102 #apply_approve_nodes #confirm_notification_node #multi_step_route

---

## Day 103 — Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước khi chuyển lên Tổng giám đốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 101 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ; Day 102 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 104: Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property` (Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 100 triệu tự động đẩy)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước khi chuyển lên Tổng giám đốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`
- Sản phẩm đầu ra tự kiểm chứng: Lưu đồ thẩm định hợp đồng song song hai nhánh `parallel_committee_route.xml`

**Tags:** #intramart_complete_219d #day103 #horizontal_and_split #vertical_expansion_node #committee_approval

---

## Day 104 — Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 100 triệu tự động đẩy lên Ban Tổng giám đốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 101 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ; Day 102 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k; Day 103 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 105: Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm (Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung được cho toàn bộ 20 )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 100 triệu tự động đẩy lên Ban Tổng giám đốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy tắc rẽ nhánh hạn mức ngân sách 3 tầng `amount_threshold_branch.xml`

**Tags:** #intramart_complete_219d #day104 #branch_rule_condition #matter_property_key #budget_tier_routing

---

## Day 105 — Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung được cho toàn bộ 20 phòng ban.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 101 (Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)): Phân biệt rõ dữ liệu định nghĩa quy trình có phiên bản thời gian với dữ liệu hồ sơ đang chạy (`Activ; Day 102 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k; Day 103 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k; Day 104 (Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`): Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 1
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 106: Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`) (Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả ngược hồ sơ về chỉn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung được cho toàn bộ 20 phòng ban.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình đối tượng duyệt động theo tổ chức nộp đơn `dynamic_dept_chief_target.xml`

**Tags:** #intramart_complete_219d #day105 #auth_target_master #applicant_dept_post #reusable_org_route

---

## Day 106 — Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả ngược hồ sơ về chỉnh sửa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 102 (Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)): Cấu hình trọn vẹn một tuyến phê duyệt cơ bản kèm nút thông báo xác nhận cho bộ phận hành chính sau k; Day 103 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k; Day 104 (Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`): Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 1; Day 105 (Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm): Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 107: Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`) (Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật màn hình duyệt gọn cho lã)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phé
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả ngược hồ sơ về chỉnh sửa.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản kiểm chứng ủy quyền, rút đơn và trả lại `wf_deputy_sendback_scenarios`

**Tags:** #intramart_complete_219d #day106 #deputy_act_setting #pullback_sendback #reapply_workflow

---

## Day 107 — Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật màn hình duyệt gọn cho lãnh đạo đi công tác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 103 (Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định): Giải quyết bài toán một tờ trình đầu tư cần cả Phòng Pháp chế lẫn Phòng Tài chính đồng thuận trước k; Day 104 (Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`): Thiết lập quy tắc đơn dưới 10 triệu dừng ở Trưởng phòng, từ 10–100 triệu qua Giám đốc khối và trên 1; Day 105 (Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm): Sử dụng bộ chọn đối tượng theo ngữ cảnh phòng ban nộp đơn kết hợp mã chức danh để lưu đồ dùng chung ; Day 106 (Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)): Cấu hình phạm vi ủy quyền có thời hạn ngày bắt đầu – kết thúc và kiểm soát các nút đích cho phép trả
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép các phòng ban liên quan theo dõi tiến độ tờ trình mà không can thiệp nút duyệt và bật màn hình duyệt gọn cho lãnh đạo đi công tác.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình quyền xem tham chiếu & duyệt di động `wf_reference_smartphone_conf.xml`

**Tags:** #intramart_complete_219d #day107 #matter_reference_acl #smartphone_approval_ux #mobile_ringisho

---

## Day 108 — Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cần làm luôn phản hồi dưới 50ms.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 109: Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp (Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua hàng của phòng bị tắc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách vi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cần làm luôn phản hồi dưới 50ms.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`
- Sản phẩm đầu ra tự kiểm chứng: Tập câu lệnh SQL nối bảng hồ sơ đang chạy với bảng nghiệp vụ `imw_matter_join_queries.sql`

**Tags:** #intramart_complete_219d #day108 #imw_actv_matter #imw_cpl_matter #pending_task_sql

---

## Day 109 — Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua hàng của phòng bị tắc nghẽn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 108 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 110: Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA` (Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng cho các đơn nằm chờ q)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua hàng của phòng bị tắc nghẽn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình chuẩn cứu hộ hồ sơ kẹt dành cho quản trị viên `wf_matter_rescue_sop.md`

**Tags:** #intramart_complete_219d #day109 #matter_admin_rescue #reassign_approver #emergency_node_move

---

## Day 110 — Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng cho các đơn nằm chờ quá 48 giờ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 108 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ; Day 109 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 111: Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai? (Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ hệ thống và bước con)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng cho các đơn nằm chờ quá 48 giờ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu thư thông báo duyệt & tác vụ quét đơn trễ hạn `wf_sla_reminder_job`

**Tags:** #intramart_complete_219d #day110 #workflow_mail_tpl #direct_approve_url #sla_overdue_alert

---

## Day 111 — Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ hệ thống và bước con người ký duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 108 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ; Day 109 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h; Day 110 (Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`): Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 112: Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy (Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ mới không làm gãy đơn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ hệ thống và bước con người ký duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế phối hợp quy trình tổng thể `BPMN` + `IM-Workflow` `bpm_workflow_hybrid_spec.md`

**Tags:** #intramart_complete_219d #day111 #im_bpm_engine #bpmn2_process #human_system_handoff

---

## Day 112 — Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ mới không làm gãy đơn cũ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 108 (Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao): Hiểu lý do intra-mart tách riêng bảng hồ sơ đang chạy và bảng hồ sơ đã đóng để giữ danh sách việc cầ; Day 109 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h; Day 110 (Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`): Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng c; Day 111 (Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?): Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 113: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*` (Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình mở rộng bằng Java/Script )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ mới không làm gãy đơn cũ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm tra tự động 8 lỗi cấu hình lưu đồ phổ biến `wf_route_lint_checker.py`

**Tags:** #intramart_complete_219d #day112 #empty_node_fallback #flow_version_cutover #route_design_pitfalls

---

## Day 113 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 9: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền | Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình mở rộng bằng Java/Script Plugin.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 109 (Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp): Xử lý an toàn tình huống người duyệt ở bước 2 chuyển công tác giữa chừng khiến hàng chục hồ sơ mua h; Day 110 (Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`): Cấu hình mẫu thư gắn mã hồ sơ, tên người đề xuất, tóm tắt số tiền và tự động gửi thư nhắc mỗi sáng c; Day 111 (Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?): Nắm kiến trúc `BPM|Server` và `BPM|Designer` để điều phối quy trình dài ngày gọi xen kẽ giữa tác vụ ; Day 112 (Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy): Thiết lập quy tắc dự phòng khi phòng ban khuyết cấp trưởng và quy trình phát hành phiên bản lưu đồ m
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn vẹn kiến thức thiết kế và quản trị lưu đồ phê duyệt trước khi bước vào lập trình mở rộng bằng Java/Script Plugin.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`
- Sản phẩm đầu ra tự kiểm chứng: Gói lưu đồ mẫu chuẩn doanh nghiệp Nhật đã kiểm định `ch01_workflow_routes_pack`

**Tags:** #intramart_complete_219d #day113 #review #im_workflow #dynamic_routing #matter_tables

---

# Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch

## Day 114 — Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNodeId`) và cách gọi cửa sổ ký duyệt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 115: Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối (Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự động hoàn tác 100%.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `i
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNodeId`) và cách gọi cửa sổ ký duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`
- Sản phẩm đầu ra tự kiểm chứng: Bộ 4 màn hình đơn đề xuất mua sắm gắn chuẩn `IM-Workflow` `custom_wf_purchase_screens`

**Tags:** #intramart_complete_219d #day114 #imw_screen_contract #user_data_id_link #modal_approve_dialog

---

## Day 115 — Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự động hoàn tác 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 114 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 116: Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức (Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người duyệt cuối bấm đồng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự động hoàn tác 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`
- Sản phẩm đầu ra tự kiểm chứng: Trình xử lý sự kiện bấm nút đồng bộ trạng thái đơn `PurchaseActionProcess.java`

**Tags:** #intramart_complete_219d #day115 #action_process_plugin #shared_wf_transaction #approve_reject_hook

---

## Day 116 — Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người duyệt cuối bấm đồng ý.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 114 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod; Day 115 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 117: Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban (Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc dự án gắn trên từng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người duyệt cuối bấm đồng ý.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ đôi xử lý sự kiện đến nút và kết thúc hồ sơ `PurchaseMatterEndProcess.java`

**Tags:** #intramart_complete_219d #day116 #arrive_process_hook #matter_end_process #budget_reservation

---

## Day 117 — Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc dự án gắn trên từng mã đề tài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 114 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod; Day 115 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ; Day 116 (Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức): Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 118: Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút (Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạch toán ở bước thẩm )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc dự án gắn trên từng mã đề tài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`
- Sản phẩm đầu ra tự kiểm chứng: Plugin tra cứu người duyệt theo bảng phân công dự án `ProjectManagerTargetPlugin.java`

**Tags:** #intramart_complete_219d #day117 #custom_target_plugin #project_based_approver #workflow_plugin_xml

---

## Day 118 — Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạch toán ở bước thẩm định tài chính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 114 (Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow): Nắm rõ bộ tham số ẩn hệ thống truyền vào màn hình đơn (`imwSystemMatterId`, `imwUserDataId`, `imwNod; Day 115 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ; Day 116 (Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức): Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người ; Day 117 (Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban): Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 119: Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback` (Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê duyệt luôn phản hồi tức th)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạch toán ở bước thẩm định tài chính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`
- Sản phẩm đầu ra tự kiểm chứng: Cơ chế phân quyền sửa trường theo bước lưu đồ `node_field_acl_controller.java`

**Tags:** #intramart_complete_219d #day118 #temporary_save_imw #step_level_field_edit #workflow_attachments

---

## Day 119 — Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê duyệt luôn phản hồi tức thì không giữ khóa DB.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 115 (Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối): Đảm bảo nếu câu lệnh ghi bảng nghiệp vụ quăng lỗi thì trạng thái nút trên lưu đồ Workflow cũng tự độ; Day 116 (Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức): Tự động giữ chỗ ngân sách ngay lúc đơn được gửi đi và chính thức sinh mã đơn đặt hàng ERP khi người ; Day 117 (Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban): Giải quyết bài toán thực tế khi người duyệt bước 1 không phải trưởng phòng hành chính mà là Giám đốc; Day 118 (Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút): Cho phép người nộp lưu dở biểu mẫu dài để hôm sau điền tiếp, và chỉ cho phép Kế toán điền thêm mã hạ
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê d
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách các tác vụ gửi thư hoặc gọi hệ thống ngoài chậm ra hàng đợi sau giao dịch để nút bấm phê duyệt luôn phản hồi tức thì không giữ khóa DB.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`
- Sản phẩm đầu ra tự kiểm chứng: Mẫu kiến trúc tách tác vụ hậu phê duyệt an toàn `post_commit_wf_dispatcher.java`

**Tags:** #intramart_complete_219d #day119 #wf_tx_mismatch_bug #slow_plugin_timeout #pullback_state_reset

---

## Day 120 — Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp hết hạn cần gia hạn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 121: Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần (Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích hoạt đầy đủ `ActionPr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp hết hạn cần gia hạn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ tự động phát sinh hồ sơ trình duyệt qua API `AutoMatterTriggerService.java`

**Tags:** #intramart_complete_219d #day120 #apply_manager_api #programmatic_matter #system_triggered_wf

---

## Day 121 — Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích hoạt đầy đủ `ActionProcess` của từng đơn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 120 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 122: Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến (Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu chuẩn văn hóa giấy t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích hoạt đầy đủ `ActionProcess` của từng đơn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình & dịch vụ ký duyệt hàng loạt an toàn `BulkApprovalProcessor.java`

**Tags:** #intramart_complete_219d #day121 #bulk_approval_imw #process_manager_api #partial_failure_report

---

## Day 122 — Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu chuẩn văn hóa giấy tờ Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 120 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h; Day 121 (Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần): Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 123: Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối (Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng thái bảng nghiệp vụ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu chuẩn văn hóa giấy tờ Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`
- Sản phẩm đầu ra tự kiểm chứng: Thành phần hiển thị khung con dấu lịch sử duyệt `hanko_approval_stamp_box`

**Tags:** #intramart_complete_219d #day122 #japanese_hanko_box #matter_history_api #approval_audit_view

---

## Day 123 — Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng thái bảng nghiệp vụ đều khớp 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 120 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h; Day 121 (Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần): Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích h; Day 122 (Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến): Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 124: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ (Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa đơn duyệt và bảng dữ liệu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng thái bảng nghiệp vụ đều khớp 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động đa bước lưu đồ `WorkflowLifecycleIntegrationTest.java`

**Tags:** #intramart_complete_219d #day123 #multi_actor_wf_test #state_machine_verify #sendback_regression

---

## Day 124 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 10: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch | Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa đơn duyệt và bảng dữ liệu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 120 (Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài): Kích hoạt luồng phê duyệt nội bộ ngay khi cổng đối tác hoặc tác vụ chạy đêm phát hiện hợp đồng sắp h; Day 121 (Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần): Cho phép Giám đốc tích chọn 30 tờ trình chi phí định kỳ để ký duyệt trong một lượt bấm mà vẫn kích h; Day 122 (Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến): Trích xuất danh sách người đã duyệt, người duyệt thay và nhận xét tại từng nút để vẽ dãy ô đóng dấu ; Day 123 (Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối): Viết bộ kiểm thử tự động chuyển ngữ cảnh tài khoản qua từng cấp duyệt để đảm bảo mọi biến đổi trạng 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp các mẫu thiết kế mở rộng IM-Workflow chuẩn mực không bao giờ làm lệch trạng thái giữa đơn duyệt và bảng dữ liệu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung mẫu mở rộng `IM-Workflow Plugin` `ch02_wf_plugin_reference`

**Tags:** #intramart_complete_219d #day124 #review #action_process #bulk_approval #workflow_api

---

# Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`)

## Day 125 — Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSDL mà không cần viết lệnh DDL tay.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 126: Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động (Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng thuế GTGT (quy định)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý tron
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSDL mà không cần viết lệnh DDL tay.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`
- Sản phẩm đầu ra tự kiểm chứng: Bảng đối chiếu tính năng và biểu mẫu đề nghị thanh toán đầu tiên `forma_expense_v1.json`

**Tags:** #intramart_complete_219d #day125 #format_creator_v72 #im_formadesigner #auto_generated_tables

---

## Day 126 — Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng thuế GTGT (quy định 2025–2026).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 125 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 127: Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner` (Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ sơ đã chuyển sang bướ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng thuế GTGT (quy định 2025–2026).
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu tờ trình mua hàng đa dòng tính thuế tự động `forma_purchase_grid_form`

**Tags:** #intramart_complete_219d #day126 #forma_grid_table #auto_sum_formula #master_select_item

---

## Day 127 — Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ sơ đã chuyển sang bước Kế toán kiểm tra.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 125 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD; Day 126 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 128: Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì (Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách phòng ban theo thời gi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ sơ đã chuyển sang bước Kế toán kiểm tra.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy tắc kiểm soát hiển thị theo bước duyệt `forma_node_display_rules`

**Tags:** #intramart_complete_219d #day127 #forma_item_rules #conditional_required #node_readonly_mode

---

## Day 128 — Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách phòng ban theo thời gian thực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 125 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD; Day 126 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng; Day 127 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 129: Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java (Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trình khép kín chạy ngay)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách phòng ban theo thời gian thực.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`
- Sản phẩm đầu ra tự kiểm chứng: Tập kịch bản kiểm tra ngân sách trực tiếp trên biểu mẫu `forma_budget_check_scripts.js`

**Tags:** #intramart_complete_219d #day128 #forma_client_script #forma_server_event #realtime_budget_check

---

## Day 129 — Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trình khép kín chạy ngay.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 125 (Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu): Hiểu cách công cụ ánh xạ từng ô nhập liệu và bảng lưới trên màn hình thành các bảng vật lý trong CSD; Day 126 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng; Day 127 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s; Day 128 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 130: Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner` (Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng dòng.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trình khép kín chạy ngay.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`
- Sản phẩm đầu ra tự kiểm chứng: Gói ứng dụng quy trình phê duyệt cấu hình bằng `IM-BIS` `bis_travel_approval_pack`

**Tags:** #intramart_complete_219d #day129 #im_bis_integrator #external_datasource_bis #lowcode_wf_binding

---

## Day 130 — Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng dòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 126 (Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động): Xây dựng tờ trình mua sắm cho phép thêm/xóa dòng mặt hàng động, tự nhân đơn giá với số lượng và cộng; Day 127 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s; Day 128 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph; Day 129 (Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java): Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trìn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 131: Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện (Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang với bảng chi tiết l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng dòng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`
- Sản phẩm đầu ra tự kiểm chứng: Biểu mẫu thanh toán hỗ trợ nhập nhanh bảng lưới từ CSV `forma_csv_grid_importer`

**Tags:** #intramart_complete_219d #day130 #forma_attachment_box #grid_csv_import_export #forma_print_layout

---

## Day 131 — Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang với bảng chi tiết lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 127 (Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`): Thiết lập điều kiện bắt buộc nhập giải trình khi vượt định mức và khóa toàn bộ phần đề xuất khi hồ s; Day 128 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph; Day 129 (Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java): Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trìn; Day 130 (Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`): Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 132: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS` (Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công cụ trực quan kết hợp mã t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang với bảng chi tiết lớn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`
- Sản phẩm đầu ra tự kiểm chứng: Danh sách kiểm định hiệu năng và nâng cấp biểu mẫu `forma_version_safety_guide.md`

**Tags:** #intramart_complete_219d #day131 #forma_schema_evolution #large_grid_tuning #script_event_order

---

## Day 132 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 11: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) | Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công cụ trực quan kết hợp mã tùy chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 128 (Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì): Viết đoạn mã gọn nhẹ gắn vào sự kiện đổi mã vật tư trên bảng lưới để gọi kiểm tra số dư ngân sách ph; Day 129 (Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java): Nối liền biểu mẫu `Forma`, lưu đồ `IM-Workflow` và nguồn dữ liệu tra cứu danh mục thành một quy trìn; Day 130 (Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`): Giúp kế toán viên nạp nhanh 50 dòng chi phí từ bảng tính lên đơn điện tử mà không phải gõ tay từng d; Day 131 (Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện): Nắm quy tắc phát hành phiên bản biểu mẫu mới an toàn cho dữ liệu lịch sử và tối ưu tốc độ dựng trang
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp quy trình phát triển nhanh các loại đơn từ hành chính – nhân sự – tài chính bằng công cụ trực quan kết hợp mã tùy chỉnh.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện 3 mẫu đơn điện tử chuẩn sẵn sàng tái sử dụng `ch03_forma_bis_templates`

**Tags:** #intramart_complete_219d #day132 #review #im_formadesigner #im_bis #format_creator

---

# Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3

## Day 133 — Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ luồng trực quan có thể kiểm thử ngay.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 134: Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API (Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao thức JSON/HTTPS có xác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ luồng trực quan có thể kiểm thử ngay.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`
- Sản phẩm đầu ra tự kiểm chứng: Luồng tính phụ cấp công tác tự động `allowance_calc_logicflow.json`

**Tags:** #intramart_complete_219d #day133 #im_logicdesigner #visual_data_mapping #loop_branch_tasks

---

## Day 134 — Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao thức JSON/HTTPS có xác thực.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 133 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 135: Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng (Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn tác sạch khi gặp lỗi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao thức JSON/HTTPS có xác thực.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`
- Sản phẩm đầu ra tự kiểm chứng: Luồng đồng bộ đơn thanh toán sang dịch vụ kế toán `sync_accounting_logicflow`

**Tags:** #intramart_complete_219d #day134 #logicdesigner_rest_api #sql_task_logicflow #external_webhook_call

---

## Day 135 — Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn tác sạch khi gặp lỗi giữa luồng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 133 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l; Day 134 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 136: Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng (Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có sẵn trong bảng công c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn tác sạch khi gặp lỗi giữa luồng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình chạy định kỳ và kiểm soát giao dịch cho `Logic Flow` `scheduled_tx_logicflow`

**Tags:** #intramart_complete_219d #day135 #logicflow_job_trigger #logic_tx_boundary #codeless_batch_flow

---

## Day 136 — Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có sẵn trong bảng công cụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 133 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l; Day 134 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th; Day 135 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 137: Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo (Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà không đứt gãy ngữ c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có sẵn trong bảng công cụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`
- Sản phẩm đầu ra tự kiểm chứng: Khối tác vụ tùy chỉnh sinh chuỗi đối soát thanh toán `CustomPaymentCodeTask.java`

**Tags:** #intramart_complete_219d #day136 #user_defined_task_im #reusable_logic_block #java_logic_extension

---

## Day 137 — Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà không đứt gãy ngữ cảnh lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 133 (Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh): Tạo luồng tính toán phụ cấp công tác đa bậc theo cấp chức danh và vùng địa lý hoàn toàn bằng sơ đồ l; Day 134 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th; Day 135 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn ; Day 136 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 138: Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật (Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi công thức tính toán.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigne
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà không đứt gãy ngữ cảnh lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình liên kết sự kiện hoàn tất duyệt gọi `Logic Flow` `bis_logic_completion_hook`

**Tags:** #intramart_complete_219d #day137 #bis_action_logicflow #logic_error_boundary #end_to_end_lowcode

---

## Day 138 — Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi công thức tính toán.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 134 (Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API): Xây dựng luồng vừa cập nhật bảng nội bộ vừa đẩy thông tin đơn đã duyệt sang cổng kế toán qua giao th; Day 135 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn ; Day 136 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s; Day 137 (Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo): Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 139: Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng (Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn cho mọi khối gọi HT)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi công thức tính toán.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`
- Sản phẩm đầu ra tự kiểm chứng: Bộ ca kiểm thử biên tự động cho các luồng nghiệp vụ `logicflow_test_fixtures.json`

**Tags:** #intramart_complete_219d #day138 #logicflow_test_cases #mock_rest_response #lowcode_qa_verify

---

## Day 139 — Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn cho mọi khối gọi HTTP bên ngoài.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 135 (Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng): Đặt lịch chạy định kỳ cho luồng tổng hợp dữ liệu không cần viết lớp Java bọc ngoài và cấu hình hoàn ; Day 136 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s; Day 137 (Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo): Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà; Day 138 (Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật): Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi cô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 140: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner` (Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết Plugin Java tùy chỉnh sâ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn cho mọi khối gọi HTTP bên ngoài.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bản tối ưu hóa luồng xử lý lô và bộ quy tắc kiểm định `logicflow_perf_tuning_pack`

**Tags:** #intramart_complete_219d #day139 #logicflow_n_plus_1 #http_task_timeout #flow_version_governance

---

## Day 140 — Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết Plugin Java tùy chỉnh sâu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 136 (Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng): Biến các hàm kiểm tra chữ ký số, tạo mã QR thanh toán hoặc tính thuế phức tạp thành hộp kéo thả có s; Day 137 (Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo): Hoàn tất chu trình khép kín từ màn hình `Forma` → lưu đồ `Workflow` → luồng xử lý `LogicDesigner` mà; Day 138 (Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật): Lưu trữ các bộ dữ liệu kiểm thử biên ngay kèm định nghĩa luồng để xác minh nhanh mỗi khi thay đổi cô; Day 139 (Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng): Thay thế vòng lặp truy vấn từng dòng bằng truy vấn tập hợp và thiết lập ngưỡng thời gian chờ an toàn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa tiêu chí lựa chọn khi nào dùng tổ hợp Low-code (`Forma/BIS/Logic`) và khi nào viết Plugin Java tùy chỉnh sâu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`
- Sản phẩm đầu ra tự kiểm chứng: Ma trận quyết định kiến trúc quy trình phê duyệt `ch04_workflow_lowcode_guide.md`

**Tags:** #intramart_complete_219d #day140 #review #im_logicdesigner #forma_bis_workflow #architecture_matrix

---

## Day 141 — Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh và đính kèm ảnh chụp hóa đơn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 142: Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay (Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi đơn nội địa đi tuyến)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh và đính kèm ảnh chụp hóa đơn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`
- Sản phẩm đầu ra tự kiểm chứng: Bộ biểu mẫu điện tử tạm ứng & quyết toán `cap3_travel_expense_forms`

**Tags:** #intramart_complete_219d #day141 #travel_request_forma #expense_settlement_grid #allowance_policy_2026

---

## Day 142 — Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi đơn nội địa đi tuyến rút gọn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 141 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 143: Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán (Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ số tiền đã tạm ứng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi đơn nội địa đi tuyến rút gọn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`
- Sản phẩm đầu ra tự kiểm chứng: Lưu đồ phê duyệt công tác đa nhánh động `cap3_domestic_overseas_route`

**Tags:** #intramart_complete_219d #day142 #overseas_trip_branch #dynamic_org_approvers #hr_confirm_step

---

## Day 143 — Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ số tiền đã tạm ứng trước đó.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 141 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh; Day 142 (Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay): Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 144: Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API` (Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư thông báo ngày chuyển)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ số tiền đã tạm ứng trước đó.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm soát quỹ và đối trừ tạm ứng `cap3_advance_offset_plugin`

**Tags:** #intramart_complete_219d #day143 #advance_balance_offset #quarterly_budget_lock #reapply_unlock_hook

---

## Day 144 — Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư thông báo ngày chuyển khoản cho nhân viên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 141 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh; Day 142 (Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay): Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi ; Day 143 (Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán): Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 145: Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói (Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của lưu đồ trước khi xuất gói)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư thông báo ngày chuyển khoản cho nhân viên.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`
- Sản phẩm đầu ra tự kiểm chứng: Luồng tự động hạch toán & thông báo thanh toán `cap3_accounting_push_logic`

**Tags:** #intramart_complete_219d #day144 #journal_entry_gen #rest_erp_connector #payout_notify_flow

---

## Day 145 — Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 12: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 | Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của lưu đồ trước khi xuất gói triển khai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 141 (Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026): Xây dựng bảng lưới chi tiết vé máy bay, khách sạn, công tác phí ngày tự tính định mức theo chức danh; Day 142 (Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay): Tự động định tuyến đơn đi nước ngoài qua Giám đốc Khối + Phòng Nhân sự xác nhận bảo hiểm, trong khi ; Day 143 (Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán): Ngăn nộp đơn vượt ngân sách còn lại của quý (trừ trường hợp có cờ duyệt đặc biệt) và tự động cấn trừ; Day 144 (Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`): Kích hoạt tự động ngay khi Kế toán trưởng bấm duyệt cuối để sinh chứng từ chi ngân hàng và gửi thư t
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh không lệch một đồng giữa số tạm ứng, số thực chi và số hoàn ứng trên mọi nhánh rẽ của lưu đồ trước khi xuất gói triển khai.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`
- Sản phẩm đầu ra tự kiểm chứng: Gói ứng dụng Quản lý Công tác phí hoàn chỉnh `cap3_travel_workflow_v1`

**Tags:** #intramart_complete_219d #day145 #six_scenario_matrix #zero_balance_drift #bis_export_bundle

---

# Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP`

## Day 146 — Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái chuẩn của nền tảng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 147: Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn (Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì đổ mã HTML trang đăn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái chuẩn của nền tảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung giao diện mẫu tuân thủ quy chuẩn thiết kế hãng `imui_standard_screen_kit`

**Tags:** #intramart_complete_219d #day146 #imui_design_system #screen_design_v72 #japanese_erp_ux

---

## Day 147 — Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì đổ mã HTML trang đăng nhập vào hộp thoại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 146 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 148: Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng (Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như bảng tính.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt tha
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì đổ mã HTML trang đăng nhập vào hộp thoại.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện gọi Ajax an toàn phiên đăng nhập `im_csjs_ajax_client.js`

**Tags:** #intramart_complete_219d #day147 #csjs_ajax_wrapper #session_expired_json #imui_loading_mask

---

## Day 148 — Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như bảng tính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 146 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c; Day 147 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 149: Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện (Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toàn độ rộng sang nửa đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như bảng tính.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình lưới kế hoạch cung ứng sửa nhanh tại chỗ `imui_frozen_grid_screen`

**Tags:** #intramart_complete_219d #day148 #imui_list_table #frozen_columns_grid #inline_row_editing

---

## Day 149 — Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toàn độ rộng sang nửa độ rộng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 146 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c; Day 147 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì ; Day 148 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 150: Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi (Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích khi nâng cấp phiên bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toàn độ rộng sang nửa độ rộng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tiện ích chuẩn hóa bộ gõ Nhật–Việt phía trình duyệt `ime_zenkaku_normalizer.js`

**Tags:** #intramart_complete_219d #day149 #japanese_ime_events #zenkaku_hankaku #furigana_katakana

---

## Day 150 — Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích khi nâng cấp phiên bản nền tảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 146 (Quy Chuẩn Thiết Kế Màn Hình Doanh Nghiệp Nhật (`画面デザインガイドライン` `Ver.7.2` ↔ Hệ Thống Thẻ `imui` & Bảng Màu Chủ Đề Trên `iAP`)): Áp dụng đúng bố cục vùng tìm kiếm, thanh nút tác vụ cố định, nhãn bắt buộc và thông báo trạng thái c; Day 147 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì ; Day 148 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b; Day 149 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 151: Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2` (Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàng không cần rời tay )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích khi nâng cấp phiên bản nền tảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`
- Sản phẩm đầu ra tự kiểm chứng: Gói chủ đề giao diện thương hiệu doanh nghiệp `corporate_imui_theme.css`

**Tags:** #intramart_complete_219d #day150 #im_stylesheet_spec #custom_brand_theme #print_media_css

---

## Day 151 — Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàng không cần rời tay khỏi phím.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 147 (Lập Trình `Client-Side JS (CSJS)` Gọi Dịch Vụ Bất Đồng Bộ: Đính Kèm Tự Động Mã Chống `CSRF`, Khóa Màn Hình Chờ & Xử Lý Lỗi Phiên Hết Hạn): Viết lớp bọc gọi Ajax chuẩn phát hiện ngay khi phiên đăng nhập hết hạn để chuyển hướng mượt thay vì ; Day 148 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b; Day 149 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà; Day 150 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 152: Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền (Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo mật và đa ngôn ngữ c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàng không cần rời tay khỏi phím.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`
- Sản phẩm đầu ra tự kiểm chứng: Màn hình nhập chứng từ điều khiển hoàn toàn bằng bàn phím `keyboard_first_voucher_ui`

**Tags:** #intramart_complete_219d #day151 #imui_tree_picker #master_lookup_modal #keyboard_tab_order

---

## Day 152 — Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo mật và đa ngôn ngữ của intra-mart.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 148 (Xây Dựng Lưới Dữ Liệu Tốc Độ Cao Với `imuiListTable` / `jqGrid`: Sắp Xếp Phía Máy Chủ, Cố Định Cột Đầu (`Frozen Columns`) & Sửa Trực Tiếp Trên Dòng): Hiển thị mượt bảng kế hoạch vật tư 50 cột có thanh cuộn ngang ổn định và phím tắt nhảy ô nhanh như b; Day 149 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà; Day 150 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k; Day 151 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 153: Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn (Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham chiếu chéo hoặc rò )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo mật và đa ngôn ngữ của intra-mart.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun bảng phân bổ nguồn lực kéo thả viết bằng `Vue 3` trên `iAP` `iap_vue_resource_board`

**Tags:** #intramart_complete_219d #day152 #vue3_on_iap #spa_island_intramart #typescript_csjs_build

---

## Day 153 — Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham chiếu chéo hoặc rò rỉ bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 149 (Xử Lý Đặc Thù Nhập Liệu Tiếng Nhật: Sự Kiện Gõ Tổ Hợp `IME` (`compositionend`), Chuyển Đổi `Zenkaku` ↔ `Hankaku` & Kiểm Tra Katakana / Mã Bưu Điện): Tránh lỗi kích hoạt tìm kiếm sớm khi người dùng đang gõ dở chữ Kanji và tự động chuẩn hóa chữ số toà; Day 150 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k; Day 151 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn; Day 152 (Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền): Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 154: Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt (Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt động trơn tru dưới )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham chiếu chéo hoặc rò rỉ bộ nhớ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều phối thông điệp xuyên đa khung `iframe` an toàn `im_iframe_bus_bridge.js`

**Tags:** #intramart_complete_219d #day153 #nested_iframe_dom #safe_postmessage_im #workflow_modal_frame

---

## Day 154 — Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt động trơn tru dưới tiêu chuẩn bảo mật ngân hàng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 150 (Tùy Biến Bảng Kiểu Giao Diện (`画面デザインスタイルシート仕様書` & `iAP Theme`): Đồng Bộ Màu Thương Hiệu Tập Đoàn Không Ghi Đè Hỏng Lớp Cốt Lõi): Tạo gói giao diện thương hiệu riêng có độ tương phản cao, hỗ trợ in ấn gọn gàng mà vẫn tương thích k; Day 151 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn; Day 152 (Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền): Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo ; Day 153 (Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn): Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 155: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP (Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp Nhật Bản.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt động trơn tru dưới tiêu chuẩn bảo mật ngân hàng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ rà soát & bộ mẫu giao diện sạch lỗi `CSP` `im_csp_clean_ui_pack`

**Tags:** #intramart_complete_219d #day154 #intramart_csp_nonce #inline_script_removal #iframe_memory_cleanup

---

## Day 155 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 13: Thiết Kế Giao Diện Chuẩn Nhật (`UI Guidelines` / `IM-UI` / `CSJS`), Xử Lý DOM Đa Tầng `iframe` & Chính Sách `CSP` | Unit: Quy chuẩn 画面デザインガイドライン (Ver.7.2) vs Thư viện IM-UI / Vue (iAP), Lập trình CSJS Ajax JSON, Lưới jqGrid/ListTable & Bộ gõ tiếng Nhật IME | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 151 (Tích Hợp Cây Phân Cấp `imuiTree`, Hộp Thoại Tra Cứu Danh Mục Đa Chọn & Điều Hướng Toàn Màn Hình Bằng Phím Tắt `Enter / Tab / F2`): Tăng tốc độ nhập chứng từ cho kế toán viên bằng luồng bàn phím liền mạch mở hộp tra cứu mã khách hàn; Day 152 (Tích Hợp Thành Phần Giao Diện Hiện Đại (`Vue 3` / `TypeScript`) Vào Bên Trong Trang `iAP` Qua `REST API` Giữ Nguyên Khung Điều Hướng & Quyền): Nhúng bảng điều khiển tương tác hiện đại vào cổng doanh nghiệp mà vẫn thừa hưởng trọn vẹn phiên bảo ; Day 153 (Giải Phẫu Kiến Trúc Đa Tầng `iframe` Trong Cổng `Portal` & Hộp Thoại `IM-Workflow`: Giao Tiếp Xuyên Khung An Toàn Qua `postMessage` Có Kiểm Tra Nguồn): Truyền kết quả chọn danh mục từ hộp thoại con tầng thứ 3 về màn hình đơn cha mà không vướng lỗi tham; Day 154 (Tuân Thủ Chính Sách `Content-Security-Policy (CSP)` Nghiêm Ngặt & Gỡ Bẫy Mất Trạng Thái Khi Đóng/Mở Lại Khung `iframe` Hộp Thoại Ký Duyệt): Loại bỏ toàn bộ đoạn mã `eval` hoặc sự kiện viết thẳng trong thẻ HTML (`onclick=`) để giao diện hoạt
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Giao Diện `IM-UI`, Lưới `ListTable`, Bộ Gõ `IME`, Đa Tầng `iframe` & Tương Thích CSP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp bộ quy chuẩn xây dựng tầng giao diện người dùng mượt mà, chuẩn phong cách doanh nghiệp Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`
- Sản phẩm đầu ra tự kiểm chứng: Gói thư viện giao diện chuẩn hóa sẵn sàng cho dự án `ch01_im_frontend_core`

**Tags:** #intramart_complete_219d #day155 #review #imui_csjs #nested_iframes #csp_compliance

---

# Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`)

## Day 156 — Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng cuối trang và con dấu điện tử.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 157: Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa (Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji hiếm và dấu tiếng Việ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng cuối trang và con dấu điện tử.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`
- Sản phẩm đầu ra tự kiểm chứng: Bộ phôi chứng từ mua sắm chuẩn Nhật Bản `chohyo_purchase_order_pdf`

**Tags:** #intramart_complete_219d #day156 #im_pdfdesigner #japanese_chohyo_form #page_break_subtotals

---

## Day 157 — Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji hiếm và dấu tiếng Việt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 156 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 158: Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục (Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn trên hệ thống.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Ka
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji hiếm và dấu tiếng Việt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ kết xuất chứng từ PDF đa ngôn ngữ có kiểm tra toàn vẹn `MultilangPdfExportService.java`

**Tags:** #intramart_complete_219d #day157 #cjk_font_embedding #pdf_tamper_seal #jis2004_pdf_render

---

## Day 158 — Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn trên hệ thống.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 156 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c; Day 157 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 159: Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫ (Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dưới 30MB RAM.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn trên hệ thống.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun in gộp phiếu xuất kho kèm mã `QR` định danh `QrBatchPdfMerger.java`

**Tags:** #intramart_complete_219d #day158 #chohyo_qrcode_stamp #batch_pdf_concat #warehouse_slip_pdf

---

## Day 159 — Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dưới 30MB RAM.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 156 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c; Day 157 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h; Day 158 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 160: Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức (Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không làm hỏng định dạng gố)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tố
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dưới 30MB RAM.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ xuất sổ cái kế toán tốc độ cao bằng `SXSSFWorkbook` `StreamingExcelExporter.java`

**Tags:** #intramart_complete_219d #day159 #apache_poi_sxssf #low_memory_xlsx #currency_cell_styles

---

## Day 160 — Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không làm hỏng định dạng gốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 156 (Thiết Kế Biểu Mẫu Chứng Từ Chuẩn Nhật (`帳票` `Chohyo`) Với `IM-PDFDesigner`: Lưới Ô Kẻ Sẵn, Ngắt Trang Tự Động Khi Dài Dòng & Ô Đóng Dấu `Hanko`): Xây dựng phôi Đơn đặt hàng (`注文書`) và Giấy đề nghị thanh toán có đầu trang lặp lại, dòng tổng cộng c; Day 157 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h; Day 158 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr; Day 159 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 161: Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô (Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa và nạp lại trong một)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không làm hỏng định dạng gốc.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun trộn dữ liệu vào mẫu báo cáo quản trị `TemplateWorkbookFiller.java`

**Tags:** #intramart_complete_219d #day160 #poi_template_fill #formula_recalculation #print_area_preserve

---

## Day 161 — Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa và nạp lại trong một lần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 157 (Nhúng Phông Chữ Tiếng Nhật – Tiếng Việt (`IPAex` / `Noto Sans CJK`) Hỗ Trợ `JIS2004` Vào Tệp `PDF` & Đóng Dấu Bảo Vệ Chống Chỉnh Sửa): Đảm bảo tệp PDF mở trên mọi máy tính hoặc máy in văn phòng đều hiển thị nguyên vẹn tên người Kanji h; Day 158 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr; Day 159 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ; Day 160 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 162: Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module` (Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệp CSV giữa hệ thống )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa và nạp lại trong một lần.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm tra và chú thích lỗi tệp nhập liệu `ExcelImportRowValidator.java`

**Tags:** #intramart_complete_219d #day161 #excel_import_validation #cell_error_annotation #bulk_upload_feedback

---

## Day 162 — Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệp CSV giữa hệ thống Nhật.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 158 (Sinh Mã `QR Code / Barcode` Tra Cứu Hồ Sơ Trên Phiếu Giao Hàng `PDF` & Gộp Hàng Loạt Nhiều Chứng Từ Thành Một Tệp In Liên Tục): Gắn mã vạch định danh lô hàng ngay góc phiếu xuất kho để bộ phận kho quét đối chiếu nhanh với đơn tr; Day 159 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ; Day 160 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l; Day 161 (Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô): Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 163: Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang (Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải tệp ngay khi hoàn tất)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệp CSV giữa hệ thống Nhật.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chuyển đổi mã hóa CSV chống lỗi sóng ký tự `ms932_utf8bom_csv_codec.java`

**Tags:** #intramart_complete_219d #day162 #ms932_wave_dash_fix #utf8_bom_excel #im_graph_module

---

## Day 163 — Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải tệp ngay khi hoàn tất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 159 (Kết Xuất Sổ Kê `Excel` (`.xlsx`) Hàng Trăm Nghìn Dòng Không Tràn Bộ Nhớ `Heap` Bằng `Apache POI SXSSF` Kèm Định Dạng Tiền Tệ ¥ / ₫): Sử dụng cửa sổ ghi luồng 200 dòng trong bộ nhớ để xuất báo cáo chi tiết cả năm tài chính chỉ tốn dướ; Day 160 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l; Day 161 (Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô): Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa ; Day 162 (Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`): Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 164: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn (Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nhật Bản.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải tệp ngay khi hoàn tất.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ xếp hàng kết xuất chứng từ lô lớn `AsyncReportCenterService.java`

**Tags:** #intramart_complete_219d #day163 #async_report_queue #http_timeout_avoidance #batch_pdf_archive

---

## Day 164 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 14: Kết Xuất Chứng Từ Chuẩn Nhật `PDF` / `Excel` / `Biểu Đồ` (`IM-PDFDesigner`, `Apache POI`, `Graph Module` & `Shift-JIS / UTF-8`) | Unit: Thiết kế phôi chứng từ với IM-PDFDesigner / Jasper, Nhúng font IPAex/Noto Kanji JIS2004, Xuất Excel lớn bằng Apache POI SXSSF & Module biểu đồ | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nhật Bản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 160 (Điền Dữ Liệu Vào Khuôn Mẫu `Excel` Có Sẵn Của Phòng Kế Toán: Giữ Nguyên Biểu Đồ, Vùng In `Print Area`, Ô Gộp & Kích Hoạt Tính Lại Công Thức): Đổ số liệu thực tế từ cơ sở dữ liệu vào đúng các vùng đặt tên trên tệp mẫu của khách hàng mà không l; Day 161 (Xây Dựng Đường Ống Nhập Liệu Hàng Loạt Từ Tệp `Excel` Người Dùng Tải Lên: Kiểm Tra Cột Bắt Buộc, Kiểu Số/Ngày & Xuất Tệp Báo Lỗi Tô Đỏ Từng Ô): Trả về ngay bản sao tệp Excel có ghi chú lỗi cụ thể cạnh từng dòng không hợp lệ giúp người dùng sửa ; Day 162 (Xuất/Nhập Tệp `CSV` Tương Thích Kép (`Windows-31J / MS932` Cho Phần Mềm Kế Toán Nhật & `UTF-8 BOM` Cho Excel Quốc Tế) Kèm `Graph Module`): Xử lý chính xác ký tự gạch ngang sóng (`～` `U+301C` vs `U+FF5E`) hay gây lỗi kinh điển khi truyền tệ; Day 163 (Kiến Trúc Kết Xuất Báo Cáo Nặng Bất Đồng Bộ Qua `JobScheduler` + `PublicStorage`: Chống Đứt Kết Nối `HTTP Timeout` Khi Xuất Hàng Nghìn Trang): Chuyển yêu cầu xuất báo cáo lớn sang hàng đợi nền, hiển thị tiến độ phần trăm và gửi thông báo tải t
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Biểu Mẫu `Chohyo PDF`, `POI SXSSF`, Xử Lý Ký Tự `MS932 / JIS2004` & Hàng Đợi Báo Cáo Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn bộ giải pháp xuất bản báo cáo và chứng từ đạt độ chính xác tuyệt đối của dự án Nhật Bản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện xuất chứng từ PDF/Excel/CSV chuẩn doanh nghiệp `ch02_chohyo_export_suite`

**Tags:** #intramart_complete_219d #day164 #review #im_pdfdesigner #apache_poi_sxssf #ms932_encoding

---

# Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4

## Day 165 — Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của intra-mart không cần nhập lại mật khẩu.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 166: Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ (Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết thúc an toàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của intra-mart không cần nhập lại mật khẩu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình liên kết định danh `OIDC/SAML` chạy thử với `Keycloak` Docker `iap_sso_keycloak_lab`

**Tags:** #intramart_complete_219d #day165 #iap_saml2_sso #oidc_entra_keycloak #auto_login_plugin

---

## Day 166 — Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết thúc an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 165 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 167: Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa (Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart cũng bị vô hiệu hóa đ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết thúc an toàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lọc đồng bộ đăng xuất và chuyển tiếp thẻ xác thực `SloTokenRelayFilter.java`

**Tags:** #intramart_complete_219d #day166 #single_logout_slo #oauth2_token_relay #federated_session_im

---

## Day 167 — Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart cũng bị vô hiệu hóa đồng bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 165 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của; Day 166 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 168: Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát (Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh toán về hiển thị trên)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart cũng bị vô hiệu hóa đồng bộ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`
- Sản phẩm đầu ra tự kiểm chứng: Tác vụ đồng bộ danh bạ `LDAP` sang `Common Master` `LdapCommonMasterSyncJob.java`

**Tags:** #intramart_complete_219d #day167 #ldap_ad_sync #account_disable_sync #identity_lifecycle_im

---

## Day 168 — Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh toán về hiển thị trên hồ sơ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 165 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của; Day 166 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t; Day 167 (Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa): Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 169: Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork` (Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực mở thẳng màn hình du)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh toán về hiển thị trên hồ sơ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tích hợp hai chiều ERP có cơ chế thử lại an toàn `ErpBidirectionalConnector.java`

**Tags:** #intramart_complete_219d #day168 #erp_sap_integration #idempotency_key_rest #status_callback_webhook

---

## Day 169 — Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực mở thẳng màn hình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 165 (Tích Hợp Đăng Nhập Một Lần `SSO` Chuẩn `SAML 2.0` & `OpenID Connect (OIDC)` Giữa `iAP` Với Microsoft Entra ID / Keycloak Cục Bộ): Cấu hình ánh xạ định danh người dùng từ nhà cung cấp danh tính trung tâm sang tài khoản `Tenant` của; Day 166 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t; Day 167 (Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa): Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart c; Day 168 (Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát): Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 170: Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`) (Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản trị viên bấm gửi lại các bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực mở thẳng màn hình duyệt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`
- Sản phẩm đầu ra tự kiểm chứng: Dịch vụ gửi thông báo `Teams/Chatwork` & cổng nhận `Webhook` có chữ ký `ChatopsWebhookService.java`

**Tags:** #intramart_complete_219d #day169 #hmac_webhook_verify #teams_chatwork_notify #enterprise_chatops

---

## Day 170 — Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Cấu hình SSO SAML 2.0 / OpenID Connect (Entra ID / Keycloak), Plugin xác thực tùy chỉnh, Đồng bộ dữ liệu ERP (SAP / REST / MQ) & Xử lý lỗi tích hợp | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản trị viên bấm gửi lại các bản tin lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 166 (Xử Lý Đăng Xuất Đồng Bộ (`Single Logout — SLO`) & Chuyển Tiếp Mã Xác Thực `OAuth2 Bearer Token` Khi Gọi Sang Các Vi Dịch Vụ Nội Bộ): Đảm bảo khi người dùng bấm thoát trên cổng chính thì phiên làm việc ở mọi phân hệ vệ tinh cũng kết t; Day 167 (Đồng Bộ Tự Động Danh Bạ Nhân Sự Từ `Active Directory / LDAP` Vào `Application Common Master` Kèm Kiểm Soát Tài Khoản Khóa): Đảm bảo ngay khi bộ phận IT thu hồi tài khoản miền trên AD thì quyền đăng nhập vào cổng intra-mart c; Day 168 (Thiết Kế Cầu Nối Liên Thông Hai Chiều Giữa `intra-mart` Và Hệ Thống `ERP` (`SAP` / Kế Toán): Khóa Chống Gửi Trùng `Idempotency Key` & Đối Soát): Đẩy đơn mua hàng đã duyệt sang ERP tạo chứng từ chính thức và nhận ngược trạng thái nhập kho/thanh t; Day 169 (Xác Thực Chữ Ký `HMAC-SHA256` Cho `Webhook` Nhận Về & Đẩy Thẻ Thông Báo Phê Duyệt Tương Tác Sang `Microsoft Teams / Slack / Chatwork`): Giúp lãnh đạo nhận thông báo có đơn khẩn ngay trên ứng dụng trò chuyện nội bộ kèm liên kết xác thực 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Tích Hợp Hệ Thống Ngoài: Treo Luồng Web Khi Đích `ERP` Bảo Trì, Lệch Múi Giờ Chuỗi `ISO-8601` & Quản Lý Hàng Đợi Thư Chết (`DLQ`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng ngắt mạch tạm thời khi hệ thống đối tác ngưng phản hồi và cung cấp màn hình cho quản trị viên bấm gửi lại các bản tin lỗi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều khiển giám sát & phát lại bản tin tích hợp lỗi `IntegrationDlqConsole`

**Tags:** #intramart_complete_219d #day170 #circuit_breaker_im #dead_letter_replay #timezone_iso8601_fix

---

## Day 171 — Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe` động mà không dùng lệnh ngủ cứng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 172: Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật (Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt và tự điền vào tệp bi)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `if
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe` động mà không dùng lệnh ngủ cứng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung Page Object điều khiển đa khung `iframe` `im_playwright_frame_pom.ts`

**Tags:** #intramart_complete_219d #day171 #playwright_framelocator #intramart_e2e_pom #stable_grid_wait

---

## Day 172 — Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt và tự điền vào tệp biên bản nghiệm thu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 171 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 173: Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp (Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì phải mở mắt kiểm tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước du
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt và tự điền vào tệp biên bản nghiệm thu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ chạy kiểm thử đa vai trò & sinh báo cáo bằng chứng `im_evidence_generator.ts`

**Tags:** #intramart_complete_219d #day172 #multi_role_storagestate #japanese_test_evidence #automated_uat_pack

---

## Day 173 — Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì phải mở mắt kiểm tra thủ công từng trang.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 171 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`; Day 172 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 174: Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy (Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy song song nhiều luồ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động th
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì phải mở mắt kiểm tra thủ công từng trang.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kiểm chứng tự động nội dung PDF/Excel tải xuống `playwright_chohyo_verifier.ts`

**Tags:** #intramart_complete_219d #day173 #pdf_layout_assertion #visual_diff_snapshot #download_stream_test

---

## Day 174 — Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy song song nhiều luồng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 171 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`; Day 172 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v; Day 173 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 175: Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright` (Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo chất lượng tự động.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy song song nhiều luồng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`
- Sản phẩm đầu ra tự kiểm chứng: Bộ quy tắc khử lỗi chập chờn và cô lập dữ liệu kiểm thử `playwright_zero_flake_harness.ts`

**Tags:** #intramart_complete_219d #day174 #flaky_test_elimination #parallel_seed_isolation #network_idle_sync

---

## Day 175 — Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo chất lượng tự động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 171 (Viết Kịch Bản Kiểm Thử Tự Động `Playwright` Cho `intra-mart`: Định Vị Chuẩn Xác Phần Tử Xuyên Nhiều Tầng `frameLocator` & Chờ Bảng `jqGrid` Ổn Định): Xử lý mượt các hộp thoại chọn tổ chức và cửa sổ xác nhận ký duyệt mở lồng trong nhiều khung `iframe`; Day 172 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v; Day 173 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì; Day 174 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 176: Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO` (Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và lưới cố định cột.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo chất lượng tự động.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`
- Sản phẩm đầu ra tự kiểm chứng: Danh mục kiểm định tích hợp & chất lượng giao diện `ch03_integration_qa_gate.md`

**Tags:** #intramart_complete_219d #day175 #review #sso_saml_oidc #erp_connector #playwright_e2e

---

## Day 176 — Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và lưới cố định cột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 172 (Tự Động Hóa Kiểm Thử Đa Vai Trò (Người Nộp → Trưởng Phòng → Giám Đốc) & Tự Xuất Tệp Bằng Chứng Kiểm Thử (`Test Evidence`) Chuẩn Dự Án Nhật): Chuyển đổi phiên đăng nhập tức thì bằng `storageState`, chụp ảnh toàn màn hình tại từng bước duyệt v; Day 173 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì; Day 174 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy; Day 175 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 177: Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF` (Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết không nghẽn bộ nhớ.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và lưới cố định cột.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ giao diện cổng đơn hàng tích hợp `SSO` `cap4_sso_order_portal`

**Tags:** #intramart_complete_219d #day176 #oidc_portal_login #csp_compliant_imui #delivery_schedule_grid

---

## Day 177 — Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết không nghẽn bộ nhớ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 173 (Kiểm Chứng Tự Động Bố Cục Tệp `Chohyo PDF` / `Excel` Tải Về & So Sánh Ảnh Chụp Giao Diện (`Visual Regression`) Chống Vỡ Khung Khi Nâng Cấp): Đọc trực tiếp nội dung văn bản, tọa độ khung dấu trong tệp PDF xuất ra bằng kịch bản tự động thay vì; Day 174 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy; Day 175 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo; Day 176 (Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`): Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 178: Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ` (Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ đích tạm dừng bảo tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi ti
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết không nghẽn bộ nhớ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun xuất bản chứng từ đặt hàng PDF & sổ kê Excel `cap4_order_chohyo_exporter`

**Tags:** #intramart_complete_219d #day177 #purchase_order_pdf #hanko_stamp_render #sxssf_reconcile_book

---

## Day 178 — Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ đích tạm dừng bảo trì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 174 (Gỡ Bẫy Kiểm Thử Chập Chờn (`Flaky Tests`) Trên `intra-mart`: Đua Thời Gian Khi Hộp Thoại Ký Duyệt Đóng & Dọn Dẹp Dữ Liệu Giữa Các Lượt Chạy): Thiết lập cơ chế chờ phản hồi mạng hoàn tất cùng hạt giống dữ liệu độc lập cho từng ca kiểm thử chạy; Day 175 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo; Day 176 (Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`): Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và ; Day 177 (Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`): Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 179: Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu (Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm tra nội dung văn bản và )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ đích tạm dừng bảo trì.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`
- Sản phẩm đầu ra tự kiểm chứng: Cầu nối đồng bộ ERP chịu lỗi kèm màn hình quản trị `DLQ` `cap4_resilient_erp_bridge`

**Tags:** #intramart_complete_219d #day178 #erp_sync_connector #dlq_retry_screen #idempotent_order_push

---

## Day 179 — Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 15: Tích Hợp Đăng Nhập Một Lần `SSO` (`SAML 2.0` / `OIDC`), Liên Thông `ERP` Ngoài, Kiểm Thử Tự Động `Playwright` & Đồ Án Khóa 4 | Unit: Kiểm thử tự động E2E trên cổng đa iframe bằng Playwright, Giả lập luồng duyệt đa vai trò, Chụp bằng chứng kiểm thử & Đồ án Cuối Khóa 4 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm tra nội dung văn bản và xuất biên bản nghiệm thu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 175 (Ôn Tập Tích Lũy Chương 3 & Toàn Khóa 4: Kiểm Chứng `SSO`, Cầu Nối `ERP`, Xuất Chứng Từ `PDF/Excel` & Kiểm Thử `Playwright`): Hệ thống hóa trọn bộ kỹ năng tích hợp giao diện, báo cáo in ấn, bảo mật đăng nhập một lần và đảm bảo; Day 176 (Capstone Khóa 4 (Ngày 1/4): Dựng Giao Diện Cổng Giao Tiếp Đơn Đặt Hàng Chuẩn `IM-UI` Tương Thích `CSP` & Tích Hợp Đăng Nhập `OIDC SSO`): Xây dựng màn hình tra cứu và xác nhận lịch giao hàng hỗ trợ đầy đủ bộ gõ tiếng Nhật – tiếng Việt và ; Day 177 (Capstone Khóa 4 (Ngày 2/4): Xây Dựng Động Cơ Xuất Đơn Đặt Hàng `PDF` Có Khung Dấu `Hanko` (`JIS2004`) & Sổ Đối Chiếu `Excel SXSSF`): Kết xuất chứng từ đặt hàng song ngữ chuẩn in ấn A4 và xuất bảng kê đối chiếu 50.000 dòng chi tiết kh; Day 178 (Capstone Khóa 4 (Ngày 3/4): Kết Nối Đồng Bộ Đơn Hàng Hai Chiều Với Máy Chủ `ERP` Giả Lập Có Khóa `Idempotency` & Màn Hình Cứu Hộ `DLQ`): Đảm bảo mọi xác nhận giao hàng đều đồng bộ chính xác sang ERP kể cả khi mạng chập chờn hoặc dịch vụ 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 4 (Ngày 4/4): Chiến Dịch Kiểm Thử Đầu-Cuối Bằng `Playwright` Xuyên Đa `iframe`, Kiểm Tra Tệp `PDF/Excel` Xuất Ra & Xuất Hồ Sơ Nghiệm Thu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy tự động trọn vẹn luồng đăng nhập SSO → tạo đơn → duyệt đa cấp → đồng bộ ERP → tải PDF kiểm tra nội dung văn bản và xuất biên bản nghiệm thu.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động và hồ sơ bằng chứng nghiệm thu `cap4_portal_qa_certified_v1`

**Tags:** #intramart_complete_219d #day179 #e2e_pdf_verification #iframe_approval_bot #uat_evidence_bundle

---

# Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải

## Day 180 — Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mục) và tìm thủ phạm giữ tham chiếu gây rò rỉ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 181: Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối (Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở quá nhiều kết nối gây)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm da
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mục) và tìm thủ phạm giữ tham chiếu gây rò rỉ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`
- Sản phẩm đầu ra tự kiểm chứng: Hồ sơ tham số khởi động `JVM` chuẩn sản xuất & kịch bản chụp chẩn đoán `im_jvm_gc_tuning_pack`

**Tags:** #intramart_complete_219d #day180 #jvm_g1gc_tuning #heap_dump_analysis #resin_tomcat_memory

---

## Day 181 — Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở quá nhiều kết nối gây nghẽn khóa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 180 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 182: Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath` (Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy vượt mốc hàng triệu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở quá nhiều kết nối gây nghẽn khóa.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình bể kết nối chuẩn & bộ cảnh báo cạn kiệt kết nối `jdbc_pool_guard_conf.xml`

**Tags:** #intramart_complete_219d #day181 #jdbc_connection_pool #abandoned_conn_trace #pool_sizing_formula

---

## Day 182 — Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy vượt mốc hàng triệu bản ghi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 180 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ; Day 181 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 183: Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung (Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng ghi nhận biến động để )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy vượt mốc hàng triệu bản ghi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`
- Sản phẩm đầu ra tự kiểm chứng: Bộ chỉ mục tối ưu hóa truy vấn phê duyệt & tổ chức `im_hot_tables_indexes.sql`

**Tags:** #intramart_complete_219d #day182 #imw_index_tuning #explain_analyze_im #slow_query_remediation

---

## Day 183 — Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng ghi nhận biến động để xóa bỏ xung đột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 180 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ; Day 181 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q; Day 182 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 184: Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3` (Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sang nút còn lại không)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng ghi nhận biến động để xóa bỏ xung đột.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`
- Sản phẩm đầu ra tự kiểm chứng: Bài thực hành tái hiện và khử hoàn toàn `Deadlock` dưới tải 50 luồng `deadlock_free_budget_service`

**Tags:** #intramart_complete_219d #day183 #database_deadlock_fix #lock_acquisition_order #high_concurrency_im

---

## Day 184 — Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sang nút còn lại không mất tệp đính kèm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 180 (Tinh Chỉnh Bộ Nhớ `JVM` (`Heap`, `Metaspace`, `G1GC`) Cho Máy Chủ Resin / Tomcat Chạy intra-mart & Phân Tích Heap Dump Khi Đầy RAM): Xác định tỷ lệ vùng nhớ hợp lý cho tải hỗn hợp (phiên người dùng + xuất báo cáo + bộ nhớ đệm danh mụ; Day 181 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q; Day 182 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy ; Day 183 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 185: Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout` (Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kết nối mạng chậm.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sang nút còn lại không mất tệp đính kèm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`
- Sản phẩm đầu ra tự kiểm chứng: Sơ đồ & cấu hình cụm 2 nút máy chủ ứng dụng chịu lỗi `im_ha_cluster_compose.yml`

**Tags:** #intramart_complete_219d #day184 #multi_node_cluster_im #shared_public_storage #sticky_session_lb

---

## Day 185 — Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kết nối mạng chậm.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 181 (Cấu Hình Bể Kết Nối `JDBC Connection Pool`: Ngưỡng Tối Đa, Kiểm Tra Sống Còn (`Validation Query`), Bắt Vết Rò Rỉ & Chống Bão Kết Nối): Tính toán công thức kích thước bể kết nối theo số nhân CPU của máy chủ CSDL để tránh tình trạng mở q; Day 182 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy ; Day 183 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh; Day 184 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 186: Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút (Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn cảnh báo sớm trước kh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kết nối mạng chậm.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`
- Sản phẩm đầu ra tự kiểm chứng: Cấu hình máy chủ đảo ngược tối ưu cho cổng `intra-mart` `nginx_intramart_prod.conf`

**Tags:** #intramart_complete_219d #day185 #nginx_reverse_proxy #static_asset_caching #keepalive_timeout_im

---

## Day 186 — Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn cảnh báo sớm trước khi sập dịch vụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 182 (Phân Tích `EXPLAIN ANALYZE` & Thiết Kế Chỉ Mục Phức Hợp Cho Các Truy Vấn Nóng Giờ Cao Điểm Trên Bảng `imw_t_actv_matter` Và `imm_department_ath`): Rút ngắn thời gian mở danh sách việc chờ duyệt từ 4 giây xuống 15ms khi bảng lịch sử hồ sơ tích lũy ; Day 183 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh; Day 184 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa; Day 185 (Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`): Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 187: Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ (Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn cho phép kiểm toán )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn cảnh báo sớm trước khi sập dịch vụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bộ bảng điều khiển giám sát sức khỏe cụm máy chủ `im_grafana_observability_pack`

**Tags:** #intramart_complete_219d #day186 #jmx_prometheus_im #centralized_cluster_logs #proactive_sla_alerts

---

## Day 187 — Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn cho phép kiểm toán tra cứu khi cần.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 183 (Giải Phẫu & Khử Triệt Để Lỗi Khóa Chết (`Database Deadlock`) Khi Nhiều Luồng Duyệt Đơn Đồng Thời Cùng Cập Nhật Bảng Ngân Sách Chung): Đọc đồ thị chờ khóa trên PostgreSQL/Oracle, chuẩn hóa thứ tự `SELECT ... FOR UPDATE` và tách bảng gh; Day 184 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa; Day 185 (Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`): Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kế; Day 186 (Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút): Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 188: Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận (Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản SSJS đang làm nghẽn toàn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn cho phép kiểm toán tra cứu khi cần.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`
- Sản phẩm đầu ra tự kiểm chứng: Tác vụ lưu trữ hồ sơ cũ tuân thủ thời hạn bảo quản chứng từ 2025–2026 `matter_archiver_job`

**Tags:** #intramart_complete_219d #day187 #matter_data_archiving #storage_housekeeping #db_partition_retention

---

## Day 188 — Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Tinh chỉnh JVM Heap/GC cho Resin/Tomcat, Cấu hình JDBC Connection Pool chống cạn kiệt, Tối ưu chỉ mục bảng imw_t_* & Gỡ Deadlock CSDL | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản SSJS đang làm nghẽn toàn bộ bể luồng HTTP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 184 (Kiến Trúc Triển Khai Cụm Nhiều Máy Chủ (`Multi-Node HA Cluster`): Cân Bằng Tải `Sticky Session`, Bộ Đệm Phân Tán & Chia Sẻ `PublicStorage` Qua `NFS/S3`): Đảm bảo khi một nút máy chủ ứng dụng dừng bảo trì thì người dùng và các tác vụ nền tự động chuyển sa; Day 185 (Tối Ưu Tầng Đứng Trước `Nginx / Apache Reverse Proxy`: Nén `Brotli/Gzip`, Đệm Tài Nguyên Tĩnh `IM-UI` & Tinh Chỉnh `Keep-Alive / Proxy Timeout`): Giảm 70% băng thông tải trang ban đầu cho chi nhánh ở xa và bảo vệ tầng máy chủ ứng dụng khỏi các kế; Day 186 (Giám Sát Chủ Động Cụm `intra-mart` Theo Thời Gian Thực Với `JMX Exporter` + `Prometheus / Grafana` & Gom Nhật Ký Tập Trung Đa Nút): Thiết lập bảng đo trực quan theo dõi bộ nhớ Heap, số kết nối JDBC đang bận, hàng đợi Jobnet và bắn c; Day 187 (Chiến Lược Lưu Trữ Lịch Sử & Dọn Dẹp Định Kỳ (`Data Archiving`): Chuyển Hồ Sơ Đã Đóng Quá 5 Năm Sang Phân Vùng Lưu Trữ Giữ CSDL Luôn Nhẹ): Thiết kế quy trình di chuyển cả bản ghi `imw_t_cpl_matter` lẫn thư mục tệp đính kèm tương ứng mà vẫn
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Đứng Hình Máy Chủ (`Server Hang`): Đọc `Thread Dump` (`jstack`) Phát Hiện Luồng Bị Treo Do Gọi Mạng Không `Timeout` Hoặc Vòng Lặp Vô Tận
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thực hành chụp 3 bản ảnh luồng cách nhau 5 giây để chỉ đích danh dòng mã Java hoặc tệp kịch bản SSJS đang làm nghẽn toàn bộ bể luồng HTTP.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ phân tích nhanh ảnh chụp luồng máy chủ `im_threaddump_triage.py`

**Tags:** #intramart_complete_219d #day188 #jstack_thread_dump #hung_thread_detection #socket_timeout_guard

---

## Day 189 — Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi đối với các tệp xuất XML/JSON từ công cụ kéo thả.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 190: Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng (Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống hệt các mô-đun chính )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt tha
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi đối với các tệp xuất XML/JSON từ công cụ kéo thả.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`
- Sản phẩm đầu ra tự kiểm chứng: Khung kho mã nguồn chuẩn doanh nghiệp kèm quy tắc kiểm tra tự động `im_enterprise_git_skeleton`

**Tags:** #intramart_complete_219d #day189 #git_structure_intramart #ebuilder_gitignore #lowcode_xml_diff

---

## Day 190 — Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống hệt các mô-đun chính hãng của NTT Data.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 189 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 191: Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn (Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an toàn lên mọi môi tr)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống hệt các mô-đun chính hãng của NTT Data.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình đóng gói tự động mô-đun `.imm` bằng dòng lệnh `maven_imm_packager`

**Tags:** #intramart_complete_219d #day190 #imm_custom_module #module_xml_descriptor #juggling_assembly

---

## Day 191 — Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an toàn lên mọi môi trường.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 189 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi; Day 190 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 192: Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn (Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng cũ và mới cùng chạy )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an toàn lên mọi môi trường.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung nạp cấu hình ngoài và che giấu thông tin nhạy cảm `im_external_secrets_conf`

**Tags:** #intramart_complete_219d #day191 #externalized_im_config #secret_management_im #immutable_war_artifact

---

## Day 192 — Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng cũ và mới cùng chạy an toàn trong lúc chuyển giao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 189 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi; Day 190 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h; Day 191 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 193: Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6` (Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạm tới môi trường Sta)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng cũ và mới cùng chạy an toàn trong lúc chuyển giao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi kịch bản nâng cấp CSDL tự động có kiểm chứng `im_flyway_schema_pipeline`

**Tags:** #intramart_complete_219d #day192 #flyway_db_migration #expand_contract_ddl #zero_downtime_schema

---

## Day 193 — Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạm tới môi trường Staging.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 189 (Cấu Trúc Kho Mã Nguồn `Git` Chuẩn Cho Dự Án `intra-mart`: Quản Lý Đồng Thời Mã `Java`, Kịch Bản `SSJS`, Định Nghĩa Forma/BIS/Workflow & Tệp SQL): Thiết lập quy ước phân nhánh, tệp `.gitignore` chuẩn cho `eBuilder` và quy trình bình duyệt thay đổi; Day 190 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h; Day 191 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an; Day 192 (Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn): Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 194: Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá (Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm nóng máy chủ (`Warm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạm tới môi trường Staging.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống kiểm định & đóng gói tự động kèm kịch bản chịu tải `im_cicd_k6_pipeline.yml`

**Tags:** #intramart_complete_219d #day193 #intramart_cicd #k6_workflow_benchmark #automated_release_gate

---

## Day 194 — Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm nóng máy chủ (`Warm-up`) sau triển khai.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 190 (Đóng Gói Mô-đun Mở Rộng Riêng (`.imm` — `intra-mart Module`) Bằng `eBuilder` & `Maven`: Khai Báo Phụ Thuộc module.xml Và Phiên Bản Hóa Rõ Ràng): Biên dịch các phân hệ nghiệp vụ thành tệp `.imm` chuẩn để lắp ghép sạch sẽ vào `im-Juggling` giống h; Day 191 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an; Day 192 (Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn): Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng ; Day 193 (Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`): Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 195: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải (Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-mart cấp tập đoàn.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi độn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm nóng máy chủ (`Warm-up`) sau triển khai.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ kiểm toán xung đột thư viện trong gói `.war` `war_jar_conflict_scanner.py`

**Tags:** #intramart_complete_219d #day194 #jar_hell_scanner #jsp_cache_cleanup #warmup_healthcheck

---

## Day 195 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 16: Tối Ưu Hiệu Năng Sản Xuất (`JVM` / `Connection Pool` / `Deadlock`), Đóng Gói Mô-đun `eBuilder / .imm` & Triển Khai Cụm Cao Tải | Unit: Quản lý mã nguồn Git cho dự án intra-mart, Đóng gói mô-đun người dùng (.imm) bằng eBuilder / Maven, Tách cấu hình môi trường & Đường ống CI/CD | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-mart cấp tập đoàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 191 (Tách Biệt Cấu Hình Theo Môi Trường (`Dev` / `Staging` / `Production`) & Bảo Vệ Mật Khẩu CSDL / Khóa API Không Bao Giờ Nằm Trong Mã Nguồn): Sử dụng biến môi trường và hồ sơ cấu hình ngoài để cùng một tệp `.war` duy nhất có thể triển khai an; Day 192 (Quản Lý Tiến Hóa Lược Đồ Bảng Nghiệp Vụ Tự Động Với `Flyway` / `Liquibase`: Nâng Cấp Bảng Không Mất Dữ Liệu & Tương Thích Triển Khai Không Gián Đoạn): Áp dụng mẫu mở rộng – thu hẹp (`Expand / Contract`) khi đổi tên hoặc tách cột để phiên bản ứng dụng ; Day 193 (Xây Dựng Đường Ống `CI/CD` Tự Động Hóa: Kiểm Tra Tĩnh, Biên Dịch `.imm/.war`, Dựng Container Thử Nghiệm, Chạy `Playwright` & Đo Tải `Grafana k6`): Tự động chặn đứng mọi bản cập nhật làm giảm tốc độ duyệt đơn hoặc gây lỗi hồi quy ngay trước khi chạ; Day 194 (Gỡ Bẫy Đóng Gói & Triển Khai: Xung Đột Thư Viện `JAR` Giữa Các Mô-đun `.imm`, Quên Xóa Bộ Đệm Biên Dịch `JSP/SSJS` & Lỗi Thứ Tự Nạp Bản Vá): Thiết lập công cụ quét trùng lớp Java trong tệp `.war` trước khi phát hành và kịch bản khởi động làm
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tối Ưu `JVM/JDBC/Deadlock`, Cụm `HA`, Đóng Gói `.imm` & Đường Ống `CI/CD` Chịu Tải
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn vẹn năng lực vận hành hiệu năng cao và tự động hóa phát hành cho nền tảng intra-mart cấp tập đoàn.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`
- Sản phẩm đầu ra tự kiểm chứng: Bộ tiêu chuẩn vận hành và phát hành sản xuất `ch01_production_ops_handbook.md`

**Tags:** #intramart_complete_219d #day195 #review #jvm_deadlock_tuning #imm_packaging #cicd_ha_cluster

---

# Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026`

## Day 196 — Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương thích ngay và phần phải chuyển đổi.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 197: Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế (Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phân hệ 7.2 chưa kịp ch)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương thích ngay và phần phải chuyển đổi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ quét kiểm kê mã nguồn & API cũ `v72_migration_assessor.py`

**Tags:** #intramart_complete_219d #day196 #v72_code_inventory #deprecated_api_scan #migration_effort_sizing

---

## Day 197 — Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: worked_example (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phân hệ 7.2 chưa kịp chuyển đổi trong giai đoạn quá độ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 196 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 198: Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền (Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp số lượng quyền trên )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt cá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phân hệ 7.2 chưa kịp chuyển đổi trong giai đoạn quá độ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế kiến trúc đồng vận hành hai thế hệ `v72_iap_coexistence_arch.md`

**Tags:** #intramart_complete_219d #day197 #phased_migration_im #sso_bridge_v72_iap #cutover_risk_matrix

---

## Day 198 — Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp số lượng quyền trên từng tài khoản.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 196 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương; Day 197 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 199: Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng (Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi tới bước 3/5 tiếp tụ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp số lượng quyền trên từng tài khoản.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản chuyển đổi và đối soát dữ liệu gốc 7.2 → iAP `master_security_migrator.py`

**Tags:** #intramart_complete_219d #day198 #master_v72_to_iap #security_acl_migration #row_count_checksum

---

## Day 199 — Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi tới bước 3/5 tiếp tục duyệt mượt trên iAP mới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 196 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương; Day 197 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ; Day 198 (Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền): Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 200: Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP (Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên bản ứng dụng với đổi )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi tới bước 3/5 tiếp tục duyệt mượt trên iAP mới.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống chuyển đổi hồ sơ duyệt dở dang và lịch sử `workflow_matter_migrator.sql`

**Tags:** #intramart_complete_219d #day199 #inflight_matter_mig #completed_matter_etl #storage_attachment_move

---

## Day 200 — Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên bản ứng dụng với đổi hệ quản trị CSDL.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 196 (Kiểm Kê Định Lượng Hệ Thống `Ver.7.2` Trước Di Trú: Viết Công Cụ Quét Tự Động Đếm Trang `JSSP`, Lớp `SAStruts/Struts`, API Đã Bỏ (`Deprecated`) & Bảng Tùy Chỉnh): Thay thế việc ước lượng cảm tính bằng báo cáo phân tích tự động chỉ rõ tỷ lệ phần trăm mã chạy tương; Day 197 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ; Day 198 (Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền): Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp ; Day 199 (Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng): Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 201: Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform` (Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm thử đối chiếu kết quả th)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên bản ứng dụng với đổi hệ quản trị CSDL.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công cụ kiểm tra độ dài cột đa byte & đồng bộ `Sequence` `db_engine_mig_validator.py`

**Tags:** #intramart_complete_219d #day200 #sequence_sync_migration #oracle_to_postgres_im #multibyte_column_check

---

## Day 201 — Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Kiểm kê tự động tài sản mã nguồn Ver.7.2, Phân loại giữ lại / viết lại / chuyển Low-code, Di trú Common Master, Access Security & Hồ sơ IM-Workflow | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm thử đối chiếu kết quả thực thi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 197 (Lựa Chọn Chiến Lược Nâng Cấp (`Big Bang Cutover` Cuối Tuần Dài vs `Phased Coexistence` Qua `SSO` + Đồng Bộ `Common Master`): Phân Tích Rủi Ro Thực Tế): Thiết kế kiến trúc cầu nối cho phép người dùng đăng nhập một lần trên iAP mới mà vẫn mở mượt các phâ; Day 198 (Di Trú Dữ Liệu `Application Common Master` & `Access Security` Từ `Ver.7.2` Sang `iAP`: Ánh Xạ Bảng Thế Hệ Thời Gian, Mật Khẩu Băm & Cây Phân Quyền): Xây dựng đường ống chuyển đổi giữ nguyên toàn bộ lịch sử công tác nhiều năm trước và đối chiếu khớp ; Day 199 (Bài Toán Khó Nhất Khi Nâng Cấp: Xử Lý Hồ Sơ `IM-Workflow` Đang Chờ Duyệt Dở Dang (`In-Flight Active Matters`) & Di Trú Lịch Sử Đơn Đã Đóng): Áp dụng chiến lược đóng băng ngắn hạn kết hợp công cụ ánh xạ trạng thái nút để các tờ trình đang đi ; Day 200 (Di Trú Tầng Cơ Sở Dữ Liệu Nâng Cao: Chuẩn Hóa Bảng Mã `JIS2004 / UTF-8`, Đồng Bộ Bộ Đếm `Sequence` & Chuyển Đổi `Oracle` ↔ `PostgreSQL` Khi Lên iAP): Đảm bảo không xảy ra đụng khóa tự tăng hoặc cắt cụt chuỗi ký tự đa byte khi kết hợp nâng cấp phiên b
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyển Đổi Các `Workflow Plugin` Tùy Chỉnh & Tác Vụ Ngầm `Batch / Jobnet` Từ API `Ver.7.2` Sang Chuẩn Giao Diện Mới Của `iAP Accel Platform`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ánh xạ trọn vẹn các lớp xử lý sự kiện nút duyệt và lịch chạy đêm sang gói giao diện mới có kiểm thử đối chiếu kết quả thực thi.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mẫu chuyển đổi `ActionProcess` & `JobScheduler` sang `iAP` `plugin_job_iap_port_pack`

**Tags:** #intramart_complete_219d #day201 #wf_plugin_v72_to_iap #batch_job_porting #api_signature_mapping

---

## Day 202 — Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JSSP nhanh chóng không đổi hành vi nghiệp vụ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 203: Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới (Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn khả năng mở xem lại )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm tra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JSSP nhanh chóng không đổi hành vi nghiệp vụ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`
- Sản phẩm đầu ra tự kiểm chứng: Công cụ hỗ trợ nâng cấp cú pháp & API kịch bản `jssp_v72_to_iap_upgrader.py`

**Tags:** #intramart_complete_219d #day202 #jssp_api_migration #compatibility_adapter #automated_script_refactor

---

## Day 203 — Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn khả năng mở xem lại mọi chứng từ 5 năm trước.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 202 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 204: Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra (Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP trên cùng tập dữ liệ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn khả năng mở xem lại mọi chứng từ 5 năm trước.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`
- Sản phẩm đầu ra tự kiểm chứng: Quy trình & kịch bản ánh xạ dữ liệu biểu mẫu `formatcreator_to_forma_etl`

**Tags:** #intramart_complete_219d #day203 #formatcreator_migration #historical_form_view #forma_table_mapping

---

## Day 204 — Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP trên cùng tập dữ liệu kiểm thử.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 202 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS; Day 203 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 205: Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP` (Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP Staging và ký biên bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP trên cùng tập dữ liệu kiểm thử.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ khung kiểm thử đối chiếu song song hai phiên bản `shadow_diff_verifier.java`

**Tags:** #intramart_complete_219d #day204 #sastruts_modernization #sql_asset_reuse #shadow_response_diff

---

## Day 205 — Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP Staging và ký biên bản nghiệm thu từng mảng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 202 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS; Day 203 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn ; Day 204 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 206: Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage` (Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh năng lực ứng phó sự)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP Staging và ký biên bản nghiệm thu từng mảng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kịch bản nghiệm thu song song & hướng dẫn chuyển đổi nhanh `parallel_uat_signoff_kit.md`

**Tags:** #intramart_complete_219d #day205 #parallel_run_uat #user_transition_guide #department_signoff

---

## Day 206 — Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh năng lực ứng phó sự cố.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 202 (Nâng Cấp Mã `Script Development Model` Từ `Ver.7.2` Lên `iAP`: Thay Thế Các Hàm Cũ (`DatabaseManager` Cũ, Thẻ Giao Diện Cũ) Bằng Lớp Tương Thích & Tự Động Sửa): Dùng bộ quy tắc biến đổi mã bán tự động kết hợp lớp bọc tương thích để chuyển đổi hàng trăm trang JS; Day 203 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn ; Day 204 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP ; Day 205 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 207: Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`) (Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai toàn công ty làm việc)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh năng lực ứng phó sự cố.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`
- Sản phẩm đầu ra tự kiểm chứng: Biên bản & kịch bản tự động khôi phục thảm họa `iap_dr_restore_drill.sh`

**Tags:** #intramart_complete_219d #day206 #disaster_recovery_im #rpo_rto_verification #full_cluster_restore

---

## Day 207 — Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai toàn công ty làm việc bình thường 100%.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 203 (Chuyển Đổi Biểu Mẫu Từ `FormatCreator` (`Ver.7.2`) Sang `IM-FormaDesigner` + `IM-BIS` (iAP) & Ánh Xạ Dữ Liệu Các Đơn Cũ Sang Bảng Biểu Mẫu Mới): Tái cấu trúc các màn hình đơn điện tử cũ sang chuẩn Responsive hiện đại trên iAP đồng thời bảo toàn ; Day 204 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP ; Day 205 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S; Day 206 (Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`): Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 208: Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên (Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hình xem hồ sơ tương ứ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai toàn công ty làm việc bình thường 100%.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản điều hành đêm Cutover & bộ truy vấn đối soát tức thì `iap_cutover_rehearsal_kit`

**Tags:** #intramart_complete_219d #day207 #cutover_minute_plan #go_nogo_criteria #safe_rollback_drill

---

## Day 208 — Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hình xem hồ sơ tương ứng trên iAP.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 204 (Hiện Đại Hóa Mô-đun `JavaEE / SAStruts + S2JDBC` Lên `TERASOLUNA Spring MVC + MyBatis3`: Tái Sử Dụng Câu Lệnh `SQL` & Đối Chiếu Kết Quả Đầu Ra): Giữ nguyên logic tính toán cốt lõi và kiểm chứng song song đầu ra JSON/HTML giữa bản 7.2 và bản iAP ; Day 205 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S; Day 206 (Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`): Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh; Day 207 (Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)): Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 209: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP` (Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Nghiệp 10 ngày.)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hình xem hồ sơ tương ứng trên iAP.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lọc chuyển hướng đường dẫn di sản không gãy liên kết `legacy_url_redirect_filter.java`

**Tags:** #intramart_complete_219d #day208 #legacy_mail_link_fix #day1_hypercare_ops #post_migration_audit

---

## Day 209 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 17: Chiến Lược & Kỹ Nghệ Di Trú Thực Chiến Từ `WebPlatform Ver.7.2` Lên `iAP Accel Platform 2025/2026` | Unit: Chuyển đổi Script SSJS 7.2 -> iAP, Chuyển FormatCreator -> IM-FormaDesigner, Chuyển SAStruts/S2JDBC -> TERASOLUNA Spring/MyBatis & Diễn tập Cutover | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Nghiệp 10 ngày.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 205 (Tổ Chức Giai Đoạn Chạy Song Song Đối Chiếu (`Parallel Run UAT`) & Đào Tạo Chuyển Giao Cho Người Dùng Cuối Giữa Giao Diện `7.2` Và `iAP`): Thiết lập quy trình nhập thử nghiệm các nghiệp vụ trọng yếu của từng phòng ban trên môi trường iAP S; Day 206 (Diễn Tập Khôi Phục Thảm Họa (`Disaster Recovery Drill` Theo Chỉ Tiêu `RPO / RTO`) Cho Toàn Bộ Cụm `iAP` & Kho Đính Kèm `PublicStorage`): Đo đạc thực tế thời gian khôi phục hoàn chỉnh hệ thống lên cụm dự phòng từ bản sao lưu để chứng minh; Day 207 (Lập Kịch Bản Chuyển Đổi Giờ G (`Cutover Runbook` Theo Phút), Đối Soát Số Tổng Kiểm Toán (`Reconciliation`) & Phương Án Quay Lui An Toàn (`Rollback Plan`)): Xác định rõ tiêu chí Go / No-Go tại từng mốc kiểm tra trong đêm chuyển đổi để đảm bảo sáng thứ Hai t; Day 208 (Gỡ Bẫy Hậu Chuyển Đổi Lên `iAP`: Đường Dẫn Thư Cũ (`Bookmark / Mail Link`) Của `Ver.7.2` Bị Gãy `404`, Sai Khác Quyền Nhóm Phụ & Hiệu Năng Ngày Đầu Tiên): Thiết lập bộ chuyển hướng đường dẫn thông minh từ URL thông báo thư cũ của bản 7.2 sang thẳng màn hì
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Toàn Bộ Quy Trình Đánh Giá, Chuyển Đổi Dữ Liệu – Mã Nguồn & Diễn Tập `Cutover` `Ver.7.2` → `iAP`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện cẩm nang nâng cấp hệ thống intra-mart thực chiến trước khi bước vào Đại Đồ Án Tốt Nghiệp 10 ngày.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`
- Sản phẩm đầu ra tự kiểm chứng: Cẩm nang kỹ thuật di trú toàn diện `Ver.7.2` lên `iAP` `ch02_v72_iap_migration_playbook.md`

**Tags:** #intramart_complete_219d #day209 #review #v72_to_iap_migration #inflight_matters #cutover_runbook

---

# Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`)

## Day 210 — Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung danh bạ SSO và phân tách quyền dữ liệu chặt chẽ.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 211: Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026) (Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng phòng tiếp nhận khi l)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung danh bạ SSO và phân tách quyền dữ liệu chặt chẽ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`
- Sản phẩm đầu ra tự kiểm chứng: Nền tảng định danh, tổ chức đa công ty & ma trận phân quyền `mega_d01_holding_foundation`

**Tags:** #intramart_complete_219d #day210 #holding_multi_entity #oidc_rbac_setup #cross_border_master

---

## Day 211 — Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng phòng tiếp nhận khi luân chuyển nhân viên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 210 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 212: Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ (Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự án và rào chắn chống)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trư
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng phòng tiếp nhận khi luân chuyển nhân viên.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ quy trình phê duyệt nhân sự liên phòng ban `mega_d02_hr_transfer_suite`

**Tags:** #intramart_complete_219d #day211 #hr_requisition_forma #dual_dept_approval #employment_contract_2026

---

## Day 212 — Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự án và rào chắn chống gửi trùng chứng từ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 210 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d; Day 211 (Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)): Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng p
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 213: Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt) (Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `ArriveProcess` và hỗ trợ )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự án và rào chắn chống gửi trùng chứng từ.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`
- Sản phẩm đầu ra tự kiểm chứng: Lõi dịch vụ mua sắm và quản lý ngân sách dự án `mega_d03_procurement_domain`

**Tags:** #intramart_complete_219d #day212 #procurement_terasoluna #project_budget_guard #vendor_price_catalog

---

## Day 213 — Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `ArriveProcess` và hỗ trợ lãnh đạo ký hàng loạt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 210 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d; Day 211 (Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)): Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng p; Day 212 (Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ): Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 214: Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF (Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện tử và sổ đối chiếu Excel )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `ArriveProcess` và hỗ trợ lãnh đạo ký hàng loạt.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ lưu đồ mua sắm đa tiền tệ và duyệt lô `mega_d04_multicurrency_workflow`

**Tags:** #intramart_complete_219d #day213 #jpy_vnd_branch_route #parallel_audit_board #exec_bulk_signoff

---

## Day 214 — Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 1 (Ngày 1–5): Kiến trúc đa pháp nhân, Common Master kiêm nhiệm, SSO/Security, Hệ thống Nhân sự Forma/BIS & Phân hệ Mua sắm Spring/MyBatis | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện tử và sổ đối chiếu Excel tốc độ cao.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 210 (Đại Đồ Án Ngày 1/10: Thiết Kế Kiến Trúc Tập Đoàn Đa Pháp Nhân, Cấu Hình `OIDC SSO`, `Access Security` 8 Vai Trò & `Common Master` Có Lịch Sử Kiêm Nhiệm): Khởi tạo môi trường iAP hoàn chỉnh cho Công ty Mẹ tại Tokyo và 2 Công ty con tại Việt Nam có chung d; Day 211 (Đại Đồ Án Ngày 2/10: Xây Dựng Phân Hệ Phê Duyệt Nhân Sự Bằng `IM-FormaDesigner` + `IM-BIS` (Tuyển Dụng, Điều Chuyển Nội Bộ & Đánh Giá Hợp Đồng 2025–2026)): Tạo bộ biểu mẫu nhân sự đa ngôn ngữ Nhật–Việt tự động định tuyến đến cả Trưởng phòng cũ lẫn Trưởng p; Day 212 (Đại Đồ Án Ngày 3/10: Phát Triển Lõi Phân Hệ Mua Sắm & Quản Lý Ngân Sách Bằng `TERASOLUNA Spring MVC` + `MyBatis3` Có Khóa Lạc Quan Chống Vượt Quỹ): Xây dựng tầng dịch vụ quản lý danh mục nhà cung cấp, bảng giá khung, kiểm soát ngân sách theo mã dự ; Day 213 (Đại Đồ Án Ngày 4/10: Tích Hợp Sâu `IM-Workflow` Cho Mua Sắm Đa Cấp (Rẽ Nhánh Tiền Tệ `JPY/VND`, Hội Đồng Thẩm Định Song Song, `ActionProcess` & Duyệt Hàng Loạt)): Tự động quy đổi tỷ giá để rẽ nhánh thẩm quyền ký duyệt xuyên pháp nhân, giữ chỗ ngân sách tại `Arriv
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 5/10: Hoàn Thiện Giao Diện Lưới `IM-UI` Đa Khung `iframe` Chuẩn `CSP`, Khung Dấu `Hanko` & Xuất Đơn Đặt Hàng Chohyo PDF + Sổ Kê POI SXSSF
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cung cấp trải nghiệm làm việc chuẩn Nhật Bản kèm chức năng xuất đơn đặt hàng PDF đóng dấu điện tử và sổ đối chiếu Excel tốc độ cao.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`
- Sản phẩm đầu ra tự kiểm chứng: Tầng giao diện mua sắm và bộ xuất chứng từ `Chohyo` `mega_d05_ui_chohyo_pack`

**Tags:** #intramart_complete_219d #day214 #hanko_po_pdf_export #csp_clean_imui_grid #highspeed_po_excel

---

## Day 215 — Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã lũy đẳng không bao giờ tạo đơn trùng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 216: Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng (Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu tháng và tổng hợp b)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối so
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã lũy đẳng không bao giờ tạo đơn trùng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`
- Sản phẩm đầu ra tự kiểm chứng: Luồng tích hợp hai chiều mua sắm ↔ kho kế toán `mega_d06_erp_logic_bridge`

**Tags:** #intramart_complete_219d #day215 #po_erp_logicflow #goods_receipt_webhook #dlq_admin_recovery

---

## Day 216 — Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu tháng và tổng hợp báo cáo ngân sách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 215 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 217: Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ (Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư kiểm toán khớp 100% )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngà
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu tháng và tổng hợp báo cáo ngân sách.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`
- Sản phẩm đầu ra tự kiểm chứng: Chuỗi tác vụ tự động hóa vận hành ban đêm `mega_d07_nightly_ops_jobnet`

**Tags:** #intramart_complete_219d #day216 #monthly_closing_jobnet #auto_hr_effective_sync #overdue_sla_digest

---

## Day 217 — Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư kiểm toán khớp 100% không gãy một liên kết thư nào.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 215 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã; Day 216 (Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng): Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 218: Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock` (Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết nối JDBC và đầy đủ t)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng s
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư kiểm toán khớp 100% không gãy một liên kết thư nào.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`
- Sản phẩm đầu ra tự kiểm chứng: Bộ công cụ di trú lịch sử & biên bản đối soát khớp số `mega_d08_v72_cutover_verified`

**Tags:** #intramart_complete_219d #day217 #historical_matter_import #zero_drift_reconcile #v72_permalink_router

---

## Day 218 — Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết nối JDBC và đầy đủ tệp bằng chứng UAT.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 215 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã; Day 216 (Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng): Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu; Day 217 (Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ): Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 219: Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0` (Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm 2 nút máy chủ và bàn giao)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết nối JDBC và đầy đủ tệp bằng chứng UAT.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`
- Sản phẩm đầu ra tự kiểm chứng: Báo cáo chứng nhận chịu tải & hồ sơ bằng chứng kiểm thử `mega_d09_qa_load_certificate`

**Tags:** #intramart_complete_219d #day218 #concurrent_approval_k6 #zero_deadlock_proof #automated_uat_evidence

---

## Day 219 — Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Học Viện NTT Data intra-mart (WebPlatform Ver.7.2 → iAP Accel Platform) Thực Chiến | Chương: Chương 18: Đại Đồ Án Tốt Nghiệp 10 Ngày — Hệ Thống Phê Duyệt Nhân Sự & Mua Sắm Đa Pháp Nhân (`Multi-Entity HR & Procurement Suite` Trên `iAP`) | Unit: Giai đoạn 2 (Ngày 6–10): LogicDesigner đồng bộ ERP, Batch Jobnet khóa sổ đêm, Di trú dữ liệu lịch sử 7.2, Kiểm thử Playwright + k6 & Đóng gói .imm v1.0 | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm 2 nút máy chủ và bàn giao hồ sơ Kiến trúc sư Trưởng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 215 (Đại Đồ Án Ngày 6/10: Xây Dựng Luồng `IM-LogicDesigner` Đồng Bộ Đơn Mua Đã Duyệt Sang `ERP` Ngoài, Nhận Trạng Thái Nhập Kho & Xử Lý Hàng Đợi Lỗi `DLQ`): Tự động phát hành chứng từ sang hệ thống kế toán/kho ngay sau bước duyệt cuối kèm cơ chế đối soát mã; Day 216 (Đại Đồ Án Ngày 7/10: Thiết Kế Mạng Lưới Tác Vụ Đêm `Jobnet` Tự Động Áp Dụng Nhân Sự Đợt Mới Vào `Common Master`, Nhắc Đơn Quá Hạn `SLA` & Chốt Sổ Tháng): Vận hành chuỗi tác vụ đêm lũy đẳng tự động kích hoạt hiệu lực luân chuyển nhân sự lúc 00:05 ngày đầu; Day 217 (Đại Đồ Án Ngày 8/10: Thực Hiện Đường Ống Di Trú 10.000 Hồ Sơ Lịch Sử & Đơn Đang Chờ Từ Khuôn Dạng `Ver.7.2` Vào Hệ Thống Mới Kèm Bộ Chuyển Hướng Link Cũ): Nhập thành công toàn bộ tài sản dữ liệu lịch sử từ hệ thống cũ vào nền tảng mới và kiểm chứng số dư ; Day 218 (Đại Đồ Án Ngày 9/10: Chiến Dịch Kiểm Định Tổng Lực — `Playwright` Tự Sinh Bằng Chứng Nghiệm Thu Đa Vai Trò & Đo Tải `k6` 200 Người Duyệt Đồng Thời 0 `Deadlock`): Chứng minh hệ thống vượt qua kịch bản cao điểm cuối tháng với độ trễ P95 đạt chuẩn, không rò rỉ kết 
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Đồ Án Ngày 10/10: Đóng Gói Thành Mô-đun Chuẩn `.imm`, Lắp Ghép Cụm `HA Docker`, Hoàn Thiện Sổ Tay Kiến Trúc – Vận Hành & Phát Hành `v1.0`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói sạch toàn bộ mã nguồn thành mô-đun chuẩn hãng, kiểm chứng triển khai tự động trên cụm 2 nút máy chủ và bàn giao hồ sơ Kiến trúc sư Trưởng.
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`
- Sản phẩm đầu ra tự kiểm chứng: Bản phát hành hoàn chỉnh `Multi-Entity HR & Procurement Suite v1.0` trên `intra-mart iAP`

**Tags:** #intramart_complete_219d #day219 #imm_release_artifact #ha_cluster_verified #chief_architect_manual

---
