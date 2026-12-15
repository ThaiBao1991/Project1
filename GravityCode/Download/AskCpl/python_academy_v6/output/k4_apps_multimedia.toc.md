# Giáo trình: Khóa 4: App Đa Nền Tảng (Desktop/Mobile/TUI) + Xem Phim, Nghe Nhạc, Streaming & Đồ Họa Video

- **Lĩnh vực:** Python Desktop/Mobile Applications, Audio/Video Processing & Media Streaming
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 5 Chương · 69 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Xây ứng dụng TUI (Textual), Desktop 60fps (CustomTkinter, PySide6/QML) và đa nền tảng Mobile/Web (Flet/Kivy) rồi đóng gói .exe/.apk
- Làm chủ FFmpeg/PyAV, đồng bộ A/V, Audio DSP (FFT Visualizer, Equalizer 10 băng, librosa, MIDI/Synth)
- Tự hoàn thiện App Nghe Nhạc (LRC, Crossfade, EQ) và App Xem Phim (libmpv/VLC, phụ đề song ngữ, AI auto-sub Whisper)
- Xây dựng Streaming Server (HTTP Range 206, HLS ABR, WebRTC aiortc) và tự động hóa đồ họa/video bằng MoviePy, Manim, Blender bpy

## Chương 1: Chương 1: Ứng Dụng CLI/TUI Hiện Đại & Desktop Nhanh Gọn (`CustomTkinter`) (Day 1–9 · Độ khó 2/5)
> **Mục tiêu:** Xây ứng dụng dòng lệnh giàu đồ họa (TUI) và ứng dụng desktop mượt không giật lag bằng Tkinter/CustomTkinter.
### Unit: CLI/TUI Hiện Đại Với `Typer`, `Rich` & `Textual` (4 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Ứng Dụng CLI Đẹp Mắt Với `Typer` & `Rich`: Bảng, Progress Bar, Tree & Highlight Lỗi
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: TUI Toàn Màn Hình Với `Textual` — Phần 1/3: Widget, TCSS Layout & Phím Tắt
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: TUI Với `Textual` — Phần 2/3: Reactive Attributes, Workers Bất Đồng Bộ & DataTable
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: TUI Với `Textual` — Phần 3/3: Modal Screen, Command Palette & Kiểm Thử Tự Động `Pilot`
### Unit: Desktop Nhanh Gọn & Chống Lag Với `Tkinter` / `CustomTkinter` (5 ngày · chiến lược `component`)
- **Day 5** [concept · 60p · 🖼️ `diagram_mermaid`]: `CustomTkinter`: Grid Responsive, Chế Độ Sáng/Tối & Thiết Kế Đa Khung Hiện Đại
- **Day 6** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kỹ Thuật UI 60fps Không Treo: Danh Sách 10.000 Mục Với `ttk.Treeview` & Lọc Tức Thì
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng An Toàn Trong GUI: Worker Thread + `queue.Queue` + `root.after()`
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vẽ Tương Tác Trên `Canvas`: Biểu Đồ, Kéo Thả & Khung Cắt Ảnh (Crop Box)
- **Day 9** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: So Sánh Kiến Trúc TUI vs Tkinter/CustomTkinter

