# Giáo trình: Khóa 3: IM-Workflow Chuyên Sâu, Plugin Xử Lý Duyệt, FormatCreator / IM-FormaDesigner, IM-BIS & IM-LogicDesigner

- **Lĩnh vực:** NTT Data IM-Workflow Engine, Workflow Plugins, FormatCreator, IM-FormaDesigner, IM-BIS & IM-LogicDesigner
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 45 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Thiết kế và vận hành mọi lưu đồ phê duyệt phức tạp trên IM-Workflow bao gồm rẽ nhánh động, duyệt song song, ủy quyền và cứu hộ đơn treo.
- Lập trình thành thạo bộ Plugin mở rộng IM-Workflow bằng Java/SSJS đồng bộ giao dịch nguyên tử với bảng nghiệp vụ và duyệt hàng loạt.
- Xây dựng biểu mẫu điện tử nhiều dòng chi tiết bằng IM-FormaDesigner kết hợp Custom Script và liên kết quy trình qua IM-BIS.
- Tự động hóa luồng xử lý nghiệp vụ và kết nối REST/SOAP với hệ thống kế toán/ERP bên ngoài bằng IM-LogicDesigner.

## Chương 1: Chương 1: Trái Tim Phê Duyệt `IM-Workflow` — Kiến Trúc `Flow / Route / Matter`, Nút Duyệt Đa Cấp, Rẽ Nhánh Động & Ủy Quyền (Day 1–13 · Độ khó 2/5)
> **Mục tiêu:** Nắm trọn cơ chế vận hành bên trong động cơ phê duyệt đơn từ nổi tiếng nhất của intra-mart từ thiết kế lưu đồ đến xử lý mọi tình huống nghiệp vụ đặc thù Nhật Bản.
### Unit: Mô hình dữ liệu Flow / Version / Route / Node / Matter, Thiết kế lưu đồ duyệt tuần tự – song song (AND/OR), Nút động & Rẽ nhánh theo điều kiện (7 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Động Cơ `IM-Workflow`: Mối Quan Hệ Giữa `Flow` (Phiên Bản Quy Trình), `Route` (Lưu Đồ), `Node` (Nút) & Matter (案件 Hồ Sơ Đơn)
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Lưu Đồ Phê Duyệt Đa Cấp Chuẩn Nhật (`申請` Khởi Tạo → `承認` Trưởng Nhóm → Trưởng Phòng → `最終承認` Giám Đốc & `確認` Xác Nhận)
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Nút Duyệt Song Song (`Horizontal / AND-OR Split`) & Nút Duyệt Mở Rộng Dọc (`Vertical Multi-Approver`) Cho Hội Đồng Thẩm Định
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Rẽ Nhánh Lưu Đồ Tự Động (`Branch Start / End`) Theo Hạn Mức Số Tiền & Loại Chi Phí Dựa Trên Tham Số Nghiệp Vụ `Matter Property`
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Công Người Duyệt Động Theo `Common Master`: Tự Tìm Đúng Trưởng Phòng Trực Tiếp Của Người Nộp Đơn Kể Cả Khi Kiêm Nhiệm
- **Day 6** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Nghiệp Vụ Đặc Thù Thực Tế: Ủy Quyền Duyệt Thay Khi Đi Vắng (`代理` `Act/Deputy`), Người Nộp Tự Rút Đơn (`引戻し`) & Trả Lại Sửa (`差戻し`)
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Quyền Xem Tham Khảo Hồ Sơ (`参照者` `Matter Reference`) & Giao Diện Ký Duyệt Nhanh Trên Điện Thoại (`Workflow for Smartphone`)
### Unit: Giải phẫu bảng imw_t_actv_matter / imw_t_cpl_matter, Quản trị can thiệp đơn treo (Quản trị viên chuyển nút/đổi người duyệt) & Đối chiếu im-BPM (6 ngày · chiến lược `component`)
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Hệ Thống Bảng `imw_t_actv_matter`, `imw_t_cpl_matter` & Bảng Tác Vụ Chờ Duyệt Để Viết Truy Vấn Tra Cứu Tốc Độ Cao
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thao Tác Quản Trị Cứu Hộ Đơn Treo: Chuyển Quyền Người Xử Lý Nút Đang Chờ, Nhảy Nút Khẩn Cấp (`Node Move`) & Lưu Vết Lý Do Can Thiệp
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến Mẫu Thư Thông Báo Tự Động Của `IM-Workflow` (Có Đường Dẫn Mở Thẳng Đơn) & Tác Vụ Nhắc Duyệt Đơn Quá Hạn `SLA`
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Đối Chiếu `IM-Workflow` (Duyệt Đơn Con Người) Với `im-BPM` (`BPMN 2.0` Quy Trình Tự Động Liên Hệ Thống): Khi Nào Phối Hợp Cả Hai?
- **Day 12** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thiết Kế Lưu Đồ `IM-Workflow`: Nút Rỗng Không Tìm Thấy Người Duyệt (`Empty Approver`), Vòng Lặp Trả Lại Vô Tận & Sửa Trực Tiếp Phiên Bản Đang Chạy
- **Day 13** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Lưu Đồ Đa Cấp, Rẽ Nhánh Hạn Mức, Ủy Quyền, Cứu Hộ Đơn Treo & Truy Vấn Bảng `imw_t_*`

