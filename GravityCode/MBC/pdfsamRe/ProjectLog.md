# ProjectLog — PDFsam Reborn (`pdfsamRe`)

## [2026-12-16 13:35] Phân tích PDFsam Basic 2.2.1 & Xây dựng bản Python hoàn chỉnh (`PDFsam Py v1.0.0`)

### 1. Kết quả phân tích `source/` (PDFsam Basic 2.2.1 + `pdfsam-console-2.3.1e`)
- **6 module GUI chính trong `source/plugins/`**:
  1. `merge` (`pdfsam-merge-0.7.4.jar`): ghép nhiều PDF, chọn trang từng file (`All`, `2`, `5-23`, `2,5-7,12-`, `10-5`), mật khẩu riêng, AcroForms (`-copyfields`), Bookmark, nhập `.csv`/`.xml` (`fileset`), xuất `.xml`.
  2. `split` (`pdfsam-split-0.5.7.jar`): 7 chế độ (`BURST`, `NSPLIT`, `EVEN`, `ODD`, `SPLIT`, `SIZE`, `BLEVEL` tự quét max bookmark depth), `PrefixParser` (`[BASENAME]`, `[CURRENTPAGE###]`, `[FILENUMBER###offset]`, `[TIMESTAMP]`, `[BOOKMARK_NAME]`), `Same as source` / chọn thư mục.
  3. `mix` (`pdfsam-mix-0.2.0.jar`): trộn xen kẽ 2 PDF (`reversefirst`, `reversesecond`, `step`, `secondstep`).
  4. `rotate` (`pdfsam-rotate-0.0.5.jar`): xoay hàng loạt `90/180/270`, lọc `All/Even/Odd`, prefix `[BASENAME]`/`[TIMESTAMP]`.
  5. `vpagereorder` (`pdfsam-vpagereorder-0.0.7.jar`): lưới thumbnail bất đồng bộ, Zoom, Move Up/Down, Rotate CW/CCW, Delete/Undelete (`Ctrl+Z`), Reverse, Preview phóng to + lưu ảnh trang, `Same as source`.
  6. `vcomposer` (`pdfsam-vcomposer-0.0.8.jar`): mở nhiều PDF theo tab, chọn/ghép trang sang vùng đích ở dưới, reorder/rotate/delete/reverse/preview rồi xuất 1 file.
- **Thành phần hệ thống & console**: Environment Save/Load (`.xml`), Log panel, Settings (ngôn ngữ, âm thanh, xác nhận ghi đè, default working dir, default env), `run-console.bat`, và các lệnh bổ sung (`Encrypt`, `Decrypt`, `DocumentInfo`, `Unpack`).

### 2. Kiến trúc & File đã tạo trong `GravityCode/MBC/pdfsamRe/`
- **Giữ nguyên 100% thư mục `source/` gốc (không sửa/xóa).**
- **Khởi chạy & CLI**:
  - `main.py`, `cli.py`, `Run_PDFsam.bat` (CRLF), `Run_PDFsam_CLI.bat` (CRLF).
- **Hạ tầng (`app/`)**:
  - `app/__init__.py`, `app/bootstrap.py` (tự cài `PyMuPDF`, `customtkinter`, `Pillow`, tùy chọn `tkinterdnd2`), `app/config.py` (`ConfigManager` ghi nguyên tử `config/settings.json` lưu thư mục vào/ra riêng từng module, lịch sử `recent_folders`, tùy chọn module, geometry), `app/i18n.py` (Tiếng Việt mặc định ↔ Tiếng Anh chuyển nóng).
- **PDF Engine (`app/core/`) — PyMuPDF (`import pymupdf`)**:
  - `worker.py`, `page_ranges.py`, `prefix_parser.py`, `pdf_utils.py` (ghi qua `.pdfsam_tmp` + `close_before_replace` + `os.replace` để ghi đè `Same as source` an toàn trên Windows), `job_io.py` (CSV/XML/JSON), `pdf_ops.py` (6 module lõi), `extra_ops.py` (4 module mở rộng: Protect/Unlock, Compress/Optimize, PDF ↔ Images, Metadata & Unpack/Attach).
