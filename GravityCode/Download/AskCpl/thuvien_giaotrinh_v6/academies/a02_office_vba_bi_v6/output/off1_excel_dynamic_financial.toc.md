# Giáo trình: Khóa 1: Tư Duy Bảng Tính Chuẩn Hóa, XLOOKUP, Mảng Động (LET/LAMBDA), PivotTable & Mô Hình Tài Chính Doanh Nghiệp

- **Lĩnh vực:** Modern Excel 365 Architecture, Dynamic Arrays, LAMBDA Functional Formulas, Pivot Dashboards & 3-Statement Financial Modeling
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 50 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tổ chức sổ tính phân tầng chuẩn mực, làm chủ định dạng số 4 ngăn, tọa độ hỗn hợp, Excel Table và xử lý chuỗi – ngày làm việc.
- Thay thế hoàn toàn công thức cũ dễ gãy bằng XLOOKUP, mảng tràn FILTER/VSTACK và tự định nghĩa hàm nghiệp vụ bằng LET & LAMBDA.
- Xây dựng biểu mẫu kiểm soát nhập liệu chặt chẽ, biểu đồ Waterfall/Gantt và Dashboard quản trị tương tác mượt bằng Slicer.
- Thiết kế hoàn chỉnh mô hình thẩm định dự án XNPV/XIRR, lịch vay – khấu hao và 3 Báo cáo Tài chính liên kết chuẩn TT200/IFRS 2025–2026.

