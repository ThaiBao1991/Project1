# Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master

> **Mã khóa:** `im1_arch_setup_security_master` · **Tổng số ngày:** 50 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** Không (bắt đầu từ con số 0)
> **Mục tiêu:** Khởi đầu từ con số 0 làm chủ nền tảng cổng doanh nghiệp số 1 Nhật Bản NTT Data intra-mart: đối chiếu rõ kiến trúc `WebPlatform / AppFramework Ver.7.2` với `iAP Accel Platform`, dựng phòng thí nghiệm cục bộ bằng `Docker` (`Resin`/`Tomcat` + `PostgreSQL`), cấu hình `Service/Web Platform`, nhật ký `Logging`, chuẩn chữ Kanji `JIS2004`, vận hành `Portal`, `TableMaintenance`, `ViewCreator`, thiết kế bảo mật `Access Security` (Menu/URL/Role/Public Group) và mô hình tổ chức nhân sự lịch sử đa thời điểm `Application Common Master`.

> **Lưu ý môi trường / an toàn:** Thực hành mượt trên máy tính cá nhân RAM 8–16GB qua Docker Compose cục bộ (Tomcat/Resin + PostgreSQL UTF-8) kèm eBuilder/Eclipse.

# Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành

## Day 1 — Bóc Tách Kiến Trúc Ba Tầng Của `intra-mart Ver.7.2`: `WebPlatform`, `ServicePlatform` & Khung Ứng Dụng `AppFramework`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: concept (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day1 #intramart_v72 #webplatform_arch #service_platform

---

