# Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6

> **Mã khóa:** `cpp5_graphics_game_qt6` · **Tổng số ngày:** 64 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** cpp1_foundation_memory, cpp2_modern_stl_cpp26
> **Mục tiêu:** Làm chủ lập trình đồ họa 3D, Game Engine và phần mềm kỹ thuật máy trạm bằng C++: từ toán Mat4/Quaternion và tự viết Software Rasterizer trên CPU, sang Shaders PBR/PCF/Vulkan, tự xây nhân Sparse-Set ECS + vật lý BVH/Impulse, nắm đặc thù Unreal Engine 5 C++, phát triển giao diện công nghiệp Qt 6 hiển thị triệu dòng 0-lag và bàn giao phần mềm biên tập cảnh 3D ForgeStudio.

> **Lưu ý môi trường / an toàn:** Chạy mượt trên mọi máy tính cá nhân có GPU tích hợp hoặc GPU rời hỗ trợ OpenGL 4.1+ / Vulkan 1.2+ và bộ Qt 6 mã nguồn mở.

# Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý

## Day 1 — Đại Số Vector Đồ Họa & Vật Lý (`Vec2, Vec3, Vec4` Căn Lề `SIMD`): Ý Nghĩa Hình Học Của Tích Vô Hướng (`Dot Product`: Góc Chiếu Sáng, Trước/Sau Mặt Phẳng) & Tích Có Hướng (`Cross Product`: Pháp Tuyến Mặt!)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân vật trong 3 phép nhân!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)! (Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh tiến – Phối cảnh vào )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện vector hình học không gian 3D tối ưu nội tuyến `math3d_vec.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện vector hình học không gian 3D tối ưu nội tuyến `math3d_vec.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đại Số Vector Đồ Họa & Vật Lý (`Vec2, Vec3, Vec4` Căn Lề `SIMD`): Ý Nghĩa Hình Học Của Tích Vô Hướng (`Dot Product`: Góc Chiếu Sáng, Trước/Sau Mặt Phẳng) & Tích Có Hướng (`Cross Product`: Pháp Tuyến Mặt!)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân vật trong 3 phép nhân!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện vector hình học không gian 3D tối ưu nội tuyến `math3d_vec.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện vector hình học không gian 3D tối ưu nội tuyến `math3d_vec.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day1 #dot_cross_product_3d #geometric_vector_algebra

---

## Day 2 — Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh tiến – Phối cảnh vào 1 ma trận duy nhất!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đại Số Vector Đồ Họa & Vật Lý (`Vec2, Vec3, Vec4` Căn Lề `SIMD`): Ý Nghĩa Hình Học Của Tích Vô Hướng (`Dot Product`: Góc Chiếu Sáng, Trước/Sau Mặt Phẳng) & Tích Có Hướng (`Cross Product`: Pháp Tuyến Mặt!)): Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân vật t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`! (Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật lật trục)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện ma trận `Mat4` (chú ý thứ tự cột `Column-Major` chuẩn GPU!) kèm kiểm thử chiếu điểm `math3d_mat4_mvp.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện ma trận `Mat4` (chú ý thứ tự cột `Column-Major` chuẩn GPU!) kèm kiểm thử chiếu điểm `math3d_mat4_mvp.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – T
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh tiến – Phối cảnh vào 1 ma trận duy nhất!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện ma trận `Mat4` (chú ý thứ tự cột `Column-Major` chuẩn GPU!) kèm kiểm thử chiếu điểm `math3d_mat4_mvp.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện ma trận `Mat4` (chú ý thứ tự cột `Column-Major` chuẩn GPU!) kèm kiểm thử chiếu điểm `math3d_mat4_mvp.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day2 #homogeneous_coordinates #mvp_projection_matrix

---

## Day 3 — Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật lật trục
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đại Số Vector Đồ Họa & Vật Lý (`Vec2, Vec3, Vec4` Căn Lề `SIMD`): Ý Nghĩa Hình Học Của Tích Vô Hướng (`Dot Product`: Góc Chiếu Sáng, Trước/Sau Mặt Phẳng) & Tích Có Hướng (`Cross Product`: Pháp Tuyến Mặt!)): Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân vật t; Day 2 (Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)!): Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)! (Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn bất kỳ bí ẩn nào vớ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp `Quat` và bộ điều khiển `Orbit / Free-Fly Camera` hoàn chỉnh `math3d_quaternion_cam.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp `Quat` và bộ điều khiển `Orbit / Free-Fly Camera` hoàn chỉnh `math3d_quaternion_cam.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật lật trục
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp `Quat` và bộ điều khiển `Orbit / Free-Fly Camera` hoàn chỉnh `math3d_quaternion_cam.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Lớp `Quat` và bộ điều khiển `Orbit / Free-Fly Camera` hoàn chỉnh `math3d_quaternion_cam.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day3 #quaternion_slerp_rotation #gimbal_lock_elimination

---

## Day 4 — Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn bất kỳ bí ẩn nào với bạn nữa!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đại Số Vector Đồ Họa & Vật Lý (`Vec2, Vec3, Vec4` Căn Lề `SIMD`): Ý Nghĩa Hình Học Của Tích Vô Hướng (`Dot Product`: Góc Chiếu Sáng, Trước/Sau Mặt Phẳng) & Tích Có Hướng (`Cross Product`: Pháp Tuyến Mặt!)): Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân vật t; Day 2 (Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)!): Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh t; Day 3 (Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`!): Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 5: Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`) (Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kết xuất 3D phần mềm xuất ảnh mô hình `.obj` sắc nét `tiny_software_rasterizer/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kết xuất 3D phần mềm xuất ảnh mô hình `.obj` sắc nét `tiny_software_rasterizer/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU khôn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn bất kỳ bí ẩn nào với bạn nữa!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kết xuất 3D phần mềm xuất ảnh mô hình `.obj` sắc nét `tiny_software_rasterizer/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kết xuất 3D phần mềm xuất ảnh mô hình `.obj` sắc nét `tiny_software_rasterizer/`

**Tags:** #cpp5_graphics_game_qt6 #day4 #barycentric_rasterizer #perspective_correct_zbuffer

---

## Day 5 — Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 1 (Đại Số Vector Đồ Họa & Vật Lý (`Vec2, Vec3, Vec4` Căn Lề `SIMD`): Ý Nghĩa Hình Học Của Tích Vô Hướng (`Dot Product`: Góc Chiếu Sáng, Trước/Sau Mặt Phẳng) & Tích Có Hướng (`Cross Product`: Pháp Tuyến Mặt!)): Chỉ nhìn dấu của phép nhân vô hướng là biết ngay kẻ địch đang đứng trước mặt hay sau lưng nhân vật t; Day 2 (Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)!): Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh t; Day 3 (Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`!): Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật ; Day 4 (Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)!): Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`! (Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trông nhựa và cháy sáng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung cửa sổ đồ họa phần cứng và trình biên dịch nạp Shader nóng khi sửa tệp (`Hot-Reload Shaders`) `gpu_shader_sandbox/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung cửa sổ đồ họa phần cứng và trình biên dịch nạp Shader nóng khi sửa tệp (`Hot-Reload Shaders`) `gpu_shader_sandbox/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung cửa sổ đồ họa phần cứng và trình biên dịch nạp Shader nóng khi sửa tệp (`Hot-Reload Shaders`) `gpu_shader_sandbox/`
- Sản phẩm đầu ra tự kiểm chứng: Khung cửa sổ đồ họa phần cứng và trình biên dịch nạp Shader nóng khi sửa tệp (`Hot-Reload Shaders`) `gpu_shader_sandbox/`

**Tags:** #cpp5_graphics_game_qt6 #day5 #gpu_vbo_ubo_pipeline #shader_hot_reloading

---

## Day 6 — Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trông nhựa và cháy sáng!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 2 (Tọa Độ Đồng Nhất 4 Chiều `(x, y, z, w)` & Chuỗi Ma Trận Biến Đổi `4x4` (`Local → World [Model] → Camera [View LookAt] → Clip Space [Perspective Projection] → NDC`)!): Hiểu vì sao ma trận 3x3 không thể tịnh tiến điểm 3D nhưng lên 4x4 thì gộp cả Xoay – Co giãn – Tịnh t; Day 3 (Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`!): Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật ; Day 4 (Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)!): Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn; Day 5 (Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`)): Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)! (Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng từ vàng bóng loáng )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình kết xuất vật liệu đa kênh có không gian tiếp tuyến `TBN Normal Map` `normal_mapped_renderer/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình kết xuất vật liệu đa kênh có không gian tiếp tuyến `TBN Normal Map` `normal_mapped_renderer/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viế
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trông nhựa và cháy sáng!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình kết xuất vật liệu đa kênh có không gian tiếp tuyến `TBN Normal Map` `normal_mapped_renderer/`
- Sản phẩm đầu ra tự kiểm chứng: Trình kết xuất vật liệu đa kênh có không gian tiếp tuyến `TBN Normal Map` `normal_mapped_renderer/`

**Tags:** #cpp5_graphics_game_qt6 #day6 #srgb_gamma_correct_lighting #tangent_space_normal_map

---

## Day 7 — Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng từ vàng bóng loáng đến gỗ nhám
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 3 (Giải Mã Số Siêu Phức `Quaternion (q = w + xi + yj + zk)`: Triệt Tiêu Hiện Tượng Khóa Khớp `Gimbal Lock` Của Góc Euler & Nội Suy Chuyển Động Quay Mượt Đều `SLERP`!): Xoay camera bay lượn tự do 360 độ và pha trộn hoạt ảnh xương nhân vật mượt mà không bao giờ bị giật ; Day 4 (Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)!): Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn; Day 5 (Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`)): Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ; Day 6 (Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`!): Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trô
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Kỹ Thuật Đổ Bóng Động (`Shadow Mapping + Khử Răng Cưa Bóng PCF`), Kết Xuất Trì Hoãn `Deferred Shading (G-Buffer)` Cho Trăm Nguồn Sáng & Hậu Kỳ `HDR Tone-Mapping (ACES) + Bloom`! (Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ Shader `PBR` hoàn chỉnh hiển thị lưới cầu vật liệu kim loại – điện môi `pbr_brdf_showcase/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ Shader `PBR` hoàn chỉnh hiển thị lưới cầu vật liệu kim loại – điện môi `pbr_brdf_showcase/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng từ vàng bóng loáng đến gỗ nhám
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ Shader `PBR` hoàn chỉnh hiển thị lưới cầu vật liệu kim loại – điện môi `pbr_brdf_showcase/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ Shader `PBR` hoàn chỉnh hiển thị lưới cầu vật liệu kim loại – điện môi `pbr_brdf_showcase/`

**Tags:** #cpp5_graphics_game_qt6 #day7 #cook_torrance_ggx_pbr #fresnel_energy_conservation

---

## Day 8 — Kỹ Thuật Đổ Bóng Động (`Shadow Mapping + Khử Răng Cưa Bóng PCF`), Kết Xuất Trì Hoãn `Deferred Shading (G-Buffer)` Cho Trăm Nguồn Sáng & Hậu Kỳ `HDR Tone-Mapping (ACES) + Bloom`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 4 (Bài Học Khai Sáng Nhất Ngành Đồ Họa — Tự Viết Bộ Kết Xuất 3D Hoàn Toàn Bằng C++ Không Dùng Thư Viện GPU (`Software Triangle Rasterizer`: Cắt Cảnh, Tọa Độ Trọng Tâm `Barycentric`, Sửa Méo Phối Cảnh & Đệm Chiều Sâu `Z-Buffer`)!): Khi tự viết 300 dòng code xuất ra ảnh `.ppm/.png` mô hình 3D có ánh sáng và che khuất, GPU không còn; Day 5 (Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`)): Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ; Day 6 (Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`!): Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trô; Day 7 (Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)!): Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Bước Lên Đồ Họa & Tính Toán Tường Minh `Vulkan C++ (vulkan.hpp)`: `Queue Families`, `Swapchain`, Ghi Lệnh Đa Luồng `Command Buffers`, Hàng Rào Bộ Nhớ GPU & Compute Shaders! (Chạy tính toán đại số/hạt vật lý trực tiếp trên hàng nghìn nhân GPU qua `Vulkan Compute Shader` không cần cài CUDA độc q)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Đường ống khung hình `HDR Framebuffer` tích hợp bóng đổ mềm `PCF` và `ACES Tone-Mapping` `hdr_shadow_pipeline/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Đường ống khung hình `HDR Framebuffer` tích hợp bóng đổ mềm `PCF` và `ACES Tone-Mapping` `hdr_shadow_pipeline/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Đổ Bóng Động (`Shadow Mapping + Khử Răng Cưa Bóng PCF`), Kết Xuất Trì Hoãn `Deferred Shading (G-Buffer)` Cho Trăm Nguồn Sáng & Hậu Kỳ `HDR Tone-Mapping (ACES) + Bloom`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Đường ống khung hình `HDR Framebuffer` tích hợp bóng đổ mềm `PCF` và `ACES Tone-Mapping` `hdr_shadow_pipeline/`
- Sản phẩm đầu ra tự kiểm chứng: Đường ống khung hình `HDR Framebuffer` tích hợp bóng đổ mềm `PCF` và `ACES Tone-Mapping` `hdr_shadow_pipeline/`

**Tags:** #cpp5_graphics_game_qt6 #day8 #pcf_shadow_mapping #deferred_gbuffer_hdr_aces

---

## Day 9 — Bước Lên Đồ Họa & Tính Toán Tường Minh `Vulkan C++ (vulkan.hpp)`: `Queue Families`, `Swapchain`, Ghi Lệnh Đa Luồng `Command Buffers`, Hàng Rào Bộ Nhớ GPU & Compute Shaders!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chạy tính toán đại số/hạt vật lý trực tiếp trên hàng nghìn nhân GPU qua `Vulkan Compute Shader` không cần cài CUDA độc quyền
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 5 (Kiến Trúc Đường Ống Đồ Họa Khả Trình Trên GPU (`Vertex Buffer VBO`, `Index Buffer EBO`, `Uniform Buffer UBO` & Ngôn Ngữ `GLSL / SPIR-V Vertex & Fragment Shaders`)): Đẩy hàng triệu tam giác lên VRAM một lần duy nhất thay vì chế độ tức thời cổ lỗ sỹ; Day 6 (Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`!): Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trô; Day 7 (Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)!): Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng; Day 8 (Kỹ Thuật Đổ Bóng Động (`Shadow Mapping + Khử Răng Cưa Bóng PCF`), Kết Xuất Trì Hoãn `Deferred Shading (G-Buffer)` Cho Trăm Nguồn Sáng & Hậu Kỳ `HDR Tone-Mapping (ACES) + Bloom`!): Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Gỡ Bẫy Hiệu Năng Đồ Họa: Nghẽn CPU Do Gọi 20.000 `Draw Calls` Lẻ Tẻ (Thay Bằng `GPU Instancing / MultiDrawIndirect`), Cắt Loại Ngoài Khung Nhìn `Frustum Culling` & Bắt Lỗi Bằng `RenderDoc`! (Nâng tốc độ vẽ rừng cây 100.000 vật thể từ 6 FPS vọt lên 180 FPS mượt mà!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Chương trình xử lý ảnh và mô phỏng triệu hạt song song bằng `Vulkan Compute` `vulkan_compute_particles/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Chương trình xử lý ảnh và mô phỏng triệu hạt song song bằng `Vulkan Compute` `vulkan_compute_particles/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chạy tính toán đại số/hạt vật lý trực tiếp trên hàng nghìn nhân GPU qua `Vulkan Compute Shader`
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bước Lên Đồ Họa & Tính Toán Tường Minh `Vulkan C++ (vulkan.hpp)`: `Queue Families`, `Swapchain`, Ghi Lệnh Đa Luồng `Command Buffers`, Hàng Rào Bộ Nhớ GPU & Compute Shaders!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy tính toán đại số/hạt vật lý trực tiếp trên hàng nghìn nhân GPU qua `Vulkan Compute Shader` không cần cài CUDA độc quyền
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Chương trình xử lý ảnh và mô phỏng triệu hạt song song bằng `Vulkan Compute` `vulkan_compute_particles/`
- Sản phẩm đầu ra tự kiểm chứng: Chương trình xử lý ảnh và mô phỏng triệu hạt song song bằng `Vulkan Compute` `vulkan_compute_particles/`

**Tags:** #cpp5_graphics_game_qt6 #day9 #vulkan_hpp_cmdbuffers #gpu_compute_shader_cpp

---

## Day 10 — Gỡ Bẫy Hiệu Năng Đồ Họa: Nghẽn CPU Do Gọi 20.000 `Draw Calls` Lẻ Tẻ (Thay Bằng `GPU Instancing / MultiDrawIndirect`), Cắt Loại Ngoài Khung Nhìn `Frustum Culling` & Bắt Lỗi Bằng `RenderDoc`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nâng tốc độ vẽ rừng cây 100.000 vật thể từ 6 FPS vọt lên 180 FPS mượt mà!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 6 (Lấy Mẫu Kết Cấu Bề Mặt (`Textures`, Khử Răng Cưa Nhấp Nháy Xa Gần Bằng `Mipmaps + Anisotropic Filtering`, Không Gian Màu Tuyến Tính `sRGB -> Linear`) & Đánh Lừa Chi Tiết Lồi Lõm Bằng `Tangent-Space Normal Mapping`!): Quên giải mã `sRGB` về tuyến tính trước khi tính ánh sáng là nguyên nhân số 1 làm đồ họa tự viết trô; Day 7 (Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)!): Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng; Day 8 (Kỹ Thuật Đổ Bóng Động (`Shadow Mapping + Khử Răng Cưa Bóng PCF`), Kết Xuất Trì Hoãn `Deferred Shading (G-Buffer)` Cho Trăm Nguồn Sáng & Hậu Kỳ `HDR Tone-Mapping (ACES) + Bloom`!): Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA; Day 9 (Bước Lên Đồ Họa & Tính Toán Tường Minh `Vulkan C++ (vulkan.hpp)`: `Queue Families`, `Swapchain`, Ghi Lệnh Đa Luồng `Command Buffers`, Hàng Rào Bộ Nhớ GPU & Compute Shaders!): Chạy tính toán đại số/hạt vật lý trực tiếp trên hàng nghìn nhân GPU qua `Vulkan Compute Shader` khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Ôn Tập Nửa Đầu Chương 1: Kết Nối Toán `Mat4/Quaternion`, `Software Rasterizer`, Ánh Sáng Vật Lý `PBR`, Đổ Bóng `PCF` & Tối Ưu GPU Instancing (Nắm trọn vẹn cả lý thuyết toán học nền tảng lẫn đường ống phần cứng GPU thời gian thực)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phòng thực hành tối ưu hóa `Frustum Culling + GPU Instancing` `gpu_culling_instancing_lab.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phòng thực hành tối ưu hóa `Frustum Culling + GPU Instancing` `gpu_culling_instancing_lab.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nâng tốc độ vẽ rừng cây 100.000 vật thể từ 6 FPS vọt lên 180 FPS mượt mà!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Gỡ Bẫy Hiệu Năng Đồ Họa: Nghẽn CPU Do Gọi 20.000 `Draw Calls` Lẻ Tẻ (Thay Bằng `GPU Instancing / MultiDrawIndirect`), Cắt Loại Ngoài Khung Nhìn `Frustum Culling` & Bắt Lỗi Bằng `RenderDoc`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nâng tốc độ vẽ rừng cây 100.000 vật thể từ 6 FPS vọt lên 180 FPS mượt mà!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phòng thực hành tối ưu hóa `Frustum Culling + GPU Instancing` `gpu_culling_instancing_lab.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phòng thực hành tối ưu hóa `Frustum Culling + GPU Instancing` `gpu_culling_instancing_lab.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day10 #frustum_culling_instancing #renderdoc_frame_debugging

---

## Day 11 — Ôn Tập Nửa Đầu Chương 1: Kết Nối Toán `Mat4/Quaternion`, `Software Rasterizer`, Ánh Sáng Vật Lý `PBR`, Đổ Bóng `PCF` & Tối Ưu GPU Instancing
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Đại số tuyến tính 3D (Vec3/Vec4, Ma trận 4x4, Hệ tọa độ, Phép chiếu phối cảnh, Quaternion SLERP), Tự viết Software Rasterizer 3D trên CPU, Đường ống GPU GLSL/SPIR-V, Ánh sáng PBR & Shadow Mapping | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nắm trọn vẹn cả lý thuyết toán học nền tảng lẫn đường ống phần cứng GPU thời gian thực
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 7 (Chiếu Sáng Dựa Trên Vật Lý Đương Đại `PBR (Cook-Torrance Microfacet BRDF`: Phân Bố Vi Bề Mặt `GGX`, Che Khuất Hình Học `Smith` & Phản Xạ Góc Lướt `Fresnel Schlick`)!): Chỉ với 2 tham số trực quan `Metallic` và `Roughness`, vật liệu tự động tuân thủ bảo toàn năng lượng; Day 8 (Kỹ Thuật Đổ Bóng Động (`Shadow Mapping + Khử Răng Cưa Bóng PCF`), Kết Xuất Trì Hoãn `Deferred Shading (G-Buffer)` Cho Trăm Nguồn Sáng & Hậu Kỳ `HDR Tone-Mapping (ACES) + Bloom`!): Hiểu sự đánh đổi băng thông giữa `Forward+` và `Deferred Rendering` trong các tựa game AAA; Day 9 (Bước Lên Đồ Họa & Tính Toán Tường Minh `Vulkan C++ (vulkan.hpp)`: `Queue Families`, `Swapchain`, Ghi Lệnh Đa Luồng `Command Buffers`, Hàng Rào Bộ Nhớ GPU & Compute Shaders!): Chạy tính toán đại số/hạt vật lý trực tiếp trên hàng nghìn nhân GPU qua `Vulkan Compute Shader` khôn; Day 10 (Gỡ Bẫy Hiệu Năng Đồ Họa: Nghẽn CPU Do Gọi 20.000 `Draw Calls` Lẻ Tẻ (Thay Bằng `GPU Instancing / MultiDrawIndirect`), Cắt Loại Ngoài Khung Nhìn `Frustum Culling` & Bắt Lỗi Bằng `RenderDoc`!): Nâng tốc độ vẽ rừng cây 100.000 vật thể từ 6 FPS vọt lên 180 FPS mượt mà!
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng xem cảnh 3D đa vật thể có điều khiển camera và bật/tắt tầng debug G-Buffer `u01_mini_3d_renderer/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng xem cảnh 3D đa vật thể có điều khiển camera và bật/tắt tầng debug G-Buffer `u01_mini_3d_renderer/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nắm trọn vẹn cả lý thuyết toán học nền tảng lẫn đường ống phần cứng GPU thời gian thực
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Nửa Đầu Chương 1: Kết Nối Toán `Mat4/Quaternion`, `Software Rasterizer`, Ánh Sáng Vật Lý `PBR`, Đổ Bóng `PCF` & Tối Ưu GPU Instancing
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nắm trọn vẹn cả lý thuyết toán học nền tảng lẫn đường ống phần cứng GPU thời gian thực
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng xem cảnh 3D đa vật thể có điều khiển camera và bật/tắt tầng debug G-Buffer `u01_mini_3d_renderer/`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng xem cảnh 3D đa vật thể có điều khiển camera và bật/tắt tầng debug G-Buffer `u01_mini_3d_renderer/`

