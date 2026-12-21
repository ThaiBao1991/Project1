# Thư Mục Sao Lưu Theo Yêu Cầu (`backups/`)

Thư mục này dùng để chứa các bản chụp ảnh sao lưu (`snapshot`) của **MakingMovie Studio**.

## Quy Chuẩn Bắt Buộc (On-Demand & Fail-Closed)

1. **Chỉ sao lưu khi bạn chủ động yêu cầu** (`explicit_user_request=True`, bấm nút **Sao Lưu Dự Án** có hộp thoại xác nhận ở Tab 1 trên giao diện, hoặc chạy lệnh CLI `backup --create`). Hệ thống **không bao giờ tự động tạo snapshot ngầm** khi import, chạy test hay render video.
2. **Kiểm định tiêu chuẩn trước khi sao lưu (`Pre-Backup Gate`)**: Bản sao lưu chỉ được phép ghi ra nếu vượt qua toàn bộ kiểm tra:
   - Toàn bộ tệp `.py` vượt qua `py_compile`.
   - Toàn bộ tệp `.js` trong `MakingMovieFlowAddon/` vượt qua `node --check` và `manifest.json` đạt chuẩn Manifest V3.
   - `ProjectLog.md` nhỏ hơn `15 KB` (`< 15,360` byte), mã hóa UTF-8 không BOM.
   - Không rò rỉ tệp khóa bí mật (`_secrets.json`, `_local_bridge_config.json`, `gemini_keys.json`, `.env`, `key.txt`, `quota_tokens.json`).
   - Ổ đĩa đích còn tối thiểu `>= 0.5 GiB` dung lượng trống.
3. **Phạm vi gọn nhẹ**: Chỉ đóng gói mã nguồn (`making_movie/`, `app.py`, `cli.py`, `run_online_flow_test.py`, `*.bat`), `MakingMovieFlowAddon/`, `docs/`, `tests/`, `README.md`, `ProjectLog.md` kèm `manifest.json` mã băm `SHA-256`; loại trừ `.git/`, `__pycache__/`, môi trường ảo, `FlowBrowserProfiles/` và dữ liệu nặng tại `D:\AI\MakingMovieData`.

## Lệnh CLI Sử Dụng Nhanh

```powershell
# Kiểm tra danh sách các bản sao lưu hiện có (0 tạo file mới)
python -X utf8 cli.py backup --list

# Tạo bản sao lưu mới khi bạn muốn chốt mốc ổn định
python -X utf8 cli.py backup --create --label "moc_on_dinh_v4"

# Kiểm tra toàn vẹn mã băm SHA-256 của một bản sao lưu
python -X utf8 cli.py backup --verify "moc_on_dinh_v4"

# Khôi phục ra thư mục đích an toàn
python -X utf8 cli.py backup --restore "moc_on_dinh_v4" --target "D:\KhoiPhuc_MakingMovie"
```