- **UI Widgets & 12 Panels (`app/ui/`)**:
  - `dnd_helper.py`, `path_picker.py` (kèm nút `🕒` Thư mục gần đây & `OutputOptionsBar`), `pdf_table.py` (`ttk.Treeview` C-engine), `thumbnail_grid.py` (`tk.Canvas` ảo hóa render đa luồng + kéo-thả trực tiếp), `preview_dialog.py`.
  - 12 panels: `merge_panel.py`, `split_panel.py`, `mix_panel.py`, `rotate_panel.py`, `visual_reorder_panel.py`, `visual_composer_panel.py`, `security_panel.py`, `compress_panel.py`, `images_panel.py`, `metadata_panel.py`, `settings_panel.py`, `info_panel.py` trong `main_window.py`.
- **Kiểm thử**: `tests/test_pdfsam_core.py` (10 test suite toàn diện).

### 3. Kết quả kiểm chứng sau chỉnh sửa cuối cùng
- `py_compile`: 37/37 file `.py` biên dịch thành công (exit code 0).
- `unittest discover -s tests -v`: 10/10 test PASS (0 FAIL, 0 ERROR).
- GUI Smoke Test (`MainWindow` mở đủ 12 panel, chuyển VI ↔ EN, chuyển Light ↔ Dark, đóng sạch): PASS (`GUI SMOKE OK`).

---

## [2026-12-16 14:25] Audit Toàn Diện & Sửa Triệt Để 16 Lỗi Thực Tế (Visual Thumbnail, Threading, Layout, i18n, Profiles)

### Các lỗi gốc đã tìm thấy & xử lý
1. **Lỗi trắng khung thumbnail ở Visual Composer / Visual Reorder / PagePreviewDialog**:
   - Nguyên nhân: `class MainWindow(create_root_window().__class__)` tạo ra 2 cửa sổ `tk.Tk()` (ghost root `.`) khiến `ImageTk.PhotoImage(pil)` không truyền `master=self.canvas` bị gắn vào root ma và ném `TclError: image "pyimage2" doesn't exist` ngay ở trang đầu tiên.
   - Đã sửa: Chuyển sang `RootWindowBase` duy nhất trong `dnd_helper.py` + truyền `master=self.canvas` cho mọi `ImageTk.PhotoImage`.
2. **Thread-safety Tkinter (`queue.Queue` + main-thread pump)**:
   - Loại bỏ hoàn toàn việc gọi `.after()` từ worker thread trong `worker.py` và `thumbnail_grid.py`; thay bằng `queue.Queue` được poll định kỳ trên main thread.
3. **Bố cục Visual Composer & Toolbar Overflow**:
   - Thu gọn Log Dock mặc định (chỉ 1 dòng tiến độ, tự bung khi có `ERROR` hoặc khi bấm `Log`) giúp vùng lưới nguồn (`241px`) và lưới ghép (`207px`) cao gấp đôi trước.
   - Sửa `build_grid_toolbar` & `PdfSelectionTable` toolbar thành 2 hàng gọn nhẹ (`overflows_1260: []` trên cả 12 panel).
   - Sửa `scale` khi xoay `90°/270°` / trang khổ ngang Landscape, thêm nền giấy trắng cho thumbnail, thêm placeholder khi lưới rỗng và badge báo lỗi nếu render hỏng.
   - Bổ sung Zoom `+/-`, Xem Lớn, Chọn Hết, Drag & Drop PDF trực tiếp vào khung trên của `VisualComposerPanel`, menu chuột phải *"Thêm trang đã chọn vào bản ghép"*.
4. **Hoàn thiện tính năng & đồng bộ i18n/Theme/Profile**:
   - Thêm `close_before_replace=True` cho `encrypt_pdfs`, `decrypt_pdfs`, `compress_pdfs`; thêm `delete_attachment()` + nút **Trích Mục Chọn** / **Xóa Tệp Chọn** trong `MetadataPanel`.
   - Bổ sung `confirm_overwrite` / `confirm_overwrite_dir` cho Split, Rotate, Security, Compress, PDF→Images, và cảnh báo `Same as source` chưa tick `Ghi đè`.
   - Đầy đủ `export_job_profile()` / `import_job_profile()` cho Lưu/Nạp Hồ Sơ (lưu cả danh sách file & bố cục trang trực quan).
   - Chuyển `SecurityPanel` & `ImagesPanel` sang `CTkSegmentedButton` + cập nhật 100% chuỗi VI/EN (gồm `InfoPanel`, tất cả `messagebox`), thêm `apply_theme()` cho mọi bảng `Treeview`, và hỗ trợ CLI `split -s SPLIT -n 2-5-10`.

