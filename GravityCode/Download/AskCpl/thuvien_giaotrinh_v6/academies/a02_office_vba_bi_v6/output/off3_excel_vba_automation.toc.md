# Giáo trình: Khóa 3: Tự Động Hóa Excel VBA Chuyên Nghiệp — Variant Arrays, Dictionary/OOP, UserForm, Word/Outlook/PDF, REST API, WinAPI 64-bit & Add-in .xlam

- **Lĩnh vực:** Enterprise Excel VBA Engineering, In-Memory Variant Arrays, Scripting.Dictionary, Class OOP, UserForms, COM Automation, REST APIs & .xlam Add-ins
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 4 Chương · 53 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Viết mã Excel VBA sạch chuẩn 64-bit, xử lý hàng trăm nghìn dòng dưới 1 giây bằng 2D Variant Array kết hợp Scripting.Dictionary.
- Tổ chức kiến trúc ứng dụng hướng đối tượng với Class Modules, đọc/ghi tệp tiếng Việt chuẩn UTF-8 và bẫy lỗi ghi nhật ký tập trung.
- Xây dựng UserForm đa tầng chuyên nghiệp không phụ thuộc ActiveX cũ và tự động hóa đồng bộ Word, Outlook, PowerPoint, PDF.
- Kết nối trực tiếp REST API/JSON, khai báo an toàn Windows API PtrSafe 64-bit và đóng gói tiện ích .xlam kèm thanh Ribbon XML quản lý trên Git.

## Chương 1: Chương 1: Môi Trường `VBE`, Ngôn Ngữ `VBA` Chuẩn Sạch, Mô Hình Đối Tượng `Excel` Không Dùng `.Select` & Mảng `2D Variant Array` Tốc Độ Ánh Sáng (Day 1–13 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng tư duy lập trình VBA chuyên nghiệp: loại bỏ hoàn toàn mã rác từ Macro Recorder, thao tác trực tiếp đối tượng và xử lý 100.000 dòng dưới 0,2 giây trong RAM.
### Unit: Cấu hình VBE chuyên nghiệp, Option Explicit, Kiểu dữ liệu Long/Currency/Date chuẩn 64-bit, Cấu trúc rẽ nhánh – vòng lặp & Sub/Function (ByVal vs ByRef) (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Thiết Lập Trình Biên Tập `Visual Basic Editor (VBE)` Chuẩn Kỹ Sư: Bật Cứng `Require Variable Declaration` (`Option Explicit`) & Cấu Trúc `Standard Module`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Kiểu Dữ Liệu `VBA` Chuẩn 64-Bit: Tại Sao Cấm Dùng `Integer` Cho Số Dòng (Phải Dùng `Long`), Dùng `Currency` Chống Sai Số Tiền Tệ & LongPtr
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Điều Khiển Sạch Trong `VBA`: `Select Case` Đa Dải Giá Trị, Vòng Lặp `For...Next Step -1` (Khi Xóa Dòng Từ Dưới Lên) & `Do While / Exit For`
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Thủ Tục `Sub` & Hàm `Function` Tái Sử Dụng: Cơ Chế Mặc Định Nguy Hiểm `ByRef` Của `VBA` Đối Chiếu ByVal, Tham Số Optional & ParamArray
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Chuỗi Tốc Độ Cao (`Mid$`, `Split`, `Join`, `InStrRev`), Hàm Thời Gian DateAdd / DateDiff & Viết Hàm Tự Tạo Trên Ô (UDF) Không Bay Hơi
- **Day 6** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Ngầm Của `VBA`: Toán Tử `IIf` Luôn Tính Cả Hai Nhánh Gây Chia Cho `0`, So Sánh Chuỗi Phân Biệt Hoa Thường (`Option Compare Text`) & Ô Lỗi #N/A
### Unit: Phân cấp Application -> Workbook -> Worksheet -> Range (CodeName), Tuyệt kỹ 2D Variant Array, Khóa Application Guard & Sự kiện Worksheet/Workbook Events (7 ngày · chiến lược `component`)
- **Day 7** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ Phân Cấp `Application` → `Workbook` (`ThisWorkbook` vs `ActiveWorkbook`) → Worksheet (Dùng CodeName Không Sợ Người Dùng Đổi Tên Nhãn Sheet)
- **Day 8** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thao Tác `Range` & `ListObject` (`Excel Table` Trong VBA) Tuyệt Đối Không Dùng `.Select` / .Activate: Tìm Dòng Cuối Chuẩn & Lọc Xuất AutoFilter
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tuyệt Kỹ Tăng Tốc Gấp 500 Lần: Đọc Trọn Vùng `Range` Vào Mảng 2 Chiều `Variant` Trong RAM, Biến Đổi Tốc Độ Cao & Đổ Ngược Ra Trang Tính Một Lần
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mẫu Thiết Kế Khóa & Khôi Phục Trạng Thái `Application` (`ScreenUpdating`, `Calculation`, `EnableEvents`, DisplayAlerts) An Toàn Mọi Nhánh Thoát
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Hướng Sự Kiện Trên `Worksheet` & `ThisWorkbook`: Tự Ghi Dấu Giờ Sửa, Lọc Theo Ô Đang Chọn & Chặn Lưu Sổ Khi Còn Thiếu Trường Bắt Buộc
- **Day 12** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Kinh Điển Khi Nạp `Range` Vào Mảng: Vùng Chỉ Có `1 Ô` Duy Nhất Không Trả Về Mảng Làm Sập `UBound` & Giới Hạn 65.536 Dòng Của `Application.Transpose`
- **Day 13** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Kiểu Chuẩn 64-Bit, Tham Chiếu `CodeName / ListObject`, Động Cơ `2D Variant Array` & Sự Kiện Trang Tính