## Chương 2: Chương 2: Lập Trình Mở Rộng `IM-Workflow` — Màn Hình Nghiệp Vụ Tùy Chỉnh, `ActionProcess` / `ArriveProcess` / `MatterEndProcess` & Đồng Bộ Giao Dịch (Day 14–24 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững kỹ nghệ viết mã Java / SSJS gắn trực tiếp vào từng sự kiện bấm nút của IM-Workflow để cập nhật dữ liệu nghiệp vụ trong cùng một giao dịch nguyên tử.
### Unit: Lập trình màn hình Apply / Approve / Detail tùy chỉnh, ActionProcess (xử lý khi bấm nút), ArriveProcess, MatterEndProcess & AuthUserPlugin (6 ngày · chiến lược `component`)
- **Day 14** [concept · 60p · 🖼️ `diagram_mermaid`]: Hợp Đồng Giao Tiếp Giữa Màn Hình Tùy Chỉnh (`Apply` / `Reapply` / `Approve` / `Detail`) Với Hộp Thoại Xử Lý Chuẩn Của IM-Workflow
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `ActionProcess` (`Java` / `SSJS`): Lưu & Cập Nhật Bảng Nghiệp Vụ Trong Cùng Giao Dịch Khi Bấm `Nộp Đơn`, Phê Duyệt Hoặc Từ Chối
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `ArriveProcess` (Khi Hồ Sơ Tới Nút) & `MatterEndProcess` (Khi Hoàn Tất Toàn Tuyến): Khóa Ngân Sách Tạm Thời Và Phát Hành Đơn Chính Thức
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết `Authority / Target Plugin` Tùy Chỉnh: Xác Định Người Duyệt Động Từ Bảng Chủ Nhiệm Dự Án (`Project Manager`) Ngoài Cơ Cấu Phòng Ban
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Lưu Nháp (`Temporary Save` `一時保存`), Đính Kèm Chứng Từ Theo Từng Bước Duyệt & Khóa Chỉnh Sửa Trường Dữ Liệu Theo Mã Nút
- **Day 19** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Lập Trình `IM-Workflow Plugin`: Tự Mở Giao Dịch Mới Gây Lệch Pha Trạng Thái Đơn, Gọi API Mạng Chậm Trong `ActionProcess` & Quên Xử Lý `Pullback`
### Unit: Sử dụng IM-Workflow Programming API khởi tạo đơn tự động từ hệ thống khác, Phê duyệt hàng loạt (Batch Approval) & Kiểm thử tự động luồng duyệt (5 ngày · chiến lược `component`)
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khởi Tạo Hồ Sơ `IM-Workflow` Tự Động Bằng Mã Lập Trình (`ApplyManager` API): Tự Động Sinh Đơn Duyệt Khi Nhận Yêu Cầu Từ Hệ Thống Ngoài
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Màn Hình Phê Duyệt Hàng Loạt (`一括承認` `Bulk Approval`) Cho Lãnh Đạo: Kiểm Tra Quyền Từng Hồ Sơ, Ghi Lý Do & Xử Lý Lỗi Từng Phần
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Khung Hiển Thị Lịch Sử Ký Duyệt Trực Quan (`Approval Stamp / Hanko Box` & `Timeline`): Con Dấu Đỏ Kiểu Nhật Kèm Giờ Ký & Ý Kiến
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Tự Động Toàn Tuyến `IM-Workflow` Bằng Kịch Bản Giả Lập Đa Vai Trò: Kiểm Chứng Cả Nhánh Duyệt Xuôi, Trả Lại Sửa Và Từ Chối
- **Day 24** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng `ActionProcess`, `MatterEndProcess`, `TargetPlugin`, Duyệt Hàng Loạt & Giao Dịch Đồng Bộ

