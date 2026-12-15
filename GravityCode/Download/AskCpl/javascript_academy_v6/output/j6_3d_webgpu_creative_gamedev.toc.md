# Giáo trình: Khóa 6: Creative Coding, Tự Viết 2D Engine, PixiJS v8/Phaser 3, Toán 3D, WebGL2/GLSL, Three.js/R3F/Babylon, WebGPU/WGSL, Rapier3D, WebXR & Netcode

- **Lĩnh vực:** Creative Coding, Custom 2D/3D Game Engines, GLSL/WGSL Shaders, Three.js/R3F/Babylon, WebGPU Compute, Rapier Physics, WebXR & Multiplayer Netcode
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 6 Chương · 63 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tự kiến trúc vòng lặp game bước cố định, hệ thống ECS không tạo rác bộ nhớ, phát hiện va chạm SAT và giải thuật dẫn đường A*/Flow Field.
- Viết thành thạo chương trình đổ bóng `GLSL` và `WGSL` (cả Render lẫn Compute Shaders) chạy trực tiếp trên GPU.
- Xây dựng không gian 3D thương mại với `Three.js`/`TSL`, `React Three Fiber`, `Babylon.js`, vật lý `Rapier3D` và `WebXR` không rò rỉ VRAM.
- Thiết kế máy chủ game nhiều người chơi chống gian lận tích hợp `Client-Side Prediction`, `Server Reconciliation` và `Lag Compensation`.

## Chương 1: Chương 1: Nghệ Thuật Sinh Thủ Tục (`Creative Coding`) & Tự Chế Tạo `2D Game Engine` Từ Con Số 0 (`ECS`, Va Chạm `SAT`, Tìm Đường `A*`) (Day 1–14 · Độ khó 2/5)
> **Mục tiêu:** Đi dàn trải từ toán học vector 2D, nhiễu tự nhiên tới kiến trúc vòng lặp bước cố định, ECS hướng dữ liệu, vật lý va chạm và trí tuệ nhân tạo trong game.
### Unit: Toán vector 2D, Động lực học hạt Steering/Boids, Nhiễu Simplex & Voronoi sinh bản đồ, Vòng lặp Fixed-Timestep & Kiến trúc ECS (6 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Toán Học `Vector 2D` & Lượng Giác Cho Chuyển Động Tương Tác: Chuẩn Hóa, Tích Vô Hướng (`dot`) & Góc Hướng Nhìn `atan2`
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Lực Học Tự Hành (`Steering Behaviors`) & Mô Phỏng Bầy Đàn Tự Tổ Chức `Boids` Với Lưới Phân Vùng Nhanh
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Thế Giới Thủ Tục (Phần 1): Bộ Sinh Ngẫu Nhiên Có Hạt Giống `Mulberry32` & Trường Nhiễu Mượt `Simplex Noise` Đa Tầng (`fBm`)
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Thế Giới Thủ Tục (Phần 2): Phân Vùng Đa Giác `Voronoi`, Cây `L-Systems` & Sinh Bản Đồ Hầm Ngục Luôn Có Đường Đi
- **Day 5** [concept · 60p · 🖼️ `diagram_mermaid`]: Giải Phẫu Vòng Lặp Game Bước Cố Định (`Fixed-Timestep Accumulator`), Nội Suy Khung Hình & Chống `Spiral of Death`
- **Day 6** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Hướng Dữ Liệu `ECS` (`Entity–Component–System`) Lưu Trên Mảng Cột `TypedArray` (`Structure of Arrays`)
### Unit: Phát hiện & giải quyết va chạm AABB/Swept/SAT, Tìm đường A*/Flow Field, Cây hành vi AI & Gỡ bẫy giật khung hình GC (8 ngày · chiến lược `component`)
- **Day 7** [concept · 60p · 🖼️ `diagram_mermaid`]: Va Chạm 2D (Phần 1): Cắt Lọc Thô $O(n)$ Với Lưới Băm Không Gian `Spatial Hash Grid` & Kiểm Tra Giao Cắt Hộp `AABB`
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Va Chạm 2D (Phần 2): Quét Liên Tục Chống Đạn Xuyên Tường (`Swept AABB`) & Chiếu Tia Tầm Nhìn `Raycast 2D`
- **Day 9** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Va Chạm 2D (Phần 3): Định Lý Trục Tách Rời `SAT` Cho Đa Giác Lồi Xoay & Giải Quyết Xung Lượng Đàn Hồi + Ma Sát
- **Day 10** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tìm Đường Tối Ưu Trong Game (Phần 1): Giải Thuật `A*` Có Trọng Số Địa Hình, Làm Mượt Đường Gấp Khúc & `Jump Point Search`
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dẫn Đường Đám Đông (Phần 2): Bản Đồ Trường Vector `Flow Field` Điều Hướng Mượt 5.000 Đơn Vị Cùng Tiến Về Đích
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Trí Tuệ Nhân Tạo Trong Game Với Cây Hành Vi (`Behavior Trees`) & Bảng Trạng Thái Dùng Chung (`Blackboard`)
- **Day 13** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Giật Khung Hình (`Micro-Stutter`) Trong Game JS: Cấp Phát Vector Tạm Mỗi Nhịp, Lệch `deltaTime` & Kẹt Góc Tường
- **Day 14** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Sinh Bản Đồ Thủ Tục, `ECS` Bước Cố Định, Va Chạm `SAT` & `Behavior Trees`