**Tags:** #cpp5_graphics_game_qt6 #day11 #review #quaternion_pbr_vulkan #frustum_instanced_draw

---

## Day 12 — Giải Phẫu Vòng Lặp Trò Chơi Chuẩn Công Nghiệp (`Fixed-Timestep Physics Accumulator + Alpha Interpolation Rendering`): Tại Sao Nhân `velocity * deltaTime` Biến Thiên Làm Xuyên Tường Khi Máy Giật Lag!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, còn hình ảnh nội suy mượt ở giữa!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng! (Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên biết ngay mục tiêu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung vòng lặp mô phỏng bước cố định có nội suy trạng thái hiển thị `fixed_timestep_loop.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung vòng lặp mô phỏng bước cố định có nội suy trạng thái hiển thị `fixed_timestep_loop.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giải Phẫu Vòng Lặp Trò Chơi Chuẩn Công Nghiệp (`Fixed-Timestep Physics Accumulator + Alpha Interpolation Rendering`): Tại Sao Nhân `velocity * deltaTime` Biến Thiên Làm Xuyên Tường Khi Máy Giật Lag!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, còn hình ảnh nội suy mượt ở giữa!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung vòng lặp mô phỏng bước cố định có nội suy trạng thái hiển thị `fixed_timestep_loop.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung vòng lặp mô phỏng bước cố định có nội suy trạng thái hiển thị `fixed_timestep_loop.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day12 #fixed_timestep_accumulator #state_alpha_interpolation

---

