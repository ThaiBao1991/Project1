# Giáo trình: Khóa 2: Power Query & Ngôn Ngữ M Chuyên Sâu, Query Folding, Mô Hình Star Schema & Power Pivot DAX Business Intelligence

- **Lĩnh vực:** Power Query ETL, Functional M Language, REST API Ingestion, Query Folding, Star Schema Data Modeling & Power Pivot DAX
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 46 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây dựng đường ống Power Query tự động gộp cả thư mục tệp tháng, xoay chuẩn hóa báo cáo ma trận và đối soát chênh lệch bằng Anti-Join.
- Viết mã ngôn ngữ M chuyên sâu với tham số động, thư viện hàm riêng, bẫy lỗi cách ly dòng hỏng, hút dữ liệu REST API và bảo toàn Query Folding.
- Thiết kế mô hình dữ liệu Star Schema đa bảng sự kiện tối ưu bộ nhớ VertiPaq kèm bảng lịch tài chính DimDate chuẩn.
- Làm chủ ngữ cảnh tính toán trong DAX để viết các chỉ số tăng trưởng thời gian, phân tích Price-Volume-Mix, Pareto động và báo cáo CUBEVALUE.

## Chương 1: Chương 1: Tư Duy Đường Ống `ETL` Với `Power Query` — Cấu Trúc `let...in`, Gom Tệp Thư Mục, `Merge / Append` & Chuẩn Hóa Bảng Ma Trận `Unpivot` (Day 1–13 · Độ khó 2/5)
> **Mục tiêu:** Xóa bỏ 100% thao tác sao chép – dán thủ công hàng sáng: xây dựng đường ống làm sạch và hợp nhất hàng chục tệp dữ liệu hỗn độn chỉ bằng một nút Refresh.
### Unit: Kiến trúc ETL trong Power Query, Cú pháp hạt nhân let...in, Kiểu dữ liệu kèm Locale, Xử lý báo cáo trộn ô Fill Down & Xoay trục Unpivot (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Đường Ống `ETL` Trong `Power Query` & Cú Pháp Bất Biến `let ... in` Của Ngôn Ngữ `M` Trên Trình Soạn Thảo Advanced Editor
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Kiểu Dữ Liệu Có Ngữ Cảnh Quốc Gia (`Change Type Using Locale`): Trị Dứt Điểm Lỗi Ngày Mỹ/Việt & Dấu Phân Cách Ngàn `. / ,`
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cứu Hộ Báo Cáo Xuất Từ Phần Mềm Kế Toán Bị Trộn Ô & Thừa Dòng Tiêu Đề Phụ Bằng `Fill Down`, `Promote Headers`, `Trim/Clean` & `Split Column`
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phép Biến Đổi Quyền Năng Nhất `Table.UnpivotOtherColumns`: Xoay Bảng Kế Hoạch 12 Cột Tháng Ngang Thành Cột Ngày Chuẩn CSDL Kể Cả Khi Thêm Tháng Mới
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp `Table.Group` Giữ Nguyên Bảng Con (`All Rows`): Tính Tỷ Trọng Trong Nhóm, Lấy Giao Dịch Gần Nhất & Đánh Số Thứ Tự Theo Từng Khách Hàng
- **Day 6** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Gãy Đường Ống Khi Người Gửi Đổi Tên Hoặc Thiếu Cột (`The column '...' of the table wasn't found`): Tham Chiếu Động Với `MissingField.Ignore`
### Unit: Gộp tự động cả thư mục Folder.Files, Hợp nhất nhiều Sheet không đồng nhất, Nối dọc Append & 6 kiểu kết nối ngang Merge (Left/Inner/Anti-Join) (7 ngày · chiến lược `component`)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Động Gom Hàng Trăm Tệp Báo Cáo Tháng Trong Thư Mục Với `Folder.Files`: Lọc Bỏ Tệp Tạm `~$`, Giữ Lại Tên Tệp Gốc Làm Cột Kỳ Báo Cáo
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đọc Toàn Bộ Các `Sheet` Và `Table` Trong Nhiều Sổ Tính Bằng `Excel.Workbook(..., true)` Mà Không Bị Lặp Dữ Liệu Giữa `Sheet` Và Defined Name
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Sáu Kiểu Kết Nối Ngang `Table.NestedJoin` (`Left`, `Inner`, `Full`, Left Anti, Right Anti): Đối Soát Chênh Lệch Hóa Đơn Thuế ↔ Sổ Nội Bộ
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Gần Đúng Chuỗi Tên Viết Khác Nhau (`Fuzzy Merge` Có Bảng Ánh Xạ Từ Đồng Nghĩa) & Tra Cứu Bảng Giá Có Khoảng Ngày Hiệu Lực (`ValidFrom..ValidTo`)
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Tổ Chức Kiến Trúc Truy Vấn Nhiều Tầng (`Raw Connection` → `Staging Transform` → `Final Mart`) Chống Tải Lặp Cùng Một Tệp Nguồn Nhiều Lần
- **Day 12** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Nhân Bản Dòng (`Row Explosion / Fan-out`) Khi `Merge` Vào Bảng Danh Mục Bị Trùng Khóa Làm Sai Lệch Tổng Tiền Báo Cáo
- **Day 13** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng `let...in`, `Unpivot` Hai Tầng, Gom Thư Mục `Folder.Files` & Đối Soát Lệch Bằng `Anti-Join`

