# Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS

> **Mã khóa:** `j5_realtime_ott_collab_gis` · **Tổng số ngày:** 62 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** j1_js_core_v8_internals, j2_typescript_architecture_testing, j3_modern_frontend_motion_pwa
> **Mục tiêu:** Mở khóa trọn vẹn và dàn trải năng lực xây dựng các ứng dụng đồ họa 2D, đa phương tiện, văn phòng cộng tác và bản đồ địa lý bằng JavaScript: làm chủ `HTML5 Canvas 2D` từ hệ tọa độ HiDPI, chữ đa dòng, ma trận Pan-Zoom tới `ImageData`, chọn vật thể và `OffscreenCanvas`; gọi hình/truyền tệp P2P & phòng họp `SFU` với `WebRTC`; truyền phát phim `OTT` (`HLS`/`LL-HLS`, `EME` DRM), ứng dụng `Smart TV` (`Tizen`/`webOS` LRUD) và dựng phim phần cứng `WebCodecs`/`FFmpeg.wasm`; phòng thu `Web Audio`/`AudioWorklet`; soạn thảo kiểu Notion (`ProseMirror`+`Yjs`), bảng trắng `R-Tree`, bảng tính `DAG`, đóng dấu `PDF`/`Excel`/`Word`; phân tích triệu dòng với `Apache Arrow` + `DuckDB-WASM`, `D3`/`ECharts` và bản đồ 3D tự chủ `PMTiles` + `MapLibre GL` + `Turf.js` + `Deck.gl`.

> **Lưu ý phần cứng / môi trường:** Chạy mượt trên máy cá nhân thông thường (RAM 8–16GB) với trình duyệt Chromium hiện đại hỗ trợ WebCodecs và WebGL2.

# Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể

## Day 1 — Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm vật lý chuẩn nửa pixel.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier` (Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ không tốn chi phí phân t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung vẽ lưới kỹ thuật và thước đo sắc nét `hidpi_canvas_ruler.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung vẽ lưới kỹ thuật và thước đo sắc nét `hidpi_canvas_ruler.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm vật lý chuẩn nửa pixel.
- Bài 2: Triển khai & kiểm chứng tự động Khung vẽ lưới kỹ thuật và thước đo sắc nét `hidpi_canvas_ruler.ts`
- Sản phẩm đầu ra kiểm chứng: Khung vẽ lưới kỹ thuật và thước đo sắc nét `hidpi_canvas_ruler.ts`

**Tags:** #j5_realtime_ott_collab_gis #day1 #canvas_2d #device_pixel_ratio #subpixel_rendering

---

## Day 2 — Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ không tốn chi phí phân tích lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS): Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm vật l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob` (Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn chữ ra ngoài khung.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện dựng hình học và dây nối cong `canvas_bezier_primitives.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Thư viện dựng hình học và dây nối cong `canvas_bezier_primitives.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ không tốn chi phí phân tích lại.
- Bài 2: Triển khai & kiểm chứng tự động Thư viện dựng hình học và dây nối cong `canvas_bezier_primitives.ts`
- Sản phẩm đầu ra kiểm chứng: Thư viện dựng hình học và dây nối cong `canvas_bezier_primitives.ts`

**Tags:** #j5_realtime_ott_collab_gis #day2 #path2d_api #bezier_curves #vector_shapes_2d

---

## Day 3 — Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn chữ ra ngoài khung.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS): Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm vật l; Day 2 (Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`): Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ (Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng to đúng điểm đang trỏ)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình tạo thẻ chứng nhận và biểu ngữ đồ họa tự ngắt dòng `canvas_text_layout_engine.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình tạo thẻ chứng nhận và biểu ngữ đồ họa tự ngắt dòng `canvas_text_layout_engine.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn chữ ra ngoài khung.
- Bài 2: Triển khai & kiểm chứng tự động Trình tạo thẻ chứng nhận và biểu ngữ đồ họa tự ngắt dòng `canvas_text_layout_engine.ts`
- Sản phẩm đầu ra kiểm chứng: Trình tạo thẻ chứng nhận và biểu ngữ đồ họa tự ngắt dòng `canvas_text_layout_engine.ts`

**Tags:** #j5_realtime_ott_collab_gis #day3 #canvas_measure_text #linear_radial_gradient #canvas_to_blob

---

## Day 4 — Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng to đúng điểm đang trỏ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS): Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm vật l; Day 2 (Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`): Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ khôn; Day 3 (Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`): Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học (Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cần tạo nút DOM phụ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung nhìn mặt phẳng 2D kéo–phóng mượt như bản đồ số `canvas_pan_zoom_viewport.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung nhìn mặt phẳng 2D kéo–phóng mượt như bản đồ số `canvas_pan_zoom_viewport.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng to đúng điểm đang trỏ.
- Bài 2: Triển khai & kiểm chứng tự động Khung nhìn mặt phẳng 2D kéo–phóng mượt như bản đồ số `canvas_pan_zoom_viewport.ts`
- Sản phẩm đầu ra kiểm chứng: Khung nhìn mặt phẳng 2D kéo–phóng mượt như bản đồ số `canvas_pan_zoom_viewport.ts`

**Tags:** #j5_realtime_ott_collab_gis #day4 #canvas_transform #matrix_2d #pan_zoom_camera

---

## Day 5 — Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cần tạo nút DOM phụ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS): Khắc phục triệt để lỗi chữ và nét kẻ mảnh bị nhòe trên màn hình Retina/4K bằng tỷ lệ khung đệm vật l; Day 2 (Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`): Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ khôn; Day 3 (Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`): Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn c; Day 4 (Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ): Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập (Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên trình duyệt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ hiệu ứng mặt nạ cắt và hòa trộn lớp ảnh tương tác `canvas_composite_masks.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ hiệu ứng mặt nạ cắt và hòa trộn lớp ảnh tương tác `canvas_composite_masks.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh khô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cần tạo nút DOM phụ.
- Bài 2: Triển khai & kiểm chứng tự động Bộ hiệu ứng mặt nạ cắt và hòa trộn lớp ảnh tương tác `canvas_composite_masks.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ hiệu ứng mặt nạ cắt và hòa trộn lớp ảnh tương tác `canvas_composite_masks.ts`

**Tags:** #j5_realtime_ott_collab_gis #day5 #global_composite #clipping_masks #layer_blending

---

## Day 6 — Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 2 (Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`): Lưu đệm các hình dạng phức tạp vào `Path2D` một lần duy nhất để vẽ lặp lại hàng nghìn nút sơ đồ khôn; Day 3 (Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`): Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn c; Day 4 (Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ): Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng t; Day 5 (Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học): Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cầ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`) (Chọn chính xác từng đường cong mảnh hoặc hình đa giác bất kỳ trong tích tắc khi người dùng rê hoặc nhấp chuột.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình chỉnh sửa ảnh & phân tích điểm ảnh trực tiếp `canvas_pixel_brush_studio.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình chỉnh sửa ảnh & phân tích điểm ảnh trực tiếp `canvas_pixel_brush_studio.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên trình duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Trình chỉnh sửa ảnh & phân tích điểm ảnh trực tiếp `canvas_pixel_brush_studio.ts`
- Sản phẩm đầu ra kiểm chứng: Trình chỉnh sửa ảnh & phân tích điểm ảnh trực tiếp `canvas_pixel_brush_studio.ts`

**Tags:** #j5_realtime_ott_collab_gis #day6 #imagedata_pixels #rgba_manipulation #convolution_filters

---

## Day 7 — Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chọn chính xác từng đường cong mảnh hoặc hình đa giác bất kỳ trong tích tắc khi người dùng rê hoặc nhấp chuột.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 3 (Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`): Tự cài đặt thuật toán ngắt dòng văn bản tiếng Việt vừa khít hộp giới hạn trên Canvas không bị tràn c; Day 4 (Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ): Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng t; Day 5 (Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học): Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cầ; Day 6 (Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập): Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên trình 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Tách Luồng Vẽ Nặng Sang Worker Với `OffscreenCanvas`, Đệm Tĩnh `ImageBitmap` & Gỡ Bẫy Tụt Khung Hình (Gom nhóm các lệnh vẽ cùng màu/nét để giảm đổi trạng thái ngữ cảnh và giữ giao diện chính luôn phản hồi mượt 60fps.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun chọn, kéo và đổi kích thước vật thể trên Canvas `canvas_object_picker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun chọn, kéo và đổi kích thước vật thể trên Canvas `canvas_object_picker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chọn chính xác từng đường cong mảnh hoặc hình đa giác bất kỳ trong tích tắc khi người dùng rê h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn chính xác từng đường cong mảnh hoặc hình đa giác bất kỳ trong tích tắc khi người dùng rê hoặc nhấp chuột.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun chọn, kéo và đổi kích thước vật thể trên Canvas `canvas_object_picker.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun chọn, kéo và đổi kích thước vật thể trên Canvas `canvas_object_picker.ts`

**Tags:** #j5_realtime_ott_collab_gis #day7 #canvas_hit_testing #color_picking #interactive_shapes

---

## Day 8 — Tách Luồng Vẽ Nặng Sang Worker Với `OffscreenCanvas`, Đệm Tĩnh `ImageBitmap` & Gỡ Bẫy Tụt Khung Hình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gom nhóm các lệnh vẽ cùng màu/nét để giảm đổi trạng thái ngữ cảnh và giữ giao diện chính luôn phản hồi mượt 60fps.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 4 (Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ): Tính toán ma trận nghịch đảo chuyển đổi giữa tọa độ màn hình và tọa độ thế giới để lăn chuột phóng t; Day 5 (Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học): Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cầ; Day 6 (Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập): Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên trình ; Day 7 (Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`)): Chọn chính xác từng đường cong mảnh hoặc hình đa giác bất kỳ trong tích tắc khi người dùng rê hoặc n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tọa Độ `HiDPI`, Camera `Pan-Zoom`, `ImageData` & `OffscreenCanvas` (Kết hợp liền mạch các lớp vẽ nền, vật thể tương tác, hộp chữ tiếng Việt và xuất ảnh độ phân giải in ấn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn vẽ sơ đồ 25.000 phần tử chạy trên Worker `offscreen_diagram_renderer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bàn vẽ sơ đồ 25.000 phần tử chạy trên Worker `offscreen_diagram_renderer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Gom nhóm các lệnh vẽ cùng màu/nét để giảm đổi trạng thái ngữ cảnh và giữ giao diện chính luôn p
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tách Luồng Vẽ Nặng Sang Worker Với `OffscreenCanvas`, Đệm Tĩnh `ImageBitmap` & Gỡ Bẫy Tụt Khung Hình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gom nhóm các lệnh vẽ cùng màu/nét để giảm đổi trạng thái ngữ cảnh và giữ giao diện chính luôn phản hồi mượt 60fps.
- Bài 2: Triển khai & kiểm chứng tự động Bàn vẽ sơ đồ 25.000 phần tử chạy trên Worker `offscreen_diagram_renderer.ts`
- Sản phẩm đầu ra kiểm chứng: Bàn vẽ sơ đồ 25.000 phần tử chạy trên Worker `offscreen_diagram_renderer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day8 #offscreen_canvas #image_bitmap #canvas_batch_perf

---

## Day 9 — Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tọa Độ `HiDPI`, Camera `Pan-Zoom`, `ImageData` & `OffscreenCanvas`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể | Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp liền mạch các lớp vẽ nền, vật thể tương tác, hộp chữ tiếng Việt và xuất ảnh độ phân giải in ấn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học): Kết hợp nhiều vùng vẽ tách biệt để tạo hiệu ứng ánh sáng soi xuyên màn sương và cắt lớp ảnh không cầ; Day 6 (Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập): Duyệt mảng byte phẳng bằng góc nhìn 32-bit tốc độ cao để xử lý ảnh độ phân giải lớn ngay trên trình ; Day 7 (Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`)): Chọn chính xác từng đường cong mảnh hoặc hình đa giác bất kỳ trong tích tắc khi người dùng rê hoặc n; Day 8 (Tách Luồng Vẽ Nặng Sang Worker Với `OffscreenCanvas`, Đệm Tĩnh `ImageBitmap` & Gỡ Bẫy Tụt Khung Hình): Gom nhóm các lệnh vẽ cùng màu/nét để giảm đổi trạng thái ngữ cảnh và giữ giao diện chính luôn phản h
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung công cụ vẽ kỹ thuật 2D đa lớp `ch01_canvas2d_cad_lite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Khung công cụ vẽ kỹ thuật 2D đa lớp `ch01_canvas2d_cad_lite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp liền mạch các lớp vẽ nền, vật thể tương tác, hộp chữ tiếng Việt và xuất ảnh độ phân giả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tọa Độ `HiDPI`, Camera `Pan-Zoom`, `ImageData` & `OffscreenCanvas`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp liền mạch các lớp vẽ nền, vật thể tương tác, hộp chữ tiếng Việt và xuất ảnh độ phân giải in ấn.
- Bài 2: Triển khai & kiểm chứng tự động Khung công cụ vẽ kỹ thuật 2D đa lớp `ch01_canvas2d_cad_lite`
- Sản phẩm đầu ra kiểm chứng: Khung công cụ vẽ kỹ thuật 2D đa lớp `ch01_canvas2d_cad_lite`