## Day 13 — Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên biết ngay mục tiêu đã hủy mà không bắn nhầm!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Giải Phẫu Vòng Lặp Trò Chơi Chuẩn Công Nghiệp (`Fixed-Timestep Physics Accumulator + Alpha Interpolation Rendering`): Tại Sao Nhân `velocity * deltaTime` Biến Thiên Làm Xuyên Tường Khi Máy Giật Lag!): Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, còn hì
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache! (Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng linh hoạt như xếp hình Lego!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kho quản lý tài nguyên bất đồng bộ dùng `GenerationalHandle<Asset>` 0 lỗi Use-After-Free `generational_slot_map.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kho quản lý tài nguyên bất đồng bộ dùng `GenerationalHandle<Asset>` 0 lỗi Use-After-Free `generational_slot_map.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệc
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên biết ngay mục tiêu đã hủy mà không bắn nhầm!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kho quản lý tài nguyên bất đồng bộ dùng `GenerationalHandle<Asset>` 0 lỗi Use-After-Free `generational_slot_map.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Kho quản lý tài nguyên bất đồng bộ dùng `GenerationalHandle<Asset>` 0 lỗi Use-After-Free `generational_slot_map.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day13 #generational_index_handle #slot_map_data_structure

---

## Day 14 — Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng linh hoạt như xếp hình Lego!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Giải Phẫu Vòng Lặp Trò Chơi Chuẩn Công Nghiệp (`Fixed-Timestep Physics Accumulator + Alpha Interpolation Rendering`): Tại Sao Nhân `velocity * deltaTime` Biến Thiên Làm Xuyên Tường Khi Máy Giật Lag!): Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, còn hì; Day 13 (Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng!): Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy! (Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳng duy nhất!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện nhân `SparseECS` hỗ trợ `registry.view<Transform, RigidBody, Mesh>()` siêu tốc `sparse_ecs_core.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện nhân `SparseECS` hỗ trợ `registry.view<Transform, RigidBody, Mesh>()` siêu tốc `sparse_ecs_core.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng lin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò
- Bài 2: ghép tính năng linh hoạt như xếp hình Lego!
- Sản phẩm đầu ra tự kiểm chứng: Thư viện nhân `SparseECS` hỗ trợ `registry.view<Transform, RigidBody, Mesh>()` siêu tốc `sparse_ecs_core.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day14 #sparse_set_ecs_engine #composition_ecs_views

---

## Day 15 — Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳng duy nhất!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Giải Phẫu Vòng Lặp Trò Chơi Chuẩn Công Nghiệp (`Fixed-Timestep Physics Accumulator + Alpha Interpolation Rendering`): Tại Sao Nhân `velocity * deltaTime` Biến Thiên Làm Xuyên Tường Khi Máy Giật Lag!): Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, còn hì; Day 13 (Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng!): Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên; Day 14 (Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache!): Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng linh hoạ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)! (Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đang bay)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống phân cấp biến đổi không gian phẳng trên `ECS` `flat_transform_hierarchy.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống phân cấp biến đổi không gian phẳng trên `ECS` `flat_transform_hierarchy.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳng duy nhất!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống phân cấp biến đổi không gian phẳng trên `ECS` `flat_transform_hierarchy.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống phân cấp biến đổi không gian phẳng trên `ECS` `flat_transform_hierarchy.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day15 #flat_scene_graph_topo #parent_child_world_matrix

---

## Day 16 — Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đang bay
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 12 (Giải Phẫu Vòng Lặp Trò Chơi Chuẩn Công Nghiệp (`Fixed-Timestep Physics Accumulator + Alpha Interpolation Rendering`): Tại Sao Nhân `velocity * deltaTime` Biến Thiên Làm Xuyên Tường Khi Máy Giật Lag!): Vật lý luôn bước đều đặn `dt = 1/120s` tất định bất kể màn hình người chơi là 60Hz hay 240Hz, còn hì; Day 13 (Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng!): Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên; Day 14 (Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache!): Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng linh hoạ; Day 15 (Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy!): Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Động Cơ Vật Lý (Phần 2 — Pha Hẹp `Narrowphase` & Giải Ràng Buộc): Định Lý Trục Tách `SAT / GJK` Tìm Độ Xuyên Thấu & Bộ Giải Xung Lượng Lặp Tuần Tự (`Sequential Impulse Solver` Có Đàn Hồi & Ma Sát)! (Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định luật bảo toàn động lượng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện `DynamicBVH` hỗ trợ kiểm tra giao cắt hộp `AABB` và bắn tia `Ray-Box` `dynamic_bvh_tree.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện `DynamicBVH` hỗ trợ kiểm tra giao cắt hộp `AABB` và bắn tia `Ray-Box` `dynamic_bvh_tree.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đang bay
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện `DynamicBVH` hỗ trợ kiểm tra giao cắt hộp `AABB` và bắn tia `Ray-Box` `dynamic_bvh_tree.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện `DynamicBVH` hỗ trợ kiểm tra giao cắt hộp `AABB` và bắn tia `Ray-Box` `dynamic_bvh_tree.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day16 #dynamic_aabb_bvh_tree #raycasting_spatial_query

---

## Day 17 — Động Cơ Vật Lý (Phần 2 — Pha Hẹp `Narrowphase` & Giải Ràng Buộc): Định Lý Trục Tách `SAT / GJK` Tìm Độ Xuyên Thấu & Bộ Giải Xung Lượng Lặp Tuần Tự (`Sequential Impulse Solver` Có Đàn Hồi & Ma Sát)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định luật bảo toàn động lượng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 13 (Tay Cầm Thế Hệ Chống Con Trỏ Treo `Generational Handle (Index 20-Bit + Generation 12-Bit)`! Giải Pháp Tuyệt Hảo Thay Thế Con Trỏ Khi Thực Thể/Tài Nguyên Bị Hủy Rồi Tái Sử Dụng Ô Mảng!): Nếu viên đạn ở ô số 5 đã nổ và ô số 5 được cấp cho quái vật mới, tay cầm cũ có `generation` lệch nên; Day 14 (Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache!): Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng linh hoạ; Day 15 (Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy!): Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳ; Day 16 (Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)!): Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 18: Hệ Thống Đánh Ánh Xạ Đầu Vào Trừu Tượng (`Input Action Mapping`), Kênh Sự Kiện Kiểu Tĩnh Đệm Kép (`Double-Buffered Event Bus`) & Nguyên Lý Nhúng Ngôn Ngữ Kịch Bản Nhẹ (`Lua / ChaiScript C API`) (Cho phép nhà thiết kế chỉnh sửa hành vi màn chơi nóng mà không cần biên dịch lại nhân C++)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Động cơ vật lý thân rắn tự viết `RigidBodySolver` chạy trên `ECS` `impulse_physics_solver.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Động cơ vật lý thân rắn tự viết `RigidBodySolver` chạy trên `ECS` `impulse_physics_solver.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Động Cơ Vật Lý (Phần 2 — Pha Hẹp `Narrowphase` & Giải Ràng Buộc): Định Lý Trục Tách `SAT / GJK` Tìm Độ Xuyên Thấu & Bộ Giải Xung Lượng Lặp Tuần Tự (`Sequential Impulse Solver` Có Đàn Hồi & Ma Sát)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định luật bảo toàn động lượng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Động cơ vật lý thân rắn tự viết `RigidBodySolver` chạy trên `ECS` `impulse_physics_solver.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Động cơ vật lý thân rắn tự viết `RigidBodySolver` chạy trên `ECS` `impulse_physics_solver.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day17 #sequential_impulse_solver #sat_manifold_contact

---

## Day 18 — Hệ Thống Đánh Ánh Xạ Đầu Vào Trừu Tượng (`Input Action Mapping`), Kênh Sự Kiện Kiểu Tĩnh Đệm Kép (`Double-Buffered Event Bus`) & Nguyên Lý Nhúng Ngôn Ngữ Kịch Bản Nhẹ (`Lua / ChaiScript C API`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép nhà thiết kế chỉnh sửa hành vi màn chơi nóng mà không cần biên dịch lại nhân C++
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 14 (Tự Xây Dựng Trái Tim Game Engine Hiện Đại — Nhân `ECS (Entity-Component-System)` Dựa Trên `Sparse Set` (Kiểu `EnTT`): Thêm/Xóa Thành Phần `O(1)` & Duyệt Đa Thành Phần Tuyến Tính Trên L1 Cache!): Chấm dứt cây kế thừa `Actor -> Pawn -> Vehicle -> FlyingTank` rối như tơ vò; ghép tính năng linh hoạ; Day 15 (Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy!): Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳ; Day 16 (Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)!): Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đa; Day 17 (Động Cơ Vật Lý (Phần 2 — Pha Hẹp `Narrowphase` & Giải Ràng Buộc): Định Lý Trục Tách `SAT / GJK` Tìm Độ Xuyên Thấu & Bộ Giải Xung Lượng Lặp Tuần Tự (`Sequential Impulse Solver` Có Đàn Hồi & Ma Sát)!): Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định luật b
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Làm Chủ Đặc Thù `C++` Trong `Unreal Engine 5`: Hệ Thống Đối Tượng Phản Chiếu `UObject / USTRUCT`, Thu Gom Rác Qua `UPROPERTY()` (Quên Ghi UPROPERTY Là Con Trỏ Bị Xóa Ngầm!), GameInstanceSubsystems & GAS! (Hiểu rõ ranh giới vàng giữa C++ hiệu năng cao (Mạng, Vật lý, GAS Core) và `Blueprints` (UI, Hiệu ứng chuyển cảnh))
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống sự kiện không đệ quy vòng lặp và cầu nối hàm C++ sang máy ảo kịch bản `ecs_event_script_bus.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống sự kiện không đệ quy vòng lặp và cầu nối hàm C++ sang máy ảo kịch bản `ecs_event_script_bus.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép nhà thiết kế chỉnh sửa hành vi màn chơi nóng mà không cần biên dịch lại nhân C++
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Đánh Ánh Xạ Đầu Vào Trừu Tượng (`Input Action Mapping`), Kênh Sự Kiện Kiểu Tĩnh Đệm Kép (`Double-Buffered Event Bus`) & Nguyên Lý Nhúng Ngôn Ngữ Kịch Bản Nhẹ (`Lua / ChaiScript C API`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép nhà thiết kế chỉnh sửa hành vi màn chơi nóng mà không cần biên dịch lại nhân C++
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống sự kiện không đệ quy vòng lặp và cầu nối hàm C++ sang máy ảo kịch bản `ecs_event_script_bus.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống sự kiện không đệ quy vòng lặp và cầu nối hàm C++ sang máy ảo kịch bản `ecs_event_script_bus.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day18 #double_buffered_events #embedded_scripting_binding

---

## Day 19 — Làm Chủ Đặc Thù `C++` Trong `Unreal Engine 5`: Hệ Thống Đối Tượng Phản Chiếu `UObject / USTRUCT`, Thu Gom Rác Qua `UPROPERTY()` (Quên Ghi UPROPERTY Là Con Trỏ Bị Xóa Ngầm!), GameInstanceSubsystems & GAS!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu rõ ranh giới vàng giữa C++ hiệu năng cao (Mạng, Vật lý, GAS Core) và `Blueprints` (UI, Hiệu ứng chuyển cảnh)
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 15 (Cây Phân Cấp Không Gian Cha–Con (`Transform Hierarchy`: Cánh Tay Gắn Theo Vai, Bánh Xe Gắn Theo Khung Xe) Lưu Phẳng Theo Thứ Tự Topo Để Cập Nhật Ma Trận Thế Giới Không Đệ Quy!): Sắp xếp mảng cha đứng trước con giúp nhân ma trận toàn bộ 50.000 khớp xương trong một vòng `for` phẳ; Day 16 (Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)!): Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đa; Day 17 (Động Cơ Vật Lý (Phần 2 — Pha Hẹp `Narrowphase` & Giải Ràng Buộc): Định Lý Trục Tách `SAT / GJK` Tìm Độ Xuyên Thấu & Bộ Giải Xung Lượng Lặp Tuần Tự (`Sequential Impulse Solver` Có Đàn Hồi & Ma Sát)!): Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định luật b; Day 18 (Hệ Thống Đánh Ánh Xạ Đầu Vào Trừu Tượng (`Input Action Mapping`), Kênh Sự Kiện Kiểu Tĩnh Đệm Kép (`Double-Buffered Event Bus`) & Nguyên Lý Nhúng Ngôn Ngữ Kịch Bản Nhẹ (`Lua / ChaiScript C API`)): Cho phép nhà thiết kế chỉnh sửa hành vi màn chơi nóng mà không cần biên dịch lại nhân C++
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Ôn Tập Toàn Chương 1: Hợp Nhất Kết Xuất `3D PBR/Instancing` + Nhân `SparseECS` + Cây `Dynamic BVH` + Động Cơ Vật Lý Xung Lượng Bước Cố Định (Chạy cảnh mô phỏng 5.000 khối vật lý va chạm trực tiếp ở tốc độ mượt mà ổn định)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ mẫu kiến trúc hệ thống thuộc tính & kỹ năng chuẩn `UE5 C++ Coding Standard` `ue5_cpp_patterns_ref/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ mẫu kiến trúc hệ thống thuộc tính & kỹ năng chuẩn `UE5 C++ Coding Standard` `ue5_cpp_patterns_ref/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu rõ ranh giới vàng giữa C++ hiệu năng cao (Mạng, Vật lý, GAS Core) và `Blueprints` (UI, Hiệ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Làm Chủ Đặc Thù `C++` Trong `Unreal Engine 5`: Hệ Thống Đối Tượng Phản Chiếu `UObject / USTRUCT`, Thu Gom Rác Qua `UPROPERTY()` (Quên Ghi UPROPERTY Là Con Trỏ Bị Xóa Ngầm!), GameInstanceSubsystems & GAS!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rõ ranh giới vàng giữa C++ hiệu năng cao (Mạng, Vật lý, GAS Core) và `Blueprints` (UI, Hiệu ứng chuyển cảnh)
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ mẫu kiến trúc hệ thống thuộc tính & kỹ năng chuẩn `UE5 C++ Coding Standard` `ue5_cpp_patterns_ref/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ mẫu kiến trúc hệ thống thuộc tính & kỹ năng chuẩn `UE5 C++ Coding Standard` `ue5_cpp_patterns_ref/`

**Tags:** #cpp5_graphics_game_qt6 #day19 #unreal_uobject_uproperty #ue5_gameplay_ability_cpp

---

## Day 20 — Ôn Tập Toàn Chương 1: Hợp Nhất Kết Xuất `3D PBR/Instancing` + Nhân `SparseECS` + Cây `Dynamic BVH` + Động Cơ Vật Lý Xung Lượng Bước Cố Định
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 1: Toán Không Gian 3D, Tự Viết `Software Rasterizer`, Đường Ống `GPU Shaders / PBR / Vulkan` & Lõi Game Engine `Sparse-Set ECS` + Vật Lý | Unit: Kiến trúc Game Engine ECS (Sparse-Set EnTT & Archetype), Quản lý tài nguyên Handle, Động cơ vật lý bước cố định (BVH, SAT/GJK, Impulse Solver, Raycast), Đồ thị cảnh & C++ trong Unreal Engine 5 | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chạy cảnh mô phỏng 5.000 khối vật lý va chạm trực tiếp ở tốc độ mượt mà ổn định
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 16 (Động Cơ Vật Lý (Phần 1 — Pha Rộng `Broadphase`): Cây Phân Hoạch Không Gian Động `Dynamic AABB BVH Tree` & Lưới Băm Không Gian `Spatial Hash Grid` Giảm Kiểm Tra Từ `O(N^2)` Xuống O(N)!): Truy vấn vùng nổ và bắn tia `Raycasting` chọn vật thể 3D trong vài micro-giây giữa 10.000 vật thể đa; Day 17 (Động Cơ Vật Lý (Phần 2 — Pha Hẹp `Narrowphase` & Giải Ràng Buộc): Định Lý Trục Tách `SAT / GJK` Tìm Độ Xuyên Thấu & Bộ Giải Xung Lượng Lặp Tuần Tự (`Sequential Impulse Solver` Có Đàn Hồi & Ma Sát)!): Chứng kiến hàng trăm khối hộp và hình cầu va đập, xếp chồng lên nhau vững chãi theo đúng định luật b; Day 18 (Hệ Thống Đánh Ánh Xạ Đầu Vào Trừu Tượng (`Input Action Mapping`), Kênh Sự Kiện Kiểu Tĩnh Đệm Kép (`Double-Buffered Event Bus`) & Nguyên Lý Nhúng Ngôn Ngữ Kịch Bản Nhẹ (`Lua / ChaiScript C API`)): Cho phép nhà thiết kế chỉnh sửa hành vi màn chơi nóng mà không cần biên dịch lại nhân C++; Day 19 (Làm Chủ Đặc Thù `C++` Trong `Unreal Engine 5`: Hệ Thống Đối Tượng Phản Chiếu `UObject / USTRUCT`, Thu Gom Rác Qua `UPROPERTY()` (Quên Ghi UPROPERTY Là Con Trỏ Bị Xóa Ngầm!), GameInstanceSubsystems & GAS!): Hiểu rõ ranh giới vàng giữa C++ hiệu năng cao (Mạng, Vật lý, GAS Core) và `Blueprints` (UI, Hiệu ứng
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung động cơ mô phỏng thời gian thực `ch01_ecs_physics_sandbox/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung động cơ mô phỏng thời gian thực `ch01_ecs_physics_sandbox/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chạy cảnh mô phỏng 5.000 khối vật lý va chạm trực tiếp ở tốc độ mượt mà ổn định
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Toàn Chương 1: Hợp Nhất Kết Xuất `3D PBR/Instancing` + Nhân `SparseECS` + Cây `Dynamic BVH` + Động Cơ Vật Lý Xung Lượng Bước Cố Định
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chạy cảnh mô phỏng 5.000 khối vật lý va chạm trực tiếp ở tốc độ mượt mà ổn định
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung động cơ mô phỏng thời gian thực `ch01_ecs_physics_sandbox/`
- Sản phẩm đầu ra tự kiểm chứng: Khung động cơ mô phỏng thời gian thực `ch01_ecs_physics_sandbox/`

**Tags:** #cpp5_graphics_game_qt6 #day20 #review #ecs_bvh_impulse_engine #fixed_step_3d_sandbox

---

# Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày)

## Day 21 — Kiến Trúc Lõi `Qt 6`: Cây Sở Hữu Bộ Nhớ Tự Động `QObject Parent–Child`, Bộ Biên Dịch Siêu Đối Tượng `MOC` & Kết Nối `Signals & Slots` Bằng Con Trỏ Hàm Kiểm Tra Kiểu Lúc Biên Dịch!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: concept (~60 phút · Độ khó 2/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`! (Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ trạng thái) vẽ mượt ở )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng trạm điều khiển đa bảng nối kết bằng `Qt 6 Typed Signals & Lambda Slots` `qt6_typed_signals_hub/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng trạm điều khiển đa bảng nối kết bằng `Qt 6 Typed Signals & Lambda Slots` `qt6_typed_signals_hub/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Lõi `Qt 6`: Cây Sở Hữu Bộ Nhớ Tự Động `QObject Parent–Child`, Bộ Biên Dịch Siêu Đối Tượng `MOC` & Kết Nối `Signals & Slots` Bằng Con Trỏ Hàm Kiểm Tra Kiểu Lúc Biên Dịch!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng trạm điều khiển đa bảng nối kết bằng `Qt 6 Typed Signals & Lambda Slots` `qt6_typed_signals_hub/`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng trạm điều khiển đa bảng nối kết bằng `Qt 6 Typed Signals & Lambda Slots` `qt6_typed_signals_hub/`

**Tags:** #cpp5_graphics_game_qt6 #day21 #qt6_compile_time_connect #qobject_parent_ownership

---

## Day 22 — Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ trạng thái) vẽ mượt ở 60Hz
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kiến Trúc Lõi `Qt 6`: Cây Sở Hữu Bộ Nhớ Tự Động `QObject Parent–Child`, Bộ Biên Dịch Siêu Đối Tượng `MOC` & Kết Nối `Signals & Slots` Bằng Con Trỏ Hàm Kiểm Tra Kiểu Lúc Biên Dịch!): Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình! (Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao diện suốt 30 giây!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ thư viện 4 Widget đo lường kỹ thuật vẽ tùy chỉnh bằng `QPainter` `qt6_custom_gauges/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ thư viện 4 Widget đo lường kỹ thuật vẽ tùy chỉnh bằng `QPainter` `qt6_custom_gauges/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ trạng thái) vẽ mượt ở 60Hz
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ thư viện 4 Widget đo lường kỹ thuật vẽ tùy chỉnh bằng `QPainter` `qt6_custom_gauges/`
- Sản phẩm đầu ra tự kiểm chứng: Bộ thư viện 4 Widget đo lường kỹ thuật vẽ tùy chỉnh bằng `QPainter` `qt6_custom_gauges/`

**Tags:** #cpp5_graphics_game_qt6 #day22 #qpainter_antialiased_ui #hidpi_dark_fusion_theme

---

## Day 23 — Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao diện suốt 30 giây!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kiến Trúc Lõi `Qt 6`: Cây Sở Hữu Bộ Nhớ Tự Động `QObject Parent–Child`, Bộ Biên Dịch Siêu Đối Tượng `MOC` & Kết Nối `Signals & Slots` Bằng Con Trỏ Hàm Kiểm Tra Kiểu Lúc Biên Dịch!): Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!; Day 22 (Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`!): Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ tr
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`! (Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên nghiệp)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình xem nhật ký giao dịch và gói tin 5 triệu dòng phản hồi tức thì `qt6_virtual_table_5m/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình xem nhật ký giao dịch và gói tin 5 triệu dòng phản hồi tức thì `qt6_virtual_table_5m/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao diện suốt 30 giây!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình xem nhật ký giao dịch và gói tin 5 triệu dòng phản hồi tức thì `qt6_virtual_table_5m/`
- Sản phẩm đầu ra tự kiểm chứng: Trình xem nhật ký giao dịch và gói tin 5 triệu dòng phản hồi tức thì `qt6_virtual_table_5m/`

**Tags:** #cpp5_graphics_game_qt6 #day23 #qabstracttablemodel_fast #virtualized_ui_rendering

---

## Day 24 — Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên nghiệp
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kiến Trúc Lõi `Qt 6`: Cây Sở Hữu Bộ Nhớ Tự Động `QObject Parent–Child`, Bộ Biên Dịch Siêu Đối Tượng `MOC` & Kết Nối `Signals & Slots` Bằng Con Trỏ Hàm Kiểm Tra Kiểu Lúc Biên Dịch!): Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!; Day 22 (Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`!): Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ tr; Day 23 (Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình!): Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 25: Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)! (Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cây phân cấp đối tượng có ô lọc tìm kiếm nhanh và chỉnh sửa trực tiếp `qt6_hierarchy_inspector/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cây phân cấp đối tượng có ô lọc tìm kiếm nhanh và chỉnh sửa trực tiếp `qt6_hierarchy_inspector/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên nghiệp
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cây phân cấp đối tượng có ô lọc tìm kiếm nhanh và chỉnh sửa trực tiếp `qt6_hierarchy_inspector/`
- Sản phẩm đầu ra tự kiểm chứng: Cây phân cấp đối tượng có ô lọc tìm kiếm nhanh và chỉnh sửa trực tiếp `qt6_hierarchy_inspector/`

**Tags:** #cpp5_graphics_game_qt6 #day24 #qabstractitemmodel_tree #qstyleditemdelegate_edit

---

## Day 25 — Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 21 (Kiến Trúc Lõi `Qt 6`: Cây Sở Hữu Bộ Nhớ Tự Động `QObject Parent–Child`, Bộ Biên Dịch Siêu Đối Tượng `MOC` & Kết Nối `Signals & Slots` Bằng Con Trỏ Hàm Kiểm Tra Kiểu Lúc Biên Dịch!): Xóa bỏ hoàn toàn macro chuỗi `SIGNAL()/SLOT()` cũ dễ gõ sai tên mà không báo lỗi biên dịch!; Day 22 (Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`!): Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ tr; Day 23 (Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình!): Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao ; Day 24 (Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`!): Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên n
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent (Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắm rõ `Thread Affinit)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình biên tập sơ đồ khối nối dây tính toán trực quan `qt6_visual_node_graph/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình biên tập sơ đồ khối nối dây tính toán trực quan `qt6_visual_node_graph/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự độn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình biên tập sơ đồ khối nối dây tính toán trực quan `qt6_visual_node_graph/`
- Sản phẩm đầu ra tự kiểm chứng: Trình biên tập sơ đồ khối nối dây tính toán trực quan `qt6_visual_node_graph/`

**Tags:** #cpp5_graphics_game_qt6 #day25 #qgraphicsscene_node_graph #bezier_wire_connection

---

## Day 26 — Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắm rõ `Thread Affinity`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 22 (Hệ Thống Dàn Trang Đáp Ứng Màn Hình Độ Phân Giải Cao `HiDPI Scaling`, Bảng Màu Chế Độ Tối (`Dark Theme QSS / Fusion`) & Tự Vẽ Đồng Hồ/Biểu Đồ Vector Mượt Khử Răng Cưa Với `QPainter`!): Tự chế tạo các Widget đo kiểm công nghiệp chuyên dụng (Đồng hồ áp suất, Thanh phổ âm thanh, Sơ đồ tr; Day 23 (Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình!): Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao ; Day 24 (Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`!): Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên n; Day 25 (Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)!): Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Giao Diện Khai Báo Tăng Tốc Phần Cứng GPU `Qt Quick / QML` Kết Nối Hai Chiều Với Hậu Phương `C++23` (`QML_ELEMENT`, `Q_PROPERTY BINDABLE` Mới Của Qt 6!): Tách Biệt Hoàn Toàn Giao Diện Mượt Và Lõi Hệ Thống! (Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ thủ công)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trạm xử lý tệp lớn đa luồng có thanh tiến độ mượt và nút Hủy tức thì `qt6_threaded_pipeline/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trạm xử lý tệp lớn đa luồng có thanh tiến độ mượt và nút Hủy tức thì `qt6_threaded_pipeline/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu khô
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắm rõ `Thread Affinity`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trạm xử lý tệp lớn đa luồng có thanh tiến độ mượt và nút Hủy tức thì `qt6_threaded_pipeline/`
- Sản phẩm đầu ra tự kiểm chứng: Trạm xử lý tệp lớn đa luồng có thanh tiến độ mượt và nút Hủy tức thì `qt6_threaded_pipeline/`

