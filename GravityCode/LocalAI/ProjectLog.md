# ProjectLog — LocalAI (`4gbVramStrata` · Qwen4-35B-A3B Abliterated)

Nhật ký kỹ thuật, cấu hình phần cứng và số liệu kiểm chứng thực tế của dự án `GravityCode/LocalAI`.

---

## 2026-12-06 — Triển Khai Mới `4gbVramStrata` (`v0.1.68` `q4_lite`) & `Qwen4-35B-A3B Abliterated (UD-Q3_K_XL)`

### 1. Mục Tiêu & Phạm Vi
- Gỡ bỏ hoàn toàn hệ thống Local AI thế hệ cũ (Ollama 0.32.15 + 4 model 3B trên `C:\Users\games\.ollama` và thư mục `D:\LocalAI`), thu hồi **~14.04 GB** dung lượng SSD NVMe.
- Triển khai trực tiếp bằng mã nguồn dự án **[RandoTeam/4gbVramStrata](https://github.com/RandoTeam/4gbVramStrata)** (`v0.1.68`) cho mô hình lớn **Qwen4-35B-A3B bản Không Giới Hạn (`SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` — mức lượng tử chuẩn `UD-Q3_K_XL`)** trên laptop **AMD Ryzen 5 5600H + NVIDIA GeForce RTX 3050 Ti Laptop (4 GB VRAM) + 32 GB RAM**.
- **Ràng buộc cứng**: Tuyệt đối **0 byte** ghi hay tạm lưu trên ổ `F:`; phân bổ 100% trên hai ổ NVMe `C:` và `D:`.

### 2. Kiến Trúc & Xử Lý Kỹ Thuật Đặc Thù Windows
1. **Biên dịch Native `engine-qwen4/strata.exe` (`STRATA_GEOMETRY=q4_lite`, `sm_86`) không cần quyền Admin**:
   - Lắp ghép bộ công cụ portable NVIDIA CUDA `13.3.73` (`nvcc`, `nvvm/cicc`, `crt`, `cudart`, `cublas`, `nvrtc`, `cccl`) trong user-space kết hợp `Visual Studio 18 BuildTools` (`MSVC 19.51.36256.0`), tạo import libraries `.lib` trực tiếp từ x64 DLL bằng `dumpbin` + `lib.exe`.
   - Biên dịch thành công 147/147 targets (`strata.exe --geometry` -> `q4_lite`, `strata 0.1.68`, bật AVX2 + AVXVNNI + 17 cờ tốc độ `sm_86`).
2. **Điều phối dung lượng song song 2 ổ NVMe (`C:` + `D:`)**:
   - Tải tạm Shard 1 (`18.03 GB`) vào `C:\...\staging`, trích xuất `qwen4` tokenizer (248.320 vocab), tách `qwen4-trunk40-ud-q3_k_xl.gguf` (`17.58 GB`, 1.021 tensors) và `native pack` (`0.75 GiB` arena + `expert-profile-trace.bin`) sang `D:\4gbVramStrata`, sau đó xóa ngay Shard 1 tạm để thu hồi `18.03 GB` trên `C:`.
   - Đặt cố định Shard 2 bảng n-gram PLE (`10.73 GB`) tại `C:\Users\games\AppData\Local\Strata_Qwen4\ple\` (`--ple-io direct`).
   - Dung lượng trống sau khi cài hoàn tất: **`C:` trống `27.92 GB`** · **`D:` trống `13.67 GB`** · **`F:` chạm `0 byte`**.
3. **Tinh chỉnh Windows WDDM & OS File Cache**:
   - Đặt `--expert-cache 160` (4 slots/layer) + `--vram-reserve-mib 512` + `--max-context 16384` để tránh tràn 0 MiB VRAM dưới WDDM.
   - Bật `STRATA_UNBUFFERED_LOAD=0` và bỏ ép cứng `--resident-budget-gib 20` để engine tự co giãn theo RAM trống thực tế và tận dụng Windows Standby File Cache khi Commit Limit hẹp.

### 3. Bộ Công Cụ Đã Xây Dựng Tại `GravityCode/LocalAI`
- `config.json`: Cấu hình trung tâm & 4 chế độ vận dụng (`fast_chat`, `coding_agent`, `deep_thinking`, `uncensored_creative`).
- `install_strata_qwen4.py`: Trình cài đặt tự động có HTTP Range Resume, kiểm tra header GGUF và bảo vệ ổ `F:`.
- `strata_hub.py`: Quản lý tiến trình server `4gbVramStrata` (`http://127.0.0.1:8080`), đọc telemetry VRAM/RAM/NVMe và thu hồi sạch bộ nhớ khi tắt.
- `qwen4_client.py`: SDK Python (`ask_qwen4`, `stream_chat`, `ask_json`) & CLI tương tác hỗ trợ cả OpenAI `/v1/chat/completions` và Anthropic `/v1/messages`.
- `LocalAI_Strata_Studio.py` + `Start_Strata_AI.bat`: Giao diện Desktop CustomTkinter (tương thích Python 3.14 Tcl/Tk 9.0 qua `mywork_shared.ctk_kit`).
- `README.md`: Tài liệu hướng dẫn vận dụng và tích hợp vào Python / VS Code / Cline / OpenCode / Claude Code.

### 4. Kết Quả Kiểm Chứng Thực Tế (Gate 2)
- `py_compile`: 4/4 module Python đạt `0` lỗi cú pháp.
- Nạp mô hình thật lên RTX 3050 Ti 4GB thành công trong **30 giây** (`VRAM ~3.6–3.9 GB / 4.0 GB`, `RAM trống còn dư >11 GB`).
- Kiểm thử thực tế 4 kịch bản:
  1. Giải thích kỹ thuật Tiếng Việt + CJK (`中文` / `日本語`): PASS (tốc độ Prefill `14.2–25.1 tok/s`, Decode `2.53 tok/s` khi mở nhiều app nền chia sẻ Commit Limit).
  2. Xuất JSON có cấu trúc (`ask_json` cho kịch bản *Sài Gòn 2099*): PASS 100% schema hợp lệ.
  3. Viết độc thoại điện ảnh noir gai góc với bản Abliterated (`uncensored_creative`): PASS (0 từ chối, 0 thuyết giảng đạo đức).
  4. Dừng server (`strata_hub.py stop`): PASS (VRAM trở về **23 MiB**, RAM trống trở về **15.5+ GB**).

---

## 2026-12-06 (Bổ Sung) — Dời `OCCT` Về `LocalAI/OCCT`, Xây Dựng `ram_manager.py` & Tăng Tốc **7.3× (`15.39 tok/s`)** Với `--resident-experts`

### 1. Mục Tiêu & Triển Khai
- **Di dời trọn bộ `OCCT 17.2.4.0`**: Chuyển `OCCT.exe` (`175.96 MB`) và `OCCT.config.json` từ thư mục ẩn `WinGet\Packages\OCBase.OCCT.Personal...` về thẳng `GravityCode/LocalAI/OCCT/`, xóa thư mục cũ, cập nhật User `PATH` và thêm `.gitignore` bảo vệ repo Git.
- **Xây dựng `ram_manager.py` kế thừa cấu hình `OCCT.config.json`**:
  - Đọc trực tiếp ngưỡng nhiệt cảnh báo (`90°C`), ngưỡng tải bộ nhớ (`80%`), thông tin bo mạch (`HP 88ED`) từ `OCCT.config.json`.
  - Đo thời gian thực bằng Win32 API (`GlobalMemoryStatusEx`, `GetPerformanceInfo`, `EnumProcesses`, `GetProcessMemoryInfo`): *Physical RAM*, *System Cache*, *Virtual Commit (`53.20 GB` limit)*, *GPU Watt / Core-Mem Clock MHz / Temp °C* và *Top tiến trình ngốn RAM*.
  - Triển khai **`smart_ram_boost()`** (`psapi.EmptyWorkingSet` an toàn user-space, bảo vệ `strata.exe` và lõi hệ thống) tích hợp tự động trước khi khởi chạy `strata_hub.py start`.
- **Nâng cấp cấu hình `4gbVramStrata` sang `--resident-experts`**: Kết hợp RAM vừa thu hồi với `VirtualLock` khóa toàn bộ `14.91 GiB` Experts bổ sung vào thanh RAM 32GB (0 đọc đĩa SSD trong lúc sinh văn bản).
- **Nâng cấp giao diện `LocalAI_Strata_Studio.py`**: Tích hợp bảng điều khiển cảm biến 3 cột kiểu OCCT, nút `[🧹 DỌN & TỐI ƯU RAM]`, công tắc `[✓] Tự dọn RAM khi bật AI` và nút `[🔬 MỞ OCCT]`.

### 2. Số Liệu Kiểm Chứng Thực Tế (Gate 2)
- `Smart RAM Boost`: Tối ưu `163` tiến trình nền trong `0.35s`, thu hồi ngay **`+2.375,7 MB (+2.32 GB)`** RAM vật lý (`15.84 GB -> 18.16 GB` trống, `19.08 GiB` khi vào `FileExpertSource`).
- `FileExpertSource` (`strata-qwen4-ud-q3_k_xl.log`): Khóa cứng **`14.91 GiB` (`15.271 MiB` qua `VirtualLock`)** toàn bộ Experts ngoài GPU vào RAM trong `16s` (`no file reads`).
- **Tốc độ sinh chữ thực tế (`Qwen4-35B-A3B Abliterated UD-Q3_K_XL` trên RTX 3050 Ti 4GB)**:
  - Trước nâng cấp: `2.11 – 2.53 tok/s`
  - Sau nâng cấp (`Smart RAM Boost` + `--resident-experts`): **`13.65 – 15.39 tok/s` (nhanh hơn gấp `~7.3 lần`!)**.
- Khi dừng server (`stop_server()`): VRAM hạ về **`28 MiB`**, RAM vật lý trống đạt **`20.81 GB`**.
