# Giáo trình: Khóa 5: Lập Trình Game 2D, 3D, Shaders (`ModernGL`/`wgpu-py`), Visual Novel, Multiplayer & AI Bot

- **Lĩnh vực:** Python Game Development 2D 3D Shaders Multiplayer RL
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 5 Chương · 61 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây được nhân ECS, vật lý va chạm SAT/Quadtree và thuật toán tìm đường A*/Flow Field từ con số 0.
- Phát triển hoàn chỉnh game 2D (Pygame-CE, Arcade, Pymunk), game 3D (Ursina, Panda3D) và Visual Novel (Ren'Py).
- Viết được shader GLSL (ModernGL) và Compute Shader WGSL (wgpu-py) cập nhật 100.000 hạt trên GPU.
- Thiết kế được máy chủ game multiplayer Authoritative UDP/WebSocket có Client Prediction và bot AI Behavior Tree/RL.

## Chương 1: Chương 1: Toán Học Game, Vòng Lặp Thời Gian Thực, Vật Lý Va Chạm & Kiến Trúc ECS (Day 1–15 · Độ khó 2/5)
> **Mục tiêu:** Nắm vững nền tảng toán học 2D/3D, cố định bước thời gian vật lý, thuật toán tìm đường và kiến trúc Entity Component System không phụ thuộc engine.
### Unit: Toán Học 2D/3D & Vòng Lặp Thời Gian Thực (Game Loop) (5 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Game Loop Chuyên Nghiệp: Fixed Timestep, Delta Time & Accumulator Chống Giật Vật Lý
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vector 2D, Tích Vô Hướng (Dot Product), Góc Quay & Bắn Đạn Theo Con Trỏ Chuột
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nội Suy Tuyến Tính (`Lerp`), Hàm `Easing` & Chuyển Động Lò Xo (Spring Damper) Cho Game Cảm Giác Đã Tay
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ma Trận Biến Đổi 3D (Model-View-Projection) & Tự Viết Bộ Render Khung Dây 3D Thuần Python
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `Quaternion` Xoay 3D Không Bị Khóa Trục (`Gimbal Lock`) & Camera Quỹ Đạo (`Orbit`/`Slerp`)
### Unit: Vật Lý Va Chạm, Phân Hoạch Không Gian, Tìm Đường & Kiến Trúc ECS (10 ngày · chiến lược `component`)
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát Hiện & Giải Quyết Va Chạm AABB, Hình Tròn & Trượt Tường (Swept AABB)
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chiếu Tia (`Raycasting` 2D DDA) Cho Đạn Tức Thì (`Hitscan`), Ánh Sáng & Kiểm Tra Tầm Nhìn (`Line of Sight`)
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thuật Toán Trục Phân Tách (SAT — Separating Axis Theorem) Cho Đa Giác Xoay Tự Do
- **Day 9** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Va Chạm $O(N^2) \to O(N)$ Với `Spatial Hash Grid` & `Quadtree`
- **Day 10** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hành Vi Lái Tự Nhiên (Steering Behaviors): Seek, Flee, Arrive, Obstacle Avoidance & Bầy Đàn `Boids`
- **Day 11** [concept · 60p · 🖼️ `diagram_mermaid`]: Tìm Đường Lưới `A*` (A-Star) Có Trọng Số Địa Hình & Làm Mượt Quỹ Đạo (`String Pulling`)
- **Day 12** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tìm Đường Cho Hàng Trăm Đơn Vị Cùng Lúc Bằng `Dijkstra Map` & `Flow Field` (Game RTS/Thủ Thành)
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Entity Component System (ECS)` — Giải Quyết Vấn Đề Kế Thừa Phình To Trong Game
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mẫu Thiết Kế Game Kinh Điển: `Event Bus`, `Command Pattern` (Replay/Undo) & `Object Pooling` Chống Rác GC
- **Day 15** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Toán Game, Va Chạm, Tìm Đường & ECS

## Chương 2: Chương 2: Xây Dựng Game 2D Hoàn Chỉnh Với `Pygame-CE` & `Arcade` (OpenGL) (Day 16–27 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ quy trình phát triển game 2D từ hoạt ảnh sprite, bản đồ Tiled, hạt hiệu ứng, âm thanh, vật lý Pymunk đến sinh màn chơi tự động.
### Unit: Game 2D Chuyên Sâu Với `Pygame-CE` (Community Edition) (6 ngày · chiến lược `component`)
- **Day 16** [concept · 60p · 🖼️ `diagram_mermaid`]: `Pygame-CE`: `Surface`, `convert_alpha`, Quản Lý Cảnh (Scene Manager) & Nhập Liệu Phím/Gamepad
- **Day 17** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hoạt Ảnh `Sprite Sheet` & Máy Trạng Thái Nhân Vật (Idle, Run, Jump, Coyote Time, Jump Buffer)
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đọc Bản Đồ `Tiled` (`.tmx`/`pytmx`), Camera Theo Dõi Mượt & Nền Cuộn Đa Lớp (`Parallax`)
- **Day 19** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nghệ Thuật `Game Juice`: Hệ Thống Hạt (Particle System), Rung Màn Hình, Hitstop & Flash Trắng
- **Day 20** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Âm Thanh Game 2D: Kênh SFX Đa Âm, Nhạc Nền Chuyển Đoạn (Crossfade) & Âm Lượng Theo Khoảng Cách
- **Day 21** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Game (HUD, Hộp Thoại Đánh Chữ, Túi Đồ Inventory) & Lưu Tiến Trình Chống Hỏng File
### Unit: `Arcade` OpenGL 2D, Vật Lý Khối Cứng `Pymunk` & Sinh Màn Chơi Tự Động (PCG) (6 ngày · chiến lược `component`)
- **Day 22** [concept · 60p · 🖼️ `diagram_mermaid`]: Thư Viện `Arcade` (OpenGL): Vẽ Hàng Chục Nghìn Sprite GPU, Ánh Sáng 2D & Shader Màn Hình
- **Day 23** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Vật Lý Khối Cứng 2D Với `Pymunk`: Lực Đẩy, Ma Sát, Khớp Nối (Joints) & Phá Hủy Công Trình
- **Day 24** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Màn Chơi Tự Động (PCG) — Phần 1/2: Hầm Ngục `BSP Tree` & Hang Động `Cellular Automata`
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Sinh Thế Giới Tự Động (PCG) — Phần 2/2: `Perlin/Simplex Noise` Sinh Quần Xã & `Wave Function Collapse`
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Dự Án Nhỏ Giữa Khóa: Game 2D Top-Down Roguelite Hoàn Chỉnh (Sinh Phòng + Chiến Đấu + Nâng Cấp)
- **Day 27** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Tối Ưu Hiệu Năng Game 2D & Thiết Kế Vòng Lặp Trò Chơi

## Chương 3: Chương 3: Lập Trình Game 3D, Shaders GLSL/WGSL & Đồ Họa Thời Gian Thực (`Ursina`, `Panda3D`, `ModernGL`, `wgpu-py`) (Day 28–38 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ đồ họa 3D từ engine cấp cao đến lập trình trực tiếp ống dẫn đồ họa GPU hiện đại bằng GLSL và WebGPU (WGSL).
### Unit: Game 3D Thực Chiến Với `Ursina` & `Panda3D` (4 ngày · chiến lược `component`)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: `Ursina Engine` — Phần 1/2: Không Gian 3D, `Entity`, `FirstPersonController` & Raycasting Chọn Vật Thể
- **Day 29** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Ursina Engine` — Phần 2/2: Địa Hình Heightmap, Ánh Sáng Hướng/Bóng Đổ & Bầu Trời Skybox
- **Day 30** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Panda3D` — Phần 1/2: Cây Cảnh Scene Graph, `TaskManager`, Nạp Mô Hình `glTF` Từ Blender & Xương (Skeletal Animation)
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Panda3D` — Phần 2/2: Vật Lý 3D `Bullet Physics`, Xe 4 Bánh, Cò Bẫy Trigger & Tối Ưu Occlusion
### Unit: Lập Trình GPU Trực Tiếp: Shaders `ModernGL` (GLSL) & `wgpu-py` (WebGPU Hiện Đại) (7 ngày · chiến lược `component`)
- **Day 32** [concept · 60p · 🖼️ `diagram_mermaid`]: `ModernGL` & OpenGL Hiện Đại: VBO, VAO, IBO, Vertex Shader & Fragment Shader (GLSL)
- **Day 33** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ánh Sáng 3D Thực Tế Trong GLSL: Blinn-Phong, Normal Mapping, Khái Niệm PBR & Đổ Bóng `Shadow Mapping`
- **Day 34** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hậu Kỳ Khung Hình (`Framebuffer / FBO`): Hiệu Ứng Phát Sáng `Bloom`, Nhòe Gaussian, Viền Outline & Màn Hình CRT
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `wgpu-py` (WebGPU Thế Hệ Mới Cho Python) — Phần 1/2: Device, Surface, WGSL Shader & Render Pass
- **Day 36** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `wgpu-py` — Phần 2/2: `Compute Shader` Cập Nhật 100.000 Hạt Vật Lý Trực Tiếp Trên GPU
- **Day 37** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Thế Giới 3D Kiểu Voxel: Chia `Chunk`, Loại Bỏ Mặt Khuất (Face Culling) & `Greedy Meshing`
- **Day 38** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Kiến Trúc Engine 3D & Ống Dẫn Shader GLSL/WGSL

## Chương 4: Chương 4: Visual Novel (`Ren'Py`), Multiplayer Thời Gian Thực & Game AI/RL Bots (Day 39–52 · Độ khó 2/5)
> **Mục tiêu:** Mở rộng sang thể loại game cốt truyện tương tác, hệ thống mạng nhiều người chơi chống giật/chống gian lận và AI tự học chơi game.
### Unit: Game Cốt Truyện & Visual Novel Với `Ren'Py` (2 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: `Ren'Py` — Phần 1/2: Kịch Bản Hội Thoại, Biến Cờ Cốt Truyện, Đa Kết Thúc & Nhúng Mã Python
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Ren'Py` — Phần 2/2: Hoạt Ảnh `ATL`, Thiết Kế `Screen Language` (Bản Đồ/Túi Đồ) & Xuất Đa Nền Tảng
### Unit: Lập Trình Game Multiplayer Thời Gian Thực & Netcode Chống Lag (5 ngày · chiến lược `component`)
- **Day 41** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Authoritative Server`: Tại Sao Client Không Được Tự Quyết Định Máu/Vị Trí & Chống Gian Lận Cơ Bản
- **Day 42** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `UDP` Cho Game Hành Động: Đóng Gói Nhị Phân `struct`, Số Thứ Tự Gói & Độ Tin Cậy Tùy Chọn
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Phòng Chơi (`Lobby`), Ghép Trận (`Matchmaking`) & Trò Chuyện Thời Gian Thực Với `WebSocket`
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Netcode Đỉnh Cao — Phần 1/2: `Client-Side Prediction` & `Server Reconciliation` Chống Trễ Điều Khiển
- **Day 45** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Netcode Đỉnh Cao — Phần 2/2: `Entity Interpolation`, `Delta Compression` & `Lag Compensation` (Tua Thời Gian Hitbox)
### Unit: Game AI (Behavior Tree, GOAP, MCTS, RL Bot) & Quy Trình Phát Hành Thương Mại (7 ngày · chiến lược `component`)
- **Day 46** [concept · 60p · 🖼️ `diagram_mermaid`]: Trí Tuệ Nhân Tạo NPC Với `Behavior Tree` (Sequence, Selector, Decorator) & `Blackboard` Dùng Chung
- **Day 47** [worked_example · 60p · 🖼️ `diagram_mermaid`]: AI Chiến Thuật Sinh Động Với `Utility AI` & Lập Kế Hoạch Mục Tiêu (`GOAP` — Goal-Oriented Action Planning)
- **Day 48** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: AI Game Chiến Thuật & Bàn Cờ: `Minimax` Cắt Tỉa `Alpha-Beta` & Tìm Kiếm Cây `Monte Carlo (MCTS)`
- **Day 49** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện Bot Tự Học Chơi Game 2D Của Chính Bạn Với `Gymnasium` + `Stable-Baselines3` (PPO)
- **Day 50** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cân Bằng Game (`Game Balancing`) Bằng Mô Phỏng Monte Carlo & Phân Tích Dữ Liệu Thử Nghiệm
- **Day 51** [concept · 60p · 🖼️ `diagram_mermaid`]: Đo Hiệu Năng Khung Hình, Sửa Rò Rỉ Bộ Nhớ, Bản Địa Hóa (i18n) & Đóng Gói Phát Hành `Itch.io`/`Steam`
- **Day 52** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Visual Novel, Multiplayer Netcode & Game AI

## Chương 5: Chương 5: Đồ Án Tổng Hợp Khóa 5 — `AetherArena`: Game Hành Động Co-op Multiplayer + AI Boss (9 Ngày) (Day 53–61 · Độ khó 2/5)
> **Mục tiêu:** Xây hoàn chỉnh từ bản thiết kế đến bản phát hành một trò chơi hành động 2D/2.5D hỗ trợ chơi đơn với AI Boss và chơi mạng 2–4 người qua LAN/Internet.
### Unit: Đồ Án `AetherArena` — Từ Thiết Kế Đến Bản Phát Hành (9 ngày · chiến lược `component`)
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 1/9: Thiết Kế Game Design Document (GDD) Gọn & Dựng Nhân `ECS` + `Fixed Timestep`
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 2/9: Sinh Bản Đồ Đấu Trường PCG, Va Chạm Trượt Tường & Spatial Hash Grid
- **Day 55** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 3/9: Hệ Thống Chiến Đấu, Vũ Khí, Hạt VFX, Hitstop & Âm Thanh Stereo
- **Day 56** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 4/9: Máy Chủ `Authoritative Server` UDP + Phòng Chờ WebSocket
- **Day 57** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 5/9: Tích Hợp `Client-Side Prediction` & `Entity Interpolation` Chống Giật
- **Day 58** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 6/9: Lập Trình Boss 3 Pha Bằng `Behavior Tree` + Tùy Chọn Bot Đồng Đội RL
- **Day 59** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 7/9: Giao Diện HUD, Màn Hình Cài Đặt, Bảng Xếp Hạng & Lưu Hồ Sơ An Toàn
- **Day 60** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 8/9: Kiểm Thử Chịu Tải 4 Client, Sửa Lỗi Desync & Tối Ưu Frame Time < 10ms
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 9/9: Đóng Gói 1-Click, Viết Hướng Dẫn Chơi & Tổng Kết Portfolio Game