**Tags:** #cpp5_graphics_game_qt6 #day26 #qthread_movetothread_rule #queued_connection_safety

---

## Day 27 — Giao Diện Khai Báo Tăng Tốc Phần Cứng GPU `Qt Quick / QML` Kết Nối Hai Chiều Với Hậu Phương `C++23` (`QML_ELEMENT`, `Q_PROPERTY BINDABLE` Mới Của Qt 6!): Tách Biệt Hoàn Toàn Giao Diện Mượt Và Lõi Hệ Thống!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ thủ công
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 23 (Bí Quyết Hiển Thị `5 Triệu Dòng Dữ Liệu` Mở Trong `10 Mili-Giây` Không Đơ Giao Diện: Cài Đặt `QAbstractTableModel` Ảo Hóa Chỉ Đọc Các Ô Đang Nhìn Thấy Trên Màn Hình!): Sai lầm kinh điển nhất của người mới là nhồi 100.000 dòng vào `QTableWidget` làm đơ cứng luồng giao ; Day 24 (Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`!): Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên n; Day 25 (Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)!): Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa; Day 26 (Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent): Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Kiến Trúc Phần Mềm Studio Chuyên Nghiệp: Cửa Sổ Ghép Nối Linh Hoạt (`QDockWidget` Lưu Bố Cục `saveState/restoreGeometry`), Ngăn Xếp Hoàn Tác Vô Hạn `QUndoStack (Command Pattern)`, Phím Tắt & Đa Ngôn Ngữ `Qt Linguist`! (Mọi thao tác sửa thuộc tính, di chuyển, xóa vật thể đều bấm `Ctrl+Z / Ctrl+Y` mượt mà chính xác 100%)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng điều khiển buồng lái Robot hiện đại viết bằng `QML + C++ Backend` `qt6_qml_robot_dash/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng điều khiển buồng lái Robot hiện đại viết bằng `QML + C++ Backend` `qt6_qml_robot_dash/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Giao Diện Khai Báo Tăng Tốc Phần Cứng GPU `Qt Quick / QML` Kết Nối Hai Chiều Với Hậu Phương `C++23` (`QML_ELEMENT`, `Q_PROPERTY BINDABLE` Mới Của Qt 6!): Tách Biệt Hoàn Toàn Giao Diện Mượt Và Lõi Hệ Thống!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ thủ công
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng điều khiển buồng lái Robot hiện đại viết bằng `QML + C++ Backend` `qt6_qml_robot_dash/`
- Sản phẩm đầu ra tự kiểm chứng: Bảng điều khiển buồng lái Robot hiện đại viết bằng `QML + C++ Backend` `qt6_qml_robot_dash/`

**Tags:** #cpp5_graphics_game_qt6 #day27 #qt6_qml_element_bindable #gpu_scenegraph_ui_cpp

---

## Day 28 — Kiến Trúc Phần Mềm Studio Chuyên Nghiệp: Cửa Sổ Ghép Nối Linh Hoạt (`QDockWidget` Lưu Bố Cục `saveState/restoreGeometry`), Ngăn Xếp Hoàn Tác Vô Hạn `QUndoStack (Command Pattern)`, Phím Tắt & Đa Ngôn Ngữ `Qt Linguist`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mọi thao tác sửa thuộc tính, di chuyển, xóa vật thể đều bấm `Ctrl+Z / Ctrl+Y` mượt mà chính xác 100%
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 24 (Cây Phân Cấp `QAbstractItemModel` (Cho Cây Thư Mục / Cây Cảnh 3D `Scene Hierarchy`), Bộ Lọc Tìm Kiếm Tức Thời `QSortFilterProxyModel` & Ô Biên Tập Tùy Chỉnh `QStyledItemDelegate`!): Hiển thị thanh tiến độ, hộp chọn màu sắc và con trượt số thực ngay bên trong ô bảng dữ liệu chuyên n; Day 25 (Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)!): Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa; Day 26 (Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent): Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắ; Day 27 (Giao Diện Khai Báo Tăng Tốc Phần Cứng GPU `Qt Quick / QML` Kết Nối Hai Chiều Với Hậu Phương `C++23` (`QML_ELEMENT`, `Q_PROPERTY BINDABLE` Mới Của Qt 6!): Tách Biệt Hoàn Toàn Giao Diện Mượt Và Lõi Hệ Thống!): Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ thủ c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 29: Phòng Khám Lỗi `Qt 6 C++`: Sập Chương Trình Do Lambda Slot Bắt `[this]` Của Đối Tượng Không Kế Thừa `QObject` Đã Bị Hủy (Quên Truyền Đối Tượng Ngữ Cảnh Thứ 3 Trong `connect`!) & Rò Rỉ Hộp Thoại WA_DeleteOnClose! (Chỉ thiếu tham số ngữ cảnh thứ 3 trong `connect(btn, &QPushButton::clicked, contextObj, [&]{...})` là ứng dụng sập ngẫu )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung sườn phần mềm Studio đa bảng ghép nối tích hợp `QUndoStack` `qt6_dockable_studio_shell/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung sườn phần mềm Studio đa bảng ghép nối tích hợp `QUndoStack` `qt6_dockable_studio_shell/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mọi thao tác sửa thuộc tính, di chuyển, xóa vật thể đều bấm `Ctrl+Z / Ctrl+Y` mượt mà chính xác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiến Trúc Phần Mềm Studio Chuyên Nghiệp: Cửa Sổ Ghép Nối Linh Hoạt (`QDockWidget` Lưu Bố Cục `saveState/restoreGeometry`), Ngăn Xếp Hoàn Tác Vô Hạn `QUndoStack (Command Pattern)`, Phím Tắt & Đa Ngôn Ngữ `Qt Linguist`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mọi thao tác sửa thuộc tính, di chuyển, xóa vật thể đều bấm `Ctrl+Z / Ctrl+Y` mượt mà chính xác 100%
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung sườn phần mềm Studio đa bảng ghép nối tích hợp `QUndoStack` `qt6_dockable_studio_shell/`
- Sản phẩm đầu ra tự kiểm chứng: Khung sườn phần mềm Studio đa bảng ghép nối tích hợp `QUndoStack` `qt6_dockable_studio_shell/`

**Tags:** #cpp5_graphics_game_qt6 #day28 #qundostack_command_pattern #qdockwidget_workspace

---

## Day 29 — Phòng Khám Lỗi `Qt 6 C++`: Sập Chương Trình Do Lambda Slot Bắt `[this]` Của Đối Tượng Không Kế Thừa `QObject` Đã Bị Hủy (Quên Truyền Đối Tượng Ngữ Cảnh Thứ 3 Trong `connect`!) & Rò Rỉ Hộp Thoại WA_DeleteOnClose!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉ thiếu tham số ngữ cảnh thứ 3 trong `connect(btn, &QPushButton::clicked, contextObj, [&]{...})` là ứng dụng sập ngẫu nhiên khi đóng tab!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 25 (Khung Vẽ Cảnh 2D Tương Tác Hàng Chục Nghìn Phần Tử `QGraphicsView / QGraphicsScene`: Kéo Thả, Phóng To Thu Nhỏ Theo Con Trỏ Chuột & Xây Dựng Trình Biên Tập Sơ Đồ Khối Dây Nối (`Visual Node Graph Editor`)!): Nền tảng giao diện của các phần mềm thiết kế mạch điện, luồng xử lý ảnh, Shader Graph và tự động hóa; Day 26 (Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent): Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắ; Day 27 (Giao Diện Khai Báo Tăng Tốc Phần Cứng GPU `Qt Quick / QML` Kết Nối Hai Chiều Với Hậu Phương `C++23` (`QML_ELEMENT`, `Q_PROPERTY BINDABLE` Mới Của Qt 6!): Tách Biệt Hoàn Toàn Giao Diện Mượt Và Lõi Hệ Thống!): Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ thủ c; Day 28 (Kiến Trúc Phần Mềm Studio Chuyên Nghiệp: Cửa Sổ Ghép Nối Linh Hoạt (`QDockWidget` Lưu Bố Cục `saveState/restoreGeometry`), Ngăn Xếp Hoàn Tác Vô Hạn `QUndoStack (Command Pattern)`, Phím Tắt & Đa Ngôn Ngữ `Qt Linguist`!): Mọi thao tác sửa thuộc tính, di chuyển, xóa vật thể đều bấm `Ctrl+Z / Ctrl+Y` mượt mà chính xác 100%
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Ôn Tập Đầu Chương 2: Kiểm Tra Kiến Trúc `Model/View` Ảo Hóa, `QGraphicsScene`, Đa Luồng `moveToThread` & Hoàn Tác `QUndoStack` (Đảm bảo ứng dụng Desktop giữ tốc độ phản hồi dưới 16ms trên mọi thao tác chuột và bàn phím)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm chứng và sửa 8 lỗi vòng đời tín hiệu và bộ nhớ kinh điển trong Qt 6 `qt6_lifetime_clinic.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm chứng và sửa 8 lỗi vòng đời tín hiệu và bộ nhớ kinh điển trong Qt 6 `qt6_lifetime_clinic.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉ thiếu tham số ngữ cảnh thứ 3 trong `connect(btn, &QPushButton::clicked, contextObj, [&]{...
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Lỗi `Qt 6 C++`: Sập Chương Trình Do Lambda Slot Bắt `[this]` Của Đối Tượng Không Kế Thừa `QObject` Đã Bị Hủy (Quên Truyền Đối Tượng Ngữ Cảnh Thứ 3 Trong `connect`!) & Rò Rỉ Hộp Thoại WA_DeleteOnClose!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉ thiếu tham số ngữ cảnh thứ 3 trong `connect(btn, &QPushButton::clicked, contextObj, [&]{...})` là ứng dụng sập ngẫu nhiên khi đóng tab!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm chứng và sửa 8 lỗi vòng đời tín hiệu và bộ nhớ kinh điển trong Qt 6 `qt6_lifetime_clinic.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm chứng và sửa 8 lỗi vòng đời tín hiệu và bộ nhớ kinh điển trong Qt 6 `qt6_lifetime_clinic.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day29 #qt_connect_context_object #qobject_dangling_lambda

---

## Day 30 — Ôn Tập Đầu Chương 2: Kiểm Tra Kiến Trúc `Model/View` Ảo Hóa, `QGraphicsScene`, Đa Luồng `moveToThread` & Hoàn Tác `QUndoStack`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Kiến trúc QObject Parent-Child & MOC, Typed Signals/Slots, Layout & Custom Painting QPainter, QAbstractItemModel / ProxyModel hiển thị 1 triệu dòng 0-lag, QGraphicsView Node Editor, Đa luồng QThread & Qt Quick QML | Loại bài: review (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo ứng dụng Desktop giữ tốc độ phản hồi dưới 16ms trên mọi thao tác chuột và bàn phím
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 26 (Luật Sắt Đa Luồng Trong `Qt 6`: Cấm Tuyệt Đối Chạm `QWidget` Từ Luồng Phụ! Mẫu Chuẩn `Worker QObject::moveToThread(QThread)` + Truyền Thông Điệp Qua `Qt::QueuedConnection` & QtConcurrent): Hiểu vì sao kế thừa `QThread` rồi viết slot bên trong lại dễ chạy nhầm trên luồng chính nếu không nắ; Day 27 (Giao Diện Khai Báo Tăng Tốc Phần Cứng GPU `Qt Quick / QML` Kết Nối Hai Chiều Với Hậu Phương `C++23` (`QML_ELEMENT`, `Q_PROPERTY BINDABLE` Mới Của Qt 6!): Tách Biệt Hoàn Toàn Giao Diện Mượt Và Lõi Hệ Thống!): Cập nhật biến C++ tự động làm tươi giao diện QML trên đồ thị cảnh GPU mà không viết mã đồng bộ thủ c; Day 28 (Kiến Trúc Phần Mềm Studio Chuyên Nghiệp: Cửa Sổ Ghép Nối Linh Hoạt (`QDockWidget` Lưu Bố Cục `saveState/restoreGeometry`), Ngăn Xếp Hoàn Tác Vô Hạn `QUndoStack (Command Pattern)`, Phím Tắt & Đa Ngôn Ngữ `Qt Linguist`!): Mọi thao tác sửa thuộc tính, di chuyển, xóa vật thể đều bấm `Ctrl+Z / Ctrl+Y` mượt mà chính xác 100%; Day 29 (Phòng Khám Lỗi `Qt 6 C++`: Sập Chương Trình Do Lambda Slot Bắt `[this]` Của Đối Tượng Không Kế Thừa `QObject` Đã Bị Hủy (Quên Truyền Đối Tượng Ngữ Cảnh Thứ 3 Trong `connect`!) & Rò Rỉ Hộp Thoại WA_DeleteOnClose!): Chỉ thiếu tham số ngữ cảnh thứ 3 trong `connect(btn, &QPushButton::clicked, contextObj, [&]{...})` l
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ứng dụng giám sát và biên tập cấu hình công nghiệp đa luồng `u03_qt6_industrial_bench/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ứng dụng giám sát và biên tập cấu hình công nghiệp đa luồng `u03_qt6_industrial_bench/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo ứng dụng Desktop giữ tốc độ phản hồi dưới 16ms trên mọi thao tác chuột và bàn phím
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Đầu Chương 2: Kiểm Tra Kiến Trúc `Model/View` Ảo Hóa, `QGraphicsScene`, Đa Luồng `moveToThread` & Hoàn Tác `QUndoStack`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo ứng dụng Desktop giữ tốc độ phản hồi dưới 16ms trên mọi thao tác chuột và bàn phím
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ứng dụng giám sát và biên tập cấu hình công nghiệp đa luồng `u03_qt6_industrial_bench/`
- Sản phẩm đầu ra tự kiểm chứng: Ứng dụng giám sát và biên tập cấu hình công nghiệp đa luồng `u03_qt6_industrial_bench/`

**Tags:** #cpp5_graphics_game_qt6 #day30 #review #qt6_modelview_qthread #qundostack_node_editor

---

## Day 31 — Nhúng Khung Nhìn Đồ Họa `3D Hardware Viewport` (`QOpenGLWidget / QVulkanWindow`) Vào Giữa Các Bảng Công Cụ Ghép Nối Của `Qt 6 Studio`: Quản Lý Ngữ Cảnh GPU & Đổi Kích Thước Mượt!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung trung tâm
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`! (Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và nạp thông số lên bả)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung nhìn 3D tương tác chuột xoay/phóng mượt nằm trong cửa sổ chính Qt 6 `qt6_3d_viewport_host/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung nhìn 3D tương tác chuột xoay/phóng mượt nằm trong cửa sổ chính Qt 6 `qt6_3d_viewport_host/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nhúng Khung Nhìn Đồ Họa `3D Hardware Viewport` (`QOpenGLWidget / QVulkanWindow`) Vào Giữa Các Bảng Công Cụ Ghép Nối Của `Qt 6 Studio`: Quản Lý Ngữ Cảnh GPU & Đổi Kích Thước Mượt!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung trung tâm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung nhìn 3D tương tác chuột xoay/phóng mượt nằm trong cửa sổ chính Qt 6 `qt6_3d_viewport_host/`
- Sản phẩm đầu ra tự kiểm chứng: Khung nhìn 3D tương tác chuột xoay/phóng mượt nằm trong cửa sổ chính Qt 6 `qt6_3d_viewport_host/`

**Tags:** #cpp5_graphics_game_qt6 #day31 #qopenglwidget_vulkan_host #viewport_camera_controls

---

## Day 32 — Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và nạp thông số lên bảng bên phải!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Nhúng Khung Nhìn Đồ Họa `3D Hardware Viewport` (`QOpenGLWidget / QVulkanWindow`) Vào Giữa Các Bảng Công Cụ Ghép Nối Của `Qt 6 Studio`: Quản Lý Ngữ Cảnh GPU & Đổi Kích Thước Mượt!): Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung trun
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 33: Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)! (Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc Z trong không gian )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun bắn tia chọn vật thể 3D chính xác kết hợp viền sáng `Stencil/Shader Outline` `viewport_ray_picker.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun bắn tia chọn vật thể 3D chính xác kết hợp viền sáng `Stencil/Shader Outline` `viewport_ray_picker.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và nạp thông số lên bảng bên phải!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun bắn tia chọn vật thể 3D chính xác kết hợp viền sáng `Stencil/Shader Outline` `viewport_ray_picker.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun bắn tia chọn vật thể 3D chính xác kết hợp viền sáng `Stencil/Shader Outline` `viewport_ray_picker.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day32 #screen_to_world_unproject #3d_object_selection_outline

---

## Day 33 — Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc Z trong không gian 3D
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Nhúng Khung Nhìn Đồ Họa `3D Hardware Viewport` (`QOpenGLWidget / QVulkanWindow`) Vào Giữa Các Bảng Công Cụ Ghép Nối Của `Qt 6 Studio`: Quản Lý Ngữ Cảnh GPU & Đổi Kích Thước Mượt!): Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung trun; Day 32 (Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`!): Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh! (Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu và nối thẳng với `QU)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ điều khiển `3D Gizmo` dịch chuyển, xoay và co giãn có bắt dính bước lưới `transform_gizmo_3d.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ điều khiển `3D Gizmo` dịch chuyển, xoay và co giãn có bắt dính bước lưới `transform_gizmo_3d.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc Z trong không gian 3D
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ điều khiển `3D Gizmo` dịch chuyển, xoay và co giãn có bắt dính bước lưới `transform_gizmo_3d.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ điều khiển `3D Gizmo` dịch chuyển, xoay và co giãn có bắt dính bước lưới `transform_gizmo_3d.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day33 #interactive_3d_gizmos #axis_plane_drag_math

---

## Day 34 — Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu và nối thẳng với `QUndoStack`!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Nhúng Khung Nhìn Đồ Họa `3D Hardware Viewport` (`QOpenGLWidget / QVulkanWindow`) Vào Giữa Các Bảng Công Cụ Ghép Nối Của `Qt 6 Studio`: Quản Lý Ngữ Cảnh GPU & Đổi Kích Thước Mượt!): Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung trun; Day 32 (Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`!): Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và; Day 33 (Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)!): Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)! (Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữa thực thể phải gắn )
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Hệ thống phản chiếu thành phần nhẹ tự sinh giao diện `Property Grid` có hoàn tác `ecs_property_inspector.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Hệ thống phản chiếu thành phần nhẹ tự sinh giao diện `Property Grid` có hoàn tác `ecs_property_inspector.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu và nối thẳng với `QUndoStack`!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Hệ thống phản chiếu thành phần nhẹ tự sinh giao diện `Property Grid` có hoàn tác `ecs_property_inspector.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Hệ thống phản chiếu thành phần nhẹ tự sinh giao diện `Property Grid` có hoàn tác `ecs_property_inspector.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day34 #component_property_grid #auto_generated_editor_ui

