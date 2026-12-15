# LocalAI — Qwen4-35B-A3B Abliterated (`4gbVramStrata`) + Quản Trị RAM Chuẩn `OCCT`

Hệ thống chạy mô hình lớn **Qwen4-35B-A3B (35 tỷ tham số / kích hoạt 3B MoE — Bản Không Giới Hạn `Abliterated UD-Q3_K_XL`)** hoàn toàn offline trên laptop **NVIDIA RTX 3050 Ti 4GB VRAM + 32GB RAM** bằng engine gốc **[RandoTeam/4gbVramStrata](https://github.com/RandoTeam/4gbVramStrata)** (`q4_lite` `sm_86`) tích hợp **Bộ Quản Trị & Tối Ưu RAM chuẩn OCCT (`ram_manager.py` + `LocalAI/OCCT/OCCT.exe`)**.

---

## 1. Kiến trúc phân bổ bộ nhớ & tốc độ thực tế (`15.39 tok/s` — 100% trên 2 ổ NVMe `C:` & `D:`, 0 byte trên `F:`)

| Tầng | Nơi đặt | Vai trò |
|---|---|---|
| **GPU VRAM (`RTX 3050 Ti 4GB`)** | ~3.6–3.9 GB VRAM | Dense weights + Hybrid Linear/Sparse Attention + GPU Expert Cache (`sm_86`) |
| **System RAM (`32 GB DDR4`)** | **`14.91 GiB` Locked (`VirtualLock`)** | `Smart RAM Boost` tự dọn tiến trình nền và kích hoạt `--resident-experts` khóa cứng 100% Experts ngoài VRAM vào RAM (**0 đọc SSD khi sinh chữ -> tốc độ đạt `13.65 – 15.39 tok/s`!**) |
| **NVMe SSD `D:`** | `D:\4gbVramStrata\` | Mã nguồn `4gbVramStrata`, `engine-qwen4\strata.exe`, `trunk40` (`17.58 GB`) và `native pack` |
| **NVMe SSD `C:`** | `C:\Users\games\AppData\Local\Strata_Qwen4\` | Bảng n-gram PLE (`10.73 GB`, `--ple-io direct`) + CUDA 13.3 runtime |
| **Công cụ `OCCT`** | `LocalAI\OCCT\OCCT.exe` | Đã dời gọn về ngay trong dự án `LocalAI`, chia sẻ trực tiếp cấu hình cảm biến & ngưỡng nhiệt `90°C` / tải RAM `80%` từ `OCCT.config.json` |

---

## 2. Bốn cách chạy & vận dụng thực tế

### Cách 1: Bảng điều khiển Desktop 1-chạm + OCCT RAM Manager (Khuyên dùng hằng ngày)
Nháy đúp vào **`Start_Strata_AI.bat`** (hoặc chạy `python -X utf8 LocalAI_Strata_Studio.py`):
- **Bảng cảm biến OCCT 3 cột trực tiếp**:
  - *Physical RAM & Virtual Commit (`53.2 GB`)* kèm chỉ số *System Cache* và *Ước tính lượng Experts ghim lên RAM*.
  - *GPU RTX 3050 Ti*: VRAM, Nhiệt độ (°C), Công suất điện (W) và Xung nhịp nhân (MHz).
  - *Top Tiến trình ngốn RAM* theo thời gian thực.
- **Các nút 1-chạm**:
  - **`[🧹 DỌN & TỐI ƯU RAM]`**: Thu hồi an toàn Working Set của các tiến trình nền nhàn rỗi (+2–5 GB RAM trống chỉ trong 0.35s, bảo vệ tuyệt đối `strata.exe`).
  - **`[▶ BẬT SERVER STRATA]`**: Tự động dọn RAM trước khi nạp (nếu bật checkbox) rồi khóa toàn bộ Experts vào RAM.
  - **`[■ TẮT & XẢ RAM]`**: Dừng server và trả lại ngay >20 GB RAM trống + VRAM cho Windows.
  - **`[🔬 MỞ OCCT]`**: Khởi chạy trực tiếp `LocalAI\OCCT\OCCT.exe`.

### Cách 2: Giao diện Web Chat chính chủ của `4gbVramStrata`
Khi server đang bật, mở trình duyệt tại **`http://127.0.0.1:8080`**.

### Cách 3: Tích hợp vào các dự án Python khác của bạn (`MakingMovie`, `Game`, `VocabularyApp`...)
```python
import sys
sys.path.append(r"C:\Users\games\Desktop\Project\Python\Python MyWork\Project1\GravityCode\LocalAI")
from qwen4_client import ask_qwen4, Qwen4Client

# Gọi tạo kịch bản / nội dung không giới hạn (tự dọn RAM + bật server nếu chưa chạy):
script = ask_qwen4(
    "Viết phân cảnh đối thoại kịch tính...",
    preset="uncensored_creative",
)
print(script)
```

### Cách 4: Gắn làm AI Coding / Chat Agent (VS Code Continue, Cline, OpenCode, SillyTavern, Claude Code)
- **Chuẩn OpenAI**: Base URL `http://127.0.0.1:8080/v1` · API Key `local-strata` · Model `qwen4-35b-a3b-ud-q3_k_xl`
- **Chuẩn Anthropic**: `ANTHROPIC_BASE_URL=http://127.0.0.1:8080` · `ANTHROPIC_API_KEY=local-strata`

---

## 3. Lệnh quản trị nhanh qua Terminal
```powershell
chcp 65001
python -X utf8 ram_manager.py report     # Xem báo cáo chi tiết RAM, Commit, GPU Watt/Clock & Top App
python -X utf8 ram_manager.py boost      # Dọn & tối ưu RAM nền ngay lập tức (+2-5 GB)
python -X utf8 strata_hub.py start       # Tự dọn RAM + Bật server 4gbVramStrata (--resident-experts)
python -X utf8 strata_hub.py stop        # Tắt server & xả sạch RAM/VRAM
python -X utf8 strata_hub.py open-occt   # Mở phần mềm OCCT tại LocalAI\OCCT\OCCT.exe
python -X utf8 qwen4_client.py -i --preset uncensored_creative  # Chat trực tiếp trên Terminal
```