**Tags:** #j5_realtime_ott_collab_gis #day9 #review #canvas2d #pan_zoom #offscreen_canvas

---

# Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU`

## Day 10 — Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết bị ưa thích.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack` (Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kết nối.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phòng kiểm tra thiết bị nghe nhìn trước cuộc họp `webrtc_greenroom_lobby.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phòng kiểm tra thiết bị nghe nhìn trước cuộc họp `webrtc_greenroom_lobby.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết bị ưa thích.
- Bài 2: Triển khai & kiểm chứng tự động Phòng kiểm tra thiết bị nghe nhìn trước cuộc họp `webrtc_greenroom_lobby.ts`
- Sản phẩm đầu ra kiểm chứng: Phòng kiểm tra thiết bị nghe nhìn trước cuộc họp `webrtc_greenroom_lobby.ts`

**Tags:** #j5_realtime_ott_collab_gis #day10 #mediadevices #media_constraints #audio_level_meter

---

## Day 11 — Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kết nối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng): Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết bị ưa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu (Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất lịch sự rõ ràng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun chuyển đổi nguồn phát trực tiếp không gián đoạn `hot_swap_media_switcher.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun chuyển đổi nguồn phát trực tiếp không gián đoạn `hot_swap_media_switcher.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kết nối.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun chuyển đổi nguồn phát trực tiếp không gián đoạn `hot_swap_media_switcher.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun chuyển đổi nguồn phát trực tiếp không gián đoạn `hot_swap_media_switcher.ts`

**Tags:** #j5_realtime_ott_collab_gis #day11 #get_display_media #replace_track #screen_sharing

---

