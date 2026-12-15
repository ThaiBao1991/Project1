# Giáo trình: Khóa 5: Đồ Họa Canvas 2D, Thời Gian Thực (WebRTC), OTT Streaming & DRM, Smart TV, WebCodecs, Web Audio, App Cộng Tác, DuckDB-WASM & Web GIS

- **Lĩnh vực:** HTML5 Canvas 2D, WebRTC SFU, OTT Video/DRM/SmartTV, WebCodecs, Web Audio DSP, Collaborative Docs/Sheets/PDF, DuckDB-WASM & Web GIS
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 62 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Vẽ và tối ưu các khung nhìn tương tác 2D tốc độ 60fps trên `HTML5 Canvas` và `OffscreenCanvas`.
- Xây dựng ứng dụng hội nghị `WebRTC SFU`, trình phát `OTT` có `DRM`/`Smart TV`, trình biên tập video `WebCodecs` và phòng thu `AudioWorklet`.
- Phát triển trình soạn thảo cộng tác đa con trỏ, bảng trắng vô cực `R-Tree`, bảng tính công thức `DAG` và xuất chứng từ `PDF`/`Excel`/`Word` chính xác.
- Truy vấn phân tích tệp `Parquet` triệu dòng ngay trên trình duyệt bằng `DuckDB-WASM` và hiển thị bản đồ `GIS` triệu vật thể trên GPU với `Deck.gl`.

## Chương 1: Chương 1: Làm Chủ Đồ Họa `HTML5 Canvas 2D` Cốt Lõi — Hệ Tọa Độ `HiDPI`, Đường Cong, Ma Trận Camera, Điểm Ảnh & Chọn Vật Thể (Day 1–9 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng nền tảng vẽ 2D tốc độ cao từng bước vững chắc trên trình duyệt trước khi bước lên bảng trắng cộng tác, biểu đồ triệu điểm và dựng phim.
### Unit: Bối cảnh vẽ 2D trên màn hình Retina, Hình học đường dẫn, Văn bản/Đổ màu, Ma trận Pan-Zoom, `ImageData`, Chọn vật thể & `OffscreenCanvas` (9 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Khởi Tạo `CanvasRenderingContext2D` Sắc Nét Trên Màn Hình `devicePixelRatio` Cao & Hệ Tọa Độ Vật Lý vs CSS
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hình Học Đường Dẫn Trên Canvas: Đối Tượng Tái Sử Dụng `Path2D`, Cung Tròn & Đường Cong Mượt `Cubic Bézier`
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đo Đạc Chữ Đa Dòng Với `measureText`, Dải Chuyển Màu `Gradient`, Đổ Bóng & Xuất Ảnh Nén Tốc Độ Cao `toBlob`
- **Day 4** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ngăn Xếp Trạng Thái & Ma Trận Biến Đổi 2D (`setTransform`): Xây Dựng Camera Kéo–Thu Phóng (`Pan & Zoom`) Neo Theo Con Trỏ
- **Day 5** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chế Độ Hòa Trộn Lớp Ảnh `globalCompositeOperation`: Tạo Cọ Tẩy Xóa Mềm, Đèn Chiếu Điểm & Mặt Nạ Cắt Hình Học
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thao Tác Trực Tiếp Mảng Điểm Ảnh `ImageData` (`Uint8ClampedArray`): Biểu Đồ Sáng Tối `Histogram`, Tẩy Nền & Bộ Lọc Chập
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Tra Chạm Vật Thể 2D: So Sánh `isPointInPath`, Khung Bao Hình Học & Bảng Màu Ẩn (`Color Picking Buffer`)
- **Day 8** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tách Luồng Vẽ Nặng Sang Worker Với `OffscreenCanvas`, Đệm Tĩnh `ImageBitmap` & Gỡ Bẫy Tụt Khung Hình
- **Day 9** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Tọa Độ `HiDPI`, Camera `Pan-Zoom`, `ImageData` & `OffscreenCanvas`