## Chương 2: Chương 2: Kiến Trúc Bẫy Lỗi Tập Trung, Cấu Trúc `Scripting.Dictionary` / `RegExp`, Hệ Thống Tệp `UTF-8` & Lập Trình Hướng Đối Tượng `Class Modules` (Day 14–26 · Độ khó 2/5)
> **Mục tiêu:** Nâng cấp mã VBA từ các tập lệnh rời rạc lên kiến trúc phần mềm thực thụ: tra cứu băm O(1) trong bộ nhớ, xử lý tệp tiếng Việt chuẩn UTF-8 và đóng gói OOP.
### Unit: Kiến trúc bẫy lỗi On Error GoTo CleanFail + Ghi tệp .log, Công cụ Debug VBE, Làm chủ Scripting.Dictionary (Group By / Join trong RAM) & VBScript.RegExp (6 ngày · chiến lược `component`)
- **Day 14** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Bẫy Lỗi Chuẩn Sản Xuất (`On Error GoTo ErrHandler` → `CleanExit` + `Err.Raise` Nối Ngữ Cảnh) & Tự Động Ghi Nhật Ký Sự Cố Ra Tệp `.log`
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Gỡ Lỗi Chuyên Sâu Trong `VBE`: Biểu Thức Điều Kiện Trên `Watch Window` (`Break When Value Changes`), `Debug.Assert` & Cửa Sổ Immediate
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sức Mạnh Bảng Băm `Scripting.Dictionary` (`Early` vs `Late Binding`): Khử Trùng & Đối Chiếu Hai Bảng 200.000 Dòng Trong RAM Dưới 0,5 Giây
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gom Nhóm Nhiều Chỉ Tiêu (`In-Memory Group By`) & Dựng Bảng Chéo Động Bằng `Dictionary` Lưu Mảng Chỉ Số Dòng Kết Quả
- **Day 18** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tích Hợp Biểu Thức Chính Quy `VBScript.RegExp` Trong `VBA`: Bóc Tách Số Hóa Đơn, Mã Đơn Hàng, Email & Số Điện Thoại Từ Văn Bản Phi Cấu Trúc
- **Day 19** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Chết Người Của `Scripting.Dictionary`: Tự Động Chèn Khóa Rỗng Khi Vô Tình Đọc `dict(key)` Thay Vì `dict.Exists(key)` & Phân Biệt `CompareMode`
### Unit: Duyệt cây thư mục đệ quy với FileSystemObject, Đọc/ghi CSV/JSON chuẩn UTF-8 bằng ADODB.Stream, Hộp thoại FileDialog & Lập trình OOP với Class Modules (7 ngày · chiến lược `component`)
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Hệ Thống Tệp & Thư Mục Với `Scripting.FileSystemObject` + `Application.FileDialog`: Duyệt Đệ Quy Cây Thư Mục Con & Sao Lưu Có Dấu Thời Gian
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đọc & Xuất Tệp `CSV / JSON / SQL` Chuẩn Mã Hóa `UTF-8` (Có Hoặc Không `BOM`) Bằng `ADODB.Stream` — Chấm Dứt Lỗi Vỡ Chữ Tiếng Việt Của Open For Output
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Nén Và Giải Nén Gói Báo Cáo `.zip` Bằng `Shell.Application` / `PowerShell` Ẩn & Kiểm Tra Tệp Đang Bị Khóa Mở Bởi Người Khác
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình Hướng Đối Tượng Trong `VBA` Với `Class Module`: Đóng Gói Dữ Liệu Qua `Property Get / Let / Set`, Kiểm Tra Hợp Lệ Nội Tại & `Collection` Bọc Ngoài
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đa Hình & Tách Phụ Thuộc Trong `VBA` Với Từ Khóa `Implements`: Viết Chung Giao Diện `IReportExporter` Cho Cả Bộ Xuất `Excel`, CSV UTF-8 Và PDF
- **Day 25** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Rò Rỉ Bộ Nhớ Trong `VBA OOP`: Vòng Tham Chiếu Chéo Cha ↔ Con (`Parent-Child Circular Reference`) Khiến `Class_Terminate` Không Bao Giờ Chạy
- **Day 26** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Bẫy Lỗi Tập Trung, `Scripting.Dictionary`, `RegExp`, Luồng Tệp `UTF-8` & Kiến Trúc `Class Module`