---

## Day 35 — Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữa thực thể phải gắn bằng `UUID 64-bit` bền vững!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 31 (Nhúng Khung Nhìn Đồ Họa `3D Hardware Viewport` (`QOpenGLWidget / QVulkanWindow`) Vào Giữa Các Bảng Công Cụ Ghép Nối Của `Qt 6 Studio`: Quản Lý Ngữ Cảnh GPU & Đổi Kích Thước Mượt!): Kết hợp thanh thực đơn, cây phân cấp của Qt bên ngoài với thế giới 3D 120 FPS chạy ngay ở khung trun; Day 32 (Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`!): Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và; Day 33 (Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)!): Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc; Day 34 (Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh!): Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`! (Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị trí thiết kế ban đầu)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ lưu/nạp cảnh `ECS` có định danh `UUID` và hỗ trợ di trú lược đồ phiên bản cũ `scene_uuid_serializer.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ lưu/nạp cảnh `ECS` có định danh `UUID` và hỗ trợ di trú lược đồ phiên bản cũ `scene_uuid_serializer.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu ché
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữa thực thể phải gắn bằng `UUID 64-bit` bền vững!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ lưu/nạp cảnh `ECS` có định danh `UUID` và hỗ trợ di trú lược đồ phiên bản cũ `scene_uuid_serializer.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ lưu/nạp cảnh `ECS` có định danh `UUID` và hỗ trợ di trú lược đồ phiên bản cũ `scene_uuid_serializer.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day35 #ecs_uuid_serialization #schema_version_migration

---

## Day 36 — Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị trí thiết kế ban đầu
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 32 (Toán Học Phép Chiếu Ngược `Unproject (Tọa Độ Chuột 2D Màn Hình → Tia 3D Trong Không Gian Thế Giới)` & Chọn Chính Xác Vật Thể Dưới Con Trỏ Chuột Qua Cây `BVH`!): Nhấp chuột vào bất kỳ mô hình nào trong cảnh 3D lập tức làm sáng đường viền (`Outline Highlight`) và; Day 33 (Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)!): Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc; Day 34 (Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh!): Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu ; Day 35 (Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)!): Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)! (Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp vẽ trong 0.5ms mà kh)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ chế nhân bản nhanh thế giới `ECS` phục vụ chế độ `Play / Pause / Step-Frame / Stop` `pie_world_cloner.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ chế nhân bản nhanh thế giới `ECS` phục vụ chế độ `Play / Pause / Step-Frame / Stop` `pie_world_cloner.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đún
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị trí thiết kế ban đầu
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ chế nhân bản nhanh thế giới `ECS` phục vụ chế độ `Play / Pause / Step-Frame / Stop` `pie_world_cloner.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Cơ chế nhân bản nhanh thế giới `ECS` phục vụ chế độ `Play / Pause / Step-Frame / Stop` `pie_world_cloner.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day36 #play_in_editor_snapshot #single_frame_step_debug