## Chương 3: Chương 3: Biểu Mẫu Điện Tử Không Cần Code Với `FormatCreator` (`Ver.7.2`), `IM-FormaDesigner` & Liên Kết Quy Trình `IM-BIS` (`iAP`) (Day 25–32 · Độ khó 2/5)
> **Mục tiêu:** Tăng tốc độ phát triển màn hình đơn từ lên gấp 5 lần bằng bộ công cụ thiết kế biểu mẫu trực quan kéo thả kết hợp kịch bản tùy biến linh hoạt.
### Unit: Đối chiếu FormatCreator (Ver.7.2) với IM-FormaDesigner (iAP), Thiết kế bố cục Responsive, Bảng chi tiết nhiều dòng (GridTable) & Tự sinh bảng DB (8 ngày · chiến lược `component`)
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: Từ `FormatCreator` (`Ver.7.2`) Đến `IM-FormaDesigner` (`iAP`): Cơ Chế Tự Sinh Bảng Lưu Trữ Dữ Liệu Đơn & Quản Lý Phiên Bản Biểu Mẫu
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Biểu Mẫu Có Bảng Chi Tiết Nhiều Dòng (`GridTable`), Hộp Chọn Tổ Chức/Nhân Sự Chuẩn & Công Thức Tính Tổng Thành Tiền Tự Động
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Quy Tắc Kiểm Tra Hợp Lệ & Ẩn/Hiện – Khóa Ô Nhập Động Theo Trạng Thái Nút Duyệt Trên `IM-FormaDesigner`
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Giới Hạn Kéo Thả Bằng `Forma Custom Script` (`Client JS` & `Server Action Script`): Kiểm Tra Tồn Kho & Hạn Mức Tức Thì
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Liên Kết Biểu Mẫu Vào Lưu Đồ Duyệt Với `IM-BIS` (`Business Integrator`): Gắn Nguồn Dữ Liệu Ngoài (`External DataSource`) Không Cần Viết Java
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Hình Hộp Đính Kèm Tệp Chứng Từ, Nút Nhập/Xuất Dòng Bảng Lưới Từ `CSV / Excel` & In Biểu Mẫu Trực Tiếp Trên `IM-FormaDesigner`
- **Day 31** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `IM-FormaDesigner` & `IM-BIS`: Đổi Kiểu Cột Trên Biểu Mẫu Đã Có Đơn Thật, Chậm Tải Khi `GridTable` Quá 200 Dòng & Xung Đột Sự Kiện
- **Day 32** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Thiết Kế `IM-FormaDesigner`, Bảng Chi Tiết `GridTable`, `Custom Script` & Liên Kết `IM-BIS`