## Chương 1: Chương 1: Tư Duy Thiết Kế Bảng Tính Chuẩn Hóa, Tham Chiếu Cấu Trúc `Excel Table` & Xử Lý Chuỗi – Ngày Giờ Hiện Đại (Day 1–14 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng nền móng vững chắc từ con số 0: xóa bỏ thói quen trộn ô tùy tiện, làm chủ kiểu dữ liệu gốc, tham chiếu tọa độ và bộ hàm chuỗi – thời gian thế hệ mới.
### Unit: Kiến trúc sổ tính 3 lớp (Input – Calculation – Output), Kiểu dữ liệu thô vs NumberFormat, Tham chiếu $/F4 & Excel Structured Table (Ctrl+T) (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Sổ Tính Chuyên Nghiệp Ba Tầng (`Input` Nhập Liệu – `Engine` Tính Toán – `Output` Báo Cáo) & Quy Chuẩn Màu Sắc Phố Wall
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Chất Năm Kiểu Dữ Liệu Hạt Nhân Trong `Excel` & Nghệ Thuật Định Dạng Hiển Thị Bốn Ngăn (`Custom NumberFormat`) Không Làm Đổi Giá Trị Số
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Phím Tắt Điều Hướng & Thao Tác Tốc Độ Cao Không Dùng Chuột (`Ctrl+Arrow`, `Ctrl+Shift+L`, `Alt+E+S`, `Ctrl+Enter`, F5 Special)
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Tọa Độ Tham Chiếu Tương Đối, Tuyệt Đối & Hỗn Hợp (`A1`, `$A$1`, `$A1`, `A$1`) Trên Bảng Tính Hai Chiều
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Vùng Dữ Liệu Rời Thành Bảng Cấu Trúc `Excel Table` (`Ctrl+T`) & Quản Lý Vùng Đặt Tên Động Qua `Name Manager`
- **Day 6** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hủy Diệt Bảng Tính: Tai Họa Trộn Ô (`Merge & Center` Thay Bằng `Center Across Selection`) & Con Số Bị Lưu Nhầm Dạng Chuỗi
### Unit: Hàm logic IF/IFS/SWITCH/IFERROR, Bộ hàm chuỗi hiện đại TEXTSPLIT/TEXTBEFORE/TEXTAFTER & Xử lý ngày làm việc WORKDAY.INTL/EOMONTH (8 ngày · chiến lược `component`)
- **Day 7** [concept · 60p · 🖼️ `diagram_mermaid`]: Tư Duy Logic Đa Điều Kiện Sạch Sẽ Với `IFS`, `SWITCH`, `AND/OR/XOR` & Kỹ Thuật Nhân Mảng Logic `TRUE/FALSE` Thay Thế IF Lồng Sâu
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phòng Thủ Lỗi Công Thức Có Chọn Lọc Với `IFNA`, `IFERROR`, `ISNUMBER` — Tại Sao Bọc `IFERROR` Tràn Lan Dễ Che Giấu Sai Sót Nghiêm Trọng?
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Chuỗi Thế Hệ Mới: Bóc Tách Mã Chứng Từ & Địa Chỉ Bằng `TEXTBEFORE`, `TEXTAFTER`, `TEXTSPLIT` Và Ghép Nối Có Bỏ Ô Trống Với `TEXTJOIN`
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Hóa Văn Bản Tiếng Việt & Mã Định Danh Cố Định Với `TRIM`, `CLEAN`, `SUBSTITUTE`, `PROPER`, LEFT/MID/RIGHT & Định Dạng Chuỗi TEXT
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Chất Số Nguyên Ngày Tháng (`Serial Date`) & Nhóm Hàm Chu Kỳ Tài Chính `DATE`, `EDATE`, `EOMONTH`, YEARFRAC, DATEDIF
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tính Tiến Độ Giao Hàng & Tuổi Nợ Thực Tế Trừ Thứ Bảy/Chủ Nhật Và Lịch Nghỉ Lễ Việt Nam Bằng `WORKDAY.INTL` & `NETWORKDAYS.INTL`
- **Day 13** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Ngày Tháng Đảo Ngược `DD/MM/YYYY` ↔ `MM/DD/YYYY` Khi Nhập CSV Quốc Tế & Xử Lý Giờ Ca Đêm Qua Mốc `00:00`
- **Day 14** [review · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Hóa Chương 1: Kiểm Định Thiết Kế Sổ Tính 3 Tầng, `Excel Table`, Tham Chiếu Hỗn Hợp & Bộ Hàm Chuỗi – Thời Gian

## Chương 2: Chương 2: Thống Kê Đa Điều Kiện, Tra Cứu Hiện Đại (`XLOOKUP` / `INDEX-MATCH`) & Cuộc Cách Mạng Mảng Động (`FILTER`, `LET`, `LAMBDA`, `REDUCE`) (Day 15–28 · Độ khó 2/5)
> **Mục tiêu:** Bước nhảy vọt biến Excel thành môi trường lập trình hàm thực thụ: một công thức duy nhất tự tràn kết quả cho cả báo cáo và tự tạo hàm nghiệp vụ riêng không cần mở VBA.
### Unit: Nhóm hàm SUMIFS/COUNTIFS/MAXIFS, Tra cứu XLOOKUP hai chiều & xấp xỉ bậc thang, Tổ hợp kinh điển INDEX/XMATCH & Tra cứu đa điều kiện (6 ngày · chiến lược `component`)
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Số Liệu Đa Điều Kiện Với `SUMIFS`, `COUNTIFS`, `AVERAGEIFS`, `MINIFS/MAXIFS` Kèm Ký Tự Đại Diện * / ? & Khoảng Ngày Động
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Toàn Diện `XLOOKUP`: Tra Cứu Ngược Trái, Giá Trị Mặc Định Khi Không Thấy, Tìm Từ Cuối Lên (`search_mode = -1`) Lấy Đơn Giá Mới Nhất
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tra Cứu Hai Chiều (`XLOOKUP` Lồng `XLOOKUP`) & Dò Bậc Thang Thuế/Chiết Khấu (`match_mode = -1 / 1`) Không Cần Chuỗi `IF` Dài
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổ Hợp Kinh Điển `INDEX + XMATCH / MATCH` Tương Thích Ngược Cao & Kỹ Thuật Tham Chiếu Động Tới Nhiều Bảng Theo Tên Chọn
- **Day 19** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tra Cứu Theo Nhiều Khóa Kết Hợp (Mã Hàng + Mã Kho + Lô Sản Xuất) & Gỡ Bẫy Lệch Kiểu/Trùng Khóa Khiến Kết Quả Tổng Sai Lệch Ngầm
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Hành Tổng Hợp Tra Cứu & Thống Kê: Xây Dựng Bảng Tính Lương – Phụ Cấp – Thuế TNCN Lũy Tiến Năm 2025–2026 Hoàn Toàn Tự Động
### Unit: Động cơ mảng tràn Spill (#), FILTER/UNIQUE/SORT/SEQUENCE, VSTACK/CHOOSECOLS, Biến cục bộ LET, Hàm tự tạo LAMBDA & BYROW/REDUCE/GROUPBY (8 ngày · chiến lược `component`)
- **Day 21** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Tràn Mảng Động (`Spill Range #`): Trích Lọc Tức Thì Danh Sách Độc Nhất & Sắp Xếp Đa Điều Kiện Với `FILTER`, `UNIQUE`, `SORT`, SORTBY
- **Day 22** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tạo Lưới Lịch Động Với `SEQUENCE` & Nhào Nặn Hình Dáng Bảng Bằng `VSTACK`, `HSTACK`, `CHOOSECOLS`, TAKE, DROP, TOCOL
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Khai Báo Biến Trung Gian Với `LET`: Xóa Bỏ Việc Tính Lặp Cùng Một Biểu Thức Nặng 3–4 Lần Và Giúp Công Thức Dài Trở Nên Tự Giải Thích
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Công Thức Riêng Thành Hàm Tái Sử Dụng Toàn Sổ Tính Bằng `LAMBDA` (Không Cần `.xlsm` Hay Bật Macro): Đệ Quy & Tham Số Tùy Chọn `[x]`
- **Day 25** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Hàm Bậc Cao Trên Mảng Với `MAP`, `BYROW`, `BYCOL`, `SCAN` (Lũy Kế Động) & REDUCE (Gom Gộp Đa Bảng Phức Tạp)
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nhóm Hàm Tổng Hợp Thế Hệ Mới Nhất `GROUPBY`, `PIVOTBY`, `PERCENTOF` & Biểu Thức Chính Quy Thuần Công Thức `REGEXEXTRACT / REGEXTEST`
- **Day 27** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Mảng Động: Lỗi Cản Đường Tràn `#SPILL!`, Đặt Mảng Động Bên Trong `Excel Table` & Tránh Hàm Dễ Bay Hơi (`OFFSET`, `INDIRECT`) Gây Đơ Máy
- **Day 28** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `XLOOKUP`, Mảng Tràn `FILTER/VSTACK`, Hàm Tự Tạo `LET/LAMBDA` & `GROUPBY/PIVOTBY`

## Chương 3: Chương 3: Kiểm Soát Nhập Liệu `Data Validation`, Tô Màu Logic `Conditional Formatting`, `PivotTable` Chuyên Sâu & `Dashboard` Quản Trị (Day 29–37 · Độ khó 2/5)
> **Mục tiêu:** Biến các bảng con số khô khan thành hệ thống nhập liệu chống sai sót từ gốc và bảng điều khiển trực quan giúp ban giám đốc nắm bắt điểm nóng trong 5 giây.
### Unit: Data Validation danh sách phụ thuộc đa cấp & công thức chặn sai, Conditional Formatting theo dòng, Biểu đồ tiến độ Gantt trên ô & Icon KPI (4 ngày · chiến lược `component`)
- **Day 29** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế `Data Validation` Chuyên Sâu: Danh Sách Thả Xuống Phụ Thuộc Đa Cấp (Tỉnh → Quận/Phường) Kết Hợp Mảng Động & Chặn Nhập Trùng Mã Hóa Đơn
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Định Dạng Có Điều Kiện Bằng Công Thức (`Conditional Formatting`): Tô Sáng Toàn Dòng Theo Trạng Thái & Dựng Sơ Đồ Tiến Độ Dự Án `Gantt Chart` Trên Lưới Ô
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Thẻ Chỉ Số `KPI Cards`, Biểu Đồ Thu Nhỏ Trong Ô (`Sparklines` Xu Hướng 12 Tháng) & Thang Màu Nhiệt Độ Không Gây Nhiễu Thị Giác
- **Day 32** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Vỡ Vụn Hàng Nghìn Quy Tắc `Conditional Formatting` Do Sao Chép Dán (`Copy-Paste Rule Fragmentation`) Làm Nặng Tệp Excel
### Unit: PivotTable chuẩn Tabular, Grouping & Calculated Fields, Slicer/Timeline liên kết đa bảng, GETPIVOTDATA & Biểu đồ Waterfall / Combo Dashboard (5 ngày · chiến lược `component`)
- **Day 33** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PivotTable` Chuẩn Thực Chiến: Bố Cục Dạng Bảng (`Tabular Layout`), Gom Nhóm Khung Giá/Tháng – Quý & Hiển Thị Tỷ Trọng `% of Parent / Running Total`
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Phối Đa Bảng `Pivot` Qua `Slicer` + `Timeline` Dùng Chung (`Report Connections`) & Hút Số Vào Biểu Mẫu Cố Định Bằng GETPIVOTDATA
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Vẽ Biểu Đồ Thuyết Trình Ban Giám Đốc: Biểu Đồ Thác Nước (`Waterfall` Cầu Nối Lợi Nhuận), `Combo Chart` Hai Trục & Nhãn Động Tự Nổi Đỉnh/Đáy
- **Day 36** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `PivotTable`: Nhân Đôi Bộ Đệm `PivotCache` Làm Phình Dung Lượng Tệp Gấp 3 Lần & Rác Mục Cũ Đã Xóa Còn Nằm Trong Bộ Lọc
- **Day 37** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `Data Validation`, `Conditional Formatting`, `PivotTable`, `GETPIVOTDATA` & Thiết Kế Dashboard

## Chương 4: Chương 4: Mô Hình Tài Chính & Dòng Tiền Doanh Nghiệp Chuẩn `TT200 / IFRS 2025–2026`, Phân Tích Kịch Bản `Solver` & Đồ Án Khóa 1 (Day 38–50 · Độ khó 2/5)
> **Mục tiêu:** Ứng dụng sức mạnh bảng tính vào bài toán cốt tử của doanh nghiệp: thẩm định dự án đầu tư, lập lịch vay nợ – khấu hao và xây dựng mô hình 3 báo cáo tài chính tự cân bằng.
### Unit: Thẩm định dự án XNPV/XIRR, Lịch vay nợ PMT/IPMT/PPMT, Khấu hao TSCĐ & Thuê tài sản (TT200/IFRS 16 2025–2026) & Mô hình 3 báo cáo liên kết (4 ngày · chiến lược `component`)
- **Day 38** [concept · 60p · 🖼️ `diagram_mermaid`]: Toán Tài Chính Thẩm Định Dự Án Đầu Tư Thực Tế: Tại Sao Phải Dùng `XNPV` & `XIRR` (Theo Ngày Giải Ngân Thực) Thay Cho `NPV` / `IRR` Đều Kỳ?
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Lịch Trả Nợ Vay Ngân Hàng Đa Gói (`PMT`, `IPMT`, `PPMT`, Ân Hạn Gốc) & Bảng Khấu Hao TSCĐ `Corkscrew` (Chuẩn TT200/TT45 & IFRS 2025–2026)
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dự Phóng Vốn Lưu Động Hoạt Động Theo Số Ngày Vòng Quay: Phải Thu (`DSO`), Tồn Kho (`DIO`), Phải Trả (`DPO`) & Chu Kỳ Tiền Mặt (`CCC`)
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Trọn Vẹn Mô Hình Ba Báo Cáo Tài Chính (`KQKD P&L` ↔ `Cân Đối Kế Toán BS` ↔ `Lưu Chuyển Tiền Tệ Gián Tiếp CF` Chuẩn TT200/IFRS 2025–2026)
### Unit: Phân tích độ nhạy Data Table, Scenario Manager (Base/Best/Worst), Goal Seek, Tối ưu hóa Solver, Kiểm toán công thức & Đồ án Cuối Khóa 1 (5 ngày) (9 ngày · chiến lược `component`)
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Độ Nhạy Hai Chiều (`2D Data Table`), Công Tắc Kịch Bản (`Base / Upside / Downside Case` Với `INDEX`) & Tìm Điểm Hòa Vốn Bằng `Goal Seek`
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bài Toán Tối Ưu Hóa Phân Bổ Nguồn Lực Có Ràng Buộc Bằng `Excel Solver` (`Simplex LP`): Cực Đại Lợi Nhuận Dưới Giới Hạn Giờ Máy & Tồn Kho
- **Day 44** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Mô Hình Tài Chính & Gỡ Bẫy Tham Chiếu Vòng (`Circular Reference` Giữa Lãi Vay Thấu Chi Và Tiền Cuối Kỳ) Bằng Công Tắc Ngắt Mạch
- **Day 45** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 1: Kiểm Chứng Thẩm Định `XNPV/XIRR`, Mô Hình 3 Báo Cáo, Phân Tích Độ Nhạy & Tối Ưu `Solver`
- **Day 46** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 1/5): Thiết Kế Kiến Trúc Sổ Kế Hoạch 36 Tháng, Trang Giả Định Kinh Tế Vĩ Mô & Động Cơ Dự Báo Doanh Thu – Giá Vốn Bằng Mảng Động
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 2/5): Xây Dựng Lịch Định Biên Nhân Sự (`Headcount`), Chi Phí Hoạt Động `OPEX`, Khấu Hao `CAPEX` & Lịch Vay Trả Nợ Ngân Hàng
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 3/5): Khép Kín Ba Báo Cáo Tài Chính Tháng & Năm (`P&L`, `BS`, `Cash Flow` Chuẩn TT200/IFRS 2025–2026) Kèm Chuyển Lỗ Thuế TNDN
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 4/5): Định Giá Dòng Tiền Tự Do (`DCF / XNPV / XIRR`), Kịch Bản Chịu Đựng Khủng Hoảng (`Stress Test`) & Tối Ưu Ngân Sách Quảng Cáo `Solver`
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 1 (Ngày 5/5): Lắp Ráp Trang `Executive Dashboard` Tương Tác (`Waterfall`, `KPI Cards`, `Sparklines`, Công Tắc Kịch Bản) & Kiểm Toán Bàn Giao