## Chương 2: Chương 2: Lập Trình Ngôn Ngữ `M` Chuyên Sâu — Tham Số Động, `Custom Functions`, `try...otherwise`, `REST API / JSON` & Tối Ưu `Query Folding` (Day 14–24 · Độ khó 2/5)
> **Mục tiêu:** Viết mã M như một kỹ sư dữ liệu thực thụ: xây dựng thư viện hàm riêng, hút dữ liệu trực tiếp từ Web API có phân trang và tối ưu hóa tốc độ làm tươi hàng triệu dòng.
### Unit: Hệ thống kiểu Record/List/Table trong M, Tham số đường dẫn động từ ô Excel, Viết hàm tự tạo (x)=>..., List.Generate/List.Accumulate & Bẫy lỗi try...otherwise (5 ngày · chiến lược `component`)
- **Day 14** [concept · 60p · 🖼️ `diagram_mermaid`]: Ba Cấu Trúc Dữ Liệu Xương Sống Của Ngôn Ngữ `M`: Khởi Tạo & Truy Xuất Trực Tiếp `List { }`, `Record [ ]` Và `Table #table(...)` Không Qua Giao Diện
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Truyền Tham Số Động Từ Bảng Cấu Hình Trên Trang Tính (`fnGetParam`) Vào `Power Query`: Đổi Thư Mục Nguồn & Kỳ Lọc Không Cần Mở `Editor`
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Thư Viện Hàm Tự Tạo Trong `M` (`(input as text, optional mode as nullable number) as text => ...`) Kèm Siêu Dữ Liệu Tài Liệu Hướng Dẫn
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Hàm Bậc Cao Trong `M`: Vòng Lặp Trạng Thái Với `List.Generate`, Cộng Dồn `List.Accumulate` & Thay Thế Hàng Loạt Từ Điển Chuỗi Cùng Lúc
- **Day 18** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Xử Lý Lỗi Cấp Sản Xuất Với `try ... otherwise`: Tách Riêng Các Dòng Hỏng Ra Bảng Cách Ly (`Error Quarantine Table`) Không Chặn Báo Cáo Chính
### Unit: Gọi REST API với Web.Contents (RelativePath/Query), Phân trang tự động Pagination, Bóc tách JSON đa tầng, SharePoint/SQL & Tối ưu Query Folding / Buffer (6 ngày · chiến lược `component`)
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khai Thác `REST API` Chuyên Nghiệp Với `Web.Contents`: Sử Dụng `RelativePath` + `Query` & Vòng Lặp Phân Trang Tự Động (List.Generate / Cursor)
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Nén Cấu Trúc `JSON / XML` Lồng Nhiều Tầng Bất Đối Xứng & Kết Nối Chuẩn Mực Với Thư Viện Tệp `SharePoint.Contents` / `Sql.Database`
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bí Quyết Sống Còn Về Hiệu Năng `Query Folding`: Kiểm Tra `View Native Query`, Thứ Tự Bước Giữ Nguyên `Folding` & Các Thao Tác Làm Gãy Đẩy Truy Vấn
- **Day 22** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hiểu Thấu Cơ Chế Tính Toán Lười (`Lazy Evaluation` / `Streaming`), Khi Nào Dùng Hoặc Cấm Dùng `Table.Buffer` / `List.Buffer` & Đọc Query Diagnostics
- **Day 23** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `Formula.Firewall: Query references other queries or steps` Khi Kết Hợp Tệp Cục Bộ Với `Web API` / `SQL` Mà Không Tắt Bảo Mật Bừa Bãi
- **Day 24** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Hàm `M` Tái Dùng, Cách Ly Lỗi `try...otherwise`, Phân Trang `Web.Contents` & Tối Ưu `Query Folding`