## Chương 4: Chương 4: Tự Động Hóa Luồng Nghiệp Vụ Hậu Trường Với `IM-LogicDesigner` (`REST` / `SOAP` / `SQL`) & Đồ Án Tốt Nghiệp Khóa 3 (Day 33–45 · Độ khó 2/5)
> **Mục tiêu:** Hoàn thiện mảnh ghép tự động hóa không ranh giới trên iAP: kéo thả luồng xử lý dữ liệu hậu trường, kết nối API ngoài và tổng hợp vào đồ án công tác phí đầu-cuối.
### Unit: Kiến trúc IM-LogicDesigner, Biến đổi dữ liệu Mapping/JSON, Gọi SQL & REST/SOAP API ngoài, Viết User-Defined Task bằng Java/SSJS & Gắn vào IM-BIS/Workflow (8 ngày · chiến lược `component`)
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `IM-LogicDesigner`: Thiết Kế `Logic Flow`, Định Nghĩa Đầu Vào/Đầu Ra, Ánh Xạ Biểu Thức (`Mapping`), Vòng Lặp & Rẽ Nhánh
- **Day 34** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kết Nối Cơ Sở Dữ Liệu (`SQL Task`), Gọi Dịch Vụ Ngoài (`REST` / `SOAP Request Task`) & Xuất Điểm Cuối `Logic Flow` Thành REST API
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kích Hoạt Tự Động `Logic Flow` Theo Lịch `JobScheduler Trigger` & Kiểm Soát Phạm Vi `Transaction` Khi Một Luồng Ghi Nhiều Bảng
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Khối Tác Vụ Tự Định Nghĩa (`User-Defined Java / Script Task`) Cho `IM-LogicDesigner`: Đóng Gói Thuật Toán Phức Tạp Cho Đội Ngũ Tái Dùng
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gắn `Logic Flow` Trực Tiếp Vào Sự Kiện Nút Duyệt Của `IM-BIS` / `IM-Workflow` & Bắt Lỗi Ngoại Lệ (`Error Boundary`) Tự Gửi Cảnh Báo
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Đơn Vị Cho `Logic Flow` Bằng Bộ Dữ Liệu Đầu Vào Mẫu & Giả Lập Phản Hồi Dịch Vụ Ngoài Trước Khi Đưa Lên Môi Trường Thật
- **Day 39** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `IM-LogicDesigner`: Vòng Lặp Gọi Truy Vấn Đơn Lẻ (`N+1 SQL Task`), Quá Tải Bộ Nhớ Khi Ánh Xạ Mảng Lớn & Quản Lý Phiên Bản Luồng
- **Day 40** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Phối Hợp Nhịp Nhàng `IM-Workflow` + `IM-FormaDesigner` + `IM-BIS` + `IM-LogicDesigner`
### Unit: Đồ án Cuối Khóa 3 (5 ngày): Hệ thống Đề xuất Tạm ứng & Quyết toán Công tác phí Tự động hóa Đầu-Cuối (5 ngày · chiến lược `component`)
- **Day 41** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 1/5): Thiết Kế Bộ Đôi Biểu Mẫu `IM-FormaDesigner` (Đơn Xin Công Tác Tạm Ứng & Đơn Quyết Toán Chi Phí Đa Dòng) Năm 2025–2026
- **Day 42** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 2/5): Thiết Kế Lưu Đồ `IM-Workflow` Rẽ Nhánh Công Tác Nội Địa / Quốc Tế, Kiểm Soát Hạn Mức & Ủy Quyền Duyệt Thay
- **Day 43** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 3/5): Viết `Workflow Plugin` & `Custom Script` Kiểm Tra Quỹ Phòng Ban Thời Gian Thực, Khóa Tạm Ứng & Đối Trừ Khi Quyết Toán
- **Day 44** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 4/5): Xây Dựng `IM-LogicDesigner Flow` Tự Sinh Bút Toán Thanh Toán (Chuẩn TT200 2025–2026) & Đẩy Sang Hệ Kế Toán Qua `REST API`
- **Day 45** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 5/5): Kiểm Thử Toàn Tuyến 6 Kịch Bản (Duyệt Xuôi, Vượt Định Mức, Trả Lại Sửa, Duyệt Thay, Hủy Chuyến) & Đóng Gói