## Chương 2: Chương 2: Desktop Chuyên Nghiệp (`PySide6`/Qt6), Mobile Đa Nền Tảng (`Flet`/`Kivy`) & Đóng Gói Phát Hành (Day 10–24 · Độ khó 2/5)
> **Mục tiêu:** Xây ứng dụng desktop chuẩn thương mại bằng Qt6, ứng dụng chạy được trên Android/Desktop/Web và đóng gói bộ cài hoàn chỉnh.
### Unit: `PySide6` (Qt6) Chuyên Nghiệp Cho Ứng Dụng Nặng & Đa Phương Tiện (9 ngày · chiến lược `component`)
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: `PySide6` Cốt Lõi — Phần 1/2: `QMainWindow`, Layout Linh Hoạt, Menu/Toolbar & Signal/Slot An Toàn Kiểu
- **Day 11** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `PySide6` — Phần 2/2: Thiết Kế Giao Diện Hiện Đại Với `QSS`, `QIcon` SVG & Biến Đổi Dark/Light Theme
- **Day 12** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc `Model/View` (`QAbstractTableModel` + `QSortFilterProxyModel`)
- **Day 13** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tùy Biến Ô Hiển Thị (`QStyledItemDelegate`), Kéo Thả Tệp (`Drag & Drop`) & Clipboard Đa Định Dạng
- **Day 14** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đa Luồng Chuẩn Qt: `QThreadPool`, `QRunnable`, Worker Signals & Tích Hợp `qasync`
- **Day 15** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiểm Thử Giao Diện Desktop Tự Động Với `pytest-qt` (`qtbot` Mô Phỏng Click, Phím & Chờ Signal)
- **Day 16** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đồ Họa Tùy Chỉnh Với `QPainter` & `QGraphicsView` (Sóng Âm, Thanh Tua & Nút Chuyên Dụng)
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giao Diện Mượt Kiểu Ứng Dụng Hiện Đại Với `Qt Quick / QML` + Python Backend
- **Day 18** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nhúng Giao Diện Web Vào App Desktop (`QWebEngineView` / `pywebview` + `QWebChannel`)
### Unit: Ứng Dụng Đa Nền Tảng Mobile/Desktop (`Flet`/`Kivy`) & Đóng Gói `.exe`/`.apk` (6 ngày · chiến lược `component`)
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: `Flet` (Flutter Bằng Python) — Phần 1/2: Controls, Navigation, Responsive Mobile/Desktop/Web
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `Flet` — Phần 2/2: Quản Lý Trạng Thái, Lưu Trữ Cục Bộ, FilePicker & Đóng Gói `flet build`
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Kivy` & `KivyMD`: KV Language, Cảm Ứng Đa Điểm (Multi-Touch) & Quy Trình `Buildozer` APK
- **Day 22** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Chuyên Nghiệp: `PyInstaller`, `Nuitka` (Biên Dịch C++), Asset Path & Giảm Nhận Nhầm Antivirus
- **Day 23** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Động Cập Nhật Ứng Dụng Desktop, Quản Lý Cấu Hình Người Dùng & Crash Reporter Cục Bộ
- **Day 24** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Chọn Framework App (CTk vs PySide6 vs Flet vs Kivy vs WebView)

## Chương 3: Chương 3: Giải Mã Audio/Video (`FFmpeg`/`PyAV`) & Xử Lý Âm Thanh DSP (Day 25–38 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu cấu trúc tệp phim/nhạc (Container, Codec, Frame, PTS/DTS) và tự xử lý âm thanh số, bộ lọc EQ, MIDI.
### Unit: Bản Chất Media Số, `FFmpeg` Tăng Tốc Phần Cứng & Thư Viện `PyAV` (8 ngày · chiến lược `component`)
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Phim/Nhạc Số: Container (`MP4/MKV/FLAC`), Codec (`H.264/H.265/AV1/Opus`) & `ffprobe`
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `FFmpeg` Filtergraph Nâng Cao: Chèn Logo/Watermark, Cắt Khung, Ghép Phụ Đề Cứng & Chuẩn Hóa Âm Lượng `loudnorm`
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chuyển Mã, Cắt Ghép Không Giảm Chất Lượng (`-c copy`) & Tăng Tốc GPU (`NVENC`/`QSV`/`VAAPI`)
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Giải Mã Từng Khung Hình & Gói Âm Thanh Ở Tầng Thấp Với `PyAV` (Binding Của libav)
- **Day 29** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đóng Gói Lại (Remux) & Tự Mã Hóa Khung Hình NumPy/OpenCV Thành Video MP4 Có Tiếng Bằng `PyAV`
- **Day 30** [concept · 60p · 🖼️ `diagram_mermaid`]: Đồng Bộ Hóa Hình & Tiếng (`PTS`/`DTS`, Timebase & Audio Master Clock)
- **Day 31** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Siêu Dữ Liệu Nhạc/Phim (`mutagen`: ID3v2, Vorbis, MP4) & Ảnh Bìa Album Nhúng
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Cân Bằng Độ Lớn Giữa Các Bài Nhạc (`ReplayGain`) & Nhận Diện Dấu Vân Tay Âm Thanh (`Audio Fingerprinting`)
### Unit: Xử Lý Tín Hiệu Âm Thanh Số (Audio DSP), FFT Visualizer, Equalizer & MIDI (6 ngày · chiến lược `component`)
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Phát & Thu Âm Thanh Độ Trễ Thấp Với `sounddevice` + `soundfile` (Ring Buffer Callback)
- **Day 34** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Đổi Fourier Nhanh (`FFT`), Cửa Sổ Hann & Dựng Thanh Phổ Nhạc 60fps (Spectrum Visualizer)
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Cài Bộ Lọc Âm Thanh Biquad IIR & Equalizer 10 Băng Tần (Bass/Mid/Treble)
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Tích Nhạc Với `librosa`: Dò Nhịp BPM, Hợp Âm, Đổi Tốc Độ Không Méo Giọng (Time-Stretch)
- **Day 37** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Âm Thanh Số (Sine/Saw/Square + ADSR Envelope), `MIDI` (`mido`) & Tách Nhạc AI
- **Day 38** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Toàn Cảnh Chuỗi Xử Lý Media & Audio DSP

## Chương 4: Chương 4: Tự Code App Nghe Nhạc & App Xem Phim Hoàn Chỉnh (Đa Tính Năng) (Day 39–50 · Độ khó 2/5)
> **Mục tiêu:** Ghép giao diện PySide6 với lõi phát media thực chiến để tự tạo ứng dụng nghe nhạc và xem phim như Spotify/VLC thu nhỏ.
### Unit: Xây Ứng Dụng Nghe Nhạc Desktop Hoàn Chỉnh (`PyTune Player`) (5 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 1/5: Kiến Trúc MVC, Quét Thư Viện SQLite & Danh Sách Phát (Playlist/Queue)
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 2/5: Lõi Phát Đa Định Dạng (MP3/FLAC/OGG), Phát Liền Mạch (Gapless) & Crossfade
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 3/5: Giao Diện PySide6, Bìa Album, Sóng Âm & Thanh Trượt Equalizer 10 Băng
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 4/5: Phân Tích Lời Bài Hát Đồng Bộ `.lrc` & Tự Cuộn Karaoke Theo Nhạc
- **Day 43** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: App Nghe Nhạc — Phần 5/5: Thu Nhỏ Khay Hệ Thống (System Tray), Phím Media & Mini-Player
### Unit: Xây Ứng Dụng Xem Phim Chuyên Nghiệp (`PyCinema Player`) (7 ngày · chiến lược `component`)
- **Day 44** [concept · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 1/6: Nhúng Lõi Phát Phần Cứng `libmpv` / `python-vlc` Vào Cửa Sổ PySide6
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 2/6: Thanh Điều Khiển Tự Ẩn (OSD), Phím Tắt Tua ±5s & Xem Trước Thumbnail Khi Rê Chuột
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 3/6: Bộ Xử Lý Phụ Đề `SRT`/`ASS`/`VTT`, Chỉnh Lệch Giờ (±ms) & Song Ngữ
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 4/6: Tích Hợp Tự Động Tạo Phụ Đề Offline Bằng `faster-whisper` (Không Cần Mạng)
- **Day 48** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 5/6: Nhớ Đúng Giây Đang Xem, Đánh Dấu Cảnh Phim & Thư Viện Poster
- **Day 49** [concept · 60p · 🖼️ `diagram_mermaid`]: App Xem Phim — Phần 6/6: Chuyển Kênh Âm Thanh (Thuyết Minh/Gốc), Khuyếch Đại Thoại & A-B Loop Học Ngoại Ngữ
- **Day 50** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Kiến Trúc Ứng Dụng Nghe Nhạc & Xem Phim Desktop

## Chương 5: Chương 5: Streaming Server (HLS/DASH/WebRTC), Đồ Họa Video/3D Bằng Code & Capstone Khóa 4 (Day 51–69 · Độ khó 2/5)
> **Mục tiêu:** Tự dựng máy chủ phát phim/nhạc qua mạng nội bộ/Web như Netflix/Spotify mini và tự động hóa video/3D bằng Python.
### Unit: Máy Chủ Phát Phim & Nhạc Trực Tuyến (`HTTP Range`, `HLS`/`DASH` ABR & `WebRTC`) (5 ngày · chiến lược `component`)
- **Day 51** [concept · 60p · 🖼️ `diagram_mermaid`]: Truyền Phát Video/Nhạc Chuẩn `HTTP 206 Partial Content` (Range Requests) Với `FastAPI`
- **Day 52** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phát Phim Đa Độ Phân Giải `HLS` (`.m3u8` + `.ts`/fMP4) & Adaptive Bitrate (`360p/720p/1080p`)
- **Day 53** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Tạo Kênh Livestream Cục Bộ (Low-Latency HLS / RTMP Ingest) & Quản Lý Băng Thông
- **Day 54** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Truyền Video/Âm Thanh Độ Trễ Siêu Thấp (< 200ms) Với `WebRTC` (`aiortc`)
- **Day 55** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xem Phim Chung Đồng Bộ Nhiều Thiết Bị (Watch-Party WebSocket Sync)
### Unit: Tạo Video, Hoạt Hình Toán Học & Đồ Họa 3D Bằng Code (`MoviePy`, `Manim`, `Blender bpy`) (4 ngày · chiến lược `component`)
- **Day 56** [concept · 60p · 🖼️ `diagram_mermaid`]: Tạo Đồ Họa, Poster, Watermark & Thẻ Học Tự Động Với `Pillow` (`PIL`)
- **Day 57** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Dựng Video Tự Động Bằng Code Với `MoviePy` / `FFmpeg-python`
- **Day 58** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hoạt Hình Giải Thích Toán Học & AI (Kiểu 3Blue1Brown) Với `Manim`
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Điều Khiển Đồ Họa 3D Chuyên Nghiệp Với `Blender Python API` (`bpy`)
### Unit: Capstone Khóa 4 (10 Ngày): Hệ Sinh Thái Media Gia Đình `HomeStream Studio` (Server + App Xem Phim/Nghe Nhạc) (10 ngày · chiến lược `component`)
- **Day 60** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 1/10: Thiết Kế Kiến Trúc `HomeStream Studio` (Server + Desktop + Web Mobile)
- **Day 61** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 2/10: Bộ Quét Thư Mục Media Tự Động (`ffprobe` + `mutagen` + Thumbnail PyAV)
- **Day 62** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 3/10: Máy Chủ Streaming `FastAPI` (HTTP 206 Range + HLS ABR + Signed Token)
- **Day 63** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 4/10: Ứng Dụng Desktop `PySide6` — Giao Diện Thư Viện Phim & Nhạc 60fps
- **Day 64** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 5/10: Tích Hợp Trình Phát Phim (`libmpv`/`VLC`) + Trình Nghe Nhạc (EQ + FFT + LRC)
- **Day 65** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 6/10: Tích Hợp Tự Tạo Phụ Đề AI Offline (`Whisper`) & Phụ Đề Song Ngữ
- **Day 66** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 7/10: Giao Diện Web/Mobile Responsive (`Flet` Hoặc HTML5+HTMX) + Watch-Party
- **Day 67** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 8/10: Đồng Bộ Vị Trí Đang Xem Giữa Desktop & Điện Thoại + Playlist Thông Minh
- **Day 68** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 9/10: Kiểm Thử Toàn Diện (API Range, Subtitles, LRC, UI) & Tối Ưu RAM
- **Day 69** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 4 — Ngày 10/10: Đóng Gói Thành Ứng Dụng `.exe` Độc Lập & Tổng Kết Khóa 4