## Chương 2: Chương 2: Truyền Thông Thời Gian Thực `WebRTC` — Thiết Bị Nghe Nhìn, Báo Hiệu `SDP`, Xuyên Tường Lửa `ICE`/`TURN`, `DataChannel` & `SFU` (Day 10–19 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ dàn trải từng tầng của công nghệ gọi hình/thoại độ trễ mili-giây, truyền tệp ngang hàng nhiều gigabyte và hội nghị đa điểm.
### Unit: Quản lý MediaDevices, Báo hiệu SDP Perfect Negotiation, Xuyên NAT ICE/STUN/TURN, Truyền tệp P2P & Phòng họp SFU Simulcast (10 ngày · chiến lược `component`)
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Thiết Bị Nghe Nhìn Với `MediaDevices` (Phần 1): Ràng Buộc Độ Phân Giải Camera, Lọc Tiếng Vang & Đo Mức Âm Lượng
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Thiết Bị (Phần 2): Chia Sẻ Cửa Sổ Thuyết Trình `getDisplayMedia` & Đổi Nóng Nguồn Phát Qua `replaceTrack`
- **Day 12** [concept · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Báo Hiệu `SDP` (`Offer` / `Answer`) & Mẫu Thiết Kế `Perfect Negotiation` Chống Xung Đột Hai Đầu
- **Day 13** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xuyên Tường Lửa Mạng Thực Tế Với `ICE`: Thu Thập Ứng Viên `STUN`, Chuyển Tiếp Qua `TURN` TLS 443 & Tự Nối Lại `restartIce`
- **Day 14** [concept · 60p · 🖼️ `diagram_mermaid`]: Kênh Truyền Dữ Liệu Ngang Hàng `RTCDataChannel` (Phần 1): Chế Độ Tin Cậy Có Thứ Tự Đối Chiếu Chế Độ Không Chờ Phát Lại Độ Trễ Thấp
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kênh Truyền `RTCDataChannel` (Phần 2): Bắn Tệp Nhiều GB Trực Tiếp Giữa Hai Trình Duyệt Có Điều Tiết Bộ Đệm `bufferedamountlow`
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phòng Họp Đa Điểm Với Máy Chủ `SFU` (`mediasoup` / `LiveKit` Phần 1): Quản Lý Luồng Đăng Xuất/Theo Dõi Giữa 50 Người
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phòng Họp Đa Điểm `SFU` (Phần 2): Phát Đa Tầng Chất Lượng `Simulcast`, Chỉ Báo Người Đang Nói & Tắt Hình Khung Khuất Màn Hình
- **Day 18** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Chất Lượng Đường Truyền Bằng `getStats()` & Gỡ Bẫy Quên Dừng Luồng Phần Cứng Làm Sáng Đèn Camera
- **Day 19** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Luồng Media, `Perfect Negotiation`, `TURN`, `DataChannel` & Phòng Họp `SFU`

## Chương 3: Chương 3: Truyền Phát Video `OTT` (`MSE`, `HLS`/`LL-HLS`, `EME` DRM), Ứng Dụng `Smart TV` (`Tizen`/`webOS`) & Dựng Phim `WebCodecs` (Day 20–29 · Độ khó 2/5)
> **Mục tiêu:** Giải mã trọn vẹn công nghệ phía sau các nền tảng xem phim trực tuyến triệu người xem, giao diện TV phòng khách và trình biên tập video phần cứng.
### Unit: MediaSource Extensions, Phát thích ứng HLS/LL-HLS, Đo chỉ số QoE, Bản quyền số EME DRM & Điều hướng D-Pad trên Smart TV (4 ngày · chiến lược `component`)
- **Day 20** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu `MediaSource Extensions (MSE)`: Quản Lý Vùng Đệm `SourceBuffer` & Thuật Toán Thích Ứng Băng Thông Với `HLS.js`
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truyền Phát Độ Trễ Thấp `LL-HLS`, Đồng Bộ Phụ Đề Đa Ngôn Ngữ `WebVTT` & Đo Chỉ Số Trải Nghiệm Thực Tế `QoE`
- **Day 22** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảo Vệ Bản Quyền Số Với `Encrypted Media Extensions (EME)`: Quy Trình Cấp Giấy Phép `Widevine` / `FairPlay` & Xoay Khóa
- **Day 23** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phát Triển Ứng Dụng `Smart TV` (`Samsung Tizen` / `LG webOS`): Thuật Toán Điều Hướng 4 Chiều `Spatial LRUD` & Tối Ưu Bộ Nhớ TV
### Unit: Giải mã/Mã hóa phần cứng với WebCodecs API, Đóng gói MP4, Biên tập đa rãnh với FFmpeg.wasm & Gỡ bẫy rò rỉ VRAM (6 ngày · chiến lược `component`)
- **Day 24** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebCodecs API` (Phần 1): Giải Mã Khung Hình Phần Cứng Với `VideoDecoder` & Ghép Lớp Đồ Họa Trên Canvas
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebCodecs API` (Phần 2): Mã Hóa Tăng Tốc Phần Cứng `VideoEncoder` & Đóng Gói Tệp `.mp4` Tốc Độ Gấp 5 Lần Thực Tế
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuyển Đổi Định Dạng & Trích Xuất Sóng Âm Cục Bộ Trong Worker Với `FFmpeg.wasm` Không Chặn Luồng Giao Diện
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Giao Diện Dòng Thời Gian Đa Rãnh (`Multi-Track Video Timeline`): Kéo Cắt Mép Đoạn, Khóa Khung Hình & Xem Thử Mượt
- **Day 28** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Đa Phương Tiện Trên Web: Quên `VideoFrame.close()` Làm Treo GPU, Chính Sách Chặn `Autoplay` & Lệch Hình–Tiếng
- **Day 29** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Luồng Phát `OTT`/`EME`, Ứng Dụng `Smart TV` & Động Cơ Kết Xuất `WebCodecs`

## Chương 4: Chương 4: Kỹ Nghệ Âm Thanh Số Với `Web Audio API` — Đồ Thị Âm Thanh, Tổng Hợp Nhạc, Đồng Hồ Lập Lịch, `AudioWorklet` DSP & Phổ `FFT` (Day 30–35 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ xử lý tín hiệu âm thanh thời gian thực trên luồng ưu tiên cao của trình duyệt.
### Unit: Đồ thị định tuyến âm thanh, Tổng hợp sóng & Đường bao ADSR, Đồng hồ lập lịch không trôi nhịp, `AudioWorklet` DSP & Phổ FFT (6 ngày · chiến lược `component`)
- **Day 30** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Đồ Thị Định Tuyến `AudioContext`: Chuỗi Nút Nguồn – Bộ Lọc – Âm Lượng & Đặt Không Gian Hai Tai `StereoPanner`
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Âm Thanh Nhạc Cụ Điện Tử: Bộ Dao Động `OscillatorNode`, Đường Bao Cường Độ `ADSR` & Tiếng Vang Phòng `Convolver`
- **Day 32** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật Lập Lịch Nhịp Chính Xác Mili-Giây (`Lookahead Scheduler`) Kết Hợp Đồng Hồ Phần Cứng `currentTime`
- **Day 33** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết Bộ Xử Lý Tín Hiệu Riêng Trên Luồng Âm Thanh Ưu Tiên Với `AudioWorkletProcessor`: Cổng Chống Ồn & Giới Hạn Đỉnh
- **Day 34** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Quang Phổ Tần Số `AnalyserNode` (`FFT`) Ở 60fps & Gỡ Bẫy Rò Rỉ Nút Đồ Thị Âm Thanh Gây Rè Tiếng
- **Day 35** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Tổng Hợp Âm Nhạc, Đồng Hồ `Lookahead`, `AudioWorklet` & Quang Phổ `FFT`

## Chương 5: Chương 5: Ứng Dụng Cộng Tác & Văn Phòng — Soạn Thảo Cấu Trúc (`ProseMirror`/`TipTap`), Bảng Trắng `R-Tree`, Engine Bảng Tính & Xuất `PDF`/`Excel`/`Word` (Day 36–46 · Độ khó 2/5)
> **Mục tiêu:** Giải mã kiến trúc kỹ thuật của bộ phần mềm năng suất trực tuyến kiểu Notion, Figma, Google Sheets và công cụ đóng dấu chứng từ doanh nghiệp.
### Unit: Cây tài liệu có lược đồ ProseMirror/TipTap, Cộng tác đa con trỏ, Bảng trắng vô cực R-Tree & Động cơ bảng tính công thức DAG (6 ngày · chiến lược `component`)
- **Day 36** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Soạn Thảo Giàu Cấu Trúc (`ProseMirror` / `TipTap` Phần 1): Lược Đồ Nút Nghiêm Ngặt & Biến Đổi Bất Biến `Transaction`
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Soạn Thảo Cộng Tác Đa Con Trỏ (`ProseMirror` + `Yjs` Phần 2): Con Trỏ Trực Tiếp, Bình Luận Neo Đoạn & Hoàn Tác Riêng Từng Người
- **Day 38** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bảng Trắng Vô Cực (`Infinite Canvas` Phần 1): Chỉ Mục Không Gian `R-Tree` Cắt Lọc Khung Nhìn & Giữ Mượt 30.000 Vật Thể
- **Day 39** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Trắng Vô Cực (Phần 2): Đường Gióng Căn Chỉnh Thông Minh, Dây Nối Tự Bám Cạnh Hộp & Xuất Vùng Chọn Ra Vector
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Động Cơ Bảng Tính (Phần 1): Bộ Phân Tích Công Thức Ô, Tham Chiếu Tương Đối/Tuyệt Đối (`A1` vs `$A$1`) & Vùng Chọn
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chế Tạo Động Cơ Bảng Tính (Phần 2): Đồ Thị Phụ Thuộc Ô `DAG`, Tính Lại Tối Tiểu Theo Thứ Tự Topo & Bắt Lỗi Vòng `#CYCLE!`
### Unit: Hiển thị/Đóng dấu tọa độ chính xác trên PDF và Xuất báo cáo Excel (.xlsx) / Word (.docx) giàu định dạng bằng thuần JS/TS (5 ngày · chiến lược `component`)
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hiển Thị Tài Liệu `PDF` Mượt Mà Với `PDF.js`: Kết Xuất Trang Theo Khung Nhìn, Lớp Quét Chọn Chữ & Tìm Kiếm Tô Sáng
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Dấu & Ký Duyệt Chuẩn Xác Từng Mili-Mét Với `pdf-lib`: Quy Đổi Pixel Màn Hình Sang Điểm Vector `Points` & Xử Lý Trang Xoay
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Xuất Báo Cáo Quản Trị Ra `Excel` (`.xlsx`) Chuẩn TT200 Năm 2026: Đa Trang Tính, Gộp Ô, Định Dạng Tiền Tệ & Tiến Độ `Gantt`
- **Day 45** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Động Hóa Sinh Hợp Đồng `Word` (`.docx` Năm 2026) Có Bảng Động & Gỡ Bẫy Lỗi Phông Chữ / Tràn RAM Khi Xuất Tệp Lớn
- **Day 46** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng Soạn Thảo `ProseMirror`, Bảng Trắng `R-Tree`, Bảng Tính `DAG` & Xuất `PDF`/`Excel`/`Word`

## Chương 6: Chương 6: Phân Tích Cột `Apache Arrow` + `DuckDB-WASM`, Trực Quan Hóa (`D3.js`, `ECharts`), Bản Đồ Số `Web GIS` (`MapLibre`, `Deck.gl`) & Capstone (Day 47–62 · Độ khó 2/5)
> **Mục tiêu:** Biến trình duyệt thành trạm phân tích dữ liệu lớn OLAP triệu dòng và trung tâm bản đồ không gian 3D tăng tốc bằng GPU.
### Unit: Bộ nhớ dạng cột Apache Arrow, Động cơ SQL phân tích DuckDB-WASM trên Parquet & Trực quan hóa tương tác với D3.js và Apache ECharts (7 ngày · chiến lược `component`)
- **Day 47** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Bộ Nhớ Dạng Cột `Apache Arrow` Trong JS: Tiết Kiệm 80% RAM Và Truyền Dữ Liệu Zero-Copy Sang Worker
- **Day 48** [concept · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Phân Tích SQL Phía Khách Với `DuckDB-WASM` (Phần 1): Chạy Hàm Cửa Sổ, Bảng Xoay `PIVOT` & Nối Tập Dữ Liệu Lớn Trong Worker
- **Day 49** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Đám Mây Tiết Kiệm Băng Thông Với `DuckDB-WASM` (Phần 2): Đọc Chọn Lọc Cột Trên Tệp `Parquet` Từ Xa Qua `HTTP Range`
- **Day 50** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ngữ Pháp Đồ Họa Tùy Biến Với `D3.js` (Phần 1): Thang Đo `d3-scale`, Đường Cong Hình Học & Sơ Đồ Dòng Chảy `Sankey`
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ngữ Pháp Đồ Họa `D3.js` (Phần 2): Mô Phỏng Đồ Thị Mạng Lưới Lực Đẩy–Hút `d3-force` Vẽ Trên Canvas Mượt 10.000 Nút
- **Day 52** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Trực Quan Hóa Chuỗi Thời Gian Lớn Với `Apache ECharts` (Phần 1): Thuật Toán Giảm Mẫu Giữ Đỉnh `LTTB` Cho 500.000 Điểm
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bảng Điều Khiển Tương Tác Với `Apache ECharts` (Phần 2): Quét Chọn Khung `Brush` & Lọc Chéo Đồng Bộ Giữa Nhiều Biểu Đồ
### Unit: Bản đồ Vector tự chủ PMTiles + MapLibre GL, Giải thuật không gian Turf.js, Kết xuất triệu điểm trên GPU với Deck.gl & Đồ án Khóa 5 (9 ngày · chiến lược `component`)
- **Day 54** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng Địa Không Gian Cho Kỹ Sư JS: Cấu Trúc `GeoJSON`, Hệ Tọa Độ `WGS84` Đối Chiếu Phép Chiếu `Web Mercator`
- **Day 55** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Vector Tự Chủ (Phần 1): Phục Vụ Tệp Lưu Trữ Tĩnh `PMTiles` Trên CDN & Tùy Biến Phong Cách Lớp Đường/Nền Với `MapLibre GL`
- **Day 56** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bản Đồ Vector Tự Chủ (Phần 2): Dựng Khối Tòa Nhà 3D, Địa Hình Đổ Bóng Đồi Núi & Gom Cụm Động Hàng Chục Nghìn Điểm Đánh Dấu
- **Day 57** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Hình Học Không Gian Với `Turf.js`: Khoảng Cách Trắc Địa, Vùng Đệm `Buffer` & Cảnh Báo Khoanh Vùng `Geofencing`
- **Day 58** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kết Xuất Địa Không Gian Triệu Điểm Trên GPU Với `Deck.gl`: Truyền Mảng Nhị Phân Thẳng Vào `HexagonLayer` & `TripsLayer`
- **Day 59** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Thực Tế Trong `Web GIS`: Đảo Ngược Kinh–Vĩ Độ, Sai Số Khoảng Cách Gần Cực & Rò Rỉ Bộ Nhớ Nguồn Dữ Liệu Bản Đồ
- **Day 60** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng Đường Ống `Parquet` → `DuckDB-WASM` → `Apache Arrow` → `ECharts` & Bản Đồ `MapLibre`/`Deck.gl`
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 5 (Phần 1): Bàn Điều Hành `GeoMedia Command` — Bản Đồ `MapLibre` + `Deck.gl`, Khoanh Vùng Lọc `DuckDB-WASM` & Liên Lạc Nhóm `WebRTC`
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 5 (Phần 2): Bảng Trắng Tác Nghiệp Cộng Tác `Yjs`, Trích Xuất Đoạn Ghi Hình `WebCodecs` + `AudioWorklet` & Xuất Hồ Sơ `PDF` Đóng Dấu + `Excel`