### Kết quả kiểm chứng sau khi sửa (Post-Edit)
- `py_compile`: `37/37` file `.py` OK.
- `unittest discover -s tests -v`: **`10/10` PASS** (gồm in-place encrypt/decrypt/compress, `delete_attachment`, CLI `-s SPLIT -n 2`).
- **Real `mainloop()` GUI Audit**:
  - `tk._default_root is app`: OK (0 ghost root).
  - `overflows_1260`: `[]` (0 tràn khung trên cả 12 panel).
  - Visual Composer (`src_canvas_images=4`, `out_canvas_images=4`, `vc_src_grid_h=241`, `vc_out_grid_h=207`) & Visual Reorder (`reo_canvas_images=4` có xoay 90°) + `PagePreviewDialog` (`preview_images=1`) render hoàn hảo với 0 `TclError`.
  - `profile_roundtrip`: OK; VI ↔ EN & Dark ↔ Light trên cả 12 panel: OK.

---

## [2026-12-16 14:40] Sửa Lỗi Phình Dung Lượng (`garbage=4`), Kéo-Thả Chéo Sheet & Hoàn Thiện UX/Parity

### Thay đổi chính
1. **Chống phình dung lượng 3x–8x (`pdf_utils.py`, `pdf_ops.py`, `extra_ops.py`)**:
   - Nâng mặc định `save_pdf(..., garbage=4)` + `join_duplicates=1` trên mọi `insert_pdf(...)` và gộp các đoạn trang liên tiếp trong `compose_pages` (tránh nhân bản font TTF/CJK & ảnh lặp giữa các trang).
   - Giữ & ánh xạ lại Bookmark trong `compose_pages`, bổ sung 3 chế độ Bookmark cho `merge_pdfs` (`keep` / `per_file` / `discard`), `doc.subset_fonts()` trong `compress_pdfs`, `same_as_source` trong `rotate_pdfs`, và `estimate_split_count` trong `split_panel.py`.
2. **Kéo-thả chéo từ Tab nguồn xuống đúng khe của Bản ghép (`thumbnail_grid.py`, `visual_composer_panel.py`)**:
   - Tab nguồn đặt `allow_internal_reorder=False` + `external_drop_target=out_grid` với thẻ nổi (drag ghost), vạch xanh chèn vị trí chính xác và auto-scroll cạnh trên/dưới.
   - Bổ sung dải màu phân biệt 6 file nguồn (`SOURCE_PALETTE`), rút gọn tên thông minh ở giữa (`smart_middle_truncate`), hover tooltip đầy đủ, Undo stack 30 bước (`Ctrl+Z`), `Shift+Delete` xóa hẳn trang, và nút `Chèn tại chọn ↓`.
3. **Preview, Bảng, Đường dẫn UNC & Panel**:
   - `PagePreviewDialog`: lật trang `◀ Trước` / `Sau ▶` (`←` / `→`).
   - `PathPickerFrame`: tự cuộn cuối (`xview_moveto(1.0)`) để luôn thấy tên file ở cuối đường dẫn UNC dài + tooltip đường dẫn đầy đủ.
   - `PdfSelectionTable` & `ImagesPanel`: kéo-thả đổi vị trí dòng bằng chuột + `Alt+Up/Down` + mở file/thư mục.
   - `SplitPanel` & `RotatePanel`: menu chuột phải `PrefixPopupMenu`; `MixPanel`: tổng số trang dự kiến; `MainWindow`: menu chuột phải `JLogPopupMenu` trên Log; `SettingsPanel`: nút mở thư mục `config/`.

### Kết quả kiểm chứng sau khi sửa (Post-Edit)
- `py_compile`: `37/37` file `.py` OK.
- `unittest discover -s tests -v`: **`12/12` PASS** (bao gồm `test_no_file_size_bloat_on_interleaved_compose_and_merge`, `test_merge_bookmark_modes_compose_bookmarks_and_rotate_same_dir`).
- **Real `mainloop()` GUI Test**: `overflows_1260: []`, `cross_grid_dnd_slot1: OK`, `undo_after_drop: OK`, `preview_prev_next: OK`, `smart_middle_truncate` phân biệt rõ `VDMBH-KT… (PL).pdf` vs `VDMBH-KT…62.01.pdf`.