## Chương 3: Chương 3: Thiết Kế Giao Diện `UserForm` Đa Tầng Chuyên Nghiệp & Tự Động Hóa Liên Ứng Dụng (`Word` / `Outlook` / `PowerPoint` / `PDF`) (Day 27–38 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng các màn hình ứng dụng nhập liệu mượt như phần mềm đóng gói và điều phối đồng bộ cả hệ sinh thái Microsoft Office xuất chứng từ – gửi thư tự động.
### Unit: Kiến trúc MVC cho UserForm (tránh UserForm.Show mặc định), MultiPage, ListBox đa cột 0ms, Search-as-you-type, ComboBox phụ thuộc & WithEvents động (6 ngày · chiến lược `component`)
- **Day 27** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Khởi Tạo Thực Thể `Set frm = New frmOrder` (Tuyệt Đối Tránh Thực Thể Ngầm Mặc Định Của `VBA`) & Luồng Truyền Dữ Liệu Hai Chiều `Presenter/MVC`
- **Day 28** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nạp `ListBox` Đa Cột Từ Mảng 2 Chiều Tốc Độ `0ms` (Tránh Bẫy `RowSource` & Giới Hạn 10 Cột Của `.AddItem`) Kèm Ô Gõ Tìm Kiếm Tức Thì Không Dấu
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Biểu Mẫu Đa Trang `MultiPage`, Cặp `ComboBox` Phụ Thuộc Đa Cấp, Điều Hướng Thứ Tự Phím `TabIndex` & Báo Lỗi Trực Quan Ngay Dưới Ô Nhập
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Điều Khiển Động Lúc Chạy (`Controls.Add`) & Gom Sự Kiện Hàng Chục Nút Bấm / Ô Nhập Về Một Lớp Duy Nhất Bằng `WithEvents` `Control Wrapper`
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cửa Sổ Tiến Trình Không Khóa Màn Hình (`vbModeless` `ProgressBar`) Có Nút Bấm Dừng Khẩn Cấp (`Cancel Flag` + Nhịp `DoEvents` Tiết Chế Tối Ưu)
- **Day 32** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `UserForm`: Treo Kẹt Tiến Trình Khi Mở Lồng Cửa Sổ `Modal` / `Modeless`, Nhập Số Tiền Định Dạng Dấu Phân Cách Ngàn & Tràn Bộ Nhớ Hình Ảnh
### Unit: Tự động hóa Microsoft Word (Bookmark / Content Control / Bảng động -> PDF), Outlook (HTML Table Email + Đính kèm + Quét Inbox) & PowerPoint (6 ngày · chiến lược `component`)
- **Day 33** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển `Microsoft Word` Từ `Excel VBA`: Điền Hợp Đồng Qua `Content Controls / Bookmarks`, Sinh Bảng Phụ Lục Động Đa Dòng & Xuất Thẳng `PDF` Chuẩn In
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa `Microsoft Outlook`: Chuyển Vùng Bảng/Biểu Đồ Excel Thành Nội Dung Thư `HTMLBody` Sắc Nét, Đính Kèm Tệp `PDF` Riêng & Chế Độ Xem Trước `.Display`
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quét Hộp Thư Đến `Outlook Inbox` Theo Tiêu Đề / Người Gửi: Tự Động Lưu Tệp Báo Cáo Đính Kèm Về Thư Mục Ngày & Chuyển Thư Vào Nhãn `Đã Xử Lý`
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Động Xuất Bộ Trình Chiếu Báo Cáo Tháng Sang `Microsoft PowerPoint`: Đổ Biểu Đồ Độ Phân Giải Cao, Bảng Tổng Hợp & Điền Số Vào Khung Chữ Khuôn Mẫu
- **Day 37** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy `COM Automation`: Tiến Trình Ma `WINWORD.EXE / POWERPNT.EXE` Treo Ngầm Trong `Task Manager` Do Dùng Tham Chiếu Ngầm & Hộp Thoại Hỏi Lưu Ẩn
- **Day 38** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng `UserForm MVC`, Tìm Kiếm Tức Thì `ListBox`, Lớp Sự Kiện `WithEvents` & Liên Kết `Word / Outlook / PPT / PDF`

