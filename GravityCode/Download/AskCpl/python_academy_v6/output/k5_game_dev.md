# Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot

> **Mã khóa:** `k5_game_dev` · **Tổng số ngày:** 61 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Làm chủ toàn bộ công nghệ làm game bằng Python: toán học & vật lý game, ECS, game 2D Pygame-CE/Arcade/Pymunk/PCG, game 3D Ursina/Panda3D, shader GLSL/WGSL (wgpu-py), Visual Novel Ren'Py, netcode multiplayer chống lag và huấn luyện bot RL.

> **Lưu ý phần cứng / môi trường:** Hầu hết bài học 2D, Ren'Py, Multiplayer và Ursina chạy tốt trên laptop thông thường (CPU + GPU tích hợp). | Các bài shader ModernGL và wgpu-py yêu cầu GPU hỗ trợ OpenGL 3.3+ hoặc Vulkan/DirectX 12/Metal (đa số máy sản xuất từ 2016 trở lại đều hỗ trợ).

# Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS

## Day 1 — Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị trí chống rung.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột (Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x; dùng dot product kiểm tra góc nhìn (FOV) kẻ địch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `fixed_timestep_loop.py` mô phỏng bóng nảy nhất quán 100% ở cả 30FPS lẫn 144FPS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `fixed_timestep_loop.py` mô phỏng bóng nảy nhất quán 100% ở cả 30FPS lẫn 144FPS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị trí chống rung.
- Bài 2: Triển khai & kiểm chứng Module `fixed_timestep_loop.py` mô phỏng bóng nảy nhất quán 100% ở cả 30FPS lẫn 144FPS
- Sản phẩm đầu ra kiểm chứng: Module `fixed_timestep_loop.py` mô phỏng bóng nảy nhất quán 100% ở cả 30FPS lẫn 144FPS

**Tags:** #k5_game_dev #day1 #game_loop #fixed_timestep #delta_time

---