---

## Day 37 — Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp vẽ trong 0.5ms mà không mất một gai nhọn bất thường nào!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 33 (Chế Tạo Bộ Tay Cầm Thao Tác Trực Quan 3 Trục `3D Transform Gizmos` (Kéo Trục Mũi Tên Dịch Chuyển `Translate`, Vòng Tròn Xoay `Rotate` & Bắt Dính Lưới `Grid Snapping`)!): Chiếu tia chuột lên mặt phẳng chứa trục đang kéo để vật thể trượt mượt mà theo đúng 1 trục X, Y hoặc; Day 34 (Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh!): Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu ; Day 35 (Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)!): Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữ; Day 36 (Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`!): Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe! (Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong Viewport vẽ thông s)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun đồ thị dao động ký thời gian thực đa kênh dùng giảm mẫu cực trị `realtime_minmax_plotter.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun đồ thị dao động ký thời gian thực đa kênh dùng giảm mẫu cực trị `realtime_minmax_plotter.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp vẽ trong 0.5ms mà không mất một gai nhọn bất thường nào!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun đồ thị dao động ký thời gian thực đa kênh dùng giảm mẫu cực trị `realtime_minmax_plotter.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun đồ thị dao động ký thời gian thực đa kênh dùng giảm mẫu cực trị `realtime_minmax_plotter.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day37 #minmax_pixel_decimation #realtime_oscilloscope_ui

---

## Day 38 — Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong Viewport vẽ thông số chẩn đoán tức thì
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 34 (Tự Động Sinh 'Bảng Kiểm Tra & Chỉnh Sửa Thuộc Tính Động (`Dynamic Property Inspector`)' Cho Mọi Thành Phần `ECS` Nhờ Bảng Mô Tả Trường Kiểu Tĩnh!): Thêm một thành phần C++ mới vào hệ thống là giao diện tự động hiện ô nhập số, hộp kiểm, bộ chọn màu ; Day 35 (Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)!): Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữ; Day 36 (Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`!): Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị ; Day 37 (Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)!): Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 39: Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)! (Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tính đó)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Lớp phủ chẩn đoán hiệu năng khung hình và vẽ tia gỡ lỗi vật lý `DebugDraw` `viewport_debug_overlay.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Lớp phủ chẩn đoán hiệu năng khung hình và vẽ tia gỡ lỗi vật lý `DebugDraw` `viewport_debug_overlay.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong Viewport vẽ thông số chẩn đoán tức thì
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Lớp phủ chẩn đoán hiệu năng khung hình và vẽ tia gỡ lỗi vật lý `DebugDraw` `viewport_debug_overlay.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Lớp phủ chẩn đoán hiệu năng khung hình và vẽ tia gỡ lỗi vật lý `DebugDraw` `viewport_debug_overlay.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day38 #debug_draw_wireframes #frame_time_graph_overlay

---

## Day 39 — Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tính đó
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 35 (Tuần Tự Hóa & Nạp Lại Toàn Bộ Cảnh `ECS` (`Scene Serialization`: Giữ Nguyên Quan Hệ Cha–Con Bất Chấp `Entity ID` Thay Đổi Qua Bảng Ánh Xạ `UUID` & Nâng Cấp Phiên Bản Tệp Cũ)!): Khi lưu cảnh ra tệp `.fscene` (JSON dễ quản lý Git hoặc Nhị phân nén nhanh), các tham chiếu chéo giữ; Day 36 (Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`!): Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị ; Day 37 (Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)!): Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp ; Day 38 (Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe!): Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)! (Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở hậu trường)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ quản lý khuôn mẫu `Prefab` và ghi đè cấp trường trên `ECS` `ecs_prefab_system.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ quản lý khuôn mẫu `Prefab` và ghi đè cấp trường trên `ECS` `ecs_prefab_system.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tính đó
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ quản lý khuôn mẫu `Prefab` và ghi đè cấp trường trên `ECS` `ecs_prefab_system.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ quản lý khuôn mẫu `Prefab` và ghi đè cấp trường trên `ECS` `ecs_prefab_system.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day39 #prefab_instance_overrides #hierarchical_entity_spawn

---

## Day 40 — Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở hậu trường
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 36 (Cơ Chế 'Chạy Thử Trực Tiếp Trong Trình Biên Tập (`Play-In-Editor / PIE`)': Sao Chép Nhanh Thế Giới `ECS` Trong 1 Mili-Giây Khi Bấm `Play` Và Khôi Phục Nguyên Trạng Khi Bấm `Stop`!): Cho phép chỉnh thử trọng lực, bắn thử vật thể ngay trong lúc đang chạy rồi bấm Dừng quay về đúng vị ; Day 37 (Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)!): Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp ; Day 38 (Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe!): Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong; Day 39 (Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)!): Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tín
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station! (Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật toán EKF/PID đang c)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Trình nhập mô hình 3D bất đồng bộ kèm tối ưu hóa bộ nhớ đệm đỉnh `async_mesh_importer.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Trình nhập mô hình 3D bất đồng bộ kèm tối ưu hóa bộ nhớ đệm đỉnh `async_mesh_importer.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở hậu trường
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Trình nhập mô hình 3D bất đồng bộ kèm tối ưu hóa bộ nhớ đệm đỉnh `async_mesh_importer.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Trình nhập mô hình 3D bất đồng bộ kèm tối ưu hóa bộ nhớ đệm đỉnh `async_mesh_importer.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day40 #vertex_cache_optimization #async_gltf_obj_importer

---

## Day 41 — Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật toán EKF/PID đang chạy!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 37 (Vẽ Đồ Thị Dao Động Ký Kỹ Thuật Thời Gian Thực `60 FPS` Cho Hàng Chục Kênh Cảm Biến (Bộ Đệm Vòng + Giảm Mẫu Bảo Toàn Đỉnh `Min-Max LTTB Decimation` Không Vẽ Đè Triệu Đoạn Thẳng)!): Khi cửa sổ rộng 1.000 pixel mà có 1 triệu mẫu dữ liệu, thu gom cực đại–cực tiểu từng cột pixel giúp ; Day 38 (Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe!): Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong; Day 39 (Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)!): Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tín; Day 40 (Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)!): Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính! (Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun kết nối luồng đo xa không chặn cập nhật trực tiếp thực thể 3D `live_telemetry_link.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun kết nối luồng đo xa không chặn cập nhật trực tiếp thực thể 3D `live_telemetry_link.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật toán EKF/PID đang chạy!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun kết nối luồng đo xa không chặn cập nhật trực tiếp thực thể 3D `live_telemetry_link.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun kết nối luồng đo xa không chặn cập nhật trực tiếp thực thể 3D `live_telemetry_link.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day41 #ground_control_station_ui #nonblocking_socket_qt

---

## Day 42 — Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: worked_example (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 38 (Nguyên Lý Giao Diện Chế Độ Tức Thời (`Immediate-Mode GUI` Kiểu `Dear ImGui`) Đặt Chồng Lên Khung Nhìn 3D Để Hiển Thị Bảng Đo `FPS`, Thời Gian Khung Hình `ms` & Bật/Tắt Lưới Va Chạm Wireframe!): Hiểu sự bổ trợ tuyệt vời: `Qt 6` giữ vai trò khung ứng dụng máy trạm bền vững, còn lớp phủ nhẹ trong; Day 39 (Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)!): Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tín; Day 40 (Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)!): Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở; Day 41 (Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station!): Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI! (Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Cơ chế nạp Plugin công cụ phân tích/xuất tệp động cho Studio `studio_plugin_api.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Cơ chế nạp Plugin công cụ phân tích/xuất tệp động cho Studio `studio_plugin_api.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Cơ chế nạp Plugin công cụ phân tích/xuất tệp động cho Studio `studio_plugin_api.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Cơ chế nạp Plugin công cụ phân tích/xuất tệp động cho Studio `studio_plugin_api.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day42 #dynamic_plugin_loader #stable_plugin_interface

---

## Day 43 — Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 39 (Hệ Thống Khuôn Mẫu Tái Sử Dụng (`Prefabs / Blueprints Nhẹ`): Lưu Một Cụm Thực Thể Cha–Con Thành Khuôn Mẫu Và Kéo Thả Hàng Trăm Bản Thể Có Ghi Đè Thuộc Tính Riêng (`Property Overrides`)!): Sửa màu sắc hoặc khối lượng của khuôn mẫu gốc tự động cập nhật cho mọi bản thể chưa ghi đè thuộc tín; Day 40 (Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)!): Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở; Day 41 (Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station!): Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật; Day 42 (Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính!): Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)! (Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.dll / VCRUNTIME`')
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử giao diện tự động chạy nền không cần mở cửa sổ thật `headless_ui_test_suite.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử giao diện tự động chạy nền không cần mở cửa sổ thật `headless_ui_test_suite.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay b
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử giao diện tự động chạy nền không cần mở cửa sổ thật `headless_ui_test_suite.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử giao diện tự động chạy nền không cần mở cửa sổ thật `headless_ui_test_suite.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day43 #qt_qtest_qsignalspy #offscreen_headless_gui_ci

---