## Chương 4: Chương 4: Giao Tiếp `REST API / JSON`, `Windows API PtrSafe` 64-Bit, Đóng Gói `Add-in .xlam` Kèm Thanh `Ribbon XML` & Đồ Án Khóa 3 (Day 39–53 · Độ khó 2/5)
> **Mục tiêu:** Đưa ứng dụng Excel VBA vượt khỏi biên giới máy cục bộ: kết nối dịch vụ Web, khai thác hàm hệ điều hành 64-bit và đóng gói thành tiện ích cài đặt có thanh công cụ riêng.
### Unit: Gọi REST API bằng MSXML2.ServerXMLHTTP60 (Timeouts, Bearer Auth, Retry 429), Parse/Serialize JSON đa tầng & Khai báo chuẩn Windows API PtrSafe 64-bit (5 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Trình Khách `REST API` Bằng `MSXML2.ServerXMLHTTP60`: Cấu Hình `setTimeouts`, Đính Kèm `Bearer Token`, Kiểm Tra Mã HTTP & Tự Thử Lại Khi 429
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Tích & Đóng Gói Chuỗi `JSON` Phức Tạp Trong `VBA` (`Dictionary` + `Collection` Lồng Nhau): Chuyển Bảng Hóa Đơn Thành Gói Tin POST JSON Chuẩn UTF-8
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Hóa Khai Báo `Windows API` Tương Thích Kép 32/64-Bit Với `#If VBA7 Then Declare PtrSafe` & Kiểu Con Trỏ `LongPtr`: Đo Hiệu Năng Micro-Giây & `Clipboard`
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nâng Cấp Giao Diện `UserForm` Bằng `Windows API` (Tắt Nút `[X]`, Cho Phép Kéo Giãn Kích Thước Cửa Sổ, Cuộn Con Lăn Chuột `MouseWheel` Trên ListBox)
- **Day 43** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Gọi `API` & `WinAPI`: Tuyệt Đối Không Nhúng Cứng Khóa Bí Mật `API Key` Trong Tệp Gửi Cho Khách, Lỗi `TLS 1.2/1.3` & Đụng Độ Bộ Nhớ Con Trỏ
### Unit: Thiết kế thanh công cụ Ribbon XML (CustomUI14), Đóng gói Add-in .xlam toàn cục, Chữ ký số Trust Center, Quản lý mã VBA trên Git + Unit Test & Đồ án Khóa 3 (6 ngày) (10 ngày · chiến lược `component`)
- **Day 44** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Thanh Công Cụ Riêng Trên `Excel Ribbon` Bằng `CustomUI XML` (`Office RibbonX Editor`): Tạo `Tab`, Group, Button, DropDown & Cập Nhật Động Invalidate
- **Day 45** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đóng Gói Tiện Ích Mở Rộng `.xlam` (`Excel Add-in`): Lưu Cấu Hình Ngầm, Bắt Sự Kiện Toàn Cục `App_WorkbookOpen` & Kịch Bản Cài Đặt Tự Động
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ký Điện Tử Dự Án `VBA` (`Digital Certificate` Tương Thích `Trust Center`), Xuất Mô-đun Văn Bản Quản Lý Trên `Git` & Viết Bộ Kiểm Thử Đơn Vị Tự Động
- **Day 47** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4 & Toàn Khóa 3: Kiểm Chứng `REST API / JSON`, `WinAPI PtrSafe` 64-Bit, Thanh `Ribbon XML`, Gói `.xlam` & Quản Lý Git
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 1/6): Khởi Tạo Khung Tiện Ích Doanh Nghiệp `BizAutoSuite.xlam`, Thanh `Ribbon XML` Đa Nhóm Lệnh, Cấu Hình Động & Ghi Nhật Ký Lỗi
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 2/6): Xây Dựng Động Cơ Hợp Nhất & Kiểm Toán Sổ Sách Đa Tệp Tốc Độ Cao Bằng `2D Variant Array` + `Scripting.Dictionary` + `RegExp`
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 3/6): Phát Triển Cửa Sổ Quản Trị `UserForm MVC` Đa Thẻ Có Lưới Tìm Kiếm Tức Thì 0ms, Bộ Chọn Ngày Thuần `VBA` & Cuộn Chuột 64-Bit
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 4/6): Xây Dựng Nhà Máy Xuất Chứng Từ Hàng Loạt: Trộn Mẫu `Word` Đa Bảng, Xuất Biên Bản Đối Chiếu `PDF` & Đóng Gói Tệp `.zip`
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 5/6): Tích Hợp Hút Tỷ Giá Ngoại Tệ `REST API`, Gửi Thư Đối Chiếu `Outlook HTML` Cá Nhân Hóa & Bắn Báo Cáo Tóm Tắt Qua `Webhook`
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 3 (Ngày 6/6): Chạy Bộ Kiểm Thử Đơn Vị Toàn Tiện Ích, Xuất Mã Nguồn Sạch Lên `Git`, Ký Chữ Ký Số & Đóng Gói Trình Cài Đặt `v1.0`