## Day 2 — Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x; dùng dot product kiểm tra góc nhìn (FOV) kẻ địch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý): Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị trí chống
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay (Tạo camera trượt êm, thanh máu tụt mượt và hiệu ứng bật nảy UI bằng các hàm cubic/elastic/spring.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `stealth_fov_demo.py` vẽ lính gác có hình nón tầm nhìn tự phát hiện người chơi khi lọt góc chiếu
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `stealth_fov_demo.py` vẽ lính gác có hình nón tầm nhìn tự phát hiện người chơi khi lọt góc chiếu; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x; dùng dot product kiểm tra góc nhìn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x
- Bài 2: dùng dot product kiểm tra góc nhìn (FOV) kẻ địch.
- Sản phẩm đầu ra kiểm chứng: Demo `stealth_fov_demo.py` vẽ lính gác có hình nón tầm nhìn tự phát hiện người chơi khi lọt góc chiếu

**Tags:** #k5_game_dev #day2 #vector2d #dot_product #fov_math

---

## Day 3 — Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo camera trượt êm, thanh máu tụt mượt và hiệu ứng bật nảy UI bằng các hàm cubic/elastic/spring.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý): Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị trí chống; Day 2 (Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột): Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x; dùng dot product kiểm tra góc nhìn (FOV) kẻ 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Ma Trận Biến Đổi 3D (Model-View-Projection) & Tự Viết Bộ Render Khung Dây 3D Thuần Python (Nhân ma trận quay/tịnh tiến/phối cảnh 4x4 để chiếu hình lập phương 3D lên màn hình 2D không cần GPU.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `tween_easing.py` điều khiển hiệu ứng chuyển động mượt cho UI và camera 2D
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `tween_easing.py` điều khiển hiệu ứng chuyển động mượt cho UI và camera 2D; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo camera trượt êm, thanh máu tụt mượt và hiệu ứng bật nảy UI bằng các hàm cubic/elastic/
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo camera trượt êm, thanh máu tụt mượt và hiệu ứng bật nảy UI bằng các hàm cubic/elastic/spring.
- Bài 2: Triển khai & kiểm chứng Thư viện `tween_easing.py` điều khiển hiệu ứng chuyển động mượt cho UI và camera 2D
- Sản phẩm đầu ra kiểm chứng: Thư viện `tween_easing.py` điều khiển hiệu ứng chuyển động mượt cho UI và camera 2D

**Tags:** #k5_game_dev #day3 #lerp #easing #game_feel

---

## Day 4 — Ma Trận Biến Đổi 3D (Model-View-Projection) & Tự Viết Bộ Render Khung Dây 3D Thuần Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nhân ma trận quay/tịnh tiến/phối cảnh 4x4 để chiếu hình lập phương 3D lên màn hình 2D không cần GPU.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý): Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị trí chống; Day 2 (Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột): Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x; dùng dot product kiểm tra góc nhìn (FOV) kẻ ; Day 3 (Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay): Tạo camera trượt êm, thanh máu tụt mượt và hiệu ứng bật nảy UI bằng các hàm cubic/elastic/spring.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: `Quaternion` Xoay 3D Không Bị Khóa Trục (`Gimbal Lock`) & Camera Quỹ Đạo (`Orbit`/`Slerp`) (Hiểu vì sao góc Euler gây kẹt xoay trong game máy bay/3D và dùng nội suy cầu `Slerp` xoay camera mượt tuyệt đối.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Chương trình `software_3d_wireframe.py` xoay và chiếu mô hình đa giác 3D thời gian thực
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Chương trình `software_3d_wireframe.py` xoay và chiếu mô hình đa giác 3D thời gian thực; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nhân ma trận quay/tịnh tiến/phối cảnh 4x4 để chiếu hình lập phương 3D lên màn hình 2D khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ma Trận Biến Đổi 3D (Model-View-Projection) & Tự Viết Bộ Render Khung Dây 3D Thuần Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhân ma trận quay/tịnh tiến/phối cảnh 4x4 để chiếu hình lập phương 3D lên màn hình 2D không cần GPU.
- Bài 2: Triển khai & kiểm chứng Chương trình `software_3d_wireframe.py` xoay và chiếu mô hình đa giác 3D thời gian thực
- Sản phẩm đầu ra kiểm chứng: Chương trình `software_3d_wireframe.py` xoay và chiếu mô hình đa giác 3D thời gian thực

**Tags:** #k5_game_dev #day4 #mvp_matrix #3d_projection #wireframe

---

## Day 5 — `Quaternion` Xoay 3D Không Bị Khóa Trục (`Gimbal Lock`) & Camera Quỹ Đạo (`Orbit`/`Slerp`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu vì sao góc Euler gây kẹt xoay trong game máy bay/3D và dùng nội suy cầu `Slerp` xoay camera mượt tuyệt đối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý): Tách vòng cập nhật vật lý cố định (60Hz) khỏi vòng vẽ khung hình (60–240FPS) và nội suy vị trí chống; Day 2 (Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột): Chuẩn hóa vector vận tốc chống đi chéo nhanh hơn 1.41x; dùng dot product kiểm tra góc nhìn (FOV) kẻ ; Day 3 (Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay): Tạo camera trượt êm, thanh máu tụt mượt và hiệu ứng bật nảy UI bằng các hàm cubic/elastic/spring.; Day 4 (Ma Trận Biến Đổi 3D (Model-View-Projection) & Tự Viết Bộ Render Khung Dây 3D Thuần Python): Nhân ma trận quay/tịnh tiến/phối cảnh 4x4 để chiếu hình lập phương 3D lên màn hình 2D không cần GPU.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `quat_camera_3d.py` cài phép nhân Quaternion + nội suy Slerp điều khiển camera xoay quanh mục tiêu 3D
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `quat_camera_3d.py` cài phép nhân Quaternion + nội suy Slerp điều khiển camera xoay quanh mục tiêu 3D; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu vì sao góc Euler gây kẹt xoay trong game máy bay/3D và dùng nội suy cầu `Slerp` xoay
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Quaternion` Xoay 3D Không Bị Khóa Trục (`Gimbal Lock`) & Camera Quỹ Đạo (`Orbit`/`Slerp`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao góc Euler gây kẹt xoay trong game máy bay/3D và dùng nội suy cầu `Slerp` xoay camera mượt tuyệt đối.
- Bài 2: Triển khai & kiểm chứng Module `quat_camera_3d.py` cài phép nhân Quaternion + nội suy Slerp điều khiển camera xoay quanh mục tiêu 3D
- Sản phẩm đầu ra kiểm chứng: Module `quat_camera_3d.py` cài phép nhân Quaternion + nội suy Slerp điều khiển camera xoay quanh mục tiêu 3D

**Tags:** #k5_game_dev #day5 #quaternion #slerp #gimbal_lock

---

## Day 6 — Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt dọc vách.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`) (Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm nào.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine nhỏ `aabb_physics_2d.py` chạy nhân vật nhảy/trượt tường ổn định không bị kẹt góc
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine nhỏ `aabb_physics_2d.py` chạy nhân vật nhảy/trượt tường ổn định không bị kẹt góc; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt dọc vách.
- Bài 2: Triển khai & kiểm chứng Engine nhỏ `aabb_physics_2d.py` chạy nhân vật nhảy/trượt tường ổn định không bị kẹt góc
- Sản phẩm đầu ra kiểm chứng: Engine nhỏ `aabb_physics_2d.py` chạy nhân vật nhảy/trượt tường ổn định không bị kẹt góc

**Tags:** #k5_game_dev #day6 #aabb #collision_resolution #swept_aabb

---

## Day 7 — Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm nào.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)): Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt dọc vách.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do (Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `raycast_visibility_2d.py` dựng vùng nhìn sáng 360° theo vị trí chuột và bóng đổ thời gian thực sau tường
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `raycast_visibility_2d.py` dựng vùng nhìn sáng 360° theo vị trí chuột và bóng đổ thời gian thực sau tường; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm nào.
- Bài 2: Triển khai & kiểm chứng Demo `raycast_visibility_2d.py` dựng vùng nhìn sáng 360° theo vị trí chuột và bóng đổ thời gian thực sau tường
- Sản phẩm đầu ra kiểm chứng: Demo `raycast_visibility_2d.py` dựng vùng nhìn sáng 360° theo vị trí chuột và bóng đổ thời gian thực sau tường

**Tags:** #k5_game_dev #day7 #raycasting_2d #dda_algorithm #visibility_polygon

---

## Day 8 — Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)): Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt dọc vách.; Day 7 (Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)): Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree` (Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng nghìn viên đạn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `sat_polygon_collider.py` cho phép xoay hai khối đa giác và hiển thị trục đẩy MTV trực tiếp
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `sat_polygon_collider.py` cho phép xoay hai khối đa giác và hiển thị trục đẩy MTV trực tiếp; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.
- Bài 2: Triển khai & kiểm chứng Demo `sat_polygon_collider.py` cho phép xoay hai khối đa giác và hiển thị trục đẩy MTV trực tiếp
- Sản phẩm đầu ra kiểm chứng: Demo `sat_polygon_collider.py` cho phép xoay hai khối đa giác và hiển thị trục đẩy MTV trực tiếp

**Tags:** #k5_game_dev #day8 #sat_collision #polygon #mtv

---

## Day 9 — Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng nghìn viên đạn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)): Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt dọc vách.; Day 7 (Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)): Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm ; Day 8 (Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do): Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids` (Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Benchmark `spatial_grid_bench.py` chạy 2.000 thực thể va chạm đạt trên 60FPS trên CPU
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Benchmark `spatial_grid_bench.py` chạy 2.000 thực thể va chạm đạt trên 60FPS trên CPU; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng nghìn viên đạn.
- Bài 2: Triển khai & kiểm chứng Benchmark `spatial_grid_bench.py` chạy 2.000 thực thể va chạm đạt trên 60FPS trên CPU
- Sản phẩm đầu ra kiểm chứng: Benchmark `spatial_grid_bench.py` chạy 2.000 thực thể va chạm đạt trên 60FPS trên CPU

**Tags:** #k5_game_dev #day9 #spatial_hash #quadtree #broadphase

---

## Day 10 — Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)): Ngăn vật thể đi xuyên tường khi tốc độ cao và tách trục X/Y độc lập để nhân vật trượt mượt dọc vách.; Day 7 (Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)): Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm ; Day 8 (Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do): Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.; Day 9 (Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`): Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng ngh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`) (Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự nhiên.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `boids_swarm_sim.py` với 300 tác nhân tự giữ khoảng cách, nhập đàn và tránh chướng ngại vật
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `boids_swarm_sim.py` với 300 tác nhân tự giữ khoảng cách, nhập đàn và tránh chướng ngại vật; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `boids_swarm_sim.py` với 300 tác nhân tự giữ khoảng cách, nhập đàn và tránh chướng ngại vật
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `boids_swarm_sim.py` với 300 tác nhân tự giữ khoảng cách, nhập đàn và tránh chướng ngại vật

**Tags:** #k5_game_dev #day10 #steering_behaviors #boids #game_ai

---

## Day 11 — Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự nhiên.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)): Dùng thuật toán DDA bước qua lưới gạch $O(L)$ để kiểm tra đạn/tia sáng chạm tường đầu tiên tại điểm ; Day 8 (Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do): Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.; Day 9 (Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`): Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng ngh; Day 10 (Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`): Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 12: Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành) (Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ vững 60FPS.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `astar_weighted_grid.py` vẽ địa hình có trọng số bùn/đường/tường và so sánh đường đi A* trước/sau làm mượt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `astar_weighted_grid.py` vẽ địa hình có trọng số bùn/đường/tường và so sánh đường đi A* trước/sau làm mượt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự nhiên.
- Bài 2: Triển khai & kiểm chứng Demo `astar_weighted_grid.py` vẽ địa hình có trọng số bùn/đường/tường và so sánh đường đi A* trước/sau làm mượt
- Sản phẩm đầu ra kiểm chứng: Demo `astar_weighted_grid.py` vẽ địa hình có trọng số bùn/đường/tường và so sánh đường đi A* trước/sau làm mượt

**Tags:** #k5_game_dev #day11 #astar #path_smoothing #pathfinding

---

## Day 12 — Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ vững 60FPS.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 8 (Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do): Kiểm tra va chạm hai đa giác lồi bất kỳ và tính vector đẩy tối thiểu (MTV) tách vật thể.; Day 9 (Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`): Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng ngh; Day 10 (Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`): Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.; Day 11 (Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)): Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game (Tách dữ liệu thuần (Component) khỏi logic xử lý (System) giúp tổ hợp hàng trăm loại quái/vật phẩm sạch sẽ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `flowfield_swarm_rts.py` điều khiển 400 đơn vị cùng di chuyển về mục tiêu di động mượt mà không giật
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `flowfield_swarm_rts.py` điều khiển 400 đơn vị cùng di chuyển về mục tiêu di động mượt mà không giật; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ vững 60FPS.
- Bài 2: Triển khai & kiểm chứng Demo `flowfield_swarm_rts.py` điều khiển 400 đơn vị cùng di chuyển về mục tiêu di động mượt mà không giật
- Sản phẩm đầu ra kiểm chứng: Demo `flowfield_swarm_rts.py` điều khiển 400 đơn vị cùng di chuyển về mục tiêu di động mượt mà không giật

**Tags:** #k5_game_dev #day12 #flow_field #dijkstra_map #rts_ai

---

## Day 13 — Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách dữ liệu thuần (Component) khỏi logic xử lý (System) giúp tổ hợp hàng trăm loại quái/vật phẩm sạch sẽ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 9 (Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`): Chia bản đồ thành lưới/cây tứ phân để chỉ kiểm tra va chạm giữa các thực thể lân cận khi có hàng ngh; Day 10 (Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`): Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.; Day 11 (Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)): Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự; Day 12 (Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)): Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ vững 60FPS
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Mẫu Thiết Kế Game Kinh Điển: `Event Bus`, `Command Pattern` (Replay/Undo) & `Object Pooling` Chống Rác GC (Tái sử dụng đối tượng viên đạn/hạt thay vì cấp phát mới liên tục gây khựng GC và ghi lại chuỗi lệnh để phát lại trận đấu)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mini-framework `tiny_ecs.py` hỗ trợ đăng ký Entity, truy vấn Component và chạy vòng System tách biệt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mini-framework `tiny_ecs.py` hỗ trợ đăng ký Entity, truy vấn Component và chạy vòng System tách biệt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách dữ liệu thuần (Component) khỏi logic xử lý (System) giúp tổ hợp hàng trăm loại quái/v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách dữ liệu thuần (Component) khỏi logic xử lý (System) giúp tổ hợp hàng trăm loại quái/vật phẩm sạch sẽ.
- Bài 2: Triển khai & kiểm chứng Mini-framework `tiny_ecs.py` hỗ trợ đăng ký Entity, truy vấn Component và chạy vòng System tách biệt
- Sản phẩm đầu ra kiểm chứng: Mini-framework `tiny_ecs.py` hỗ trợ đăng ký Entity, truy vấn Component và chạy vòng System tách biệt

**Tags:** #k5_game_dev #day13 #ecs #game_architecture #data_oriented

---

## Day 14 — Mẫu Thiết Kế Game Kinh Điển: `Event Bus`, `Command Pattern` (Replay/Undo) & `Object Pooling` Chống Rác GC
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tái sử dụng đối tượng viên đạn/hạt thay vì cấp phát mới liên tục gây khựng GC và ghi lại chuỗi lệnh để phát lại trận đấu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 10 (Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`): Tạo chuyển động bầy quái vật, đàn chim hoặc xe cộ tránh nhau mượt mà không bị đâm chồng.; Day 11 (Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)): Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự; Day 12 (Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)): Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ vững 60FPS; Day 13 (Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game): Tách dữ liệu thuần (Component) khỏi logic xử lý (System) giúp tổ hợp hàng trăm loại quái/vật phẩm sạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Toán Game, Va Chạm, Tìm Đường & ECS (Rà soát sai lầm kinh điển (quên delta time, xuyên tường, kế thừa sâu) qua 15 bài tập thiết kế kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `replay_pool_kit.py` ghi/phát lại trọn vẹn trận chơi mẫu từ tệp Input Replay chỉ nặng vài KB
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `replay_pool_kit.py` ghi/phát lại trọn vẹn trận chơi mẫu từ tệp Input Replay chỉ nặng vài KB; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tái sử dụng đối tượng viên đạn/hạt thay vì cấp phát mới liên tục gây khựng GC và ghi lại c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mẫu Thiết Kế Game Kinh Điển: `Event Bus`, `Command Pattern` (Replay/Undo) & `Object Pooling` Chống Rác GC
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tái sử dụng đối tượng viên đạn/hạt thay vì cấp phát mới liên tục gây khựng GC và ghi lại chuỗi lệnh để phát lại trận đấu.
- Bài 2: Triển khai & kiểm chứng Module `replay_pool_kit.py` ghi/phát lại trọn vẹn trận chơi mẫu từ tệp Input Replay chỉ nặng vài KB
- Sản phẩm đầu ra kiểm chứng: Module `replay_pool_kit.py` ghi/phát lại trọn vẹn trận chơi mẫu từ tệp Input Replay chỉ nặng vài KB

**Tags:** #k5_game_dev #day14 #object_pooling #command_pattern #game_replay

---

## Day 15 — Ôn Tập Tích Lũy Chương 1: Tổng Hợp Toán Game, Va Chạm, Tìm Đường & ECS
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS | Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Rà soát sai lầm kinh điển (quên delta time, xuyên tường, kế thừa sâu) qua 15 bài tập thiết kế kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 11 (Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)): Dùng hàng đợi ưu tiên tìm đường ngắn nhất tránh vũng lầy/tường và bỏ bước ziczac giúp nhân vật đi tự; Day 12 (Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)): Tính đúng 1 trường vector hướng cho toàn bản đồ thay vì chạy A* 500 lần mỗi giây giúp giữ vững 60FPS; Day 13 (Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game): Tách dữ liệu thuần (Component) khỏi logic xử lý (System) giúp tổ hợp hàng trăm loại quái/vật phẩm sạ; Day 14 (Mẫu Thiết Kế Game Kinh Điển: `Event Bus`, `Command Pattern` (Replay/Undo) & `Object Pooling` Chống Rác GC): Tái sử dụng đối tượng viên đạn/hạt thay vì cấp phát mới liên tục gây khựng GC và ghi lại chuỗi lệnh 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ unit test `test_game_core_math.py` kiểm chứng vector, SAT, Quadtree, A* và ECS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ unit test `test_game_core_math.py` kiểm chứng vector, SAT, Quadtree, A* và ECS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Rà soát sai lầm kinh điển (quên delta time, xuyên tường, kế thừa sâu) qua 15 bài tập thiết
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Toán Game, Va Chạm, Tìm Đường & ECS
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát sai lầm kinh điển (quên delta time, xuyên tường, kế thừa sâu) qua 15 bài tập thiết kế kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bộ unit test `test_game_core_math.py` kiểm chứng vector, SAT, Quadtree, A* và ECS
- Sản phẩm đầu ra kiểm chứng: Bộ unit test `test_game_core_math.py` kiểm chứng vector, SAT, Quadtree, A* và ECS

**Tags:** #k5_game_dev #day15 #review #game_math #ecs

---

# Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL)

## Day 16 — `Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joystick.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer) (Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thương mại.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Khung game `scene_manager_pygame.py` chuyển cảnh mượt có hiệu ứng mờ dần và đọc đầu vào đa thiết bị
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Khung game `scene_manager_pygame.py` chuyển cảnh mượt có hiệu ứng mờ dần và đọc đầu vào đa thiết bị; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joystick.
- Bài 2: Triển khai & kiểm chứng Khung game `scene_manager_pygame.py` chuyển cảnh mượt có hiệu ứng mờ dần và đọc đầu vào đa thiết bị
- Sản phẩm đầu ra kiểm chứng: Khung game `scene_manager_pygame.py` chuyển cảnh mượt có hiệu ứng mờ dần và đọc đầu vào đa thiết bị

**Tags:** #k5_game_dev #day16 #pygame_ce #scene_manager #gamepad

---

## Day 17 — Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thương mại.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (`Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad): Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joystick.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`) (Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4 lớp.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `platformer_controller.py` với nhân vật đổi hoạt ảnh mượt, nhảy tường và đệm phím nhảy chuẩn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `platformer_controller.py` với nhân vật đổi hoạt ảnh mượt, nhảy tường và đệm phím nhảy chuẩn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thương mại.
- Bài 2: Triển khai & kiểm chứng Demo `platformer_controller.py` với nhân vật đổi hoạt ảnh mượt, nhảy tường và đệm phím nhảy chuẩn
- Sản phẩm đầu ra kiểm chứng: Demo `platformer_controller.py` với nhân vật đổi hoạt ảnh mượt, nhảy tường và đệm phím nhảy chuẩn

**Tags:** #k5_game_dev #day17 #sprite_animation #coyote_time #platformer

---

## Day 18 — Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4 lớp.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (`Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad): Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joystick.; Day 17 (Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)): Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thươ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng (Biến cú đánh đơn giản thành phản hồi thị giác mạnh mẽ bằng đóng băng khung hình ngắn (hitstop) và bụi/tia lửa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Màn chơi `tiled_parallax_level.py` nạp bản đồ TMX với camera look-ahead và giới hạn biên bản đồ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Màn chơi `tiled_parallax_level.py` nạp bản đồ TMX với camera look-ahead và giới hạn biên bản đồ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4 lớp.
- Bài 2: Triển khai & kiểm chứng Màn chơi `tiled_parallax_level.py` nạp bản đồ TMX với camera look-ahead và giới hạn biên bản đồ
- Sản phẩm đầu ra kiểm chứng: Màn chơi `tiled_parallax_level.py` nạp bản đồ TMX với camera look-ahead và giới hạn biên bản đồ

**Tags:** #k5_game_dev #day18 #tiled_tmx #camera_2d #parallax

---

## Day 19 — Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến cú đánh đơn giản thành phản hồi thị giác mạnh mẽ bằng đóng băng khung hình ngắn (hitstop) và bụi/tia lửa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (`Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad): Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joystick.; Day 17 (Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)): Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thươ; Day 18 (Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)): Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4 lớp.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Âm Thanh Game 2D: Kênh SFX Đa Âm, Nhạc Nền Chuyển Đoạn (Crossfade) & Âm Lượng Theo Khoảng Cách (Quản lý bộ trộn âm lượng riêng Nhạc/Hiệu ứng, chống vỡ tiếng khi nổ liên hoàn và hiệu ứng trái-phải stereo.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `vfx_juice_system.py` tạo tia nổ, vệt chạy, rung màn hình giảm dần và hiệu ứng trúng đòn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `vfx_juice_system.py` tạo tia nổ, vệt chạy, rung màn hình giảm dần và hiệu ứng trúng đòn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến cú đánh đơn giản thành phản hồi thị giác mạnh mẽ bằng đóng băng khung hình ngắn (hits
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến cú đánh đơn giản thành phản hồi thị giác mạnh mẽ bằng đóng băng khung hình ngắn (hitstop) và bụi/tia lửa.
- Bài 2: Triển khai & kiểm chứng Module `vfx_juice_system.py` tạo tia nổ, vệt chạy, rung màn hình giảm dần và hiệu ứng trúng đòn
- Sản phẩm đầu ra kiểm chứng: Module `vfx_juice_system.py` tạo tia nổ, vệt chạy, rung màn hình giảm dần và hiệu ứng trúng đòn

**Tags:** #k5_game_dev #day19 #particles #game_juice #hitstop

---

## Day 20 — Âm Thanh Game 2D: Kênh SFX Đa Âm, Nhạc Nền Chuyển Đoạn (Crossfade) & Âm Lượng Theo Khoảng Cách
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý bộ trộn âm lượng riêng Nhạc/Hiệu ứng, chống vỡ tiếng khi nổ liên hoàn và hiệu ứng trái-phải stereo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 16 (`Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad): Tối ưu tốc độ vẽ blit, tổ chức màn hình Menu/Chơi/Tạm dừng/Game Over và hỗ trợ tay cầm joystick.; Day 17 (Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)): Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thươ; Day 18 (Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)): Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4 lớp.; Day 19 (Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng): Biến cú đánh đơn giản thành phản hồi thị giác mạnh mẽ bằng đóng băng khung hình ngắn (hitstop) và bụ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Giao Diện Game (HUD, Hộp Thoại Đánh Chữ, Túi Đồ Inventory) & Lưu Tiến Trình Chống Hỏng File (Vẽ thanh máu/mana, hệ thống hội thoại phân nhánh JSON và lưu tiến trình ghi nguyên tử kèm checksum.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `game_audio_manager.py` phát âm thanh có khoảng cách stereo và chuyển nhạc chiến đấu mượt mà
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `game_audio_manager.py` phát âm thanh có khoảng cách stereo và chuyển nhạc chiến đấu mượt mà; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý bộ trộn âm lượng riêng Nhạc/Hiệu ứng, chống vỡ tiếng khi nổ liên hoàn và hiệu ứng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Âm Thanh Game 2D: Kênh SFX Đa Âm, Nhạc Nền Chuyển Đoạn (Crossfade) & Âm Lượng Theo Khoảng Cách
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý bộ trộn âm lượng riêng Nhạc/Hiệu ứng, chống vỡ tiếng khi nổ liên hoàn và hiệu ứng trái-phải stereo.
- Bài 2: Triển khai & kiểm chứng Module `game_audio_manager.py` phát âm thanh có khoảng cách stereo và chuyển nhạc chiến đấu mượt mà
- Sản phẩm đầu ra kiểm chứng: Module `game_audio_manager.py` phát âm thanh có khoảng cách stereo và chuyển nhạc chiến đấu mượt mà

**Tags:** #k5_game_dev #day20 #game_audio #pygame_mixer #crossfade

---

## Day 21 — Giao Diện Game (HUD, Hộp Thoại Đánh Chữ, Túi Đồ Inventory) & Lưu Tiến Trình Chống Hỏng File
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Vẽ thanh máu/mana, hệ thống hội thoại phân nhánh JSON và lưu tiến trình ghi nguyên tử kèm checksum.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 17 (Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)): Cài kỹ thuật Coyote Time và Jump Buffer giúp thao tác nhảy nền tảng nhạy và thân thiện như game thươ; Day 18 (Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)): Nạp bản đồ thiết kế bằng trình biên tập Tiled, tạo lớp va chạm tự động và nền chiều sâu 4 lớp.; Day 19 (Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng): Biến cú đánh đơn giản thành phản hồi thị giác mạnh mẽ bằng đóng băng khung hình ngắn (hitstop) và bụ; Day 20 (Âm Thanh Game 2D: Kênh SFX Đa Âm, Nhạc Nền Chuyển Đoạn (Crossfade) & Âm Lượng Theo Khoảng Cách): Quản lý bộ trộn âm lượng riêng Nhạc/Hiệu ứng, chống vỡ tiếng khi nổ liên hoàn và hiệu ứng trái-phải 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `inventory_dialogue_save.py` hỗ trợ nhặt/trang bị vật phẩm, hội thoại và lưu/nạp 3 slot an toàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `inventory_dialogue_save.py` hỗ trợ nhặt/trang bị vật phẩm, hội thoại và lưu/nạp 3 slot an toàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Vẽ thanh máu/mana, hệ thống hội thoại phân nhánh JSON và lưu tiến trình ghi nguyên tử kèm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Diện Game (HUD, Hộp Thoại Đánh Chữ, Túi Đồ Inventory) & Lưu Tiến Trình Chống Hỏng File
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vẽ thanh máu/mana, hệ thống hội thoại phân nhánh JSON và lưu tiến trình ghi nguyên tử kèm checksum.
- Bài 2: Triển khai & kiểm chứng Hệ thống `inventory_dialogue_save.py` hỗ trợ nhặt/trang bị vật phẩm, hội thoại và lưu/nạp 3 slot an toàn
- Sản phẩm đầu ra kiểm chứng: Hệ thống `inventory_dialogue_save.py` hỗ trợ nhặt/trang bị vật phẩm, hội thoại và lưu/nạp 3 slot an toàn

**Tags:** #k5_game_dev #day21 #game_ui #inventory #save_system

---

## Day 22 — Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh tốc độ vẽ GPU batch của Arcade với CPU blit; thêm hiệu ứng ánh sáng đuốc và sương mù 2D.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình (Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `arcade_dungeon_lights.py` hiển thị 5.000 sprite cùng hiệu ứng ánh sáng động mượt 60FPS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `arcade_dungeon_lights.py` hiển thị 5.000 sprite cùng hiệu ứng ánh sáng động mượt 60FPS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh tốc độ vẽ GPU batch của Arcade với CPU blit; thêm hiệu ứng ánh sáng đuốc và sương
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh tốc độ vẽ GPU batch của Arcade với CPU blit
- Bài 2: thêm hiệu ứng ánh sáng đuốc và sương mù 2D.
- Sản phẩm đầu ra kiểm chứng: Demo `arcade_dungeon_lights.py` hiển thị 5.000 sprite cùng hiệu ứng ánh sáng động mượt 60FPS

**Tags:** #k5_game_dev #day22 #python_arcade #opengl_2d #2d_lighting

---

## Day 23 — Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình): So sánh tốc độ vẽ GPU batch của Arcade với CPU blit; thêm hiệu ứng ánh sáng đuốc và sương mù 2D.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata` (Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng bằng đồ thị kết nối.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mini-game `catapult_physics_pymunk.py` kéo ná bắn phá khối tháp với tính điểm sụp đổ vật lý thật
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mini-game `catapult_physics_pymunk.py` kéo ná bắn phá khối tháp với tính điểm sụp đổ vật lý thật; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.
- Bài 2: Triển khai & kiểm chứng Mini-game `catapult_physics_pymunk.py` kéo ná bắn phá khối tháp với tính điểm sụp đổ vật lý thật
- Sản phẩm đầu ra kiểm chứng: Mini-game `catapult_physics_pymunk.py` kéo ná bắn phá khối tháp với tính điểm sụp đổ vật lý thật

**Tags:** #k5_game_dev #day23 #pymunk #rigid_body #joints

---

## Day 24 — Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng bằng đồ thị kết nối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình): So sánh tốc độ vẽ GPU batch của Arcade với CPU blit; thêm hiệu ứng ánh sáng đuốc và sương mù 2D.; Day 23 (Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình): Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse` (Sinh bản đồ lục địa/biển/rừng theo độ cao-độ ẩm và ghép gạch theo luật lân cận Wave Function Collapse.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình sinh `dungeon_generator_pcg.py` xuất hầm ngục có phòng boss, hành lang và kiểm chứng liên thông
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình sinh `dungeon_generator_pcg.py` xuất hầm ngục có phòng boss, hành lang và kiểm chứng liên thông; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng bằng đồ thị kết nối.
- Bài 2: Triển khai & kiểm chứng Trình sinh `dungeon_generator_pcg.py` xuất hầm ngục có phòng boss, hành lang và kiểm chứng liên thông
- Sản phẩm đầu ra kiểm chứng: Trình sinh `dungeon_generator_pcg.py` xuất hầm ngục có phòng boss, hành lang và kiểm chứng liên thông

**Tags:** #k5_game_dev #day24 #pcg #bsp_dungeon #cellular_automata

---

## Day 25 — Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sinh bản đồ lục địa/biển/rừng theo độ cao-độ ẩm và ghép gạch theo luật lân cận Wave Function Collapse.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình): So sánh tốc độ vẽ GPU batch của Arcade với CPU blit; thêm hiệu ứng ánh sáng đuốc và sương mù 2D.; Day 23 (Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình): Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.; Day 24 (Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`): Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng bằng đồ thị
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Dự Án Nhỏ Giữa Khóa: Game 2D Top-Down Roguelite Hoàn Chỉnh (Sinh Phòng + Chiến Đấu + Nâng Cấp) (Tích hợp ECS, hầm ngục PCG, hiệu ứng game juice, âm thanh và lưu điểm cao thành trò chơi chơi được ngay.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `wfc_biome_generator.py` sinh bản đồ đảo có bờ biển, đường đi và làng mạc khớp gạch 100%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `wfc_biome_generator.py` sinh bản đồ đảo có bờ biển, đường đi và làng mạc khớp gạch 100%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Sinh bản đồ lục địa/biển/rừng theo độ cao-độ ẩm và ghép gạch theo luật lân cận Wave Functi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sinh bản đồ lục địa/biển/rừng theo độ cao-độ ẩm và ghép gạch theo luật lân cận Wave Function Collapse.
- Bài 2: Triển khai & kiểm chứng Demo `wfc_biome_generator.py` sinh bản đồ đảo có bờ biển, đường đi và làng mạc khớp gạch 100%
- Sản phẩm đầu ra kiểm chứng: Demo `wfc_biome_generator.py` sinh bản đồ đảo có bờ biển, đường đi và làng mạc khớp gạch 100%

**Tags:** #k5_game_dev #day25 #perlin_noise #wave_function_collapse #biome

---

## Day 26 — Dự Án Nhỏ Giữa Khóa: Game 2D Top-Down Roguelite Hoàn Chỉnh (Sinh Phòng + Chiến Đấu + Nâng Cấp)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tích hợp ECS, hầm ngục PCG, hiệu ứng game juice, âm thanh và lưu điểm cao thành trò chơi chơi được ngay.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 22 (Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình): So sánh tốc độ vẽ GPU batch của Arcade với CPU blit; thêm hiệu ứng ánh sáng đuốc và sương mù 2D.; Day 23 (Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình): Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.; Day 24 (Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`): Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng bằng đồ thị; Day 25 (Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse`): Sinh bản đồ lục địa/biển/rừng theo độ cao-độ ẩm và ghép gạch theo luật lân cận Wave Function Collaps
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Ôn Tập Tích Lũy Chương 2: Tối Ưu Hiệu Năng Game 2D & Thiết Kế Vòng Lặp Trò Chơi (Hệ thống hóa lựa chọn Pygame-CE vs Arcade, tối ưu vẽ batch và 15 câu hỏi gỡ lỗi game 2D kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trò chơi `py_crypt_survivor/` gồm 3 tầng hầm ngục, 4 loại quái, nâng cấp kỹ năng và màn hình tổng kết
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trò chơi `py_crypt_survivor/` gồm 3 tầng hầm ngục, 4 loại quái, nâng cấp kỹ năng và màn hình tổng kết; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tích hợp ECS, hầm ngục PCG, hiệu ứng game juice, âm thanh và lưu điểm cao thành trò chơi c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Dự Án Nhỏ Giữa Khóa: Game 2D Top-Down Roguelite Hoàn Chỉnh (Sinh Phòng + Chiến Đấu + Nâng Cấp)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp ECS, hầm ngục PCG, hiệu ứng game juice, âm thanh và lưu điểm cao thành trò chơi chơi được ngay.
- Bài 2: Triển khai & kiểm chứng Trò chơi `py_crypt_survivor/` gồm 3 tầng hầm ngục, 4 loại quái, nâng cấp kỹ năng và màn hình tổng kết
- Sản phẩm đầu ra kiểm chứng: Trò chơi `py_crypt_survivor/` gồm 3 tầng hầm ngục, 4 loại quái, nâng cấp kỹ năng và màn hình tổng kết

**Tags:** #k5_game_dev #day26 #roguelite #mini_game #pygame_ce

---

## Day 27 — Ôn Tập Tích Lũy Chương 2: Tối Ưu Hiệu Năng Game 2D & Thiết Kế Vòng Lặp Trò Chơi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) | Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa lựa chọn Pygame-CE vs Arcade, tối ưu vẽ batch và 15 câu hỏi gỡ lỗi game 2D kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 23 (Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình): Mô phỏng đạn pháo bắn đổ tháp gỗ, dây xích đung đưa và bánh xe chạy trên địa hình dốc.; Day 24 (Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`): Tạo bản đồ roguelike không bao giờ trùng lặp có đảm bảo lối đi thông suốt giữa mọi phòng bằng đồ thị; Day 25 (Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse`): Sinh bản đồ lục địa/biển/rừng theo độ cao-độ ẩm và ghép gạch theo luật lân cận Wave Function Collaps; Day 26 (Dự Án Nhỏ Giữa Khóa: Game 2D Top-Down Roguelite Hoàn Chỉnh (Sinh Phòng + Chiến Đấu + Nâng Cấp)): Tích hợp ECS, hầm ngục PCG, hiệu ứng game juice, âm thanh và lưu điểm cao thành trò chơi chơi được n
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo đo `cProfile` khung hình của `py_crypt_survivor` và tối ưu giảm thời gian frame dưới 8ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo đo `cProfile` khung hình của `py_crypt_survivor` và tối ưu giảm thời gian frame dưới 8ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa lựa chọn Pygame-CE vs Arcade, tối ưu vẽ batch và 15 câu hỏi gỡ lỗi game 2D kè
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Tối Ưu Hiệu Năng Game 2D & Thiết Kế Vòng Lặp Trò Chơi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa lựa chọn Pygame-CE vs Arcade, tối ưu vẽ batch và 15 câu hỏi gỡ lỗi game 2D kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Báo cáo đo `cProfile` khung hình của `py_crypt_survivor` và tối ưu giảm thời gian frame dưới 8ms
- Sản phẩm đầu ra kiểm chứng: Báo cáo đo `cProfile` khung hình của `py_crypt_survivor` và tối ưu giảm thời gian frame dưới 8ms

**Tags:** #k5_game_dev #day27 #review #2d_game #profiling

---

# Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`)

## Day 28 — `Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Game 3D Thực Chiến Với `Ursina` & `Panda3D` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dựng cảnh 3D đầu tiên, xử lý va chạm tia nhìn (raycast) để nhặt/đặt vật thể và di chuyển góc nhìn FPS.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: `Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox (Tạo đồi núi từ ảnh độ cao, thiết lập ánh sáng mặt trời tạo bóng mềm và hiệu ứng sương mù khoảng cách.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `ursina_voxel_sandbox.py` cho phép đi lại góc nhìn thứ nhất, đặt và phá khối kiểu xây dựng 3D
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `ursina_voxel_sandbox.py` cho phép đi lại góc nhìn thứ nhất, đặt và phá khối kiểu xây dựng 3D; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dựng cảnh 3D đầu tiên, xử lý va chạm tia nhìn (raycast) để nhặt/đặt vật thể và di chuyển g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dựng cảnh 3D đầu tiên, xử lý va chạm tia nhìn (raycast) để nhặt/đặt vật thể và di chuyển góc nhìn FPS.
- Bài 2: Triển khai & kiểm chứng Demo `ursina_voxel_sandbox.py` cho phép đi lại góc nhìn thứ nhất, đặt và phá khối kiểu xây dựng 3D
- Sản phẩm đầu ra kiểm chứng: Demo `ursina_voxel_sandbox.py` cho phép đi lại góc nhìn thứ nhất, đặt và phá khối kiểu xây dựng 3D

**Tags:** #k5_game_dev #day28 #ursina #3d_game #raycasting

---

## Day 29 — `Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Game 3D Thực Chiến Với `Ursina` & `Panda3D` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo đồi núi từ ảnh độ cao, thiết lập ánh sáng mặt trời tạo bóng mềm và hiệu ứng sương mù khoảng cách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (`Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể): Dựng cảnh 3D đầu tiên, xử lý va chạm tia nhìn (raycast) để nhặt/đặt vật thể và di chuyển góc nhìn FP
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: `Panda3D` — Phần 1/2: Cây Cảnh Scene Graph, `TaskManager`, Nạp Mô Hình `glTF` Từ Blender & Xương (Skeletal Animation) (Sử dụng engine 3D thương mại mã nguồn mở Panda3D nạp nhân vật có hoạt ảnh xương xuất từ Blender.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cảnh 3D `ursina_island_explorer.py` gồm địa hình đồi núi, chu kỳ ngày-đêm và mini-map định vị
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cảnh 3D `ursina_island_explorer.py` gồm địa hình đồi núi, chu kỳ ngày-đêm và mini-map định vị; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo đồi núi từ ảnh độ cao, thiết lập ánh sáng mặt trời tạo bóng mềm và hiệu ứng sương mù k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo đồi núi từ ảnh độ cao, thiết lập ánh sáng mặt trời tạo bóng mềm và hiệu ứng sương mù khoảng cách.
- Bài 2: Triển khai & kiểm chứng Cảnh 3D `ursina_island_explorer.py` gồm địa hình đồi núi, chu kỳ ngày-đêm và mini-map định vị
- Sản phẩm đầu ra kiểm chứng: Cảnh 3D `ursina_island_explorer.py` gồm địa hình đồi núi, chu kỳ ngày-đêm và mini-map định vị

**Tags:** #k5_game_dev #day29 #ursina #heightmap #3d_lighting

---

## Day 30 — `Panda3D` — Phần 1/2: Cây Cảnh Scene Graph, `TaskManager`, Nạp Mô Hình `glTF` Từ Blender & Xương (Skeletal Animation)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Game 3D Thực Chiến Với `Ursina` & `Panda3D` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sử dụng engine 3D thương mại mã nguồn mở Panda3D nạp nhân vật có hoạt ảnh xương xuất từ Blender.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (`Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể): Dựng cảnh 3D đầu tiên, xử lý va chạm tia nhìn (raycast) để nhặt/đặt vật thể và di chuyển góc nhìn FP; Day 29 (`Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox): Tạo đồi núi từ ảnh độ cao, thiết lập ánh sáng mặt trời tạo bóng mềm và hiệu ứng sương mù khoảng cách
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: `Panda3D` — Phần 2/2: Vật Lý 3D `Bullet Physics`, Xe 4 Bánh, Cò Bẫy Trigger & Tối Ưu Occlusion (Tích hợp động cơ vật lý 3D Bullet cho va chạm lưới phức tạp, xe chạy trên dốc và vùng kích hoạt sự kiện.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `panda3d_character_arena.py` điều khiển nhân vật 3D chuyển mượt hoạt ảnh chạy/nhảy theo góc camera
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `panda3d_character_arena.py` điều khiển nhân vật 3D chuyển mượt hoạt ảnh chạy/nhảy theo góc camera; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Sử dụng engine 3D thương mại mã nguồn mở Panda3D nạp nhân vật có hoạt ảnh xương xuất từ Bl
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Panda3D` — Phần 1/2: Cây Cảnh Scene Graph, `TaskManager`, Nạp Mô Hình `glTF` Từ Blender & Xương (Skeletal Animation)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sử dụng engine 3D thương mại mã nguồn mở Panda3D nạp nhân vật có hoạt ảnh xương xuất từ Blender.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `panda3d_character_arena.py` điều khiển nhân vật 3D chuyển mượt hoạt ảnh chạy/nhảy theo góc camera
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `panda3d_character_arena.py` điều khiển nhân vật 3D chuyển mượt hoạt ảnh chạy/nhảy theo góc camera

**Tags:** #k5_game_dev #day30 #panda3d #gltf #skeletal_animation

---

## Day 31 — `Panda3D` — Phần 2/2: Vật Lý 3D `Bullet Physics`, Xe 4 Bánh, Cò Bẫy Trigger & Tối Ưu Occlusion
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Game 3D Thực Chiến Với `Ursina` & `Panda3D` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tích hợp động cơ vật lý 3D Bullet cho va chạm lưới phức tạp, xe chạy trên dốc và vùng kích hoạt sự kiện.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 28 (`Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể): Dựng cảnh 3D đầu tiên, xử lý va chạm tia nhìn (raycast) để nhặt/đặt vật thể và di chuyển góc nhìn FP; Day 29 (`Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox): Tạo đồi núi từ ảnh độ cao, thiết lập ánh sáng mặt trời tạo bóng mềm và hiệu ứng sương mù khoảng cách; Day 30 (`Panda3D` — Phần 1/2: Cây Cảnh Scene Graph, `TaskManager`, Nạp Mô Hình `glTF` Từ Blender & Xương (Skeletal Animation)): Sử dụng engine 3D thương mại mã nguồn mở Panda3D nạp nhân vật có hoạt ảnh xương xuất từ Blender.
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `panda3d_vehicle_track.py` mô phỏng xe 3D chạy qua đường đua có cầu nhảy và tính thời gian vòng đua
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `panda3d_vehicle_track.py` mô phỏng xe 3D chạy qua đường đua có cầu nhảy và tính thời gian vòng đua; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tích hợp động cơ vật lý 3D Bullet cho va chạm lưới phức tạp, xe chạy trên dốc và vùng kích
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Panda3D` — Phần 2/2: Vật Lý 3D `Bullet Physics`, Xe 4 Bánh, Cò Bẫy Trigger & Tối Ưu Occlusion
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tích hợp động cơ vật lý 3D Bullet cho va chạm lưới phức tạp, xe chạy trên dốc và vùng kích hoạt sự kiện.
- Bài 2: Triển khai & kiểm chứng Demo `panda3d_vehicle_track.py` mô phỏng xe 3D chạy qua đường đua có cầu nhảy và tính thời gian vòng đua
- Sản phẩm đầu ra kiểm chứng: Demo `panda3d_vehicle_track.py` mô phỏng xe 3D chạy qua đường đua có cầu nhảy và tính thời gian vòng đua

**Tags:** #k5_game_dev #day31 #panda3d #bullet_physics #3d_physics

---

## Day 32 — `ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hình 60fps.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping` (Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn đèn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Chương trình `moderngl_textured_cube.py` xoay khối 3D dán vân bề mặt viết hoàn toàn bằng shader GLSL
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Chương trình `moderngl_textured_cube.py` xoay khối 3D dán vân bề mặt viết hoàn toàn bằng shader GLSL; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hình 60fps.
- Bài 2: Triển khai & kiểm chứng Chương trình `moderngl_textured_cube.py` xoay khối 3D dán vân bề mặt viết hoàn toàn bằng shader GLSL
- Sản phẩm đầu ra kiểm chứng: Chương trình `moderngl_textured_cube.py` xoay khối 3D dán vân bề mặt viết hoàn toàn bằng shader GLSL

**Tags:** #k5_game_dev #day32 #moderngl #glsl #vbo_vao

---

## Day 33 — Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn đèn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (`ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)): Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hình 60fps.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT (Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `glsl_shadow_scene.py` chiếu đèn xoay quanh tượng 3D tạo bóng đổ thời gian thực trên mặt sàn
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `glsl_shadow_scene.py` chiếu đèn xoay quanh tượng 3D tạo bóng đổ thời gian thực trên mặt sàn; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn đèn.
- Bài 2: Triển khai & kiểm chứng Demo `glsl_shadow_scene.py` chiếu đèn xoay quanh tượng 3D tạo bóng đổ thời gian thực trên mặt sàn
- Sản phẩm đầu ra kiểm chứng: Demo `glsl_shadow_scene.py` chiếu đèn xoay quanh tượng 3D tạo bóng đổ thời gian thực trên mặt sàn

**Tags:** #k5_game_dev #day33 #glsl_lighting #shadow_mapping #normal_map

---

## Day 34 — Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (`ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)): Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hình 60fps.; Day 33 (Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`): Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: `wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass (Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ shader WGSL an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `postprocess_shader_lab.py` bật/tắt trực tiếp 4 bộ lọc hậu kỳ trên cảnh 3D thời gian thực
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `postprocess_shader_lab.py` bật/tắt trực tiếp 4 bộ lọc hậu kỳ trên cảnh 3D thời gian thực; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.
- Bài 2: Triển khai & kiểm chứng Pipeline `postprocess_shader_lab.py` bật/tắt trực tiếp 4 bộ lọc hậu kỳ trên cảnh 3D thời gian thực
- Sản phẩm đầu ra kiểm chứng: Pipeline `postprocess_shader_lab.py` bật/tắt trực tiếp 4 bộ lọc hậu kỳ trên cảnh 3D thời gian thực

**Tags:** #k5_game_dev #day34 #framebuffer #post_processing #bloom_shader

---

## Day 35 — `wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ shader WGSL an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (`ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)): Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hình 60fps.; Day 33 (Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`): Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn; Day 34 (Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT): Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: `wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU (Tính toán vị trí/vận tốc hàng trăm nghìn hạt song song hoàn toàn trên GPU không cần vòng lặp Python.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `wgpu_3d_viewer.py` hiển thị mô hình 3D xoay mượt bằng `wgpu-py` và shader WGSL
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `wgpu_3d_viewer.py` hiển thị mô hình 3D xoay mượt bằng `wgpu-py` và shader WGSL; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ shader WGSL an toàn.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `wgpu_3d_viewer.py` hiển thị mô hình 3D xoay mượt bằng `wgpu-py` và shader WGSL
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `wgpu_3d_viewer.py` hiển thị mô hình 3D xoay mượt bằng `wgpu-py` và shader WGSL

**Tags:** #k5_game_dev #day35 #wgpu_py #wgsl #webgpu_python

---

## Day 36 — `wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tính toán vị trí/vận tốc hàng trăm nghìn hạt song song hoàn toàn trên GPU không cần vòng lặp Python.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 32 (`ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)): Đẩy mảng đỉnh NumPy thẳng lên VRAM, truyền biến `uniform` thời gian/ma trận và vẽ khung hình 60fps.; Day 33 (Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`): Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn; Day 34 (Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT): Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.; Day 35 (`wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass): Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ shader WG
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Tối Ưu Thế Giới 3D Kiểu Voxel: Chia `Chunk`, Loại Bỏ Mặt Khuất (Face Culling) & `Greedy Meshing` (Giảm số lượng tam giác 10–30 lần khi dựng địa hình khối 3D bằng cách không vẽ các mặt giáp nhau bên trong.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `wgpu_100k_particles.py` vẽ 100.000 hạt hút theo con trỏ chuột mượt mà ở 60FPS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `wgpu_100k_particles.py` vẽ 100.000 hạt hút theo con trỏ chuột mượt mà ở 60FPS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tính toán vị trí/vận tốc hàng trăm nghìn hạt song song hoàn toàn trên GPU không cần vòng l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tính toán vị trí/vận tốc hàng trăm nghìn hạt song song hoàn toàn trên GPU không cần vòng lặp Python.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `wgpu_100k_particles.py` vẽ 100.000 hạt hút theo con trỏ chuột mượt mà ở 60FPS
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `wgpu_100k_particles.py` vẽ 100.000 hạt hút theo con trỏ chuột mượt mà ở 60FPS

**Tags:** #k5_game_dev #day36 #compute_shader #wgpu_py #gpu_particles

---

## Day 37 — Tối Ưu Thế Giới 3D Kiểu Voxel: Chia `Chunk`, Loại Bỏ Mặt Khuất (Face Culling) & `Greedy Meshing`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giảm số lượng tam giác 10–30 lần khi dựng địa hình khối 3D bằng cách không vẽ các mặt giáp nhau bên trong.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`): Tạo độ sâu gồ ghề bề mặt bằng bản đồ pháp tuyến và vẽ bóng đổ sắc nét bằng bản đồ độ sâu từ góc nhìn; Day 34 (Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT): Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.; Day 35 (`wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass): Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ shader WG; Day 36 (`wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU): Tính toán vị trí/vận tốc hàng trăm nghìn hạt song song hoàn toàn trên GPU không cần vòng lặp Python.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Engine 3D & Ống Dẫn Shader GLSL/WGSL (So sánh Ursina, Panda3D, ModernGL, wgpu-py và giải 15 tình huống tối ưu draw-call/shader kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `voxel_chunk_engine.py` sinh địa hình 3D vô hạn theo chunk với tốc độ tạo lưới dưới 15ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `voxel_chunk_engine.py` sinh địa hình 3D vô hạn theo chunk với tốc độ tạo lưới dưới 15ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giảm số lượng tam giác 10–30 lần khi dựng địa hình khối 3D bằng cách không vẽ các mặt giáp
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tối Ưu Thế Giới 3D Kiểu Voxel: Chia `Chunk`, Loại Bỏ Mặt Khuất (Face Culling) & `Greedy Meshing`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm số lượng tam giác 10–30 lần khi dựng địa hình khối 3D bằng cách không vẽ các mặt giáp nhau bên trong.
- Bài 2: Triển khai & kiểm chứng Engine `voxel_chunk_engine.py` sinh địa hình 3D vô hạn theo chunk với tốc độ tạo lưới dưới 15ms
- Sản phẩm đầu ra kiểm chứng: Engine `voxel_chunk_engine.py` sinh địa hình 3D vô hạn theo chunk với tốc độ tạo lưới dưới 15ms

**Tags:** #k5_game_dev #day37 #voxel_engine #face_culling #greedy_meshing

---

## Day 38 — Ôn Tập Tích Lũy Chương 3: Kiến Trúc Engine 3D & Ống Dẫn Shader GLSL/WGSL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) | Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh Ursina, Panda3D, ModernGL, wgpu-py và giải 15 tình huống tối ưu draw-call/shader kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT): Render cảnh vào texture trung gian rồi áp bộ lọc hậu kỳ toàn màn hình để nâng tầm thẩm mỹ đồ họa.; Day 35 (`wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass): Tiếp cận API đồ họa hiện đại thay thế OpenGL cũ (chạy trên Vulkan/DX12/Metal) với ngôn ngữ shader WG; Day 36 (`wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU): Tính toán vị trí/vận tốc hàng trăm nghìn hạt song song hoàn toàn trên GPU không cần vòng lặp Python.; Day 37 (Tối Ưu Thế Giới 3D Kiểu Voxel: Chia `Chunk`, Loại Bỏ Mặt Khuất (Face Culling) & `Greedy Meshing`): Giảm số lượng tam giác 10–30 lần khi dựng địa hình khối 3D bằng cách không vẽ các mặt giáp nhau bên 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bảng chẩn đoán nút cổ chai GPU (draw calls, overdraw, VRAM) áp dụng trên demo 3D đã viết
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bảng chẩn đoán nút cổ chai GPU (draw calls, overdraw, VRAM) áp dụng trên demo 3D đã viết; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh Ursina, Panda3D, ModernGL, wgpu-py và giải 15 tình huống tối ưu draw-call/shader k
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Engine 3D & Ống Dẫn Shader GLSL/WGSL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh Ursina, Panda3D, ModernGL, wgpu-py và giải 15 tình huống tối ưu draw-call/shader kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bảng chẩn đoán nút cổ chai GPU (draw calls, overdraw, VRAM) áp dụng trên demo 3D đã viết
- Sản phẩm đầu ra kiểm chứng: Bảng chẩn đoán nút cổ chai GPU (draw calls, overdraw, VRAM) áp dụng trên demo 3D đã viết

**Tags:** #k5_game_dev #day38 #review #3d_graphics #shaders

---

# Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots

## Day 39 — `Ren'Py` — Phần 1/2: Kịch Bản Hội Thoại, Biến Cờ Cốt Truyện, Đa Kết Thúc & Nhúng Mã Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game Cốt Truyện & Visual Novel Với `Ren'Py` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây cấu trúc cốt truyện nhiều nhánh không bị rối biến trạng thái, hỗ trợ hồi tưởng và chỉ số hảo cảm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: `Ren'Py` — Phần 2/2: Hoạt Ảnh `ATL`, Thiết Kế `Screen Language` (Bản Đồ/Túi Đồ) & Xuất Đa Nền Tảng (Tùy biến giao diện hộp thoại, thanh trạng thái riêng, hoạt ảnh chuyển cảnh và đóng gói xuất Windows/Android/Web.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dự án mẫu `renpy_detective_vn/` gồm 3 chương điều tra, hệ thống manh mối Python và 2 kết thúc khác nhau
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dự án mẫu `renpy_detective_vn/` gồm 3 chương điều tra, hệ thống manh mối Python và 2 kết thúc khác nhau; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây cấu trúc cốt truyện nhiều nhánh không bị rối biến trạng thái, hỗ trợ hồi tưởng và chỉ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Ren'Py` — Phần 1/2: Kịch Bản Hội Thoại, Biến Cờ Cốt Truyện, Đa Kết Thúc & Nhúng Mã Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây cấu trúc cốt truyện nhiều nhánh không bị rối biến trạng thái, hỗ trợ hồi tưởng và chỉ số hảo cảm.
- Bài 2: Triển khai & kiểm chứng Dự án mẫu `renpy_detective_vn/` gồm 3 chương điều tra, hệ thống manh mối Python và 2 kết thúc khác nhau
- Sản phẩm đầu ra kiểm chứng: Dự án mẫu `renpy_detective_vn/` gồm 3 chương điều tra, hệ thống manh mối Python và 2 kết thúc khác nhau

**Tags:** #k5_game_dev #day39 #renpy #visual_novel #branching_story

---

## Day 40 — `Ren'Py` — Phần 2/2: Hoạt Ảnh `ATL`, Thiết Kế `Screen Language` (Bản Đồ/Túi Đồ) & Xuất Đa Nền Tảng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game Cốt Truyện & Visual Novel Với `Ren'Py` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tùy biến giao diện hộp thoại, thanh trạng thái riêng, hoạt ảnh chuyển cảnh và đóng gói xuất Windows/Android/Web.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (`Ren'Py` — Phần 1/2: Kịch Bản Hội Thoại, Biến Cờ Cốt Truyện, Đa Kết Thúc & Nhúng Mã Python): Xây cấu trúc cốt truyện nhiều nhánh không bị rối biến trạng thái, hỗ trợ hồi tưởng và chỉ số hảo cảm
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mở rộng `renpy_detective_vn/` với màn hình Sổ Tay Manh Mối tương tác và hoạt ảnh nhân vật ATL
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mở rộng `renpy_detective_vn/` với màn hình Sổ Tay Manh Mối tương tác và hoạt ảnh nhân vật ATL; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tùy biến giao diện hộp thoại, thanh trạng thái riêng, hoạt ảnh chuyển cảnh và đóng gói xuấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Ren'Py` — Phần 2/2: Hoạt Ảnh `ATL`, Thiết Kế `Screen Language` (Bản Đồ/Túi Đồ) & Xuất Đa Nền Tảng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tùy biến giao diện hộp thoại, thanh trạng thái riêng, hoạt ảnh chuyển cảnh và đóng gói xuất Windows/Android/Web.
- Bài 2: Triển khai & kiểm chứng Mở rộng `renpy_detective_vn/` với màn hình Sổ Tay Manh Mối tương tác và hoạt ảnh nhân vật ATL
- Sản phẩm đầu ra kiểm chứng: Mở rộng `renpy_detective_vn/` với màn hình Sổ Tay Manh Mối tương tác và hoạt ảnh nhân vật ATL

**Tags:** #k5_game_dev #day40 #renpy_atl #renpy_screens #vn_export

---

## Day 41 — Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server; server mô phỏng và phát trạng thái chuẩn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn (So sánh TCP head-of-line blocking vs UDP; thiết kế header gói tin gọn dưới 12 byte có số thứ tự và ACK.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ & khung `authoritative_arena_server.py` xác thực tốc độ di chuyển và sát thương hoàn toàn trên server
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ & khung `authoritative_arena_server.py` xác thực tốc độ di chuyển và sát thương hoàn toàn trên server; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server; server mô phỏng và phá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server
- Bài 2: server mô phỏng và phát trạng thái chuẩn.
- Sản phẩm đầu ra kiểm chứng: Sơ đồ & khung `authoritative_arena_server.py` xác thực tốc độ di chuyển và sát thương hoàn toàn trên server

**Tags:** #k5_game_dev #day41 #authoritative_server #multiplayer #anti_cheat

---

## Day 42 — Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh TCP head-of-line blocking vs UDP; thiết kế header gói tin gọn dưới 12 byte có số thứ tự và ACK.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản): Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server; server mô phỏng và phát trạng th
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket` (Xây phòng chờ tạo/vào phòng theo mã 6 ký tự, đánh dấu Sẵn sàng và chuyển đồng bộ sang phiên trận đấu.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `udp_game_transport.py` gửi/nhận snapshot vị trí 30Hz qua UDP kèm mô phỏng mất gói 10% cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `udp_game_transport.py` gửi/nhận snapshot vị trí 30Hz qua UDP kèm mô phỏng mất gói 10% cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh TCP head-of-line blocking vs UDP; thiết kế header gói tin gọn dưới 12 byte có số t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh TCP head-of-line blocking vs UDP
- Bài 2: thiết kế header gói tin gọn dưới 12 byte có số thứ tự và ACK.
- Sản phẩm đầu ra kiểm chứng: Module `udp_game_transport.py` gửi/nhận snapshot vị trí 30Hz qua UDP kèm mô phỏng mất gói 10% cục bộ

**Tags:** #k5_game_dev #day42 #udp_netcode #binary_protocol #struct_pack

---

## Day 43 — Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây phòng chờ tạo/vào phòng theo mã 6 ký tự, đánh dấu Sẵn sàng và chuyển đồng bộ sang phiên trận đấu.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản): Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server; server mô phỏng và phát trạng th; Day 42 (Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn): So sánh TCP head-of-line blocking vs UDP; thiết kế header gói tin gọn dưới 12 byte có số thứ tự và A
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Netcode Đỉnh Cao — Phần 1/2: `Client-Side Prediction` & `Server Reconciliation` Chống Trễ Điều Khiển (Cho phép nhân vật phản hồi tức thì ngay khi bấm phím dù ping 150ms, sau đó âm thầm đối chiếu và phát lại lịch sử input k)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `game_lobby_service.py` (FastAPI WebSocket) quản lý nhiều phòng chơi song song và xử lý mất kết nối
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `game_lobby_service.py` (FastAPI WebSocket) quản lý nhiều phòng chơi song song và xử lý mất kết nối; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây phòng chờ tạo/vào phòng theo mã 6 ký tự, đánh dấu Sẵn sàng và chuyển đồng bộ sang phiê
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây phòng chờ tạo/vào phòng theo mã 6 ký tự, đánh dấu Sẵn sàng và chuyển đồng bộ sang phiên trận đấu.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `game_lobby_service.py` (FastAPI WebSocket) quản lý nhiều phòng chơi song song và xử lý mất kết nối
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `game_lobby_service.py` (FastAPI WebSocket) quản lý nhiều phòng chơi song song và xử lý mất kết nối

**Tags:** #k5_game_dev #day43 #websocket_game #lobby #matchmaking

---

## Day 44 — Netcode Đỉnh Cao — Phần 1/2: `Client-Side Prediction` & `Server Reconciliation` Chống Trễ Điều Khiển
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép nhân vật phản hồi tức thì ngay khi bấm phím dù ping 150ms, sau đó âm thầm đối chiếu và phát lại lịch sử input khi gói server về.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản): Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server; server mô phỏng và phát trạng th; Day 42 (Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn): So sánh TCP head-of-line blocking vs UDP; thiết kế header gói tin gọn dưới 12 byte có số thứ tự và A; Day 43 (Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket`): Xây phòng chờ tạo/vào phòng theo mã 6 ký tự, đánh dấu Sẵn sàng và chuyển đồng bộ sang phiên trận đấu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Netcode Đỉnh Cao — Phần 2/2: `Entity Interpolation`, `Delta Compression` & `Lag Compensation` (Tua Thời Gian Hitbox) (Nội suy mượt chuyển động đồng đội trong quá khứ 100ms, chỉ gửi các thuộc tính thay đổi (giảm 70% băng thông) và kiểm tra)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `netcode_prediction_lab.py` mô phỏng ping 150ms chứng minh điều khiển mượt trước và sau khi bật Prediction
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `netcode_prediction_lab.py` mô phỏng ping 150ms chứng minh điều khiển mượt trước và sau khi bật Prediction; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép nhân vật phản hồi tức thì ngay khi bấm phím dù ping 150ms, sau đó âm thầm đối chi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Netcode Đỉnh Cao — Phần 1/2: `Client-Side Prediction` & `Server Reconciliation` Chống Trễ Điều Khiển
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép nhân vật phản hồi tức thì ngay khi bấm phím dù ping 150ms, sau đó âm thầm đối chiếu và phát lại lịch sử input khi gói server về.
- Bài 2: Triển khai & kiểm chứng Demo `netcode_prediction_lab.py` mô phỏng ping 150ms chứng minh điều khiển mượt trước và sau khi bật Prediction
- Sản phẩm đầu ra kiểm chứng: Demo `netcode_prediction_lab.py` mô phỏng ping 150ms chứng minh điều khiển mượt trước và sau khi bật Prediction

**Tags:** #k5_game_dev #day44 #client_prediction #reconciliation #netcode

---

## Day 45 — Netcode Đỉnh Cao — Phần 2/2: `Entity Interpolation`, `Delta Compression` & `Lag Compensation` (Tua Thời Gian Hitbox)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nội suy mượt chuyển động đồng đội trong quá khứ 100ms, chỉ gửi các thuộc tính thay đổi (giảm 70% băng thông) và kiểm tra trúng đạn công bằng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản): Thiết kế giao thức chỉ gửi lệnh đầu vào (Input Command) lên server; server mô phỏng và phát trạng th; Day 42 (Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn): So sánh TCP head-of-line blocking vs UDP; thiết kế header gói tin gọn dưới 12 byte có số thứ tự và A; Day 43 (Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket`): Xây phòng chờ tạo/vào phòng theo mã 6 ký tự, đánh dấu Sẵn sàng và chuyển đồng bộ sang phiên trận đấu; Day 44 (Netcode Đỉnh Cao — Phần 1/2: `Client-Side Prediction` & `Server Reconciliation` Chống Trễ Điều Khiển): Cho phép nhân vật phản hồi tức thì ngay khi bấm phím dù ping 150ms, sau đó âm thầm đối chiếu và phát
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `delta_snapshot_lagcomp.py` nén gói snapshot và cài bộ đệm lịch sử hitbox 200ms trên server
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `delta_snapshot_lagcomp.py` nén gói snapshot và cài bộ đệm lịch sử hitbox 200ms trên server; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nội suy mượt chuyển động đồng đội trong quá khứ 100ms, chỉ gửi các thuộc tính thay đổi (gi
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Netcode Đỉnh Cao — Phần 2/2: `Entity Interpolation`, `Delta Compression` & `Lag Compensation` (Tua Thời Gian Hitbox)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nội suy mượt chuyển động đồng đội trong quá khứ 100ms, chỉ gửi các thuộc tính thay đổi (giảm 70% băng thông) và kiểm tra trúng đạn công bằng.
- Bài 2: Triển khai & kiểm chứng Module `delta_snapshot_lagcomp.py` nén gói snapshot và cài bộ đệm lịch sử hitbox 200ms trên server
- Sản phẩm đầu ra kiểm chứng: Module `delta_snapshot_lagcomp.py` nén gói snapshot và cài bộ đệm lịch sử hitbox 200ms trên server

**Tags:** #k5_game_dev #day45 #entity_interpolation #delta_compression #lag_compensation

---

## Day 46 — Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tra, truy đuổi và né đòn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning) (Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt không kịch bản cứng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `behavior_tree_boss.py` điều khiển Boss 3 giai đoạn kèm công cụ in trạng thái nút đang chạy
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `behavior_tree_boss.py` điều khiển Boss 3 giai đoạn kèm công cụ in trạng thái nút đang chạy; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tr
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tra, truy đuổi và né đòn.
- Bài 2: Triển khai & kiểm chứng Thư viện `behavior_tree_boss.py` điều khiển Boss 3 giai đoạn kèm công cụ in trạng thái nút đang chạy
- Sản phẩm đầu ra kiểm chứng: Thư viện `behavior_tree_boss.py` điều khiển Boss 3 giai đoạn kèm công cụ in trạng thái nút đang chạy

**Tags:** #k5_game_dev #day46 #behavior_tree #blackboard #boss_ai

---

## Day 47 — AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt không kịch bản cứng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung): Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tra, truy đu
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)` (Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0.5 giây.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `goap_npc_planner.py` lập kế hoạch tự động cho NPC tìm chìa khóa → mở kho → lấy vũ khí → tấn công
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `goap_npc_planner.py` lập kế hoạch tự động cho NPC tìm chìa khóa → mở kho → lấy vũ khí → tấn công; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động lin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt không kịch bản cứng.
- Bài 2: Triển khai & kiểm chứng Module `goap_npc_planner.py` lập kế hoạch tự động cho NPC tìm chìa khóa → mở kho → lấy vũ khí → tấn công
- Sản phẩm đầu ra kiểm chứng: Module `goap_npc_planner.py` lập kế hoạch tự động cho NPC tìm chìa khóa → mở kho → lấy vũ khí → tấn công

**Tags:** #k5_game_dev #day47 #utility_ai #goap #npc_planning

---

## Day 48 — AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0.5 giây.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung): Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tra, truy đu; Day 47 (AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)): Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt khô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO) (Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học né đạn từ con số 0.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trò chơi `mcts_board_ai.py` cài đặt cả Alpha-Beta và MCTS cho phép 2 AI tự đấu và đo tỷ lệ thắng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trò chơi `mcts_board_ai.py` cài đặt cả Alpha-Beta và MCTS cho phép 2 AI tự đấu và đo tỷ lệ thắng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0.5 giây.
- Bài 2: Triển khai & kiểm chứng Trò chơi `mcts_board_ai.py` cài đặt cả Alpha-Beta và MCTS cho phép 2 AI tự đấu và đo tỷ lệ thắng
- Sản phẩm đầu ra kiểm chứng: Trò chơi `mcts_board_ai.py` cài đặt cả Alpha-Beta và MCTS cho phép 2 AI tự đấu và đo tỷ lệ thắng

**Tags:** #k5_game_dev #day48 #minimax #alpha_beta #mcts

---

## Day 49 — Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học né đạn từ con số 0.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung): Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tra, truy đu; Day 47 (AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)): Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt khô; Day 48 (AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`): Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm (Chạy 10.000 trận chiến đấu mô phỏng tự động để phát hiện vũ khí/kỹ năng quá mạnh (OP) trước khi ra mắt người chơi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Môi trường `dodge_arena_gym.py` + script huấn luyện PPO đạt tỷ lệ sống sót > 90% sau 200k bước
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Môi trường `dodge_arena_gym.py` + script huấn luyện PPO đạt tỷ lệ sống sót > 90% sau 200k bước; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học né đạn từ con số 0.
- Bài 2: Triển khai & kiểm chứng Môi trường `dodge_arena_gym.py` + script huấn luyện PPO đạt tỷ lệ sống sót > 90% sau 200k bước
- Sản phẩm đầu ra kiểm chứng: Môi trường `dodge_arena_gym.py` + script huấn luyện PPO đạt tỷ lệ sống sót > 90% sau 200k bước

**Tags:** #k5_game_dev #day49 #gymnasium #rl_game_bot #ppo

---

## Day 50 — Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy 10.000 trận chiến đấu mô phỏng tự động để phát hiện vũ khí/kỹ năng quá mạnh (OP) trước khi ra mắt người chơi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 46 (Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung): Thay thế hàng trăm câu lệnh `if/elif` rối rắm bằng cây hành vi mô-đun giúp boss tự tuần tra, truy đu; Day 47 (AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)): Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt khô; Day 48 (AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`): Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0; Day 49 (Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)): Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học né đạn từ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Đo Hiệu Năng Khung Hình, Sửa Rò Rỉ Bộ Nhớ, Bản Địa Hóa (i18n) & Đóng Gói Phát Hành `Itch.io`/`Steam` (Tối ưu tải tài nguyên, tách chuỗi ngôn ngữ Việt/Anh và đóng gói bản dựng sạch chạy 1 click không cần cài Python.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `combat_balance_sim.py` mô phỏng 10.000 trận đấu giữa 5 lớp nhân vật và xuất ma trận tỷ lệ thắng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `combat_balance_sim.py` mô phỏng 10.000 trận đấu giữa 5 lớp nhân vật và xuất ma trận tỷ lệ thắng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy 10.000 trận chiến đấu mô phỏng tự động để phát hiện vũ khí/kỹ năng quá mạnh (OP) trướ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy 10.000 trận chiến đấu mô phỏng tự động để phát hiện vũ khí/kỹ năng quá mạnh (OP) trước khi ra mắt người chơi.
- Bài 2: Triển khai & kiểm chứng Công cụ `combat_balance_sim.py` mô phỏng 10.000 trận đấu giữa 5 lớp nhân vật và xuất ma trận tỷ lệ thắng
- Sản phẩm đầu ra kiểm chứng: Công cụ `combat_balance_sim.py` mô phỏng 10.000 trận đấu giữa 5 lớp nhân vật và xuất ma trận tỷ lệ thắng

**Tags:** #k5_game_dev #day50 #game_balance #monte_carlo_sim #game_design

---

## Day 51 — Đo Hiệu Năng Khung Hình, Sửa Rò Rỉ Bộ Nhớ, Bản Địa Hóa (i18n) & Đóng Gói Phát Hành `Itch.io`/`Steam`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tối ưu tải tài nguyên, tách chuỗi ngôn ngữ Việt/Anh và đóng gói bản dựng sạch chạy 1 click không cần cài Python.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)): Giúp NPC tự cân nhắc điểm tiện ích (đói/máu thấp/có vũ khí) để tự ghép chuỗi hành động linh hoạt khô; Day 48 (AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`): Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0; Day 49 (Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)): Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học né đạn từ; Day 50 (Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm): Chạy 10.000 trận chiến đấu mô phỏng tự động để phát hiện vũ khí/kỹ năng quá mạnh (OP) trước khi ra m
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Visual Novel, Multiplayer Netcode & Game AI (Tổng kết kiến thức mạng nhiều người chơi và AI game qua 15 tình huống thực chiến kèm lời giải chi tiết.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Pipeline `release_game_builder.py` đóng gói game + kiểm tra tài nguyên thiếu + tạo bản nén phát hành
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Pipeline `release_game_builder.py` đóng gói game + kiểm tra tài nguyên thiếu + tạo bản nén phát hành; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tối ưu tải tài nguyên, tách chuỗi ngôn ngữ Việt/Anh và đóng gói bản dựng sạch chạy 1 click
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đo Hiệu Năng Khung Hình, Sửa Rò Rỉ Bộ Nhớ, Bản Địa Hóa (i18n) & Đóng Gói Phát Hành `Itch.io`/`Steam`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tối ưu tải tài nguyên, tách chuỗi ngôn ngữ Việt/Anh và đóng gói bản dựng sạch chạy 1 click không cần cài Python.
- Bài 2: Triển khai & kiểm chứng Pipeline `release_game_builder.py` đóng gói game + kiểm tra tài nguyên thiếu + tạo bản nén phát hành
- Sản phẩm đầu ra kiểm chứng: Pipeline `release_game_builder.py` đóng gói game + kiểm tra tài nguyên thiếu + tạo bản nén phát hành

**Tags:** #k5_game_dev #day51 #game_release #profiling #i18n

---

## Day 52 — Ôn Tập Tích Lũy Chương 4: Kiến Trúc Visual Novel, Multiplayer Netcode & Game AI
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots | Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng kết kiến thức mạng nhiều người chơi và AI game qua 15 tình huống thực chiến kèm lời giải chi tiết.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`): Lập trình đối thủ máy chơi Cờ Ca-rô/Connect-4/Cờ Vua mini đánh bại người chơi thông thường trong < 0; Day 49 (Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)): Bọc game Pygame thành môi trường Gym chuẩn (`reset`, `step`, reward shaping) và xem AI học né đạn từ; Day 50 (Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm): Chạy 10.000 trận chiến đấu mô phỏng tự động để phát hiện vũ khí/kỹ năng quá mạnh (OP) trước khi ra m; Day 51 (Đo Hiệu Năng Khung Hình, Sửa Rò Rỉ Bộ Nhớ, Bản Địa Hóa (i18n) & Đóng Gói Phát Hành `Itch.io`/`Steam`): Tối ưu tải tài nguyên, tách chuỗi ngôn ngữ Việt/Anh và đóng gói bản dựng sạch chạy 1 click không cần
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Checklist kiểm thử trò chơi trước phát hành (FPS, mất mạng giữa trận, lỗi lưu game, phím tắt)
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Checklist kiểm thử trò chơi trước phát hành (FPS, mất mạng giữa trận, lỗi lưu game, phím tắt); Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng kết kiến thức mạng nhiều người chơi và AI game qua 15 tình huống thực chiến kèm lời g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Visual Novel, Multiplayer Netcode & Game AI
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng kết kiến thức mạng nhiều người chơi và AI game qua 15 tình huống thực chiến kèm lời giải chi tiết.
- Bài 2: Triển khai & kiểm chứng Checklist kiểm thử trò chơi trước phát hành (FPS, mất mạng giữa trận, lỗi lưu game, phím tắt)
- Sản phẩm đầu ra kiểm chứng: Checklist kiểm thử trò chơi trước phát hành (FPS, mất mạng giữa trận, lỗi lưu game, phím tắt)

**Tags:** #k5_game_dev #day52 #review #multiplayer #game_ai

---

# Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày)

## Day 53 — Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể chạy headless trên server.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid (Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa mọi máy.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư mục `aether_arena/core/` với nhân ECS + vòng mô phỏng không phụ thuộc giao diện và unit test bước thời gian
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư mục `aether_arena/core/` với nhân ECS + vòng mô phỏng không phụ thuộc giao diện và unit test bước thời gian; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể chạy headless trên server.
- Bài 2: Triển khai & kiểm chứng Thư mục `aether_arena/core/` với nhân ECS + vòng mô phỏng không phụ thuộc giao diện và unit test bước thời gian
- Sản phẩm đầu ra kiểm chứng: Thư mục `aether_arena/core/` với nhân ECS + vòng mô phỏng không phụ thuộc giao diện và unit test bước thời gian

**Tags:** #k5_game_dev #day53 #capstone #gdd #ecs

---

## Day 54 — Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa mọi máy.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`): Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể chạy head
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo (Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoảng cách.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `aether_arena/world/` sinh đấu trường theo seed + kiểm chứng va chạm 500 đạn mượt 60FPS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `aether_arena/world/` sinh đấu trường theo seed + kiểm chứng va chạm 500 đạn mượt 60FPS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa mọi máy.
- Bài 2: Triển khai & kiểm chứng Module `aether_arena/world/` sinh đấu trường theo seed + kiểm chứng va chạm 500 đạn mượt 60FPS
- Sản phẩm đầu ra kiểm chứng: Module `aether_arena/world/` sinh đấu trường theo seed + kiểm chứng va chạm 500 đạn mượt 60FPS

**Tags:** #k5_game_dev #day54 #capstone #pcg #collision

---

## Day 55 — Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoảng cách.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`): Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể chạy head; Day 54 (Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid): Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket (Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng thái 20Hz.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `aether_arena/client/` chạy chế độ chơi thử đơn có hoạt ảnh, hạt nổ, rung màn hình và âm thanh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `aether_arena/client/` chạy chế độ chơi thử đơn có hoạt ảnh, hạt nổ, rung màn hình và âm thanh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoảng cách.
- Bài 2: Triển khai & kiểm chứng Module `aether_arena/client/` chạy chế độ chơi thử đơn có hoạt ảnh, hạt nổ, rung màn hình và âm thanh
- Sản phẩm đầu ra kiểm chứng: Module `aether_arena/client/` chạy chế độ chơi thử đơn có hoạt ảnh, hạt nổ, rung màn hình và âm thanh

**Tags:** #k5_game_dev #day55 #capstone #combat #vfx

---

## Day 56 — Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng thái 20Hz.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`): Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể chạy head; Day 54 (Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid): Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa ; Day 55 (Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo): Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoản
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật (Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đồng đội.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `aether_arena/server/` chạy phòng chờ ghép trận và đồng bộ trạng thái trận đấu cho nhiều client cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `aether_arena/server/` chạy phòng chờ ghép trận và đồng bộ trạng thái trận đấu cho nhiều client cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapsh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng thái 20Hz.
- Bài 2: Triển khai & kiểm chứng Module `aether_arena/server/` chạy phòng chờ ghép trận và đồng bộ trạng thái trận đấu cho nhiều client cục bộ
- Sản phẩm đầu ra kiểm chứng: Module `aether_arena/server/` chạy phòng chờ ghép trận và đồng bộ trạng thái trận đấu cho nhiều client cục bộ

**Tags:** #k5_game_dev #day56 #capstone #authoritative_server #udp

---

## Day 57 — Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đồng đội.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 53 (Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`): Chốt vòng lặp cốt lõi, sơ đồ thành phần thực thể và dựng khung vòng lặp vật lý 60Hz có thể chạy head; Day 54 (Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid): Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa ; Day 55 (Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo): Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoản; Day 56 (Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket): Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL (Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A* quanh trụ chắn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bài kiểm thử mô phỏng mạng ping 120ms + 5% mất gói chứng minh nhân vật vẫn di chuyển mượt không bị giật lùi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bài kiểm thử mô phỏng mạng ping 120ms + 5% mất gói chứng minh nhân vật vẫn di chuyển mượt không bị giật lùi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đồng đội.
- Bài 2: Triển khai & kiểm chứng Bài kiểm thử mô phỏng mạng ping 120ms + 5% mất gói chứng minh nhân vật vẫn di chuyển mượt không bị giật lùi
- Sản phẩm đầu ra kiểm chứng: Bài kiểm thử mô phỏng mạng ping 120ms + 5% mất gói chứng minh nhân vật vẫn di chuyển mượt không bị giật lùi

**Tags:** #k5_game_dev #day57 #capstone #netcode #prediction

---

## Day 58 — Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A* quanh trụ chắn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 54 (Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid): Tạo đấu trường có trụ che chắn, bẫy và vùng hồi phục bằng bộ sinh ngẫu nhiên theo seed đồng bộ giữa ; Day 55 (Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo): Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoản; Day 56 (Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket): Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng t; Day 57 (Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật): Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn (Hoàn thiện màn hình chính, cấu hình âm lượng/phím bấm, HUD máu Boss/đồng đội và lưu thành tích JSON nguyên tử.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `aether_arena/ai/` điều khiển Boss 3 giai đoạn cùng bảng ghi log quyết định AI
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `aether_arena/ai/` điều khiển Boss 3 giai đoạn cùng bảng ghi log quyết định AI; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A*
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A* quanh trụ chắn.
- Bài 2: Triển khai & kiểm chứng Module `aether_arena/ai/` điều khiển Boss 3 giai đoạn cùng bảng ghi log quyết định AI
- Sản phẩm đầu ra kiểm chứng: Module `aether_arena/ai/` điều khiển Boss 3 giai đoạn cùng bảng ghi log quyết định AI

**Tags:** #k5_game_dev #day58 #capstone #behavior_tree #boss_ai

---

## Day 59 — Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn thiện màn hình chính, cấu hình âm lượng/phím bấm, HUD máu Boss/đồng đội và lưu thành tích JSON nguyên tử.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 55 (Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo): Cài 3 loại kỹ năng nhân vật (bắn, lướt miễn thương, chiêu cuối), hiệu ứng hạt và trộn âm thanh khoản; Day 56 (Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket): Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng t; Day 57 (Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật): Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đ; Day 58 (Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL): Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A* quanh trụ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Capstone Ngày 8/9: Kiểm Thử Chịu Tải 4 Client, Sửa Lỗi Desync & Tối Ưu Frame Time < 10ms (Chạy 4 client bot tự động đấu liên tục 10 phút kiểm tra rò rỉ bộ nhớ, lệch trạng thái và đo biểu đồ FPS.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hoàn thiện giao diện đầy đủ + tùy chọn tiếng Việt/Anh và bộ lưu cấu hình không hỏng khi tắt đột ngột
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hoàn thiện giao diện đầy đủ + tùy chọn tiếng Việt/Anh và bộ lưu cấu hình không hỏng khi tắt đột ngột; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hoàn thiện màn hình chính, cấu hình âm lượng/phím bấm, HUD máu Boss/đồng đội và lưu thành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện màn hình chính, cấu hình âm lượng/phím bấm, HUD máu Boss/đồng đội và lưu thành tích JSON nguyên tử.
- Bài 2: Triển khai & kiểm chứng Hoàn thiện giao diện đầy đủ + tùy chọn tiếng Việt/Anh và bộ lưu cấu hình không hỏng khi tắt đột ngột
- Sản phẩm đầu ra kiểm chứng: Hoàn thiện giao diện đầy đủ + tùy chọn tiếng Việt/Anh và bộ lưu cấu hình không hỏng khi tắt đột ngột

**Tags:** #k5_game_dev #day59 #capstone #game_ui #save_system

---

## Day 60 — Capstone Ngày 8/9: Kiểm Thử Chịu Tải 4 Client, Sửa Lỗi Desync & Tối Ưu Frame Time < 10ms
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chạy 4 client bot tự động đấu liên tục 10 phút kiểm tra rò rỉ bộ nhớ, lệch trạng thái và đo biểu đồ FPS.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 56 (Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket): Chạy mô phỏng trận đấu trên server, nhận gói đầu vào từ tối đa 4 người chơi và phát snapshot trạng t; Day 57 (Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật): Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đ; Day 58 (Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL): Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A* quanh trụ; Day 59 (Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn): Hoàn thiện màn hình chính, cấu hình âm lượng/phím bấm, HUD máu Boss/đồng đội và lưu thành tích JSON 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Ngày 9/9: Đóng Gói 1-Click, Viết Hướng Dẫn Chơi & Tổng Kết Portfolio Game (Đóng gói bản client và server độc lập bằng PyInstaller, kiểm tra chạy sạch trên máy không cài thư viện và tạo README.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ kiểm thử `tests/test_multiplayer_sync.py` + báo cáo benchmark hiệu năng CPU/RAM/băng thông mạng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ kiểm thử `tests/test_multiplayer_sync.py` + báo cáo benchmark hiệu năng CPU/RAM/băng thông mạng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chạy 4 client bot tự động đấu liên tục 10 phút kiểm tra rò rỉ bộ nhớ, lệch trạng thái và đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 8/9: Kiểm Thử Chịu Tải 4 Client, Sửa Lỗi Desync & Tối Ưu Frame Time < 10ms
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy 4 client bot tự động đấu liên tục 10 phút kiểm tra rò rỉ bộ nhớ, lệch trạng thái và đo biểu đồ FPS.
- Bài 2: Triển khai & kiểm chứng Bộ kiểm thử `tests/test_multiplayer_sync.py` + báo cáo benchmark hiệu năng CPU/RAM/băng thông mạng
- Sản phẩm đầu ra kiểm chứng: Bộ kiểm thử `tests/test_multiplayer_sync.py` + báo cáo benchmark hiệu năng CPU/RAM/băng thông mạng

**Tags:** #k5_game_dev #day60 #capstone #stress_test #desync

---

## Day 61 — Capstone Ngày 9/9: Đóng Gói 1-Click, Viết Hướng Dẫn Chơi & Tổng Kết Portfolio Game
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) | Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói bản client và server độc lập bằng PyInstaller, kiểm tra chạy sạch trên máy không cài thư viện và tạo README.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 57 (Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật): Giảm độ trễ thao tác ở client bằng dự đoán cục bộ, đối chiếu reconciliation và nội suy chuyển động đ; Day 58 (Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL): Thiết kế Boss biết chọn mục tiêu yếu máu, tung chiêu theo pha máu và phối hợp tìm đường A* quanh trụ; Day 59 (Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn): Hoàn thiện màn hình chính, cấu hình âm lượng/phím bấm, HUD máu Boss/đồng đội và lưu thành tích JSON ; Day 60 (Capstone Ngày 8/9: Kiểm Thử Chịu Tải 4 Client, Sửa Lỗi Desync & Tối Ưu Frame Time < 10ms): Chạy 4 client bot tự động đấu liên tục 10 phút kiểm tra rò rỉ bộ nhớ, lệch trạng thái và đo biểu đồ 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói phát hành hoàn chỉnh `dist/AetherArena/` kèm ảnh chụp màn hình và tài liệu kiến trúc hệ thống
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói phát hành hoàn chỉnh `dist/AetherArena/` kèm ảnh chụp màn hình và tài liệu kiến trúc hệ thống; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói bản client và server độc lập bằng PyInstaller, kiểm tra chạy sạch trên máy không
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 9/9: Đóng Gói 1-Click, Viết Hướng Dẫn Chơi & Tổng Kết Portfolio Game
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói bản client và server độc lập bằng PyInstaller, kiểm tra chạy sạch trên máy không cài thư viện và tạo README.
- Bài 2: Triển khai & kiểm chứng Gói phát hành hoàn chỉnh `dist/AetherArena/` kèm ảnh chụp màn hình và tài liệu kiến trúc hệ thống
- Sản phẩm đầu ra kiểm chứng: Gói phát hành hoàn chỉnh `dist/AetherArena/` kèm ảnh chụp màn hình và tài liệu kiến trúc hệ thống

**Tags:** #k5_game_dev #day61 #capstone #packaging #portfolio

---