## Chương 2: Chương 2: Sản Xuất Game 2D Thương Mại Với `PixiJS v8` (WebGL2/WebGPU Batcher), Hoạt Ảnh Xương `Spine` & `Phaser 3` (Day 15–23 · Độ khó 2/5)
> **Mục tiêu:** Đưa trò chơi 2D lên chất lượng phát hành thương mại với kết xuất GPU cực tốc, cảm giác điều khiển nhạy bén và kiến trúc màn chơi chuyên nghiệp.
### Unit: Gộp lệnh vẽ GPU trong PixiJS v8, Hoạt ảnh xương 2D & Shader Filters, Bản đồ Tiled trong Phaser 3, Game Feel & Hệ thống âm thanh/lưu trữ (9 ngày · chiến lược `component`)
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PixiJS v8` (Phần 1): Cây Cảnh Phân Cấp, Đóng Gói `Spritesheet Atlas` Giảm Lệnh Vẽ GPU & Hạt `ParticleContainer`
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PixiJS v8` (Phần 2): Hoạt Ảnh Xương 2D Với `Spine`, Pha Trộn Chuyển Động & Gắn Vũ Khí Động Theo Khớp
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `PixiJS v8` (Phần 3): Mặt Nạ Cắt `Masking`, Bộ Lọc Đổ Bóng Tùy Chỉnh & Đổ Bóng Ánh Sáng Đuốc 2D Động
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Trò Chơi Đa Màn Với `Phaser 3` (Phần 1): Chuỗi Vòng Đời `Scene` (Boot → Preload → Play → HUD) & Quản Lý Bộ Đệm Tài Nguyên
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Phaser 3` (Phần 2): Bản Đồ Nhiều Lớp `Tiled`, Lưới Va Chạm Địa Hình & Camera Có Vùng Trễ Bám Mượt
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Cảm Giác Điều Khiển (`Game Feel`): Khoan Dung Mép Vực `Coyote Time`, Đệm Phím Nhảy `Jump Buffering` & Rung Chấn
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Bể Tái Sử Dụng Đạn `Object Pool` 0-GC & Hệ Thống Âm Thanh Trò Chơi Biến Thiên Cao Độ Chống Mỏi Tai
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hệ Thống Lưu Tiến Độ Trò Chơi (`Save System`): Di Trú Lược Đồ Qua Các Bản Cập Nhật & Kiểm Tra Toàn Vẹn Tệp Lưu
- **Day 23** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Kiểm Chứng Tối Ưu `PixiJS v8`, Kiến Trúc `Phaser 3`, `Game Feel` & Lưu Trữ Tiến Độ

## Chương 3: Chương 3: Toán Không Gian 3D (`Ma Trận 4x4`, `Quaternion`), Đường Ống `WebGL2` Cấp Thấp & Lập Trình Đổ Bóng `GLSL` Shaders (Day 24–34 · Độ khó 2/5)
> **Mục tiêu:** Hiểu tường tận từ gốc cách tam giác 3D đi qua đường ống đồ họa lên màn hình và tự tay viết các chương trình đổ bóng toán học trên GPU.
### Unit: Chuỗi ma trận MVP, Nội suy góc quay Quaternion, Chọn tia Raycasting, Bộ đệm VAO/FBO trong WebGL2 & Nghệ thuật GLSL Shaders (11 ngày · chiến lược `component`)
- **Day 24** [concept · 60p · 🖼️ `diagram_mermaid`]: Toán Học 3D Thực Chiến (Phần 1): Hệ Tọa Độ Tay Phải, Chuỗi Ma Trận `Model–View–Projection` & Camera Quỹ Đạo
- **Day 25** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Toán Học 3D Thực Chiến (Phần 2): Biểu Diễn Góc Quay Không Khóa Trục Bằng `Quaternion` & Nội Suy Cầu Mượt `SLERP`
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Toán Học 3D Thực Chiến (Phần 3): Chiếu Ngược Tọa Độ Chuột Thành Tia 3D (`Raycasting`), Giao Cắt Khối & Tay Cầm Kéo `Gizmo`
- **Day 27** [concept · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `WebGL2` Cấp Thấp (Phần 1): Biên Dịch Chương Trình Đổ Bóng, Bố Cục Đỉnh Xen Kẽ & Đối Tượng `VAO`
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `WebGL2` (Phần 2): Chia Sẻ Khối Ma Trận Qua `Uniform Buffer`, Kiểm Tra Chiều Sâu & Loại Bỏ Mặt Khuất
- **Day 29** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống `WebGL2` (Phần 3): Vẽ Lặp Hàng Vạn Khối `Instanced Drawing` & Dựng Cảnh Đa Lượt Qua `Framebuffer (FBO)`
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `GLSL` Shaders (Phần 1): Mô Hình Chiếu Sáng Cổ Điển `Blinn-Phong`, Ánh Sáng Viền `Fresnel` & Bản Đồ Pháp Tuyến
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `GLSL` Shaders (Phần 2): Đổ Bóng Hoạt Hình Bậc Thang `Cel-Shading` & Mặt Biển Động Bằng Sóng `Gerstner`
- **Day 32** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình `GLSL` Shaders (Phần 3): Dựng Hình Học 3D Ẩn Bằng Hàm Khoảng Cách Có Dấu `SDF Raymarching` & Hòa Quyện Mềm
- **Day 33** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Hiệu Năng & Độ Chính Xác Đồ Họa 3D: Phân Kỳ Luồng Rẽ Nhánh Trên GPU, Sai Số `float` Xa Gốc Tọa Độ & `Z-Fighting`
- **Day 34** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiểm Chứng Toán `MVP`/`Quaternion`, Đường Ống `WebGL2 FBO` & Chất Liệu `GLSL`

## Chương 4: Chương 4: Đồ Họa 3D Chuyên Nghiệp Với `Three.js` (`PBR`, `glTF`/`KTX2`, `InstancedMesh`, `TSL`), `React Three Fiber` & `Babylon.js` (Day 35–45 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng không gian 3D thương mại chân thực, tối ưu bộ nhớ VRAM chặt chẽ và tích hợp mượt mà vào giao diện ứng dụng hiện đại.
### Unit: Cây cảnh & Vật liệu PBR trong Three.js, Đường ống nén glTF/KTX2, Cảnh lớn Instancing/LOD/TSL, React Three Fiber, Babylon.js & Quản trị VRAM (11 ngày · chiến lược `component`)
- **Day 35** [concept · 60p · 🖼️ `diagram_mermaid`]: Nền Tảng `Three.js`: Đồ Thị Cây Cảnh Phân Cấp, Hệ Thống Camera Phối Cảnh/Trực Giao & Các Nguồn Sáng Không Gian
- **Day 36** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vật Liệu Chân Thực Quang Học Trong `Three.js`: Chuẩn Vật Lý `PBR`, Ánh Sáng Môi Trường `HDRI` & Tối Ưu Bóng Đổ Mềm
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đường Ống Nén Tài Nguyên 3D: Giải Mã Hình Học `Draco`/`Meshopt` & Giữ Nguyên Định Dạng Vân Nén `KTX2` Trên Bộ Nhớ GPU
- **Day 38** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Hoạt Ảnh Nhân Vật 3D: Cây Xương `SkinnedMesh`, Pha Trộn Chuyển Cảnh Mượt Bằng `AnimationMixer` & Bám Mục Tiêu
- **Day 39** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Cảnh Lớn Trong `Three.js`: `InstancedMesh`, Đa Mức Chi Tiết `LOD` & Tăng Tốc Chọn Tia Bằng Cây `BVH`
- **Day 40** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ngôn Ngữ Đổ Bóng Thế Hệ Mới `Three Shading Language (TSL)`: Viết Đồ Thị Nút Bằng TypeScript Biên Dịch Ra Cả `GLSL` & `WGSL`
- **Day 41** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc 3D Khai Báo Với `React Three Fiber` (Phần 1): Quản Lý Tài Nguyên Tự Động & Kỷ Luật Không Gọi `setState` Trong `useFrame`
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `React Three Fiber` (Phần 2): Hệ Tiện Ích `drei`, Hiệu Ứng Ống Kính Hậu Kỳ (`Bloom`, `SSAO`) & Chuyển Góc Máy Điện Ảnh
- **Day 43** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hệ Sinh Thái `Babylon.js`: Dựng Bản Sao Số Dây Chuyền Công Nghiệp (`Digital Twin`), Giao Diện Nhúng Trong Không Gian 3D & Thanh Kiểm Tra
- **Day 44** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán & Phòng Chống Rò Rỉ Bộ Nhớ Đồ Họa `VRAM`: Giải Phóng Toàn Cây `Geometry`/`Texture` & Phục Hồi Khi Mất Ngữ Cảnh GPU
- **Day 45** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiểm Chứng Nén `glTF`/`KTX2`, `TSL`, `React Three Fiber`, `Babylon.js` & Quản Trị `VRAM`

## Chương 5: Chương 5: Đồ Họa & Tính Toán Song Song Trên GPU Với `WebGPU` + `WGSL`, Vật Lý 3D `Rapier.js` & Thực Tế Ảo/Tăng Cường `WebXR` (Day 46–54 · Độ khó 2/5)
> **Mục tiêu:** Chạm tới hiệu năng tính toán sát phần cứng hiện đại bằng Compute Shaders, động cơ vật lý WASM tất định và không gian nhập vai VR/AR.
### Unit: Đường ống kết xuất WebGPU, Tính toán song song WGSL Compute Shaders, Động cơ vật lý Rapier3D & WebXR VR/AR kèm bộ mô phỏng (9 ngày · chiến lược `component`)
- **Day 46** [concept · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 1): Khởi Tạo `GPUDevice`, Cấu Hình Khung Vẽ & Thiết Kế Bố Cục Tài Nguyên `BindGroup`
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 2): Ngôn Ngữ Đổ Bóng `WGSL`, Quy Tắc Căn Biên Bộ Nhớ 16-Byte & Ghi Lệnh `CommandEncoder`
- **Day 48** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 3): Lập Trình Tính Toán Song Song `Compute Shaders` & Bộ Nhớ Chia Sẻ Tốc Độ Cao `var<workgroup>`
- **Day 49** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Làm Chủ `WebGPU` (Phần 4): Mô Phỏng Tương Tác 300.000 Hạt Trên Compute Shader Vẽ Thẳng Sang Render Pipeline 0 Sao Chép
- **Day 50** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Vật Lý 3D Tất Định Với `Rapier3D` (Phần 1): Vật Rắn, Nhóm Lọc Va Chạm, Khớp Bản Lề & Giữ Nhân Vật Không Lún Dốc
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Động Cơ Vật Lý `Rapier3D` (Phần 2): Hệ Thống Giảm Xóc Lò Xo Xe 4 Bánh (`RaycastVehicle`), Độ Bám Lốp & Phá Hủy Vật Thể
- **Day 52** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thực Tế Ảo Nhập Vai Với `WebXR` (Phần 1): Phiên Dựng Hai Mắt Tốc Độ Cao, Theo Dõi Tay Cầm `6DoF` & Di Chuyển Chống Chóng Mặt
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thực Tế Tăng Cường Trên Web Với `WebXR` (Phần 2): Dò Mặt Sàn Thực Tế `AR Hit-Test`, Neo Vật Thể & Ước Lượng Ánh Sáng Phòng
- **Day 54** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Kiểm Chứng `WebGPU` Render/Compute, Bộ Nhớ `Workgroup`, `Rapier3D` & `WebXR`

## Chương 6: Chương 6: Lập Trình Mạng Game Nhiều Người Chơi (`Authoritative Server`, `Client Prediction`, `Lag Compensation`) & Đồ Án Tổng Kết Khóa 6 (Day 55–63 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ kiến trúc đồng bộ trạng thái thời gian thực chống gian lận và giữ cảm giác điều khiển tức thì dưới mạng Internet thực tế.
### Unit: Máy chủ thẩm quyền quyết định Colyseus, Nén bit Delta, Tiên đoán & Đối chiếu phía khách, Nội suy thực thể, Bù trễ & Đồ án Khóa 6 (9 ngày · chiến lược `component`)
- **Day 55** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Authoritative Game Server` Với `Colyseus` / Socket Nhị Phân: Vòng Lặp Mô Phỏng Máy Chủ & Chống Gian Lận Tốc Độ
- **Day 56** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Băng Thông Mạng Trò Chơi: Lọc Vùng Quan Tâm (`Interest Management`), Lượng Tử Hóa Số Thực & Nén Chênh Lệch `Delta`
- **Day 57** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Bù Trễ Phía Khách (Phần 1): Tiên Đoán Tức Thì `Client-Side Prediction` & Phát Lại Sửa Sai `Server Reconciliation`
- **Day 58** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bù Trễ Phía Khách (Phần 2): Đệm Nội Suy Chuyển Động Đối Thủ `Entity Interpolation` Chống Rung Trễ Mạng (`Jitter`)
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tua Ngược Lịch Sử Hộp Va Chạm Phía Máy Chủ (`Lag Compensation`): Phán Xử Công Bằng Theo Đúng Khung Hình Người Chơi Nhìn Thấy
- **Day 60** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Gỡ Bẫy Lệch Trạng Thái Mạng (`Desync`): Khác Biệt Số Thực Dấu Phẩy Động, Sai Thứ Tự Sự Kiện & Rò Rỉ Phòng Trống Trên Máy Chủ
- **Day 61** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Kiểm Chứng `Authoritative Server`, Nén `Delta`, `Prediction` & `Lag Compensation`
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 6 (Phần 1): Xây Dựng Game Đấu Trường Xe Chiến Đấu 3D (`NovaArena 3D`) — Kết Xuất `Three.js`/`TSL`, Vật Lý `Rapier3D` & Hạt Nổ GPU
- **Day 63** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 6 (Phần 2): Máy Chủ Đấu Trường Ủy Quyền 8 Người Chơi, Đồng Bộ `Prediction`/`Lag Compensation`, AI Bot `Behavior Tree` & Phát Lại `Replay`