## Day 44 — Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.dll / VCRUNTIME`'
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 40 (Đường Ống Nhập & Tối Ưu Hóa Tài Nguyên 3D Trên Luồng Nền (`Async Mesh/Texture Importer`: Đọc `.obj / glTF`, Tính Pháp Tuyến/Tiếp Tuyến, Sắp Lại Đỉnh Tối Ưu `Vertex Cache` Rồi Đẩy Lên GPU)!): Thanh giao diện vẫn mượt mà 60 FPS trong khi luồng công nhân đang giải nén mô hình 500.000 đa giác ở; Day 41 (Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station!): Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật; Day 42 (Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính!): Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản; Day 43 (Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI!): Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU! (Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Kịch bản `CMake + CPack` tự động gom đủ thư viện phụ thuộc xuất bộ cài hoàn chỉnh `cpack_desktop_deploy/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Kịch bản `CMake + CPack` tự động gom đủ thư viện phụ thuộc xuất bộ cài hoàn chỉnh `cpack_desktop_deploy/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.dll / VCRUNTIME`'
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Kịch bản `CMake + CPack` tự động gom đủ thư viện phụ thuộc xuất bộ cài hoàn chỉnh `cpack_desktop_deploy/`
- Sản phẩm đầu ra tự kiểm chứng: Kịch bản `CMake + CPack` tự động gom đủ thư viện phụ thuộc xuất bộ cài hoàn chỉnh `cpack_desktop_deploy/`

**Tags:** #cpp5_graphics_game_qt6 #day44 #windeployqt_cpack_bundle #standalone_cpp_installer

---

## Day 45 — Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 41 (Kết Nối Trực Tiếp Phần Mềm Máy Trạm `Qt 6` Với Bộ Mô Phỏng Robot `AeroRover` (Khóa 4) Hoặc Mạch Nhúng Qua `Serial / UDP Socket`: Biến `ForgeStudio` Thành Trạm Điều Hành Mặt Đất Ground Control Station!): Nhìn thấy chiếc xe tự hành 3D di chuyển thời gian thực trên màn hình khớp từng xăng-ti-mét với thuật; Day 42 (Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính!): Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản; Day 43 (Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI!): Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết; Day 44 (Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)!): Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)! (Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lập tức!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng kiểm toán độ mượt giao diện và phòng chống vòng lặp tín hiệu bằng `QSignalBlocker` `ui_jank_signal_clinic.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng kiểm toán độ mượt giao diện và phòng chống vòng lặp tín hiệu bằng `QSignalBlocker` `ui_jank_signal_clinic.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng kiểm toán độ mượt giao diện và phòng chống vòng lặp tín hiệu bằng `QSignalBlocker` `ui_jank_signal_clinic.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng kiểm toán độ mượt giao diện và phòng chống vòng lặp tín hiệu bằng `QSignalBlocker` `ui_jank_signal_clinic.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day45 #qsignalblocker_loop_fix #sixteen_ms_frame_budget

---

## Day 46 — Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: concept (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lập tức!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 42 (Thiết Kế Hệ Thống Mở Rộng Bằng Plugin Động (`QPluginLoader / Shared Library C ABI`): Nạp Thêm Công Cụ Mới Vào Phần Mềm Mà Không Cần Biên Dịch Lại Nhân Chính!): Định nghĩa giao diện mở rộng bền vững không gãy khi nâng cấp phiên bản; Day 43 (Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI!): Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết; Day 44 (Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)!): Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.; Day 45 (Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU!): Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 47: Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)! (Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân ma trận xương lên GP)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ trộn âm thanh không gian dùng hàng đợi lệnh `SPSC` không khóa `lockfree_spatial_mixer.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ trộn âm thanh không gian dùng hàng đợi lệnh `SPSC` không khóa `lockfree_spatial_mixer.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lập tức!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ trộn âm thanh không gian dùng hàng đợi lệnh `SPSC` không khóa `lockfree_spatial_mixer.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ trộn âm thanh không gian dùng hàng đợi lệnh `SPSC` không khóa `lockfree_spatial_mixer.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day46 #realtime_audio_callback #lockfree_3d_sound_mixer

---

## Day 47 — Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân ma trận xương lên GPU
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 43 (Kiểm Thử Tự Động Giao Diện & Trình Biên Tập Bằng `Qt Test (QTest::mouseClick, keyClicks, QSignalSpy)` Chạy Chế Độ Không Màn Hình (`Offscreen Headless`) Trên Máy Chủ CI!): Đảm bảo sửa mã nhân không bao giờ làm hỏng nút bấm Undo/Redo hay bảng thuộc tính mà không hay biết; Day 44 (Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)!): Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.; Day 45 (Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU!): Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!; Day 46 (Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)!): Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lậ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp! (Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Mô-đun tính bảng ma trận xương nội suy `SLERP` gửi lên `Uniform Buffer` `skeletal_skinning_core.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Mô-đun tính bảng ma trận xương nội suy `SLERP` gửi lên `Uniform Buffer` `skeletal_skinning_core.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân ma trận xương lên GPU
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Mô-đun tính bảng ma trận xương nội suy `SLERP` gửi lên `Uniform Buffer` `skeletal_skinning_core.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Mô-đun tính bảng ma trận xương nội suy `SLERP` gửi lên `Uniform Buffer` `skeletal_skinning_core.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day47 #gpu_skeletal_skinning #inverse_bind_pose_slerp

---

## Day 48 — Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 44 (Đóng Gói & Phân Phối Phần Mềm C++ Desktop Độc Lập Cho Người Dùng Cuối (`windeployqt / macdeployqt / Linux AppImage` + `CMake CPack` Tạo Bộ Cài Không Thiếu Tệp `.dll / .so` Nào)!): Giải quyết dứt điểm cơn ác mộng 'Chạy được trên máy em nhưng sang máy khách hàng báo thiếu `Qt6Core.; Day 45 (Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU!): Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!; Day 46 (Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)!): Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lậ; Day 47 (Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)!): Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh) (Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung đệm đa đích `Color + Depth + EntityID` phục vụ trình biên tập 3D `mrt_pixel_picker.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung đệm đa đích `Color + Depth + EntityID` phục vụ trình biên tập 3D `mrt_pixel_picker.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung đệm đa đích `Color + Depth + EntityID` phục vụ trình biên tập 3D `mrt_pixel_picker.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung đệm đa đích `Color + Depth + EntityID` phục vụ trình biên tập 3D `mrt_pixel_picker.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day48 #multiple_render_targets #pixel_perfect_id_picking

---

## Day 49 — Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: lab_practice (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 45 (Phòng Khám Hiệu Năng Phần Mềm Máy Trạm: Săn Lùng Nguyên Nhân Gây Rơi Khung Hình (`UI Jank > 16ms`), Phát Hiện Tín Hiệu Lặp Vòng Vô Tận (`Signal Ping-Pong Loop`) & Rò Rỉ Tài Nguyên GPU!): Dùng `QSignalBlocker` chặn vòng lặp phản hồi ngược khi cập nhật giá trị ô nhập liệu từ mã nguồn!; Day 46 (Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)!): Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lậ; Day 47 (Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)!): Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân ; Day 48 (Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp!): Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)! (Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng tìm kiếm lệnh mờ `FuzzyCommandPalette` tích hợp mọi hành động của Studio `command_palette_fuzzy.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng tìm kiếm lệnh mờ `FuzzyCommandPalette` tích hợp mọi hành động của Studio `command_palette_fuzzy.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng tìm kiếm lệnh mờ `FuzzyCommandPalette` tích hợp mọi hành động của Studio `command_palette_fuzzy.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng tìm kiếm lệnh mờ `FuzzyCommandPalette` tích hợp mọi hành động của Studio `command_palette_fuzzy.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day49 #fuzzy_command_palette #power_user_ergonomics

---

## Day 50 — Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: pitfalls_debug (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 46 (Tích Hợp Động Cơ Âm Thanh Không Gian 3D Thời Gian Thực (`Lock-Free Audio Callback Thread`: Pha Trộn Đa Kênh, Suy Hao Khoảng Cách & Hiệu Ứng `Doppler` Với `0` Lần Khóa Hay Cấp Phát Trong Luồng Âm Thanh)!): Luồng âm thanh của hệ điều hành là thời gian thực cứng — chỉ trễ 5ms là loa nổ tiếng lụp bụp ngay lậ; Day 47 (Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)!): Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân ; Day 48 (Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp!): Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!; Day 49 (Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh)): Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)! (Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo thực thể!)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng `StudioLogDock` tốc độ cao dùng bộ đệm vòng cố định `studio_log_console.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng `StudioLogDock` tốc độ cao dùng bộ đệm vòng cố định `studio_log_console.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng `StudioLogDock` tốc độ cao dùng bộ đệm vòng cố định `studio_log_console.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng `StudioLogDock` tốc độ cao dùng bộ đệm vòng cố định `studio_log_console.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day50 #ringbuffer_log_console #subsystem_log_filtering

---

## Day 51 — Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: concept (~60 phút · Độ khó 3/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo thực thể!
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 47 (Toán Học Hoạt Ảnh Xương Nhân Vật 3D (`Skeletal Skinning`: Cây Xương `Bind Pose`, Ma Trận Nghịch Đảo `Inverse Bind Matrix`, Pha Trộn Hoạt Ảnh `Cross-Fade` & Biến Hình Đỉnh Trên Vertex Shader)!): Hiểu trọn vẹn cách một mô hình nhân vật cử động mượt mà với chi phí CPU tối thiểu nhờ đẩy phép nhân ; Day 48 (Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp!): Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!; Day 49 (Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh)): Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím; Day 50 (Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)!): Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)! (Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng `AssetBrowserDock` hỗ trợ kéo thả (`Drag-and-Drop`) vào khung cảnh 3D `asset_browser_dragdrop.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng `AssetBrowserDock` hỗ trợ kéo thả (`Drag-and-Drop`) vào khung cảnh 3D `asset_browser_dragdrop.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D đ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo thực thể!
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng `AssetBrowserDock` hỗ trợ kéo thả (`Drag-and-Drop`) vào khung cảnh 3D `asset_browser_dragdrop.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng `AssetBrowserDock` hỗ trợ kéo thả (`Drag-and-Drop`) vào khung cảnh 3D `asset_browser_dragdrop.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day51 #qfilesystemwatcher_assets #viewport_drag_drop_spawn

---

## Day 52 — Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: worked_example (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 48 (Kỹ Thuật Khung Đệm Đa Đích Kết Xuất (`MRT — Multiple Render Targets`): Vừa Vẽ Hình Ảnh `PBR` Đẹp Mắt Vừa Xuất Kèm Đệm `uint32_t EntityID` Để Chọn Chính Xác Từng Điểm Ảnh Của Lưới Phức Tạp!): Nhấp chuột trúng cả sợi dây mảnh hay nan hoa bánh xe chính xác tuyệt đối đến từng pixel!; Day 49 (Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh)): Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím; Day 50 (Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)!): Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn; Day 51 (Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)!): Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack (Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong 11 ngày Capstone)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ ghi ảnh chụp trạng thái nén theo chu kỳ hỗ trợ tua ngược thanh thời gian `simulation_time_scrubber.hpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ ghi ảnh chụp trạng thái nén theo chu kỳ hỗ trợ tua ngược thanh thời gian `simulation_time_scrubber.hpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ ghi ảnh chụp trạng thái nén theo chu kỳ hỗ trợ tua ngược thanh thời gian `simulation_time_scrubber.hpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ ghi ảnh chụp trạng thái nén theo chu kỳ hỗ trợ tua ngược thanh thời gian `simulation_time_scrubber.hpp`

**Tags:** #cpp5_graphics_game_qt6 #day52 #time_scrubbing_replay #delta_state_snapshots

---

## Day 53 — Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: review (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong 11 ngày Capstone
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 49 (Thiết Kế Trải Nghiệm Người Dùng Đẳng Cấp Kỹ Sư (`Command Palette Ctrl+K` Tìm Kiếm Mờ `Fuzzy Search` Mọi Lệnh Trong 50ms, Hệ Phím Tắt Tùy Biến & Thanh Trạng Thái Thông Minh)): Giúp người dùng chuyên nghiệp thao tác nhanh gấp 3 lần không cần rời tay khỏi bàn phím; Day 50 (Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)!): Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn; Day 51 (Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)!): Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo; Day 52 (Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)!): Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản (Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh lẫn trình biên tập)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bản thiết kế kiến trúc phần mềm máy trạm `ForgeStudio` `forge_studio_architecture.md`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bản thiết kế kiến trúc phần mềm máy trạm `ForgeStudio` `forge_studio_architecture.md`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong 11 ngày Capstone
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bản thiết kế kiến trúc phần mềm máy trạm `ForgeStudio` `forge_studio_architecture.md`
- Sản phẩm đầu ra tự kiểm chứng: Bản thiết kế kiến trúc phần mềm máy trạm `ForgeStudio` `forge_studio_architecture.md`

**Tags:** #cpp5_graphics_game_qt6 #day53 #review #ecs_3d_qt6_studio_gate #forgestudio_blueprint

---

## Day 54 — Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh lẫn trình biên tập
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 50 (Xây Dựng Bảng Điều Khiển Nhật Ký Phân Mức Trong Studio (`Dockable Log Console` Dùng `RingBuffer + QAbstractListModel`: Lọc Tức Thời Theo Mức `Info/Warn/Error` Và Nhãn Phân Hệ Không Chậm Luồng Mô Phỏng)!): Ghi nhận 100.000 dòng log chẩn đoán từ vật lý/kịch bản mà không tốn RAM tăng dần vô hạn; Day 51 (Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)!): Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo; Day 52 (Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)!): Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành; Day 53 (Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack): Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 55: Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core` (Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Thư viện lõi cảnh và tuần tự hóa `forge_studio/core/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Thư viện lõi cảnh và tuần tự hóa `forge_studio/core/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh lẫn trình biên tập
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Thư viện lõi cảnh và tuần tự hóa `forge_studio/core/`
- Sản phẩm đầu ra tự kiểm chứng: Thư viện lõi cảnh và tuần tự hóa `forge_studio/core/`

**Tags:** #cpp5_graphics_game_qt6 #day54 #capstone #forge_core_ecs_scene

---

## Day 55 — Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 51 (Trình Duyệt Kho Tài Nguyên Trực Quan (`Asset Browser Dock` Kết Hợp `<filesystem> + QFileSystemWatcher` Tự Động Nhận Diện Tệp Mới Thêm Vào Thư Mục Dự Án & Tạo Ảnh Thu Nhỏ `Thumbnails`)!): Kéo thả tệp mô hình hoặc khuôn mẫu `Prefab` từ trình duyệt tài nguyên thẳng vào khung nhìn 3D để tạo; Day 52 (Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)!): Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành; Day 53 (Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack): Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong ; Day 54 (Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản): Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 56: Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw` (Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ vật lý thân rắn và `Prefab` trong `forge_studio/physics/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ vật lý thân rắn và `Prefab` trong `forge_studio/physics/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ vật lý thân rắn và `Prefab` trong `forge_studio/physics/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ vật lý thân rắn và `Prefab` trong `forge_studio/physics/`

**Tags:** #cpp5_graphics_game_qt6 #day55 #capstone #forge_bvh_physics_world

---

## Day 56 — Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 52 (Chức Năng Ghi Băng & Tua Ngược Thời Gian Mô Phỏng (`Time-Scrubbing Simulation Recorder`: Kéo Thanh Trượt Thời Gian Tua Lùi Lại Khoảnh Khắc Va Chạm Để Phân Tích Từng Khung Hình 1/120s)!): Công cụ mơ ước cho cả phát triển Game lẫn phân tích động học Robot tự hành; Day 53 (Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack): Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong ; Day 54 (Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản): Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh ; Day 55 (Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core`): Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 57: Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`) (Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ kết xuất đồ họa 3D `forge_studio/renderer/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ kết xuất đồ họa 3D `forge_studio/renderer/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ kết xuất đồ họa 3D `forge_studio/renderer/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ kết xuất đồ họa 3D `forge_studio/renderer/`

**Tags:** #cpp5_graphics_game_qt6 #day56 #capstone #forge_pbr_mrt_renderer

---

## Day 57 — Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 53 (Ôn Tập Trước Capstone Khóa 5: Tổng Duyệt `3D PBR/MRT`, Nhân `SparseECS`, Vật Lý `BVH/Impulse`, Giao Diện `Qt 6 Model/View/Dock/Undo` & Đóng Gói CPack): Sẵn sàng ghép nối thành Phần mềm Biên tập Cảnh & Mô phỏng Vật lý Thời gian thực `ForgeStudio` trong ; Day 54 (Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản): Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh ; Day 55 (Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core`): Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz; Day 56 (Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw`): Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 58: Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn (Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung giao diện máy trạm và hệ thống lệnh `forge_studio/editor/main_window.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung giao diện máy trạm và hệ thống lệnh `forge_studio/editor/main_window.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung giao diện máy trạm và hệ thống lệnh `forge_studio/editor/main_window.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung giao diện máy trạm và hệ thống lệnh `forge_studio/editor/main_window.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day57 #capstone #forge_qt6_dock_shell

---

## Day 58 — Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 54 (Capstone Khóa 5 (Ngày 1/11): Khởi Tạo Nhân `ForgeStudio` — Thế Giới `SparseECS`, Cây Cha–Con Phẳng, Định Danh `UUID` & Bộ Lưu/Mở Cảnh `.fscene` Có Kiểm Tra Phiên Bản): Tách hoàn toàn thư viện lõi `forge_core` không phụ thuộc giao diện để chạy được cả chế độ dòng lệnh ; Day 55 (Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core`): Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz; Day 56 (Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw`): Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS; Day 57 (Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`)): Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 59: Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser` (Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ cây cảnh và bảng thuộc tính động `forge_studio/editor/panels/`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ cây cảnh và bảng thuộc tính động `forge_studio/editor/panels/`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ cây cảnh và bảng thuộc tính động `forge_studio/editor/panels/`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ cây cảnh và bảng thuộc tính động `forge_studio/editor/panels/`

**Tags:** #cpp5_graphics_game_qt6 #day58 #capstone #forge_hierarchy_inspector

---

## Day 59 — Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 55 (Capstone Khóa 5 (Ngày 2/11): Tích Hợp Động Cơ Vật Lý Bước Thời Gian Cố Định (`Dynamic BVH + Impulse Solver + Raycast`) & Hệ Thống Khuôn Mẫu `Prefab` Vào Nhân `forge_core`): Xử lý mượt mà hàng nghìn khối thân rắn va chạm tất định ở 120Hz; Day 56 (Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw`): Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS; Day 57 (Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`)): Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước; Day 58 (Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn): Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 60: Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`! (Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác dụng)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Khung nhìn tương tác 3D và `Gizmo` trong `forge_studio/editor/viewport_widget.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Khung nhìn tương tác 3D và `Gizmo` trong `forge_studio/editor/viewport_widget.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Khung nhìn tương tác 3D và `Gizmo` trong `forge_studio/editor/viewport_widget.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Khung nhìn tương tác 3D và `Gizmo` trong `forge_studio/editor/viewport_widget.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day59 #capstone #forge_interactive_gizmos

---