## Day 12 — Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất lịch sự rõ ràng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng): Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết bị ưa; Day 11 (Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`): Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kế
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce` (Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi điện thoại đổi mạng di)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Kênh báo hiệu WebSocket và máy trạng thái thương lượng chuẩn `webrtc_signaling_negotiator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Kênh báo hiệu WebSocket và máy trạng thái thương lượng chuẩn `webrtc_signaling_negotiator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất lịch sự rõ ràng.
- Bài 2: Triển khai & kiểm chứng tự động Kênh báo hiệu WebSocket và máy trạng thái thương lượng chuẩn `webrtc_signaling_negotiator.ts`
- Sản phẩm đầu ra kiểm chứng: Kênh báo hiệu WebSocket và máy trạng thái thương lượng chuẩn `webrtc_signaling_negotiator.ts`

**Tags:** #j5_realtime_ott_collab_gis #day12 #sdp_negotiation #perfect_negotiation #signaling_channel

---

## Day 13 — Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi điện thoại đổi mạng di động.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng): Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết bị ưa; Day 11 (Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`): Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kế; Day 12 (Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu): Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp (Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển quan trọng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun kiểm tra kết nối xuyên NAT và tự động hồi phục đường truyền `ice_turn_connectivity_kit.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun kiểm tra kết nối xuyên NAT và tự động hồi phục đường truyền `ice_turn_connectivity_kit.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi điện thoại đổi mạng di động.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun kiểm tra kết nối xuyên NAT và tự động hồi phục đường truyền `ice_turn_connectivity_kit.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun kiểm tra kết nối xuyên NAT và tự động hồi phục đường truyền `ice_turn_connectivity_kit.ts`

**Tags:** #j5_realtime_ott_collab_gis #day13 #ice_candidates #stun_turn_relay #ice_restart

---

## Day 14 — Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển quan trọng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng): Xử lý lịch sự mọi kịch bản người dùng từ chối quyền hoặc rút micro giữa chừng và ghi nhớ thiết bị ưa; Day 11 (Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`): Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kế; Day 12 (Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu): Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất l; Day 13 (Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`): Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi đi
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow` (Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã băm khi ghép xong.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lớp vận chuyển sự kiện ngang hàng đa kênh độ trễ mili-giây `datachannel_dual_transport.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Lớp vận chuyển sự kiện ngang hàng đa kênh độ trễ mili-giây `datachannel_dual_transport.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển quan trọng.
- Bài 2: Triển khai & kiểm chứng tự động Lớp vận chuyển sự kiện ngang hàng đa kênh độ trễ mili-giây `datachannel_dual_transport.ts`
- Sản phẩm đầu ra kiểm chứng: Lớp vận chuyển sự kiện ngang hàng đa kênh độ trễ mili-giây `datachannel_dual_transport.ts`

**Tags:** #j5_realtime_ott_collab_gis #day14 #rtc_datachannel #unreliable_low_latency #p2p_messaging

---

## Day 15 — Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã băm khi ghép xong.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`): Chuyển mượt từ webcam sang màn hình chia sẻ hoặc đổi tai nghe ngay giữa cuộc gọi mà không làm đứt kế; Day 12 (Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu): Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất l; Day 13 (Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`): Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi đi; Day 14 (Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp): Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người (Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói tin thông minh không giải m)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng truyền tệp ngang hàng trực tiếp không lưu qua máy chủ `p2p_quantum_drop.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng truyền tệp ngang hàng trực tiếp không lưu qua máy chủ `p2p_quantum_drop.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã băm khi ghép xong.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng truyền tệp ngang hàng trực tiếp không lưu qua máy chủ `p2p_quantum_drop.ts`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng truyền tệp ngang hàng trực tiếp không lưu qua máy chủ `p2p_quantum_drop.ts`

**Tags:** #j5_realtime_ott_collab_gis #day15 #p2p_file_transfer #flow_control #stream_reassembly

---

## Day 16 — Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói tin thông minh không giải mã lại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 12 (Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu): Xử lý tự động tình huống cả hai người cùng bật camera đúng một thời điểm bằng phân vai lịch sự/bất l; Day 13 (Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`): Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi đi; Day 14 (Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp): Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển; Day 15 (Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`): Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã bă
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình (Tự động hạ phân giải các ô video nhỏ và chỉ nhận luồng nét cao cho người đang thuyết trình chính để tiết kiệm pin và mạn)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy chủ điều phối phòng họp trực tuyến nhiều người tham gia `sfu_room_coordinator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy chủ điều phối phòng họp trực tuyến nhiều người tham gia `sfu_room_coordinator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói ti
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói tin thông minh không giải mã lại.
- Bài 2: Triển khai & kiểm chứng tự động Máy chủ điều phối phòng họp trực tuyến nhiều người tham gia `sfu_room_coordinator.ts`
- Sản phẩm đầu ra kiểm chứng: Máy chủ điều phối phòng họp trực tuyến nhiều người tham gia `sfu_room_coordinator.ts`

**Tags:** #j5_realtime_ott_collab_gis #day16 #sfu_architecture #mediasoup_livekit #selective_forwarding

---

## Day 17 — Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động hạ phân giải các ô video nhỏ và chỉ nhận luồng nét cao cho người đang thuyết trình chính để tiết kiệm pin và mạng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`): Hiểu vì sao mạng doanh nghiệp đối xứng bắt buộc cần máy chủ `TURN` và cách khôi phục cuộc gọi khi đi; Day 14 (Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp): Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển; Day 15 (Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`): Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã bă; Day 16 (Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người): Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói tin thô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Chẩn Đoán Chất Lượng Đường Truyền Bằng `getStats()` & Gỡ Bẫy Quên Dừng Luồng Phần Cứng Làm Sáng Đèn Camera (Đọc chỉ số rớt gói, độ rung trễ `jitter` theo thời gian thực để cảnh báo mạng yếu và thu hồi sạch tài nguyên khi rời phò)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện phòng họp lưới thích ứng băng thông thông minh `simulcast_adaptive_stage.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Giao diện phòng họp lưới thích ứng băng thông thông minh `simulcast_adaptive_stage.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động hạ phân giải các ô video nhỏ và chỉ nhận luồng nét cao cho người đang thuyết trình chín
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động hạ phân giải các ô video nhỏ và chỉ nhận luồng nét cao cho người đang thuyết trình chính để tiết kiệm pin và mạng.
- Bài 2: Triển khai & kiểm chứng tự động Giao diện phòng họp lưới thích ứng băng thông thông minh `simulcast_adaptive_stage.tsx`
- Sản phẩm đầu ra kiểm chứng: Giao diện phòng họp lưới thích ứng băng thông thông minh `simulcast_adaptive_stage.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day17 #simulcast_svc #active_speaker_detection #bandwidth_estimation

---

## Day 18 — Chẩn Đoán Chất Lượng Đường Truyền Bằng `getStats()` & Gỡ Bẫy Quên Dừng Luồng Phần Cứng Làm Sáng Đèn Camera
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc chỉ số rớt gói, độ rung trễ `jitter` theo thời gian thực để cảnh báo mạng yếu và thu hồi sạch tài nguyên khi rời phòng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 14 (Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp): Chọn đúng cấu hình kênh cho đồng bộ con trỏ chuột 60 lần/giây so với kênh truyền tin nhắn điều khiển; Day 15 (Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`): Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã bă; Day 16 (Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người): Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói tin thô; Day 17 (Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình): Tự động hạ phân giải các ô video nhỏ và chỉ nhận luồng nét cao cho người đang thuyết trình chính để 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Luồng Media, `Perfect Negotiation`, `TURN`, `DataChannel` & Phòng Họp `SFU` (Kết hợp liền mạch gọi hình nhóm, chia sẻ màn hình, trò chuyện văn bản và gửi tệp trực tiếp trong cùng một phiên.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng điều khiển chẩn đoán chất lượng cuộc gọi trực tiếp `webrtc_stats_doctor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bảng điều khiển chẩn đoán chất lượng cuộc gọi trực tiếp `webrtc_stats_doctor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đọc chỉ số rớt gói, độ rung trễ `jitter` theo thời gian thực để cảnh báo mạng yếu và thu hồi sạ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chẩn Đoán Chất Lượng Đường Truyền Bằng `getStats()` & Gỡ Bẫy Quên Dừng Luồng Phần Cứng Làm Sáng Đèn Camera
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc chỉ số rớt gói, độ rung trễ `jitter` theo thời gian thực để cảnh báo mạng yếu và thu hồi sạch tài nguyên khi rời phòng.
- Bài 2: Triển khai & kiểm chứng tự động Bảng điều khiển chẩn đoán chất lượng cuộc gọi trực tiếp `webrtc_stats_doctor.ts`
- Sản phẩm đầu ra kiểm chứng: Bảng điều khiển chẩn đoán chất lượng cuộc gọi trực tiếp `webrtc_stats_doctor.ts`

**Tags:** #j5_realtime_ott_collab_gis #day18 #webrtc_getstats #jitter_packet_loss #media_track_cleanup

---

## Day 19 — Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Luồng Media, `Perfect Negotiation`, `TURN`, `DataChannel` & Phòng Họp `SFU`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` | Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp liền mạch gọi hình nhóm, chia sẻ màn hình, trò chuyện văn bản và gửi tệp trực tiếp trong cùng một phiên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 15 (Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`): Cắt mảnh tệp lớn, giữ tốc độ truyền sát trần băng thông mạng nội bộ không tràn RAM và kiểm tra mã bă; Day 16 (Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người): Giải quyết bài toán bùng nổ băng thông của mạng lưới ngang hàng bằng máy chủ chuyển tiếp gói tin thô; Day 17 (Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình): Tự động hạ phân giải các ô video nhỏ và chỉ nhận luồng nét cao cho người đang thuyết trình chính để ; Day 18 (Chẩn Đoán Chất Lượng Đường Truyền Bằng `getStats()` & Gỡ Bẫy Quên Dừng Luồng Phần Cứng Làm Sáng Đèn Camera): Đọc chỉ số rớt gói, độ rung trễ `jitter` theo thời gian thực để cảnh báo mạng yếu và thu hồi sạch tà
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ khung truyền thông thời gian thực đa năng `ch02_webrtc_collab_core`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ khung truyền thông thời gian thực đa năng `ch02_webrtc_collab_core`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp liền mạch gọi hình nhóm, chia sẻ màn hình, trò chuyện văn bản và gửi tệp trực tiếp tron
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Luồng Media, `Perfect Negotiation`, `TURN`, `DataChannel` & Phòng Họp `SFU`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp liền mạch gọi hình nhóm, chia sẻ màn hình, trò chuyện văn bản và gửi tệp trực tiếp trong cùng một phiên.
- Bài 2: Triển khai & kiểm chứng tự động Bộ khung truyền thông thời gian thực đa năng `ch02_webrtc_collab_core`
- Sản phẩm đầu ra kiểm chứng: Bộ khung truyền thông thời gian thực đa năng `ch02_webrtc_collab_core`

**Tags:** #j5_realtime_ott_collab_gis #day19 #review #webrtc #datachannel #sfu

---

# Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs`

## Day 20 — Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: MediaSource Extensions, Phát thích ứng HLS/LL-HLS, Đo chỉ số QoE, Bản quyền số EME DRM & Điều hướng D-Pad trên Smart TV | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nạp từng phân đoạn video nhị phân, chủ động cắt dọn vùng đệm cũ tránh tràn RAM và chuyển đổi độ nét 480p ↔ 4K không khựng hình.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE` (Hiển thị khung ảnh xem trước khi rê thanh thời gian và ghi nhận chính xác thời gian hiện khung đầu tiên cùng tỷ lệ xoay )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân trình phát video thích ứng băng thông tự quản lý bộ đệm `mse_hls_adaptive_core.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân trình phát video thích ứng băng thông tự quản lý bộ đệm `mse_hls_adaptive_core.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nạp từng phân đoạn video nhị phân, chủ động cắt dọn vùng đệm cũ tránh tràn RAM và chuyển đổi độ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nạp từng phân đoạn video nhị phân, chủ động cắt dọn vùng đệm cũ tránh tràn RAM và chuyển đổi độ nét 480p ↔ 4K không khựng hình.
- Bài 2: Triển khai & kiểm chứng tự động Nhân trình phát video thích ứng băng thông tự quản lý bộ đệm `mse_hls_adaptive_core.ts`
- Sản phẩm đầu ra kiểm chứng: Nhân trình phát video thích ứng băng thông tự quản lý bộ đệm `mse_hls_adaptive_core.ts`

**Tags:** #j5_realtime_ott_collab_gis #day20 #media_source_extensions #hls_streaming #adaptive_bitrate

---

## Day 21 — Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: MediaSource Extensions, Phát thích ứng HLS/LL-HLS, Đo chỉ số QoE, Bản quyền số EME DRM & Điều hướng D-Pad trên Smart TV | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiển thị khung ảnh xem trước khi rê thanh thời gian và ghi nhận chính xác thời gian hiện khung đầu tiên cùng tỷ lệ xoay vòng chờ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`): Nạp từng phân đoạn video nhị phân, chủ động cắt dọn vùng đệm cũ tránh tràn RAM và chuyển đổi độ nét 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Bảo Vệ Bản Quyền Số Với `Encrypted Media Extensions (EME)`: Quy Trình Cấp Giấy Phép `Widevine` / `FairPlay` & Xoay Khóa (Hiểu luồng trao đổi giấy phép có xác thực thuê bao với máy chủ bản quyền trong khi luồng giải mã khung hình nằm kín ở ph)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình phát video thương mại kèm bảng đo chỉ số chất lượng `ott_qoe_cinema_player.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình phát video thương mại kèm bảng đo chỉ số chất lượng `ott_qoe_cinema_player.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiển thị khung ảnh xem trước khi rê thanh thời gian và ghi nhận chính xác thời gian hiện khung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị khung ảnh xem trước khi rê thanh thời gian và ghi nhận chính xác thời gian hiện khung đầu tiên cùng tỷ lệ xoay vòng chờ.
- Bài 2: Triển khai & kiểm chứng tự động Trình phát video thương mại kèm bảng đo chỉ số chất lượng `ott_qoe_cinema_player.ts`
- Sản phẩm đầu ra kiểm chứng: Trình phát video thương mại kèm bảng đo chỉ số chất lượng `ott_qoe_cinema_player.ts`

**Tags:** #j5_realtime_ott_collab_gis #day21 #ll_hls_live #webvtt_subtitles #qoe_telemetry

---

## Day 22 — Bảo Vệ Bản Quyền Số Với `Encrypted Media Extensions (EME)`: Quy Trình Cấp Giấy Phép `Widevine` / `FairPlay` & Xoay Khóa
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: MediaSource Extensions, Phát thích ứng HLS/LL-HLS, Đo chỉ số QoE, Bản quyền số EME DRM & Điều hướng D-Pad trên Smart TV | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu luồng trao đổi giấy phép có xác thực thuê bao với máy chủ bản quyền trong khi luồng giải mã khung hình nằm kín ở phần cứng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`): Nạp từng phân đoạn video nhị phân, chủ động cắt dọn vùng đệm cũ tránh tràn RAM và chuyển đổi độ nét ; Day 21 (Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE`): Hiển thị khung ảnh xem trước khi rê thanh thời gian và ghi nhận chính xác thời gian hiện khung đầu t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Phát Triển Ứng Dụng `Smart TV` (`Samsung Tizen` / `LG webOS`): Thuật Toán Điều Hướng 4 Chiều `Spatial LRUD` & Tối Ưu Bộ Nhớ TV (Ghi nhớ cột vừa đứng khi bấm phím Lên/Xuống trên điều khiển từ xa và giữ giao diện mượt trên phần cứng TV giới hạn RAM.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun tích hợp phát nội dung mã hóa chuẩn `EME` phục vụ kiểm thử `eme_license_manager.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun tích hợp phát nội dung mã hóa chuẩn `EME` phục vụ kiểm thử `eme_license_manager.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu luồng trao đổi giấy phép có xác thực thuê bao với máy chủ bản quyền trong khi luồng giải m
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bảo Vệ Bản Quyền Số Với `Encrypted Media Extensions (EME)`: Quy Trình Cấp Giấy Phép `Widevine` / `FairPlay` & Xoay Khóa
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu luồng trao đổi giấy phép có xác thực thuê bao với máy chủ bản quyền trong khi luồng giải mã khung hình nằm kín ở phần cứng.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun tích hợp phát nội dung mã hóa chuẩn `EME` phục vụ kiểm thử `eme_license_manager.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun tích hợp phát nội dung mã hóa chuẩn `EME` phục vụ kiểm thử `eme_license_manager.ts`

**Tags:** #j5_realtime_ott_collab_gis #day22 #encrypted_media_extensions #drm_streaming #media_key_session

---

## Day 23 — Phát Triển Ứng Dụng `Smart TV` (`Samsung Tizen` / `LG webOS`): Thuật Toán Điều Hướng 4 Chiều `Spatial LRUD` & Tối Ưu Bộ Nhớ TV
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: MediaSource Extensions, Phát thích ứng HLS/LL-HLS, Đo chỉ số QoE, Bản quyền số EME DRM & Điều hướng D-Pad trên Smart TV | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghi nhớ cột vừa đứng khi bấm phím Lên/Xuống trên điều khiển từ xa và giữ giao diện mượt trên phần cứng TV giới hạn RAM.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`): Nạp từng phân đoạn video nhị phân, chủ động cắt dọn vùng đệm cũ tránh tràn RAM và chuyển đổi độ nét ; Day 21 (Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE`): Hiển thị khung ảnh xem trước khi rê thanh thời gian và ghi nhận chính xác thời gian hiện khung đầu t; Day 22 (Bảo Vệ Bản Quyền Số Với `Encrypted Media Extensions (EME)`: Quy Trình Cấp Giấy Phép `Widevine` / `FairPlay` & Xoay Khóa): Hiểu luồng trao đổi giấy phép có xác thực thuê bao với máy chủ bản quyền trong khi luồng giải mã khu
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Giao diện truyền hình phòng khách điều khiển hoàn toàn bằng phím cứng `smarttv_lrud_launcher.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Giao diện truyền hình phòng khách điều khiển hoàn toàn bằng phím cứng `smarttv_lrud_launcher.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Ghi nhớ cột vừa đứng khi bấm phím Lên/Xuống trên điều khiển từ xa và giữ giao diện mượt trên ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phát Triển Ứng Dụng `Smart TV` (`Samsung Tizen` / `LG webOS`): Thuật Toán Điều Hướng 4 Chiều `Spatial LRUD` & Tối Ưu Bộ Nhớ TV
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhớ cột vừa đứng khi bấm phím Lên/Xuống trên điều khiển từ xa và giữ giao diện mượt trên phần cứng TV giới hạn RAM.
- Bài 2: Triển khai & kiểm chứng tự động Giao diện truyền hình phòng khách điều khiển hoàn toàn bằng phím cứng `smarttv_lrud_launcher.tsx`
- Sản phẩm đầu ra kiểm chứng: Giao diện truyền hình phòng khách điều khiển hoàn toàn bằng phím cứng `smarttv_lrud_launcher.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day23 #smart_tv_apps #tizen_webos #spatial_navigation_lrud

---

## Day 24 — Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu không tốn sao chép sang CPU.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế (Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát ngay trên mọi thiết bị.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ xem và trộn hiệu ứng video từng khung hình độ trễ thấp `webcodecs_frame_compositor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ xem và trộn hiệu ứng video từng khung hình độ trễ thấp `webcodecs_frame_compositor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu không tốn sao chép sang CPU.
- Bài 2: Triển khai & kiểm chứng tự động Bộ xem và trộn hiệu ứng video từng khung hình độ trễ thấp `webcodecs_frame_compositor.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ xem và trộn hiệu ứng video từng khung hình độ trễ thấp `webcodecs_frame_compositor.ts`

**Tags:** #j5_realtime_ott_collab_gis #day24 #webcodecs_api #video_decoder #gpu_video_frames

---

## Day 25 — Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát ngay trên mọi thiết bị.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 24 (Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas): Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu không
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện (Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay trên máy khách.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ kết xuất video tốc độ phần cứng ra tệp `.mp4` `webcodecs_mp4_exporter.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ kết xuất video tốc độ phần cứng ra tệp `.mp4` `webcodecs_mp4_exporter.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát ngay trên mọi thiết bị.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ kết xuất video tốc độ phần cứng ra tệp `.mp4` `webcodecs_mp4_exporter.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ kết xuất video tốc độ phần cứng ra tệp `.mp4` `webcodecs_mp4_exporter.ts`

**Tags:** #j5_realtime_ott_collab_gis #day25 #video_encoder #mp4_muxing #hardware_encoding

---

## Day 26 — Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay trên máy khách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 24 (Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas): Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu không; Day 25 (Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế): Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát nga
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt (Đồng bộ hóa con trỏ phát thời gian thực trên nhiều lớp hình, chữ và nhạc nền với khả năng hoàn tác từng thao tác cắt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ xử lý tệp phương tiện và vẽ sóng âm trong Worker `ffmpeg_waveform_worker.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Dịch vụ xử lý tệp phương tiện và vẽ sóng âm trong Worker `ffmpeg_waveform_worker.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay trên máy khách.
- Bài 2: Triển khai & kiểm chứng tự động Dịch vụ xử lý tệp phương tiện và vẽ sóng âm trong Worker `ffmpeg_waveform_worker.ts`
- Sản phẩm đầu ra kiểm chứng: Dịch vụ xử lý tệp phương tiện và vẽ sóng âm trong Worker `ffmpeg_waveform_worker.ts`

**Tags:** #j5_realtime_ott_collab_gis #day26 #ffmpeg_wasm #waveform_extraction #client_transcoding

---

## Day 27 — Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đồng bộ hóa con trỏ phát thời gian thực trên nhiều lớp hình, chữ và nhạc nền với khả năng hoàn tác từng thao tác cắt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 24 (Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas): Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu không; Day 25 (Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế): Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát nga; Day 26 (Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện): Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay trên m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Gỡ Bẫy Đa Phương Tiện Trên Web: Quên `VideoFrame.close()` Làm Treo GPU, Chính Sách Chặn `Autoplay` & Lệch Hình–Tiếng (Lấy đồng hồ âm thanh làm chuẩn đồng bộ và đóng giải phóng khung hình ngay lập tức sau mỗi nhịp vẽ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình biên tập video đa rãnh chạy trực tiếp trên trình duyệt `browser_timeline_video_studio`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình biên tập video đa rãnh chạy trực tiếp trên trình duyệt `browser_timeline_video_studio`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đồng bộ hóa con trỏ phát thời gian thực trên nhiều lớp hình, chữ và nhạc nền với khả năng hoàn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đồng bộ hóa con trỏ phát thời gian thực trên nhiều lớp hình, chữ và nhạc nền với khả năng hoàn tác từng thao tác cắt.
- Bài 2: Triển khai & kiểm chứng tự động Trình biên tập video đa rãnh chạy trực tiếp trên trình duyệt `browser_timeline_video_studio`
- Sản phẩm đầu ra kiểm chứng: Trình biên tập video đa rãnh chạy trực tiếp trên trình duyệt `browser_timeline_video_studio`

**Tags:** #j5_realtime_ott_collab_gis #day27 #nonlinear_editor #timeline_scrubbing #multitrack_sync

---

## Day 28 — Gỡ Bẫy Đa Phương Tiện Trên Web: Quên `VideoFrame.close()` Làm Treo GPU, Chính Sách Chặn `Autoplay` & Lệch Hình–Tiếng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lấy đồng hồ âm thanh làm chuẩn đồng bộ và đóng giải phóng khung hình ngay lập tức sau mỗi nhịp vẽ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 24 (Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas): Đọc trực tiếp từng đối tượng `VideoFrame` trên bộ nhớ GPU để phủ chữ chuyển động và bộ lọc màu không; Day 25 (Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế): Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát nga; Day 26 (Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện): Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay trên m; Day 27 (Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt): Đồng bộ hóa con trỏ phát thời gian thực trên nhiều lớp hình, chữ và nhạc nền với khả năng hoàn tác t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Luồng Phát `OTT`/`EME`, Ứng Dụng `Smart TV` & Động Cơ Kết Xuất `WebCodecs` (Tổng hợp trọn vẹn hai đầu chuỗi video: từ dựng/xuất tệp MP4 tới truyền phát thích ứng đa thiết bị.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm định vòng đời bộ nhớ khung hình & đồng bộ A/V `media_sync_vram_guard.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ kiểm định vòng đời bộ nhớ khung hình & đồng bộ A/V `media_sync_vram_guard.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Lấy đồng hồ âm thanh làm chuẩn đồng bộ và đóng giải phóng khung hình ngay lập tức sau mỗi nhịp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Đa Phương Tiện Trên Web: Quên `VideoFrame.close()` Làm Treo GPU, Chính Sách Chặn `Autoplay` & Lệch Hình–Tiếng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lấy đồng hồ âm thanh làm chuẩn đồng bộ và đóng giải phóng khung hình ngay lập tức sau mỗi nhịp vẽ.
- Bài 2: Triển khai & kiểm chứng tự động Bộ kiểm định vòng đời bộ nhớ khung hình & đồng bộ A/V `media_sync_vram_guard.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm định vòng đời bộ nhớ khung hình & đồng bộ A/V `media_sync_vram_guard.ts`

**Tags:** #j5_realtime_ott_collab_gis #day28 #videoframe_leak #av_sync_clock #autoplay_policy

---

## Day 29 — Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Luồng Phát `OTT`/`EME`, Ứng Dụng `Smart TV` & Động Cơ Kết Xuất `WebCodecs`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` | Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp trọn vẹn hai đầu chuỗi video: từ dựng/xuất tệp MP4 tới truyền phát thích ứng đa thiết bị.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế): Kiểm soát tốc độ bit, khoảng cách khung khóa và ghép luồng hình + tiếng thành tệp MP4 chuẩn phát nga; Day 26 (Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện): Cắt trích đoạn âm thanh, chuẩn hóa âm lượng và tạo mảng biên độ sóng âm từ tệp video gốc ngay trên m; Day 27 (Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt): Đồng bộ hóa con trỏ phát thời gian thực trên nhiều lớp hình, chữ và nhạc nền với khả năng hoàn tác t; Day 28 (Gỡ Bẫy Đa Phương Tiện Trên Web: Quên `VideoFrame.close()` Làm Treo GPU, Chính Sách Chặn `Autoplay` & Lệch Hình–Tiếng): Lấy đồng hồ âm thanh làm chuẩn đồng bộ và đóng giải phóng khung hình ngay lập tức sau mỗi nhịp vẽ.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ công cụ kiểm định chất lượng luồng phát và kết xuất video `ch03_ott_media_workbench`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ công cụ kiểm định chất lượng luồng phát và kết xuất video `ch03_ott_media_workbench`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tổng hợp trọn vẹn hai đầu chuỗi video: từ dựng/xuất tệp MP4 tới truyền phát thích ứng đa thiết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Luồng Phát `OTT`/`EME`, Ứng Dụng `Smart TV` & Động Cơ Kết Xuất `WebCodecs`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp trọn vẹn hai đầu chuỗi video: từ dựng/xuất tệp MP4 tới truyền phát thích ứng đa thiết bị.
- Bài 2: Triển khai & kiểm chứng tự động Bộ công cụ kiểm định chất lượng luồng phát và kết xuất video `ch03_ott_media_workbench`
- Sản phẩm đầu ra kiểm chứng: Bộ công cụ kiểm định chất lượng luồng phát và kết xuất video `ch03_ott_media_workbench`

**Tags:** #j5_realtime_ott_collab_gis #day29 #review #ott_streaming #smart_tv #webcodecs

---

# Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT`

## Day 30 — Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` | Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh âm thanh vào kênh tổng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver` (Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và nhả phím đàn nhanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn trộn âm lượng và cân bằng tần số 4 kênh cơ sở `webaudio_channel_mixer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bàn trộn âm lượng và cân bằng tần số 4 kênh cơ sở `webaudio_channel_mixer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh âm thanh vào kênh tổng.
- Bài 2: Triển khai & kiểm chứng tự động Bàn trộn âm lượng và cân bằng tần số 4 kênh cơ sở `webaudio_channel_mixer.ts`
- Sản phẩm đầu ra kiểm chứng: Bàn trộn âm lượng và cân bằng tần số 4 kênh cơ sở `webaudio_channel_mixer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day30 #web_audio_api #audio_routing_graph #biquad_filter

---

## Day 31 — Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` | Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và nhả phím đàn nhanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`): Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh âm t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime` (Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đang tải giao diện nặng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhạc cụ tổng hợp đa âm điều khiển bằng bàn phím máy tính `polyphonic_fm_synth.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhạc cụ tổng hợp đa âm điều khiển bằng bàn phím máy tính `polyphonic_fm_synth.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và nhả phím đàn nhanh.
- Bài 2: Triển khai & kiểm chứng tự động Nhạc cụ tổng hợp đa âm điều khiển bằng bàn phím máy tính `polyphonic_fm_synth.ts`
- Sản phẩm đầu ra kiểm chứng: Nhạc cụ tổng hợp đa âm điều khiển bằng bàn phím máy tính `polyphonic_fm_synth.ts`

**Tags:** #j5_realtime_ott_collab_gis #day31 #oscillator_synth #adsr_envelope #convolver_reverb

---

## Day 32 — Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` | Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đang tải giao diện nặng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`): Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh âm t; Day 31 (Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`): Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh (Tuân thủ kỷ luật 0 cấp phát đối tượng rác bên trong hàm xử lý khối 128 mẫu để âm thanh thu trực tiếp luôn trong trẻo.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy phối nhịp 16 bước đa nhạc cụ xuất được tệp `.wav` `lookahead_drum_sequencer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy phối nhịp 16 bước đa nhạc cụ xuất được tệp `.wav` `lookahead_drum_sequencer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đang tải giao diện nặng.
- Bài 2: Triển khai & kiểm chứng tự động Máy phối nhịp 16 bước đa nhạc cụ xuất được tệp `.wav` `lookahead_drum_sequencer.ts`
- Sản phẩm đầu ra kiểm chứng: Máy phối nhịp 16 bước đa nhạc cụ xuất được tệp `.wav` `lookahead_drum_sequencer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day32 #lookahead_scheduler #audio_clock #wav_exporter

---

## Day 33 — Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` | Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tuân thủ kỷ luật 0 cấp phát đối tượng rác bên trong hàm xử lý khối 128 mẫu để âm thanh thu trực tiếp luôn trong trẻo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`): Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh âm t; Day 31 (Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`): Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và n; Day 32 (Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`): Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đang tải
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Phân Tích Quang Phổ Tần Số `AnalyserNode` (`FFT`) Ở 60fps & Gỡ Bẫy Rò Rỉ Nút Đồ Thị Âm Thanh Gây Rè Tiếng (Trực quan hóa dải tần âm nhạc mượt mà và ngắt kết nối thu hồi sạch các nút dao động đã phát xong.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô-đun lọc ồn micro và nén dải động thời gian thực `audioworklet_voice_dsp.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Mô-đun lọc ồn micro và nén dải động thời gian thực `audioworklet_voice_dsp.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tuân thủ kỷ luật 0 cấp phát đối tượng rác bên trong hàm xử lý khối 128 mẫu để âm thanh thu trực
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tuân thủ kỷ luật 0 cấp phát đối tượng rác bên trong hàm xử lý khối 128 mẫu để âm thanh thu trực tiếp luôn trong trẻo.
- Bài 2: Triển khai & kiểm chứng tự động Mô-đun lọc ồn micro và nén dải động thời gian thực `audioworklet_voice_dsp.ts`
- Sản phẩm đầu ra kiểm chứng: Mô-đun lọc ồn micro và nén dải động thời gian thực `audioworklet_voice_dsp.ts`

**Tags:** #j5_realtime_ott_collab_gis #day33 #audio_worklet #realtime_dsp #zero_alloc_audio

---

## Day 34 — Phân Tích Quang Phổ Tần Số `AnalyserNode` (`FFT`) Ở 60fps & Gỡ Bẫy Rò Rỉ Nút Đồ Thị Âm Thanh Gây Rè Tiếng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` | Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trực quan hóa dải tần âm nhạc mượt mà và ngắt kết nối thu hồi sạch các nút dao động đã phát xong.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 30 (Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`): Nắm quy tắc đánh thức ngữ cảnh âm thanh từ thao tác người dùng và nối ghép linh hoạt nhiều rãnh âm t; Day 31 (Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`): Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và n; Day 32 (Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`): Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đang tải; Day 33 (Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh): Tuân thủ kỷ luật 0 cấp phát đối tượng rác bên trong hàm xử lý khối 128 mẫu để âm thanh thu trực tiếp
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Tổng Hợp Âm Nhạc, Đồng Hồ `Lookahead`, `AudioWorklet` & Quang Phổ `FFT` (Kết nối thu âm trực tiếp, chuỗi hiệu ứng DSP tùy chỉnh, trộn nhiều kênh và xuất bản âm thanh chất lượng phòng thu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bàn thu âm kèm đồng hồ đo đỉnh âm lượng và phổ tần số `fft_spectrum_daw_meter.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bàn thu âm kèm đồng hồ đo đỉnh âm lượng và phổ tần số `fft_spectrum_daw_meter.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Trực quan hóa dải tần âm nhạc mượt mà và ngắt kết nối thu hồi sạch các nút dao động đã phát xon
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phân Tích Quang Phổ Tần Số `AnalyserNode` (`FFT`) Ở 60fps & Gỡ Bẫy Rò Rỉ Nút Đồ Thị Âm Thanh Gây Rè Tiếng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trực quan hóa dải tần âm nhạc mượt mà và ngắt kết nối thu hồi sạch các nút dao động đã phát xong.
- Bài 2: Triển khai & kiểm chứng tự động Bàn thu âm kèm đồng hồ đo đỉnh âm lượng và phổ tần số `fft_spectrum_daw_meter.ts`
- Sản phẩm đầu ra kiểm chứng: Bàn thu âm kèm đồng hồ đo đỉnh âm lượng và phổ tần số `fft_spectrum_daw_meter.ts`

**Tags:** #j5_realtime_ott_collab_gis #day34 #fft_spectrum #analyser_node #audio_node_cleanup

---

## Day 35 — Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Tổng Hợp Âm Nhạc, Đồng Hồ `Lookahead`, `AudioWorklet` & Quang Phổ `FFT`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` | Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối thu âm trực tiếp, chuỗi hiệu ứng DSP tùy chỉnh, trộn nhiều kênh và xuất bản âm thanh chất lượng phòng thu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 31 (Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`): Điều khiển biến thiên âm lượng mượt theo đường mũ để triệt tiêu hoàn toàn tiếng nổ tách khi bấm và n; Day 32 (Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`): Giữ nhịp trống điện tử đều tăm tắp không bao giờ trôi hay khựng ngay cả khi tab trình duyệt đang tải; Day 33 (Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh): Tuân thủ kỷ luật 0 cấp phát đối tượng rác bên trong hàm xử lý khối 128 mẫu để âm thanh thu trực tiếp; Day 34 (Phân Tích Quang Phổ Tần Số `AnalyserNode` (`FFT`) Ở 60fps & Gỡ Bẫy Rò Rỉ Nút Đồ Thị Âm Thanh Gây Rè Tiếng): Trực quan hóa dải tần âm nhạc mượt mà và ngắt kết nối thu hồi sạch các nút dao động đã phát xong.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trạm thu âm & biên tập podcast ngay trên trình duyệt `ch04_browser_podcast_studio`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trạm thu âm & biên tập podcast ngay trên trình duyệt `ch04_browser_podcast_studio`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết nối thu âm trực tiếp, chuỗi hiệu ứng DSP tùy chỉnh, trộn nhiều kênh và xuất bản âm thanh ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Tổng Hợp Âm Nhạc, Đồng Hồ `Lookahead`, `AudioWorklet` & Quang Phổ `FFT`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối thu âm trực tiếp, chuỗi hiệu ứng DSP tùy chỉnh, trộn nhiều kênh và xuất bản âm thanh chất lượng phòng thu.
- Bài 2: Triển khai & kiểm chứng tự động Trạm thu âm & biên tập podcast ngay trên trình duyệt `ch04_browser_podcast_studio`
- Sản phẩm đầu ra kiểm chứng: Trạm thu âm & biên tập podcast ngay trên trình duyệt `ch04_browser_podcast_studio`

**Tags:** #j5_realtime_ott_collab_gis #day35 #review #web_audio #audio_worklet #daw_mixing

---

# Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word`

## Day 36 — Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây mô hình tài liệu có kiểm duyệt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người (Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu người B vừa viết ở dòng )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình soạn thảo khối cấu trúc hỗ trợ lệnh gạch chéo `/` và bảng tùy chỉnh `structured_block_editor.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình soạn thảo khối cấu trúc hỗ trợ lệnh gạch chéo `/` và bảng tùy chỉnh `structured_block_editor.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây mô hình tài liệu có kiểm duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Trình soạn thảo khối cấu trúc hỗ trợ lệnh gạch chéo `/` và bảng tùy chỉnh `structured_block_editor.tsx`
- Sản phẩm đầu ra kiểm chứng: Trình soạn thảo khối cấu trúc hỗ trợ lệnh gạch chéo `/` và bảng tùy chỉnh `structured_block_editor.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day36 #prosemirror_schema #tiptap_extensions #editor_transactions

---

## Day 37 — Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu người B vừa viết ở dòng dưới.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`): Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây mô hì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể (Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ kiến trúc quy mô lớn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Không gian soạn thảo tài liệu cộng tác nhiều người thời gian thực `collab_richtext_workspace.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Không gian soạn thảo tài liệu cộng tác nhiều người thời gian thực `collab_richtext_workspace.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu người B vừa viết ở dòng dưới.
- Bài 2: Triển khai & kiểm chứng tự động Không gian soạn thảo tài liệu cộng tác nhiều người thời gian thực `collab_richtext_workspace.tsx`
- Sản phẩm đầu ra kiểm chứng: Không gian soạn thảo tài liệu cộng tác nhiều người thời gian thực `collab_richtext_workspace.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day37 #collaborative_editing #per_user_undo #inline_comments

---

## Day 38 — Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ kiến trúc quy mô lớn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`): Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây mô hì; Day 37 (Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người): Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu ngườ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector (Tự động cập nhật đầu mút dây mũi tên khi người dùng kéo di chuyển các hộp sơ đồ và xuất bản vẽ sắc nét.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Nhân không gian bảng trắng có chỉ mục `R-Tree` tốc độ cao `rtree_viewport_culler.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Nhân không gian bảng trắng có chỉ mục `R-Tree` tốc độ cao `rtree_viewport_culler.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ kiến trúc quy mô lớn.
- Bài 2: Triển khai & kiểm chứng tự động Nhân không gian bảng trắng có chỉ mục `R-Tree` tốc độ cao `rtree_viewport_culler.ts`
- Sản phẩm đầu ra kiểm chứng: Nhân không gian bảng trắng có chỉ mục `R-Tree` tốc độ cao `rtree_viewport_culler.ts`

**Tags:** #j5_realtime_ott_collab_gis #day38 #infinite_canvas #rtree_spatial_index #viewport_culling

---

## Day 39 — Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động cập nhật đầu mút dây mũi tên khi người dùng kéo di chuyển các hộp sơ đồ và xuất bản vẽ sắc nét.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`): Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây mô hì; Day 37 (Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người): Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu ngườ; Day 38 (Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể): Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ kiến
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Chế Tạo Động Cơ Bảng Tính (Phần 1): Bộ Phân Tích Công Thức Ô, Tham Chiếu Tương Đối/Tuyệt Đối (`A1` vs `$A$1`) & Vùng Chọn (Phân tích chuỗi biểu thức số học, hàm tổng hợp dải ô và tự động tịnh tiến địa chỉ ô chính xác khi sao chép công thức.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng bảng trắng sơ đồ cộng tác hoàn chỉnh `smart_snapping_whiteboard.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng bảng trắng sơ đồ cộng tác hoàn chỉnh `smart_snapping_whiteboard.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tự động cập nhật đầu mút dây mũi tên khi người dùng kéo di chuyển các hộp sơ đồ và xuất bản vẽ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động cập nhật đầu mút dây mũi tên khi người dùng kéo di chuyển các hộp sơ đồ và xuất bản vẽ sắc nét.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng bảng trắng sơ đồ cộng tác hoàn chỉnh `smart_snapping_whiteboard.ts`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng bảng trắng sơ đồ cộng tác hoàn chỉnh `smart_snapping_whiteboard.ts`

**Tags:** #j5_realtime_ott_collab_gis #day39 #smart_snapping #orthogonal_connectors #diagram_export

---

## Day 40 — Chế Tạo Động Cơ Bảng Tính (Phần 1): Bộ Phân Tích Công Thức Ô, Tham Chiếu Tương Đối/Tuyệt Đối (`A1` vs `$A$1`) & Vùng Chọn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích chuỗi biểu thức số học, hàm tổng hợp dải ô và tự động tịnh tiến địa chỉ ô chính xác khi sao chép công thức.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 36 (Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`): Hiểu vì sao mọi trình soạn thảo chuyên nghiệp đều từ bỏ `contenteditable` tự do để quản lý cây mô hì; Day 37 (Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người): Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu ngườ; Day 38 (Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể): Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ kiến; Day 39 (Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector): Tự động cập nhật đầu mút dây mũi tên khi người dùng kéo di chuyển các hộp sơ đồ và xuất bản vẽ sắc n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Chế Tạo Động Cơ Bảng Tính (Phần 2): Đồ Thị Phụ Thuộc Ô `DAG`, Tính Lại Tối Tiểu Theo Thứ Tự Topo & Bắt Lỗi Vòng `#CYCLE!` (Chỉ tính toán lại đúng nhánh ô bị ảnh hưởng trong vài mili-giây trên bảng 100.000 ô mà không quét lại toàn trang tính.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ phân tích và định trị công thức bảng tính có kiểu `spreadsheet_formula_lexer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ phân tích và định trị công thức bảng tính có kiểu `spreadsheet_formula_lexer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Phân tích chuỗi biểu thức số học, hàm tổng hợp dải ô và tự động tịnh tiến địa chỉ ô chính xác k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chế Tạo Động Cơ Bảng Tính (Phần 1): Bộ Phân Tích Công Thức Ô, Tham Chiếu Tương Đối/Tuyệt Đối (`A1` vs `$A$1`) & Vùng Chọn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích chuỗi biểu thức số học, hàm tổng hợp dải ô và tự động tịnh tiến địa chỉ ô chính xác khi sao chép công thức.
- Bài 2: Triển khai & kiểm chứng tự động Bộ phân tích và định trị công thức bảng tính có kiểu `spreadsheet_formula_lexer.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ phân tích và định trị công thức bảng tính có kiểu `spreadsheet_formula_lexer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day40 #spreadsheet_engine #formula_parser #cell_references

---

## Day 41 — Chế Tạo Động Cơ Bảng Tính (Phần 2): Đồ Thị Phụ Thuộc Ô `DAG`, Tính Lại Tối Tiểu Theo Thứ Tự Topo & Bắt Lỗi Vòng `#CYCLE!`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chỉ tính toán lại đúng nhánh ô bị ảnh hưởng trong vài mili-giây trên bảng 100.000 ô mà không quét lại toàn trang tính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 37 (Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người): Đảm bảo khi người A bấm `Ctrl+Z` thì chỉ hoàn tác đúng chữ người A vừa gõ mà không xóa nhầm câu ngườ; Day 38 (Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể): Chỉ gửi lệnh vẽ cho các hình thực sự nằm trong khung nhìn hiện tại để giữ vững 60fps trên sơ đồ kiến; Day 39 (Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector): Tự động cập nhật đầu mút dây mũi tên khi người dùng kéo di chuyển các hộp sơ đồ và xuất bản vẽ sắc n; Day 40 (Chế Tạo Động Cơ Bảng Tính (Phần 1): Bộ Phân Tích Công Thức Ô, Tham Chiếu Tương Đối/Tuyệt Đối (`A1` vs `$A$1`) & Vùng Chọn): Phân tích chuỗi biểu thức số học, hàm tổng hợp dải ô và tự động tịnh tiến địa chỉ ô chính xác khi sa
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng bảng tính công thức phản ứng có cuộn ảo triệu ô `dag_spreadsheet_studio.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng bảng tính công thức phản ứng có cuộn ảo triệu ô `dag_spreadsheet_studio.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chỉ tính toán lại đúng nhánh ô bị ảnh hưởng trong vài mili-giây trên bảng 100.000 ô mà không qu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Chế Tạo Động Cơ Bảng Tính (Phần 2): Đồ Thị Phụ Thuộc Ô `DAG`, Tính Lại Tối Tiểu Theo Thứ Tự Topo & Bắt Lỗi Vòng `#CYCLE!`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ tính toán lại đúng nhánh ô bị ảnh hưởng trong vài mili-giây trên bảng 100.000 ô mà không quét lại toàn trang tính.
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng bảng tính công thức phản ứng có cuộn ảo triệu ô `dag_spreadsheet_studio.ts`
- Sản phẩm đầu ra kiểm chứng: Ứng dụng bảng tính công thức phản ứng có cuộn ảo triệu ô `dag_spreadsheet_studio.ts`

**Tags:** #j5_realtime_ott_collab_gis #day41 #dependency_dag #incremental_recalc #cycle_error_sheet

---

## Day 42 — Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ thanh mục lục.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay (Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/270` kèm nhúng font tiếng)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình đọc tài liệu PDF tùy biến có tìm kiếm tức thì `virtualized_pdf_reader.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình đọc tài liệu PDF tùy biến có tìm kiếm tức thì `virtualized_pdf_reader.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ thanh mục lục.
- Bài 2: Triển khai & kiểm chứng tự động Trình đọc tài liệu PDF tùy biến có tìm kiếm tức thì `virtualized_pdf_reader.tsx`
- Sản phẩm đầu ra kiểm chứng: Trình đọc tài liệu PDF tùy biến có tìm kiếm tức thì `virtualized_pdf_reader.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day42 #pdf_js #pdf_text_layer #lazy_page_rendering

---

## Day 43 — Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/270` kèm nhúng font tiếng Việt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng): Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ thanh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt` (Sinh trực tiếp tệp bảng tính có công thức cộng tổng động, màu nền cảnh báo và biểu đồ thanh tiến độ dự án không cần gói )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ kéo-thả vị trí con dấu và xuất PDF tiếng Việt chuẩn in ấn `precision_pdf_stamper.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Công cụ kéo-thả vị trí con dấu và xuất PDF tiếng Việt chuẩn in ấn `precision_pdf_stamper.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/270` kèm nhúng font tiếng Việt.
- Bài 2: Triển khai & kiểm chứng tự động Công cụ kéo-thả vị trí con dấu và xuất PDF tiếng Việt chuẩn in ấn `precision_pdf_stamper.ts`
- Sản phẩm đầu ra kiểm chứng: Công cụ kéo-thả vị trí con dấu và xuất PDF tiếng Việt chuẩn in ấn `precision_pdf_stamper.ts`

**Tags:** #j5_realtime_ott_collab_gis #day43 #pdf_lib #pdf_coordinate_mapping #vietnamese_fonts

---

## Day 44 — Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sinh trực tiếp tệp bảng tính có công thức cộng tổng động, màu nền cảnh báo và biểu đồ thanh tiến độ dự án không cần gói C++.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng): Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ thanh; Day 43 (Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay): Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/270` 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Tự Động Hóa Sinh Hợp Đồng `Word` (`.docx` Năm 2026) Có Bảng Động & Gỡ Bẫy Lỗi Phông Chữ / Tràn RAM Khi Xuất Tệp Lớn (Trộn dữ liệu có cấu trúc vào mẫu hợp đồng nhiều điều khoản giữ nguyên định dạng lề in và xuất theo luồng nén mượt mà.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Động cơ xuất báo cáo tài chính & lịch biểu Gantt chuẩn `.xlsx` `xlsx_gantt_report_builder.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Động cơ xuất báo cáo tài chính & lịch biểu Gantt chuẩn `.xlsx` `xlsx_gantt_report_builder.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Sinh trực tiếp tệp bảng tính có công thức cộng tổng động, màu nền cảnh báo và biểu đồ thanh tiế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sinh trực tiếp tệp bảng tính có công thức cộng tổng động, màu nền cảnh báo và biểu đồ thanh tiến độ dự án không cần gói C++.
- Bài 2: Triển khai & kiểm chứng tự động Động cơ xuất báo cáo tài chính & lịch biểu Gantt chuẩn `.xlsx` `xlsx_gantt_report_builder.ts`
- Sản phẩm đầu ra kiểm chứng: Động cơ xuất báo cáo tài chính & lịch biểu Gantt chuẩn `.xlsx` `xlsx_gantt_report_builder.ts`

**Tags:** #j5_realtime_ott_collab_gis #day44 #excel_xlsx_export #spreadsheet_styling #gantt_projection

---

## Day 45 — Tự Động Hóa Sinh Hợp Đồng `Word` (`.docx` Năm 2026) Có Bảng Động & Gỡ Bẫy Lỗi Phông Chữ / Tràn RAM Khi Xuất Tệp Lớn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Trộn dữ liệu có cấu trúc vào mẫu hợp đồng nhiều điều khoản giữ nguyên định dạng lề in và xuất theo luồng nén mượt mà.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng): Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ thanh; Day 43 (Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay): Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/270` ; Day 44 (Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt`): Sinh trực tiếp tệp bảng tính có công thức cộng tổng động, màu nền cảnh báo và biểu đồ thanh tiến độ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Soạn Thảo `ProseMirror`, Bảng Trắng `R-Tree`, Bảng Tính `DAG` & Xuất `PDF`/`Excel`/`Word` (Tích hợp liền mạch cả 4 công cụ làm việc tri thức và xuất bản hồ sơ đóng dấu chính xác.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ máy kết xuất hợp đồng `.docx` đa điều khoản `docx_contract_composer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ máy kết xuất hợp đồng `.docx` đa điều khoản `docx_contract_composer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Trộn dữ liệu có cấu trúc vào mẫu hợp đồng nhiều điều khoản giữ nguyên định dạng lề in và xuất t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Tự Động Hóa Sinh Hợp Đồng `Word` (`.docx` Năm 2026) Có Bảng Động & Gỡ Bẫy Lỗi Phông Chữ / Tràn RAM Khi Xuất Tệp Lớn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trộn dữ liệu có cấu trúc vào mẫu hợp đồng nhiều điều khoản giữ nguyên định dạng lề in và xuất theo luồng nén mượt mà.
- Bài 2: Triển khai & kiểm chứng tự động Bộ máy kết xuất hợp đồng `.docx` đa điều khoản `docx_contract_composer.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ máy kết xuất hợp đồng `.docx` đa điều khoản `docx_contract_composer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day45 #word_docx_openxml #document_templating #streaming_zip_export

---

## Day 46 — Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Soạn Thảo `ProseMirror`, Bảng Trắng `R-Tree`, Bảng Tính `DAG` & Xuất `PDF`/`Excel`/`Word`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` | Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tích hợp liền mạch cả 4 công cụ làm việc tri thức và xuất bản hồ sơ đóng dấu chính xác.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng): Nạp từng trang theo luồng cho tệp PDF dài 500 trang không chiếm hết RAM trình duyệt và đồng bộ thanh; Day 43 (Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay): Áp dụng công thức lật trục tung gốc trái-dưới kể cả khi trang PDF có cờ xoay ngang `/Rotate 90/270` ; Day 44 (Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt`): Sinh trực tiếp tệp bảng tính có công thức cộng tổng động, màu nền cảnh báo và biểu đồ thanh tiến độ ; Day 45 (Tự Động Hóa Sinh Hợp Đồng `Word` (`.docx` Năm 2026) Có Bảng Động & Gỡ Bẫy Lỗi Phông Chữ / Tràn RAM Khi Xuất Tệp Lớn): Trộn dữ liệu có cấu trúc vào mẫu hợp đồng nhiều điều khoản giữ nguyên định dạng lề in và xuất theo l
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ ứng dụng văn phòng trực tuyến thu gọn `ch05_web_productivity_suite`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ ứng dụng văn phòng trực tuyến thu gọn `ch05_web_productivity_suite`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Tích hợp liền mạch cả 4 công cụ làm việc tri thức và xuất bản hồ sơ đóng dấu chính xác.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Soạn Thảo `ProseMirror`, Bảng Trắng `R-Tree`, Bảng Tính `DAG` & Xuất `PDF`/`Excel`/`Word`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp liền mạch cả 4 công cụ làm việc tri thức và xuất bản hồ sơ đóng dấu chính xác.
- Bài 2: Triển khai & kiểm chứng tự động Bộ ứng dụng văn phòng trực tuyến thu gọn `ch05_web_productivity_suite`
- Sản phẩm đầu ra kiểm chứng: Bộ ứng dụng văn phòng trực tuyến thu gọn `ch05_web_productivity_suite`

**Tags:** #j5_realtime_ott_collab_gis #day46 #review #prosemirror #whiteboard_rtree #pdf_xlsx_docx

---

# Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone

## Day 47 — Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời rạc với bảng cột liên tục của Arrow.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker (Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không cần máy chủ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện lọc & tổng hợp nhanh trên bảng cột nhị phân `arrow_columnar_processor.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Thư viện lọc & tổng hợp nhanh trên bảng cột nhị phân `arrow_columnar_processor.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời rạc với bảng cột liên tục của Arrow.
- Bài 2: Triển khai & kiểm chứng tự động Thư viện lọc & tổng hợp nhanh trên bảng cột nhị phân `arrow_columnar_processor.ts`
- Sản phẩm đầu ra kiểm chứng: Thư viện lọc & tổng hợp nhanh trên bảng cột nhị phân `arrow_columnar_processor.ts`

**Tags:** #j5_realtime_ott_collab_gis #day47 #apache_arrow #columnar_memory #zero_copy_ipc

---

## Day 48 — Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không cần máy chủ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker): So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời rạc v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range` (Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng trăm MB.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sổ tay truy vấn SQL phân tích ngoại tuyến trên trình duyệt `duckdb_local_sql_studio.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Sổ tay truy vấn SQL phân tích ngoại tuyến trên trình duyệt `duckdb_local_sql_studio.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không cần máy chủ.
- Bài 2: Triển khai & kiểm chứng tự động Sổ tay truy vấn SQL phân tích ngoại tuyến trên trình duyệt `duckdb_local_sql_studio.tsx`
- Sản phẩm đầu ra kiểm chứng: Sổ tay truy vấn SQL phân tích ngoại tuyến trên trình duyệt `duckdb_local_sql_studio.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day48 #duckdb_wasm #in_browser_olap #pivot_analytics

---

## Day 49 — Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng trăm MB.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker): So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời rạc v; Day 48 (Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker): Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey` (Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòng tiền và chuyển đổi phễu)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình khám phá tệp `Parquet` từ xa tốc độ cao `parquet_range_explorer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình khám phá tệp `Parquet` từ xa tốc độ cao `parquet_range_explorer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng h
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng trăm MB.
- Bài 2: Triển khai & kiểm chứng tự động Trình khám phá tệp `Parquet` từ xa tốc độ cao `parquet_range_explorer.ts`
- Sản phẩm đầu ra kiểm chứng: Trình khám phá tệp `Parquet` từ xa tốc độ cao `parquet_range_explorer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day49 #parquet_http_range #column_pruning #zero_server_bi

---

## Day 50 — Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòng tiền và chuyển đổi phễu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker): So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời rạc v; Day 48 (Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker): Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không c; Day 49 (Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`): Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút (Kết hợp mô phỏng vật lý hạt của D3 với khả năng kéo-ghim nút và tìm kiếm làm nổi bật nhánh quan hệ liên quan.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ biểu đồ phân tích dòng chảy ngân sách tùy biến bằng `D3` `d3_sankey_flow_chart.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ biểu đồ phân tích dòng chảy ngân sách tùy biến bằng `D3` `d3_sankey_flow_chart.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòng tiền và chuyển đổi phễu.
- Bài 2: Triển khai & kiểm chứng tự động Bộ biểu đồ phân tích dòng chảy ngân sách tùy biến bằng `D3` `d3_sankey_flow_chart.tsx`
- Sản phẩm đầu ra kiểm chứng: Bộ biểu đồ phân tích dòng chảy ngân sách tùy biến bằng `D3` `d3_sankey_flow_chart.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day50 #d3_scales_shapes #sankey_diagram #custom_dataviz

---

## Day 51 — Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết hợp mô phỏng vật lý hạt của D3 với khả năng kéo-ghim nút và tìm kiếm làm nổi bật nhánh quan hệ liên quan.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker): So sánh trực tiếp chi phí bộ nhớ và tốc độ quét tính tổng giữa mảng 1 triệu đối tượng JSON rời rạc v; Day 48 (Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker): Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không c; Day 49 (Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`): Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng t; Day 50 (Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`): Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòng tiề
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Trực Quan Hóa Chuỗi Thời Gian Lớn Với `Apache ECharts` (Phần 1): Thuật Toán Giảm Mẫu Giữ Đỉnh `LTTB` Cho 500.000 Điểm (Hiển thị mượt đường biến động nửa triệu mẫu đo mà vẫn giữ nguyên các đỉnh bất thường quan trọng không bị làm phẳng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình khám phá mạng lưới quan hệ tương tác tốc độ cao `d3_canvas_network_explorer.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trình khám phá mạng lưới quan hệ tương tác tốc độ cao `d3_canvas_network_explorer.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kết hợp mô phỏng vật lý hạt của D3 với khả năng kéo-ghim nút và tìm kiếm làm nổi bật nhánh quan
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp mô phỏng vật lý hạt của D3 với khả năng kéo-ghim nút và tìm kiếm làm nổi bật nhánh quan hệ liên quan.
- Bài 2: Triển khai & kiểm chứng tự động Trình khám phá mạng lưới quan hệ tương tác tốc độ cao `d3_canvas_network_explorer.tsx`
- Sản phẩm đầu ra kiểm chứng: Trình khám phá mạng lưới quan hệ tương tác tốc độ cao `d3_canvas_network_explorer.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day51 #d3_force_graph #network_topology #canvas_dataviz

---

## Day 52 — Trực Quan Hóa Chuỗi Thời Gian Lớn Với `Apache ECharts` (Phần 1): Thuật Toán Giảm Mẫu Giữ Đỉnh `LTTB` Cho 500.000 Điểm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiển thị mượt đường biến động nửa triệu mẫu đo mà vẫn giữ nguyên các đỉnh bất thường quan trọng không bị làm phẳng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker): Biến trình duyệt thành kho dữ liệu phân tích xử lý mượt tệp CSV và JSON hàng trăm nghìn dòng không c; Day 49 (Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`): Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng t; Day 50 (Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`): Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòng tiề; Day 51 (Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút): Kết hợp mô phỏng vật lý hạt của D3 với khả năng kéo-ghim nút và tìm kiếm làm nổi bật nhánh quan hệ l
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Bảng Điều Khiển Tương Tác Với `Apache ECharts` (Phần 2): Quét Chọn Khung `Brush` & Lọc Chéo Đồng Bộ Giữa Nhiều Biểu Đồ (Khoanh vùng bất kỳ khoảng thời gian nào trên biểu đồ chính để lọc tức thì biểu đồ phân bố và bảng chi tiết bên cạnh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Biểu đồ giám sát thông số chuỗi thời gian mật độ cao `echarts_lttb_monitor.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Biểu đồ giám sát thông số chuỗi thời gian mật độ cao `echarts_lttb_monitor.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiển thị mượt đường biến động nửa triệu mẫu đo mà vẫn giữ nguyên các đỉnh bất thường quan trọng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Trực Quan Hóa Chuỗi Thời Gian Lớn Với `Apache ECharts` (Phần 1): Thuật Toán Giảm Mẫu Giữ Đỉnh `LTTB` Cho 500.000 Điểm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị mượt đường biến động nửa triệu mẫu đo mà vẫn giữ nguyên các đỉnh bất thường quan trọng không bị làm phẳng.
- Bài 2: Triển khai & kiểm chứng tự động Biểu đồ giám sát thông số chuỗi thời gian mật độ cao `echarts_lttb_monitor.tsx`
- Sản phẩm đầu ra kiểm chứng: Biểu đồ giám sát thông số chuỗi thời gian mật độ cao `echarts_lttb_monitor.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day52 #apache_echarts #lttb_downsampling #high_density_charts

---

## Day 53 — Bảng Điều Khiển Tương Tác Với `Apache ECharts` (Phần 2): Quét Chọn Khung `Brush` & Lọc Chéo Đồng Bộ Giữa Nhiều Biểu Đồ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khoanh vùng bất kỳ khoảng thời gian nào trên biểu đồ chính để lọc tức thì biểu đồ phân bố và bảng chi tiết bên cạnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`): Chỉ tải đúng siêu dữ liệu chân tệp và 2 cột cần tính toán thay vì tải nguyên tệp dữ liệu nặng hàng t; Day 50 (Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`): Dùng D3 làm bộ máy tính toán tọa độ chính xác kết hợp kết xuất giao diện sạch để dựng sơ đồ dòng tiề; Day 51 (Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút): Kết hợp mô phỏng vật lý hạt của D3 với khả năng kéo-ghim nút và tìm kiếm làm nổi bật nhánh quan hệ l; Day 52 (Trực Quan Hóa Chuỗi Thời Gian Lớn Với `Apache ECharts` (Phần 1): Thuật Toán Giảm Mẫu Giữ Đỉnh `LTTB` Cho 500.000 Điểm): Hiển thị mượt đường biến động nửa triệu mẫu đo mà vẫn giữ nguyên các đỉnh bất thường quan trọng khôn
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Màn hình điều hành phân tích đa chiều liên kết chặt `echarts_crossfilter_cockpit.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Màn hình điều hành phân tích đa chiều liên kết chặt `echarts_crossfilter_cockpit.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Khoanh vùng bất kỳ khoảng thời gian nào trên biểu đồ chính để lọc tức thì biểu đồ phân bố và bả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bảng Điều Khiển Tương Tác Với `Apache ECharts` (Phần 2): Quét Chọn Khung `Brush` & Lọc Chéo Đồng Bộ Giữa Nhiều Biểu Đồ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khoanh vùng bất kỳ khoảng thời gian nào trên biểu đồ chính để lọc tức thì biểu đồ phân bố và bảng chi tiết bên cạnh.
- Bài 2: Triển khai & kiểm chứng tự động Màn hình điều hành phân tích đa chiều liên kết chặt `echarts_crossfilter_cockpit.tsx`
- Sản phẩm đầu ra kiểm chứng: Màn hình điều hành phân tích đa chiều liên kết chặt `echarts_crossfilter_cockpit.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day53 #crossfilter_charts #interactive_brushing #linked_dashboards

---

## Day 54 — Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện tích khi tiến về hai cực.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL` (Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu trữ duy nhất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ công cụ kiểm duyệt, chuẩn hóa và chuyển đổi dữ liệu địa lý `geojson_crs_validator.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ công cụ kiểm duyệt, chuẩn hóa và chuyển đổi dữ liệu địa lý `geojson_crs_validator.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện tích khi tiến về hai cực.
- Bài 2: Triển khai & kiểm chứng tự động Bộ công cụ kiểm duyệt, chuẩn hóa và chuyển đổi dữ liệu địa lý `geojson_crs_validator.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ công cụ kiểm duyệt, chuẩn hóa và chuyển đổi dữ liệu địa lý `geojson_crs_validator.ts`

**Tags:** #j5_realtime_ott_collab_gis #day54 #geojson_spec #wgs84_mercator #geospatial_basics

---

## Day 55 — Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu trữ duy nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`): Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện tích k
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu (Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận theo mức phóng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Máy khách bản đồ vector tự chủ có giao diện Sáng/Tối `selfhosted_pmtiles_map.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Máy khách bản đồ vector tự chủ có giao diện Sáng/Tối `selfhosted_pmtiles_map.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu trữ duy nhất.
- Bài 2: Triển khai & kiểm chứng tự động Máy khách bản đồ vector tự chủ có giao diện Sáng/Tối `selfhosted_pmtiles_map.ts`
- Sản phẩm đầu ra kiểm chứng: Máy khách bản đồ vector tự chủ có giao diện Sáng/Tối `selfhosted_pmtiles_map.ts`

**Tags:** #j5_realtime_ott_collab_gis #day55 #maplibre_gl #pmtiles_archive #custom_map_styles

---

## Day 56 — Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận theo mức phóng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`): Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện tích k; Day 55 (Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`): Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing` (Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trình duyệt.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản đồ đô thị 3D và gom cụm điểm tương tác nhanh `maplibre_3d_cluster_explorer.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bản đồ đô thị 3D và gom cụm điểm tương tác nhanh `maplibre_3d_cluster_explorer.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao n
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận theo mức phóng.
- Bài 2: Triển khai & kiểm chứng tự động Bản đồ đô thị 3D và gom cụm điểm tương tác nhanh `maplibre_3d_cluster_explorer.ts`
- Sản phẩm đầu ra kiểm chứng: Bản đồ đô thị 3D và gom cụm điểm tương tác nhanh `maplibre_3d_cluster_explorer.ts`

**Tags:** #j5_realtime_ott_collab_gis #day56 #vector_tiles_3d #point_clustering #terrain_hillshade

---

## Day 57 — Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trình duyệt.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`): Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện tích k; Day 55 (Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`): Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu ; Day 56 (Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu): Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer` (Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng di chuyển đô thị ở )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ quy hoạch vùng giao hàng & cảnh báo đi lệch lộ trình `turf_geofence_planner.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Công cụ quy hoạch vùng giao hàng & cảnh báo đi lệch lộ trình `turf_geofence_planner.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trình duyệt.
- Bài 2: Triển khai & kiểm chứng tự động Công cụ quy hoạch vùng giao hàng & cảnh báo đi lệch lộ trình `turf_geofence_planner.ts`
- Sản phẩm đầu ra kiểm chứng: Công cụ quy hoạch vùng giao hàng & cảnh báo đi lệch lộ trình `turf_geofence_planner.ts`

**Tags:** #j5_realtime_ott_collab_gis #day57 #turf_js #spatial_geometry #geofencing_polygon

---

## Day 58 — Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng di chuyển đô thị ở 60fps.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`): Hiểu rõ quy ước thứ tự kinh độ đứng trước vĩ độ `[lng, lat]` của chuẩn GeoJSON và sai số diện tích k; Day 55 (Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`): Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu ; Day 56 (Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu): Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận t; Day 57 (Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`): Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ (Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng chuyển chế độ xem.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản đồ nhiệt khối 3D và mô phỏng hành trình triệu điểm `deckgl_urban_mobility_gpu.tsx`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bản đồ nhiệt khối 3D và mô phỏng hành trình triệu điểm `deckgl_urban_mobility_gpu.tsx`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng di chuyển đô thị ở 60fps.
- Bài 2: Triển khai & kiểm chứng tự động Bản đồ nhiệt khối 3D và mô phỏng hành trình triệu điểm `deckgl_urban_mobility_gpu.tsx`
- Sản phẩm đầu ra kiểm chứng: Bản đồ nhiệt khối 3D và mô phỏng hành trình triệu điểm `deckgl_urban_mobility_gpu.tsx`

**Tags:** #j5_realtime_ott_collab_gis #day58 #deck_gl #gpu_geospatial #binary_attribute_layers

---

## Day 59 — Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng chuyển chế độ xem.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 55 (Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`): Loại bỏ hoàn toàn chi phí tính tiền theo lượt tải bản đồ nhờ đọc mảnh byte trực tiếp từ một tệp lưu ; Day 56 (Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu): Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận t; Day 57 (Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`): Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trì; Day 58 (Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`): Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl` (Xây dựng luồng phân tích không gian – thời gian chạy trọn vẹn phía khách với tốc độ tương tác tức thì.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm định độ chính xác tọa độ và tối ưu bộ nhớ bản đồ `gis_precision_memory_guard.ts`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Bộ kiểm định độ chính xác tọa độ và tối ưu bộ nhớ bản đồ `gis_precision_memory_guard.ts`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng chuyển chế độ xem.
- Bài 2: Triển khai & kiểm chứng tự động Bộ kiểm định độ chính xác tọa độ và tối ưu bộ nhớ bản đồ `gis_precision_memory_guard.ts`
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm định độ chính xác tọa độ và tối ưu bộ nhớ bản đồ `gis_precision_memory_guard.ts`

**Tags:** #j5_realtime_ott_collab_gis #day59 #coordinate_order_fix #geodesic_accuracy #map_layer_cleanup

---

## Day 60 — Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây dựng luồng phân tích không gian – thời gian chạy trọn vẹn phía khách với tốc độ tương tác tức thì.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu): Giữ khung hình xoay nghiêng bản đồ 3D mượt mà trong khi hiển thị mật độ cửa hàng và trạm giao nhận t; Day 57 (Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`): Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trì; Day 58 (Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`): Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng; Day 59 (Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ): Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng chuyển
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Khóa 5 (Phần 1): Bàn Điều Hành `GeoMedia Command` — Bản Đồ `MapLibre` + `Deck.gl`, Khoanh Vùng Lọc `DuckDB-WASM` & Liên Lạc Nhóm `WebRTC` (Vẽ đa giác trực tiếp trên bản đồ để truy vấn tức thì hàng triệu sự kiện lịch sử qua DuckDB-WASM đồng thời đàm thoại nhóm)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trạm khám phá dữ liệu lớn & địa lý không máy chủ `ch06_geo_olap_dashboard`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Trạm khám phá dữ liệu lớn & địa lý không máy chủ `ch06_geo_olap_dashboard`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Xây dựng luồng phân tích không gian – thời gian chạy trọn vẹn phía khách với tốc độ tương tác t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây dựng luồng phân tích không gian – thời gian chạy trọn vẹn phía khách với tốc độ tương tác tức thì.
- Bài 2: Triển khai & kiểm chứng tự động Trạm khám phá dữ liệu lớn & địa lý không máy chủ `ch06_geo_olap_dashboard`
- Sản phẩm đầu ra kiểm chứng: Trạm khám phá dữ liệu lớn & địa lý không máy chủ `ch06_geo_olap_dashboard`

**Tags:** #j5_realtime_ott_collab_gis #day60 #review #duckdb_arrow #echarts_d3 #maplibre_deckgl

---

## Day 61 — Capstone Khóa 5 (Phần 1): Bàn Điều Hành `GeoMedia Command` — Bản Đồ `MapLibre` + `Deck.gl`, Khoanh Vùng Lọc `DuckDB-WASM` & Liên Lạc Nhóm `WebRTC`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vẽ đa giác trực tiếp trên bản đồ để truy vấn tức thì hàng triệu sự kiện lịch sử qua DuckDB-WASM đồng thời đàm thoại nhóm độ trễ thấp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 57 (Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`): Kiểm tra tức thì phương tiện có đi chệch hành lang lộ trình hay đi vào khu vực hạn chế ngay trên trì; Day 58 (Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`): Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng; Day 59 (Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ): Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng chuyển; Day 60 (Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl`): Xây dựng luồng phân tích không gian – thời gian chạy trọn vẹn phía khách với tốc độ tương tác tức th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 5 (Phần 2): Bảng Trắng Tác Nghiệp Cộng Tác `Yjs`, Trích Xuất Đoạn Ghi Hình `WebCodecs` + `AudioWorklet` & Xuất Hồ Sơ `PDF` Đóng Dấu + `Excel` (Phác thảo phương án điều phối đa con trỏ trên nền `Canvas 2D`, cắt xuất video hiện trường đã lọc ồn và xuất biên bản PDF)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Phân hệ bản đồ GPU, phân tích OLAP và liên lạc `WebRTC` của `GeoMedia Command`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Phân hệ bản đồ GPU, phân tích OLAP và liên lạc `WebRTC` của `GeoMedia Command`; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Vẽ đa giác trực tiếp trên bản đồ để truy vấn tức thì hàng triệu sự kiện lịch sử qua DuckDB-WASM
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Capstone Khóa 5 (Phần 1): Bàn Điều Hành `GeoMedia Command` — Bản Đồ `MapLibre` + `Deck.gl`, Khoanh Vùng Lọc `DuckDB-WASM` & Liên Lạc Nhóm `WebRTC`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẽ đa giác trực tiếp trên bản đồ để truy vấn tức thì hàng triệu sự kiện lịch sử qua DuckDB-WASM đồng thời đàm thoại nhóm độ trễ thấp.
- Bài 2: Triển khai & kiểm chứng tự động Phân hệ bản đồ GPU, phân tích OLAP và liên lạc `WebRTC` của `GeoMedia Command`
- Sản phẩm đầu ra kiểm chứng: Phân hệ bản đồ GPU, phân tích OLAP và liên lạc `WebRTC` của `GeoMedia Command`

**Tags:** #j5_realtime_ott_collab_gis #day61 #capstone #geomedia_map #webrtc_comms #duckdb_olap

---

## Day 62 — Capstone Khóa 5 (Phần 2): Bảng Trắng Tác Nghiệp Cộng Tác `Yjs`, Trích Xuất Đoạn Ghi Hình `WebCodecs` + `AudioWorklet` & Xuất Hồ Sơ `PDF` Đóng Dấu + `Excel`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS | Chương: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone | Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phác thảo phương án điều phối đa con trỏ trên nền `Canvas 2D`, cắt xuất video hiện trường đã lọc ồn và xuất biên bản PDF đóng dấu chuẩn xác (năm 2026).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 58 (Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`): Bỏ qua bước tạo đối tượng JS trung gian bằng cách nạp thẳng `Float32Array` lên GPU để mô phỏng luồng; Day 59 (Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ): Thiết lập lớp kiểm tra tọa độ đầu vào và giải phóng sạch các tầng dữ liệu động khi người dùng chuyển; Day 60 (Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl`): Xây dựng luồng phân tích không gian – thời gian chạy trọn vẹn phía khách với tốc độ tương tác tức th; Day 61 (Capstone Khóa 5 (Phần 1): Bàn Điều Hành `GeoMedia Command` — Bản Đồ `MapLibre` + `Deck.gl`, Khoanh Vùng Lọc `DuckDB-WASM` & Liên Lạc Nhóm `WebRTC`): Vẽ đa giác trực tiếp trên bản đồ để truy vấn tức thì hàng triệu sự kiện lịch sử qua DuckDB-WASM đồng
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng hoàn chỉnh `GeoMedia Command v1.0` vượt qua toàn bộ kiểm thử đồng bộ và xuất bản chứng từ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng đầu ra thực tế: Ứng dụng hoàn chỉnh `GeoMedia Command v1.0` vượt qua toàn bộ kiểm thử đồng bộ và xuất bản chứng từ; Giải thích rõ cơ chế bên dưới & xử lý tối thiểu 2 trường hợp biên của: Phác thảo phương án điều phối đa con trỏ trên nền `Canvas 2D`, cắt xuất video hiện trường đã lọ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng thực thi minh họa trực quan cho: Capstone Khóa 5 (Phần 2): Bảng Trắng Tác Nghiệp Cộng Tác `Yjs`, Trích Xuất Đoạn Ghi Hình `WebCodecs` + `AudioWorklet` & Xuất Hồ Sơ `PDF` Đóng Dấu + `Excel`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được không chặn luồng nhập tay, sơ đồ Mermaid, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phác thảo phương án điều phối đa con trỏ trên nền `Canvas 2D`, cắt xuất video hiện trường đã lọc ồn và xuất biên bản PDF đóng dấu chuẩn xác (năm 2026).
- Bài 2: Triển khai & kiểm chứng tự động Ứng dụng hoàn chỉnh `GeoMedia Command v1.0` vượt qua toàn bộ kiểm thử đồng bộ và xuất bản chứng từ
- Sản phẩm đầu ra kiểm chứng: Ứng dụng hoàn chỉnh `GeoMedia Command v1.0` vượt qua toàn bộ kiểm thử đồng bộ và xuất bản chứng từ

**Tags:** #j5_realtime_ott_collab_gis #day62 #capstone #webcodecs_export #collab_whiteboard #pdf_stamper

---