## Day 2 — Đối Chiếu Thế Hệ `WebPlatform Ver.7.2` Với `iAP Accel Platform`: Thay Đổi Hạt Nhân, Mô-đun `Juggling` & Menu Quản Trị
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: worked_example (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day2 #iap_accel_platform #juggling_composer #version_mapping

---

## Day 3 — Đọc Hiểu `Release Notes` & Xây Dựng Từ Điển Thuật Ngữ Kỹ Thuật Nhật–Việt Cốt Lõi Cho Kỹ Sư Dự Án `intra-mart`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day3 #kanji_glossary #release_notes_v72 #japanese_enterprise

---

## Day 4 — Ma Trận Tương Thích `JDK`, Máy Chủ Ứng Dụng `Caucho Resin` / `Apache Tomcat` & Hệ Quản Trị `PostgreSQL` / Oracle
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: lab_practice (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day4 #caucho_resin #tomcat_servlet #jdbc_compatibility

---

## Day 5 — Giải Phẫu Cây Thư Mục Cài Đặt `imart`: Tách Biệt Cấu Hình `conf`, Mã Nguồn `pages/src` & Kho Tệp Chung `Public/Session Storage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day5 #imart_folders #virtual_storage #xml_conf_layout

---

## Day 6 — Thiết Lập Phòng Thí Nghiệm Cục Bộ Bằng `Docker Compose`: Khởi Chạy `PostgreSQL` Chuẩn `UTF-8` + Máy Chủ Ứng Dụng `Resin`/Tomcat
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Kiến trúc 3 tầng WebPlatform / ServicePlatform / AppFramework, Đối chiếu Ver.7.2 với iAP Accel Platform & Từ điển thuật ngữ Nhật–Việt | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day6 #docker_intramart #postgres_utf8_init #local_sandbox

---

## Day 7 — Thực Hành Cài Đặt `Server Manager` & `Service Platform`: Khởi Tạo Kết Nối `DataSource` JNDI Và Chạy Script Sinh Bảng Hệ Thống
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: worked_example (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day7 #server_manager #jndi_datasource #schema_bootstrap

---

## Day 8 — Đóng Gói Gói Cài Đặt Bằng `im-Juggling` (iAP) & Thiết Lập `AppFramework` (Ver.7.2): Chọn Module & Áp Bản Vá `Patch`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day8 #appframework_setup #war_packaging #patch_management

---

## Day 9 — Cài Đặt Trình Phát Triển `eBuilder` (Dựa Trên `Eclipse`): Kết Nối `Debug Server`, Đồng Bộ Tài Nguyên Nóng & Cấu Hình Mã Hóa `UTF-8`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day9 #ebuilder_ide #hot_sync_debug #eclipse_utf8

---

## Day 10 — Thiết Lập Môi Trường Phát Triển `SAStruts + S2JDBC` Trên `Ver.7.2`: Cấu Hình `Dolteng`, Cây Thư Mục `convention.dicon` & Hotdeploy
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: worked_example (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day10 #sastruts_setup #s2jdbc_config #convention_dicon

---

## Day 11 — Gỡ Bẫy Khởi Động Lần Đầu: Xung Đột Cổng `Port`, Sai Quyền Thư Mục `Storage`, Lỗi `OutOfMemory PermGen/Metaspace` & Sai Múi Giờ `JST`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day11 #startup_troubleshooting #metaspace_tuning #timezone_jst

---

## Day 12 — Hệ Thống Hóa Chương 1: Kiểm Định Kiến Trúc `Ver.7.2` ↔ `iAP`, Luồng Khởi Động `Resin`/`Tomcat` & Môi Trường eBuilder
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 1: Kiến Trúc Nền Tảng `intra-mart WebPlatform / AppFramework Ver.7.2` Đối Chiếu `iAP Accel Platform` & Thiết Lập Môi Trường Thực Hành | Unit: Cài đặt Server Manager /HttpServer, Khởi tạo Schema Tenant, Thiết lập IDE Eclipse / eBuilder & Chuẩn bị SAStruts+S2JDBC | Loại bài: review (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day12 #review #intramart_setup #ebuilder_env #v72_iap_arch

---

# Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`)

## Day 13 — Tinh Chỉnh Cấu Hình `Service Platform` & `Web Platform`: Thời Gian Chờ Phiên `Session Timeout`, Giới Hạn Tải Tệp & Bộ Nhớ Đệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: concept (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day13 #session_timeout_im #upload_limit_conf #cache_settings

---

## Day 14 — Cấu Hình Nhật Ký Hệ Thống (`Log Config Guide`): Phân Mức `ERROR/WARN/INFO`, Xoay Vòng Tệp Theo Ngày & Truy Vết Theo `Request ID`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: worked_example (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day14 #im_log_config #request_id_mdc #log_rotation

---

## Day 15 — Kiểm Toán Nhật Ký Thay Đổi Dữ Liệu Gốc (`Master Update Log`) & Cấu Hình Lưu Vết Thao Tác Quản Trị Viên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day15 #master_update_log #admin_audit_trail #compliance_logging

---

## Day 16 — Xử Lý Chuẩn Ký Tự Tiếng Nhật Mở Rộng `JIS2004` (`Surrogate Pairs`): Chống Lỗi Vỡ Chữ Tên Người/Địa Danh Từ Trình Duyệt Xuống DB
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day16 #jis2004_surrogate #japanese_charset #utf8mb4_kanji

---

## Day 17 — Giải Mã Hệ Thống Mã Lỗi Chuẩn (`Error Guide`) & Cấu Hình `Event Navigator` / Thông Báo Tức Thì Cho Người Dùng (`Client Notification`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day17 #im_error_codes #event_navigator #client_notification

---

## Day 18 — Cấu Hình Máy Chủ Gửi Thư `SMTP` Đa Ngôn Ngữ, Lịch Nghỉ Lễ Doanh Nghiệp (`Calendar`) & Danh Bạ Dịch Vụ Nội Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day18 #smtp_javamail_im #business_calendar #system_parameters

---

## Day 19 — Thực Hành Tổng Hợp Cấu Hình & Truy Vết Lỗi: Mô Phỏng 5 Sự Cố Môi Trường Và Khoanh Vùng Nguyên Nhân Qua `im_log`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Cấu hình Service/Web Platform, Hệ thống Log4j/SLF4J, Nhật ký cập nhật Master, Chuẩn chữ Kanji JIS2004 & Giải mã Error Guide | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day19 #log_diagnostics #config_drill #incident_triage

---

## Day 20 — Phân Tách Quyền Quản Trị Hệ Thống (`System Admin`) & Quản Trị Đơn Vị Thuê Bao (`Tenant / Group Admin`) Trong Vận Hành Thực Tế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: concept (~60 phút · Độ khó 1/5).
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

**Tags:** #im1_arch_setup_security_master #day20 #system_admin_im #tenant_management #group_admin_ops

---

## Day 21 — Thiết Kế Cổng Thông Tin Nội Bộ (`Portal`): Bố Cục Cột, Phân Quyền Hiển Thị `Portlet` Cá Nhân Hóa & Kết Nối `WSRP`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: worked_example (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day21 #intramart_portal #portlet_layout #wsrp_portlet

---

## Day 22 — Phát Triển `Custom Portlet` Nhúng Trên Trang Chủ: Tải Dữ Liệu Bất Đồng Bộ Không Chặn Tốc Độ Mở Cổng `Portal`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day22 #custom_portlet_dev #async_portlet_load #portal_performance

---

## Day 23 — Quản Trị Bảng Nghiệp Vụ Trực Tiếp Với `TableMaintenance`: Tra Cứu, Chỉnh Sửa Có Kiểm Soát, Nhập/Xuất CSV & Khóa Bảng Nhạy Cảm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day23 #table_maintenance #csv_data_import #admin_data_guard

---

## Day 24 — Xây Dựng Màn Hình Tra Cứu & Biểu Đồ Không Cần Viết Code Bằng `ViewCreator`: Liên Kết Nhiều Bảng (`JOIN`), Tham Số Lọc Động & Xuất Excel
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: worked_example (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day24 #im_viewcreator #nocode_sql_view #dynamic_filter_report

---

## Day 25 — Phòng Tránh Bẫy Quá Tải Trên `Portal` & `ViewCreator`: Truy Vấn Thiếu Chỉ Mục Khi Mở Trang Chủ & Lộ Dữ Liệu Chéo Phòng Ban
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: pitfalls_debug (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day25 #viewcreator_security #portal_n_plus_1 #row_filter_context

---

## Day 26 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Cấu Hình `Logging`, Mã Hóa `JIS2004`, Bố Cục `Portal` & Báo Cáo `ViewCreator`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 2: Cấu Hình Hệ Thống, Nhật Ký Chẩn Đoán `Logging`, Chuẩn Ký Tự `JIS2004`, Vận Hành `Tenant/Portal` & Công Cụ Không Code (`ViewCreator` / `TableMaintenance`) | Unit: Vận hành System Admin / Tenant Admin, Thiết kế Portal & Portlet, Quản trị bảng TableMaintenance & Tạo báo cáo không code với ViewCreator | Loại bài: review (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day26 #review #im_portal #viewcreator_ops #jis2004_logging

---

# Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`)

## Day 27 — Mô Hình Bảo Mật Truy Cập (`Access Security Specification`): Mối Quan Hệ Giữa `Subject` (`Role`/`Group`), Resource (Menu/URL) & Permission
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: concept (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day27 #access_security_im #rbac_authorization #security_subjects

---

## Day 28 — Thiết Kế Cây `Menu` Điều Hướng Đa Ngôn Ngữ (Nhật – Việt – Anh) & Gắn Điều Kiện Hiển Thị Động Theo Vai Trò Người Dùng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: worked_example (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day28 #im_menu_config #multilang_labels #menu_visibility

---

## Day 29 — Khóa Chặt Tài Nguyên Đường Dẫn `URL` / `Service ID`: Chặn Đứng Hành Vi Gõ Thẳng Địa Chỉ Hoặc Gọi API Khi Không Có Quyền Trên Menu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day29 #url_access_guard #service_authorization #broken_access_fix

---

## Day 30 — Chiến Lược Tổ Chức `Role` (Vai Trò Hệ Thống) Kết Hợp `Public Group` (Nhóm Liên Phòng Ban / Ban Dự Án) Dễ Bảo Trì Dài Hạn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day30 #im_role_design #public_group_im #dynamic_membership

---

## Day 31 — Giải Phẫu Cấu Trúc Bảng Bảo Mật (`Access Security Table Definition`) & Viết Truy Vấn Kiểm Toán Quyền Thực Tế Của Từng Tài Khoản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: worked_example (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day31 #im_sec_tables #permission_sql_audit #quarterly_access_review

---

## Day 32 — Gỡ Bẫy Phân Quyền Thực Tế: Quên Xóa Bộ Nhớ Đệm Quyền Sau Khi Cập Nhật DB, Xung Đột Quyền Cấm `Deny` & Tài Khoản Nghỉ Việc Còn Phiên
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day32 #security_cache_flush #deny_precedence #session_revocation

---

## Day 33 — Bài Thực Hành Tổng Hợp Bảo Mật: Thiết Lập Ma Trận 4 Cấp Quyền (Nhân Viên, Trưởng Bộ Phận, Nhân Sự, Kiểm Toán) & Kiểm Chứng Chặn URL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Kiến trúc Access Security, Cây Menu điều hướng, Bảo vệ tài nguyên URL/Page/Service, Quản lý Role / Public Group & Bảng im_sec_* | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day33 #rbac_verification #menu_url_lock #four_role_lab

---

## Day 34 — Nguyên Lý Lịch Sử Thế Hệ Thời Gian (`Term / Span`) Trong `IM-共通マスタ`: Tại Sao Dữ Liệu Tổ Chức Nhật Bản Luôn Gắn Khoảng Hiệu Lực Ngày?
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: concept (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day34 #common_master_im #temporal_term_span #org_restructuring

---

## Day 35 — Thiết Kế Cây Pháp Nhân (`Company`), Phòng Ban Phân Cấp (`Department`) & Hệ Thống Chức Danh (`Post`) Cho Tập Đoàn Đa Công Ty
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: worked_example (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day35 #company_department_tree #japanese_post_ranks #org_hierarchy_im

---

## Day 36 — Quản Lý Hồ Sơ Nhân Sự (`imm_user`) & Nghiệp Vụ Kiêm Nhiệm Đa Phòng Ban / Đa Pháp Nhân (`主務` Chính Vụ vs `兼務` Kiêm Vụ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day36 #imm_user_profile #concurrent_affiliation #shumu_kenmu

---

## Day 37 — Đồng Bộ Hàng Loạt Nhân Sự & Tổ Chức Qua Công Cụ `Import / Export` Chuẩn Của `Application Common Master` Không Vỡ Khóa Ngoại
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day37 #master_import_export #batch_hr_sync #xml_csv_loader

---

## Day 38 — Truy Xuất Tổ Chức – Nhân Sự Bằng `Common Master API` (`DepartmentManager`, `UserManager`) & Nhúng Hộp Thoại Tìm Kiếm Chuẩn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: worked_example (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day38 #common_master_api #master_search_dialog #effective_date_lookup

---

## Day 39 — Giải Phẫu Định Nghĩa Bảng `imm_user`, `imm_department`, `imm_department_ath`, `imm_post` & Cách Viết JOIN Có Ràng Buộc term_cd
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day39 #imm_master_tables #term_cd_join #duplicate_row_prevention

---

## Day 40 — Gỡ Bẫy Vận Hành `IM-共通マスタ`: Đứt Gãy Thế Hệ Ngày Hiệu Lực, Nhân Viên Mồ Côi Phòng Ban & Quên Đồng Bộ `Public Group` Tự Động
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day40 #timespan_gap_bug #orphan_user_check #master_data_hygiene

---

## Day 41 — Tổng Hợp & Kiểm Định Chương 3: Kết Hợp `Access Security` Với `Application Common Master` Đa Thế Hệ Và Đa Pháp Nhân
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 3: Bảo Mật Truy Cập `Access Security` & Quản Lý Tổ Chức – Nhân Sự Đa Thời Điểm Với `Application Common Master` (`IM-共通マスタ`) | Unit: Application Common Master (IM-共通マスタ): Mô hình thế hệ thời gian Term/Span, Công ty – Phòng ban – Chức danh – Nhân sự, Kiêm nhiệm & API/Import-Export | Loại bài: review (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day41 #review #access_security #common_master #multi_company

---

# Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1

## Day 42 — Quy Trình Tự Động Hóa Vòng Đời Tài Khoản Nhân Sự (Tuyển Mới – Luân Chuyển Đợt Đầu Quý – Nghỉ Việc Khóa Tức Thì) Năm 2025–2026
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: worked_example (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day42 #account_lifecycle #quarterly_transfer #internal_control_jsox

---

## Day 43 — Chiến Lược Sao Lưu Toàn Diện Một `Tenant`: Đồng Bộ Giữa Bản Sao CSDL Quan Hệ Với Kho Tệp Vật Lý `Public/Session Storage`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day43 #tenant_backup #storage_db_sync #restore_verification

---

## Day 44 — Cấu Hình Giao Diện Truy Cập Trên Thiết Bị Di Động (`IM-Mobile` / `Smartphone View`) & Kiểm Soát Phiên Đăng Nhập Từ Xa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: lab_practice (~60 phút · Độ khó 2/5).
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

**Tags:** #im1_arch_setup_security_master #day44 #im_mobile_view #smartphone_operation #remote_session_guard

---

## Day 45 — Xây Dựng Cẩm Nang Xử Lý Sự Cố Cấp 1 (`L1/L2 Admin Runbook`): Khóa Tài Khoản Do Nhập Sai Mật Khẩu, Lệch Quyền Menu & Treo Dịch Vụ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day45 #admin_runbook #account_lockout_fix #operational_triage

---

## Day 46 — Hệ Thống Hóa Toàn Khóa 1: Kiểm Tra Tổng Thể Hạ Tầng, `Logging`, `Portal`, `Access Security` & `Common Master` Trước Đồ Án
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Quản lý tài khoản vòng đời nhân sự, Sao lưu cấu hình Tenant, Kiểm tra sức khỏe định kỳ & Diễn tập xử lý sự cố vận hành | Loại bài: review (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day46 #review #tenant_governance #backup_restore #im1_summary

---

## Day 47 — Capstone Khóa 1 (Ngày 1/4): Dựng Cụm Máy Chủ Thực Hành `Docker`, Khởi Tạo `Tenant` Tập Đoàn, Chuẩn `JIS2004` & Nhật Ký Phân Tầng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day47 #tenant_infra_build #jis2004_verified #structured_im_logs

---

## Day 48 — Capstone Khóa 1 (Ngày 2/4): Nạp Dữ Liệu `Common Master` Cho 3 Công Ty, 15 Phòng Ban, 80 Nhân Sự Kèm Kiêm Nhiệm & Tái Cơ Cấu Kỳ Tới
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day48 #holding_org_seed #two_period_master #concurrent_managers

---

## Day 49 — Capstone Khóa 1 (Ngày 3/4): Thiết Kế Cây `Menu` Tam Ngữ (Nhật–Việt–Anh), 6 `Role`, 4 `Public Group` & Khóa Cứng Tài Nguyên `URL`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 3/5).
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

**Tags:** #im1_arch_setup_security_master #day49 #multilang_rbac_menu #cross_company_isolation #url_guard_verified

---

## Day 50 — Capstone Khóa 1 (Ngày 4/4): Hoàn Thiện Cổng `Portal` Theo Vai Trò, Báo Cáo Nhân Sự `ViewCreator` & Hồ Sơ Bàn Giao Vận Hành
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 1: Kiến Trúc intra-mart Ver.7.2 & iAP, Cài Đặt Môi Trường, Cấu Hình Hệ Thống, Access Security & Application Common Master | Chương: Chương 4: Quản Trị Vận Hành Đa Pháp Nhân, Quy Trình Bàn Giao Tenant & Đồ Án Tốt Nghiệp Khóa 1 | Unit: Đồ án Cuối Khóa 1 (4 ngày): Thiết lập & Bàn giao Nền tảng Cổng Nội bộ Tập đoàn 3 Pháp nhân (Holding + 2 Công ty con) | Loại bài: capstone (~60 phút · Độ khó 4/5).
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

**Tags:** #im1_arch_setup_security_master #day50 #executive_portal_ui #hr_directory_view #tenant_handover_pack

---