## Chương 3: Chương 3: Kiến Trúc Mô Hình Dữ Liệu `Star Schema` (`VertiPaq`) & Ngôn Ngữ `Power Pivot DAX` Từ Gốc Bản Chất Ngữ Cảnh (Day 25–35 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững nền tảng tư duy cốt lõi phân biệt người mới với chuyên gia BI: thiết kế lược đồ hình sao chuẩn mực và làm chủ tuyệt đối hai ngữ cảnh Row Context & Filter Context.
### Unit: Thiết kế Star Schema (Fact vs Dimension), Động cơ nén cột VertiPaq, Bảng lịch chuẩn DimDate, Quan hệ 1-N một chiều & Bẫy quan hệ 2 chiều (4 ngày · chiến lược `component`)
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: Tại Sao Bảng Phẳng Nhiều Cột Thất Bại Trong `BI`? Nguyên Lý Thiết Kế `Star Schema` Tách Biệt Bảng Sự Kiện (`Fact`) Và Bảng Chiều (`Dimension`)
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Động Cơ Lưu Trữ Nén Theo Cột `VertiPaq`: Tách Cột `DateTime` Thành Ngày + Giờ Riêng & Loại Bỏ Cột Độ Phân Tán Cao (`High Cardinality`)
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bảng Lịch Chuẩn Doanh Nghiệp (`DimDate`) Bằng `Power Query M`: Đầy Đủ Năm Tài Chính, Quý, Tuần `ISO`, Ngày Làm Việc & Cờ Kỳ Hiện Hành
- **Day 28** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Quan Hệ `1-to-Many` Một Chiều Lọc, Xử Lý Cặp Bảng `Header – Detail` & Lý Do Phải Tránh Bật Lọc Hai Chiều (`Bi-Directional`) Tràn Lan
### Unit: Calculated Column vs Measure, Row Context vs Filter Context, Hàm lặp SUMX/RANKX, Trái tim CALCULATE + ALL/REMOVEFILTERS/KEEPFILTERS & Biến VAR (7 ngày · chiến lược `component`)
- **Day 29** [concept · 60p · 🖼️ `diagram_mermaid`]: Phân Biệt Cốt Tử `Calculated Column` (`Row Context` Tĩnh Tốn RAM) Với `Explicit Measure` (`Filter Context` Động) — Tại Sao Tỷ Lệ % Phải Luôn Là Measure?
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhóm Hàm Duyệt Từng Dòng `Iterator` (`SUMX`, `AVERAGEX`, `MINX`, MAXX, RANKX): Tính Doanh Thu Từ Số Lượng × Đơn Giá Không Cần Tạo Cột Phụ
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trái Tim Của `DAX` — Hàm `CALCULATE` & Cơ Chế Chuyển Đổi Ngữ Cảnh (`Context Transition` Khi Gọi `Measure` Bên Trong Một Vòng Lặp Dòng)
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Tinh Vi Bộ Lọc Với `REMOVEFILTERS`, `ALL`, `ALLSELECTED`, `ALLEXCEPT` & Giữ Ngữ Cảnh Giao Thoa Bằng KEEPFILTERS
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kích Hoạt Quan Hệ Ngủ Đông Bằng `USERELATIONSHIP` (Ngày Đặt Hàng vs Ngày Xuất Hóa Đơn), Quan Hệ Ảo Chiều Khác Độ Hạt `TREATAS` & Biến `VAR ... RETURN`
- **Day 34** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kinh Điển Trong `DAX`: Dòng Tổng Cộng `Grand Total` Không Bằng Tổng Các Dòng Con (`HASONEVALUE` / `SUMX(VALUES(...))`) & Lọc Trực Tiếp Bảng Fact
- **Day 35** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `Star Schema`, Bảng `DimDate`, Hàm Lặp `SUMX/RANKX`, `CALCULATE` & TREATAS