## Day 60 — Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác dụng
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 56 (Capstone Khóa 5 (Ngày 3/11): Xây Dựng Bộ Kết Xuất `3D PBR + PCF Shadows + GPU Instancing + MRT EntityID` Kèm Lưới Mặt Đất Vô Tận & Khung Dây Chẩn Đoán `DebugDraw`): Đạt chất lượng hình ảnh sắc nét hiện đại với tốc độ trên 120 FPS; Day 57 (Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`)): Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước; Day 58 (Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn): Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D; Day 59 (Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser`): Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 61: Capstone Khóa 5 (Ngày 8/11): Bảng Đo Hiệu Năng Thời Gian Thực (`Frame-Time Oscilloscope 60Hz`, Số Lượng `Draw Calls / Thực Thể`) & Cổng Nhận Đo Xa Từ Mô Phỏng Robot `AeroRover`! (Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot tự hành)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Phân hệ chạy thử và tua thời gian mô phỏng `forge_studio/editor/pie_controller.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Phân hệ chạy thử và tua thời gian mô phỏng `forge_studio/editor/pie_controller.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác dụng
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Phân hệ chạy thử và tua thời gian mô phỏng `forge_studio/editor/pie_controller.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Phân hệ chạy thử và tua thời gian mô phỏng `forge_studio/editor/pie_controller.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day60 #capstone #forge_pie_time_scrubber

---

## Day 61 — Capstone Khóa 5 (Ngày 8/11): Bảng Đo Hiệu Năng Thời Gian Thực (`Frame-Time Oscilloscope 60Hz`, Số Lượng `Draw Calls / Thực Thể`) & Cổng Nhận Đo Xa Từ Mô Phỏng Robot `AeroRover`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot tự hành
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 57 (Capstone Khóa 5 (Ngày 4/11): Dựng Khung Cửa Sổ Chính `Qt 6 Dockable Studio` (Giao Diện Tối Chuyên Nghiệp, Lưu Bố Cục, `QUndoStack` Toàn Cục & `Command Palette Ctrl+K`)): Mọi thao tác trong phần mềm đều đi qua kiến trúc lệnh hỗ trợ hoàn tác/làm lại nhiều bước; Day 58 (Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn): Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D; Day 59 (Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser`): Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender; Day 60 (Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`!): Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 62: Capstone Khóa 5 (Ngày 9/11): Bộ Kiểm Thử Giao Diện Không Màn Hình `Headless QTest` (Tạo Thực Thể, Kéo Gizmo, Undo/Redo 100 Lần, Play/Stop, Lưu/Mở Cảnh) Sạch 100% Dưới `ASan`! (Xác minh không rò rỉ một `QObject` hay vùng đệm GPU nào qua hàng nghìn chu kỳ thao tác)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bảng biểu đồ hiệu năng và cầu nối đo xa trực tiếp `forge_studio/editor/telemetry_dock.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bảng biểu đồ hiệu năng và cầu nối đo xa trực tiếp `forge_studio/editor/telemetry_dock.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 8/11): Bảng Đo Hiệu Năng Thời Gian Thực (`Frame-Time Oscilloscope 60Hz`, Số Lượng `Draw Calls / Thực Thể`) & Cổng Nhận Đo Xa Từ Mô Phỏng Robot `AeroRover`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot tự hành
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bảng biểu đồ hiệu năng và cầu nối đo xa trực tiếp `forge_studio/editor/telemetry_dock.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bảng biểu đồ hiệu năng và cầu nối đo xa trực tiếp `forge_studio/editor/telemetry_dock.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day61 #capstone #forge_realtime_profiler

---

## Day 62 — Capstone Khóa 5 (Ngày 9/11): Bộ Kiểm Thử Giao Diện Không Màn Hình `Headless QTest` (Tạo Thực Thể, Kéo Gizmo, Undo/Redo 100 Lần, Play/Stop, Lưu/Mở Cảnh) Sạch 100% Dưới `ASan`!
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Xác minh không rò rỉ một `QObject` hay vùng đệm GPU nào qua hàng nghìn chu kỳ thao tác
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 58 (Capstone Khóa 5 (Ngày 5/11): Kết Nối `Scene Hierarchy QAbstractItemModel` (Có Lọc Nhanh, Kéo Thả Đổi Cha–Con) Với `Dynamic Property Inspector` Dùng `QSignalBlocker` An Toàn): Chỉnh sửa thông số tọa độ, vật liệu PBR, khối lượng vật lý cập nhật tức thì trên khung nhìn 3D; Day 59 (Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser`): Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender; Day 60 (Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`!): Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác ; Day 61 (Capstone Khóa 5 (Ngày 8/11): Bảng Đo Hiệu Năng Thời Gian Thực (`Frame-Time Oscilloscope 60Hz`, Số Lượng `Draw Calls / Thực Thể`) & Cổng Nhận Đo Xa Từ Mô Phỏng Robot `AeroRover`!): Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot tự hà
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 63: Capstone Khóa 5 (Ngày 10/11): Tối Ưu Hóa Bản Phát Hành `-O3 LTO`, Đóng Gói Bộ Cài Độc Lập Đa Nền Tảng Bằng `CMake CPack` Kèm 3 Cảnh Mẫu Tương Tác Đẹp Mắt (Bấm đúp tệp thực thi chạy ngay mượt mà với đầy đủ Shader và tài nguyên mẫu đi kèm)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Bộ kiểm thử tự động đầu-cuối `forge_studio/tests/editor_e2e_test.cpp`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Bộ kiểm thử tự động đầu-cuối `forge_studio/tests/editor_e2e_test.cpp`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Xác minh không rò rỉ một `QObject` hay vùng đệm GPU nào qua hàng nghìn chu kỳ thao tác
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 9/11): Bộ Kiểm Thử Giao Diện Không Màn Hình `Headless QTest` (Tạo Thực Thể, Kéo Gizmo, Undo/Redo 100 Lần, Play/Stop, Lưu/Mở Cảnh) Sạch 100% Dưới `ASan`!
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xác minh không rò rỉ một `QObject` hay vùng đệm GPU nào qua hàng nghìn chu kỳ thao tác
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Bộ kiểm thử tự động đầu-cuối `forge_studio/tests/editor_e2e_test.cpp`
- Sản phẩm đầu ra tự kiểm chứng: Bộ kiểm thử tự động đầu-cuối `forge_studio/tests/editor_e2e_test.cpp`

**Tags:** #cpp5_graphics_game_qt6 #day62 #capstone #headless_qtest_verified

---

## Day 63 — Capstone Khóa 5 (Ngày 10/11): Tối Ưu Hóa Bản Phát Hành `-O3 LTO`, Đóng Gói Bộ Cài Độc Lập Đa Nền Tảng Bằng `CMake CPack` Kèm 3 Cảnh Mẫu Tương Tác Đẹp Mắt
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 4/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Bấm đúp tệp thực thi chạy ngay mượt mà với đầy đủ Shader và tài nguyên mẫu đi kèm
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 59 (Capstone Khóa 5 (Ngày 6/11): Tích Hợp Chọn Vật Thể Đích Danh Từng Pixel (`MRT Picking`), Viền Sáng, Tay Cầm Kéo 3 Trục `3D Gizmos (W/E/R)` & Kéo Thả Từ `Asset Browser`): Trải nghiệm thao tác không gian 3D mượt mà, trực quan ngang tầm Unity / Unreal / Blender; Day 60 (Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`!): Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác ; Day 61 (Capstone Khóa 5 (Ngày 8/11): Bảng Đo Hiệu Năng Thời Gian Thực (`Frame-Time Oscilloscope 60Hz`, Số Lượng `Draw Calls / Thực Thể`) & Cổng Nhận Đo Xa Từ Mô Phỏng Robot `AeroRover`!): Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot tự hà; Day 62 (Capstone Khóa 5 (Ngày 9/11): Bộ Kiểm Thử Giao Diện Không Màn Hình `Headless QTest` (Tạo Thực Thể, Kéo Gizmo, Undo/Redo 100 Lần, Play/Stop, Lưu/Mở Cảnh) Sạch 100% Dưới `ASan`!): Xác minh không rò rỉ một `QObject` hay vùng đệm GPU nào qua hàng nghìn chu kỳ thao tác
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 64: Capstone Khóa 5 (Ngày 11/11): Nghiệm Thu Phần Mềm `ForgeStudio 3D Engine & Desktop Suite v1.0` — Tiến Vào Mạng Bất Đồng Bộ, Trình Biên Dịch LLVM & Đại Đồ Án CSDL Phân Tán Khóa 6 (Làm chủ toàn diện Đồ họa 3D, Kiến trúc Game Engine ECS và Kỹ nghệ Phần mềm Máy trạm Qt 6)
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Gói phân phối ứng dụng độc lập `ForgeStudio_v1.0_Setup`
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Gói phân phối ứng dụng độc lập `ForgeStudio_v1.0_Setup`; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Bấm đúp tệp thực thi chạy ngay mượt mà với đầy đủ Shader và tài nguyên mẫu đi kèm
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 10/11): Tối Ưu Hóa Bản Phát Hành `-O3 LTO`, Đóng Gói Bộ Cài Độc Lập Đa Nền Tảng Bằng `CMake CPack` Kèm 3 Cảnh Mẫu Tương Tác Đẹp Mắt
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Bấm đúp tệp thực thi chạy ngay mượt mà với đầy đủ Shader và tài nguyên mẫu đi kèm
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Gói phân phối ứng dụng độc lập `ForgeStudio_v1.0_Setup`
- Sản phẩm đầu ra tự kiểm chứng: Gói phân phối ứng dụng độc lập `ForgeStudio_v1.0_Setup`

**Tags:** #cpp5_graphics_game_qt6 #day63 #capstone #forgestudio_cpack_bundle

---

## Day 64 — Capstone Khóa 5 (Ngày 11/11): Nghiệm Thu Phần Mềm `ForgeStudio 3D Engine & Desktop Suite v1.0` — Tiến Vào Mạng Bất Đồng Bộ, Trình Biên Dịch LLVM & Đại Đồ Án CSDL Phân Tán Khóa 6
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT, RÕ RÀNG ĐỂ HỌC & TRA CỨU OFFLINE.
Khóa học: Khóa 5: Toán Đồ Họa 3D, OpenGL/Vulkan PBR, Kiến Trúc Game Engine ECS + Vật Lý, Unreal C++ & Phần Mềm Máy Trạm Qt 6 | Chương: Chương 2: Kỹ Nghệ Phần Mềm Máy Trạm Đa Nền Tảng Với `Qt 6 C++` (`Meta-Object`, `Model/View` Triệu Dòng, Đa Luồng, `QML`, Đồ Thị Kỹ Thuật) & Capstone `ForgeStudio` (44 ngày) | Unit: Nhúng Khung nhìn 3D OpenGL/Vulkan vào Qt 6, Chọn vật thể bằng tia Ray-Picking, Tay cầm kéo 3 trục Gizmo, Tuần tự hóa cảnh JSON/Binary, Biểu đồ thời gian thực 60Hz, Đóng gói bộ cài độc lập & Capstone ForgeStudio (34 ngày) | Loại bài: capstone (~60 phút · Độ khó 5/5).
- **Phạm vi trọng tâm hôm nay (`in_scope`):** Làm chủ toàn diện Đồ họa 3D, Kiến trúc Game Engine ECS và Kỹ nghệ Phần mềm Máy trạm Qt 6
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lặp lại dài dòng):** Day 60 (Capstone Khóa 5 (Ngày 7/11): Hoàn Thiện Thanh Điều Khiển `Play / Pause / Step / Stop` (Nhân Bản Thế Giới 1ms) Kèm Thanh Trượt Tua Ngược Lịch Sử Va Chạm `Time-Scrubber`!): Cho phép dừng ngay giữa không trung lúc va chạm, tua lùi từng khung hình và kiểm tra vector lực tác ; Day 61 (Capstone Khóa 5 (Ngày 8/11): Bảng Đo Hiệu Năng Thời Gian Thực (`Frame-Time Oscilloscope 60Hz`, Số Lượng `Draw Calls / Thực Thể`) & Cổng Nhận Đo Xa Từ Mô Phỏng Robot `AeroRover`!): Biến `ForgeStudio` vừa là công cụ làm Game/Mô phỏng vừa là Trạm giám sát 3D cho hệ thống Robot tự hà; Day 62 (Capstone Khóa 5 (Ngày 9/11): Bộ Kiểm Thử Giao Diện Không Màn Hình `Headless QTest` (Tạo Thực Thể, Kéo Gizmo, Undo/Redo 100 Lần, Play/Stop, Lưu/Mở Cảnh) Sạch 100% Dưới `ASan`!): Xác minh không rò rỉ một `QObject` hay vùng đệm GPU nào qua hàng nghìn chu kỳ thao tác; Day 63 (Capstone Khóa 5 (Ngày 10/11): Tối Ưu Hóa Bản Phát Hành `-O3 LTO`, Đóng Gói Bộ Cài Độc Lập Đa Nền Tảng Bằng `CMake CPack` Kèm 3 Cảnh Mẫu Tương Tác Đẹp Mắt): Bấm đúp tệp thực thi chạy ngay mượt mà với đầy đủ Shader và tài nguyên mẫu đi kèm
- **Sản phẩm / Ví dụ thực chiến bắt buộc (`concrete_project`):** Ấn bản bàn giao hoàn chỉnh `ForgeStudio v1.0` kèm tài liệu kiến trúc đồ họa–máy trạm
- **Tiêu chí hoàn thành (`definition_of_done`):** Hoàn thành sản phẩm / bài thực hành cụ thể: Ấn bản bàn giao hoàn chỉnh `ForgeStudio v1.0` kèm tài liệu kiến trúc đồ họa–máy trạm; Tự kiểm tra tối thiểu 2 tình huống biên / lỗi thường gặp trong phạm vi: Làm chủ toàn diện Đồ họa 3D, Kiến trúc Game Engine ECS và Kỹ nghệ Phần mềm Máy trạm Qt 6
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ cấu trúc / quy trình từng bước minh họa trực quan cho: Capstone Khóa 5 (Ngày 11/11): Nghiệm Thu Phần Mềm `ForgeStudio 3D Engine & Desktop Suite v1.0` — Tiến Vào Mạng Bất Đồng Bộ, Trình Biên Dịch LLVM & Đại Đồ Án CSDL Phân Tán Khóa 6
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng chuyên sâu, ví dụ thực tế / code hoàn chỉnh, sơ đồ Mermaid trực quan, bài tập thực hành VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Làm chủ toàn diện Đồ họa 3D, Kiến trúc Game Engine ECS và Kỹ nghệ Phần mềm Máy trạm Qt 6
- Bài 2: Thực hiện hoàn chỉnh và tự đối chiếu đầu ra: Ấn bản bàn giao hoàn chỉnh `ForgeStudio v1.0` kèm tài liệu kiến trúc đồ họa–máy trạm
- Sản phẩm đầu ra tự kiểm chứng: Ấn bản bàn giao hoàn chỉnh `ForgeStudio v1.0` kèm tài liệu kiến trúc đồ họa–máy trạm

**Tags:** #cpp5_graphics_game_qt6 #day64 #capstone #cpp5_forgestudio_signoff

---