## Chương 4: Chương 4: `DAX Time Intelligence`, Phân Tích `Cohort / Pareto`, Báo Cáo Tự Do Với `Cube Functions`, `Dataflows` & Đồ Án Khóa 2 (Day 36–46 · Độ khó 2/5)
> **Mục tiêu:** Chinh phục các thước đo phân tích kinh doanh cao cấp nhất và kết hợp sức mạnh Data Model với bố cục trình bày linh hoạt của bảng tính tài chính.
### Unit: Time Intelligence chuẩn & Lịch tài chính tùy chỉnh (YTD/YoY/Rolling 12M), Phân tích ABC Pareto 80/20 & Giữ chân khách hàng, Hàm CUBEVALUE & RLS/Dataflows (6 ngày · chiến lược `component`)
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bộ Chỉ Số Biến Động Thời Gian Chuẩn: Lũy Kế Đầu Năm `TOTALYTD`, Cùng Kỳ Năm Trước `SAMEPERIODLASTYEAR`, Tăng Trưởng `YoY%` & Trượt 12 Tháng `MAT`
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thời Gian Nâng Cao: Số Dư Bán Cộng Tính (`Semi-Additive` Tồn Kho / Số Dư Tiền Cuối Kỳ `LASTNONBLANKVALUE`) & Lịch Tuần Bán Lẻ `4-4-5` Không Chuẩn
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Động `ABC / Pareto 80-20` Tập Sản Phẩm Chủ Lực, Khách Hàng Mới vs Quay Lại (`New vs Returning`) & Giỏ Hàng Mua Kèm (`Basket Analysis`)
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phóng Bố Cục Khỏi Khung `PivotTable` Bằng Bộ Hàm `CUBEMEMBER`, `CUBEVALUE`, `CUBESET`: Trình Bày Báo Cáo Tài Chính Chuẩn TT200/IFRS 2025–2026
- **Day 40** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Triển Khai Nhóm Doanh Nghiệp: Dùng Chung Tầng Chuẩn Hóa Với `Dataflows`, Phân Quyền Từng Dòng `Row-Level Security (RLS)` & Chẩn Đoán `DAX Studio`
- **Day 41** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 2: Kiểm Chứng Đường Ống `Power Query M` → `Star Schema` → `DAX Time/Pareto` → Báo Cáo `CUBEVALUE`
### Unit: Đồ án Cuối Khóa 2 (5 ngày): Hệ thống BI Tự động Hợp nhất Bán hàng – Tồn kho – Lợi nhuận & Đối chiếu Ngân sách Đa Chi nhánh (5 ngày · chiến lược `component`)
- **Day 42** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 1/5): Xây Dựng Tầng `Power Query Staging` Hút Tự Động Thư Mục Nhật Ký Bán Hàng, Sổ Nhập Xuất Kho, Tỷ Giá API & Bảng Cách Ly Lỗi
- **Day 43** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 2/5): Kiến Tạo Mô Hình `Star Schema` Đa Bảng Sự Kiện (`FactSales`, `FactInventory`, `FactBudget`) Nối Chung 5 Bảng Chiều & DimDate
- **Day 44** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 3/5): Phát Triển Bộ 25 Chỉ Số `DAX` Lõi: Doanh Thu Thuần, Giá Vốn, Lãi Gộp, `YTD / YoY%`, Thực Hiện vs Ngân Sách (`TREATAS`) & Tồn Kho Cuối Kỳ
- **Day 45** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 4/5): Phân Tích Biến Động Lợi Nhuận Theo 3 Nhân Tố (`Price – Volume – Mix Variance`) & Phân Hạng `ABC Pareto` Sản Phẩm / Khách Hàng
- **Day 46** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 (Ngày 5/5): Hoàn Thiện Báo Cáo Tài Chính `CUBEVALUE` + `Executive BI Cockpit` Đa Trang, Kiểm Chứng Hiệu Năng Làm Mới `< 5 Giây` & Bàn Giao
