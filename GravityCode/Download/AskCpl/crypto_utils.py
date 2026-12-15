import hashlib
import io
import os
import shutil
import struct
import tempfile
import zipfile

from cryptography.exceptions import InvalidTag
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

# Chunk size tối ưu cho I/O hiện đại (4MB thay vì 64KB)
_CHUNK = 4 * 1024 * 1024
_SPOOL_LIMIT_BYTES = 200 * 1024 * 1024

# Authenticated v2 container header: MAGIC(8) + SALT(16) + NONCE(12) + AES-256-GCM ciphertext + TAG(16)
_MAGIC_V2 = b"ASKCPL2\x00"
_PBKDF2_ITERS = 200_000


def get_aes_key(password: str) -> bytes:
    """Legacy v1 SHA-256 AES-256 key derivation (kept for backward compatibility)."""
    return hashlib.sha256(password.encode("utf-8")).digest()


def _derive_v2_key(password: str, salt: bytes) -> bytes:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, _PBKDF2_ITERS, dklen=32)


def _make_cipher(key: bytes, iv: bytes, mode="decrypt"):
    cipher = Cipher(algorithms.AES(key), modes.CTR(iv), backend=default_backend())
    return cipher.decryptor() if mode == "decrypt" else cipher.encryptor()


def _stream_encrypt(fin, fout, password: str, *, version: int = 2):
    """Mã hoá stream từ fin sang fout.

    Mặc định dùng định dạng v2 có xác thực (`PBKDF2-HMAC-SHA256` + `AES-256-GCM` theo từng chunk có AAD
    gắn số thứ tự chunk, chống giả mạo và không cần giữ toàn bộ file trong RAM).
    """
    if version == 1:
        key = get_aes_key(password)
        iv = os.urandom(16)
        enc = _make_cipher(key, iv, "encrypt")
        fout.write(iv)
        while True:
            chunk = fin.read(_CHUNK)
            if not chunk:
                break
            fout.write(enc.update(chunk))
        fout.write(enc.finalize())
        return

    salt = os.urandom(16)
    base_nonce = os.urandom(8)
    key = _derive_v2_key(password, salt)
    fout.write(_MAGIC_V2)
    fout.write(salt)
    fout.write(base_nonce)
    chunk_idx = 0
    while True:
        chunk = fin.read(_CHUNK)
        if not chunk:
            break
        nonce = base_nonce + struct.pack(">I", chunk_idx)
        enc = Cipher(algorithms.AES(key), modes.GCM(nonce), backend=default_backend()).encryptor()
        enc.authenticate_additional_data(struct.pack(">Q", chunk_idx))
        ct = enc.update(chunk) + enc.finalize()
        fout.write(struct.pack(">I", len(ct)))
        fout.write(ct)
        fout.write(enc.tag)
        chunk_idx += 1
    # Sentinel 0-length end marker authenticated with final chunk count
    eof_nonce = base_nonce + struct.pack(">I", chunk_idx)
    enc = Cipher(algorithms.AES(key), modes.GCM(eof_nonce), backend=default_backend()).encryptor()
    enc.authenticate_additional_data(b"EOF" + struct.pack(">Q", chunk_idx))
    enc.finalize()
    fout.write(struct.pack(">I", 0))
    fout.write(enc.tag)


def _stream_decrypt(fin, fout, password: str):
    """Giải mã stream từ fin sang fout — tự động hỗ trợ cả v2 (AES-GCM) và v1 (AES-CTR cũ)."""
    head = fin.read(8)
    if len(head) < 8:
        raise ValueError("File quá ngắn hoặc bị hỏng.")

    if head == _MAGIC_V2:
        salt = fin.read(16)
        base_nonce = fin.read(8)
        if len(salt) < 16 or len(base_nonce) < 8:
            raise ValueError("Header tệp v2 bị hỏng.")
        key = _derive_v2_key(password, salt)
        chunk_idx = 0
        try:
            while True:
                len_bytes = fin.read(4)
                if len(len_bytes) < 4:
                    raise ValueError("Tệp bị cắt ngang bất thường.")
                ct_len = struct.unpack(">I", len_bytes)[0]
                nonce = base_nonce + struct.pack(">I", chunk_idx)
                if ct_len == 0:
                    tag = fin.read(16)
                    if len(tag) < 16:
                        raise ValueError("Thiếu chữ ký xác thực cuối tệp.")
                    dec = Cipher(algorithms.AES(key), modes.GCM(nonce, tag), backend=default_backend()).decryptor()
                    dec.authenticate_additional_data(b"EOF" + struct.pack(">Q", chunk_idx))
                    dec.finalize()
                    return
                ct = fin.read(ct_len)
                tag = fin.read(16)
                if len(ct) < ct_len or len(tag) < 16:
                    raise ValueError("Khối dữ liệu mã hóa bị cắt ngang.")
                dec = Cipher(algorithms.AES(key), modes.GCM(nonce, tag), backend=default_backend()).decryptor()
                dec.authenticate_additional_data(struct.pack(">Q", chunk_idx))
                fout.write(dec.update(ct) + dec.finalize())
                chunk_idx += 1
        except InvalidTag:
            raise ValueError("Sai mật khẩu hoặc dữ liệu đã bị thay đổi/hỏng.")

    # Legacy v1 AES-CTR: head chứa 8 byte đầu của IV 16 byte
    rest_iv = fin.read(8)
    if len(rest_iv) < 8:
        raise ValueError("File quá ngắn hoặc bị hỏng.")
    iv = head + rest_iv
    key = get_aes_key(password)
    dec = _make_cipher(key, iv, "decrypt")
    while True:
        chunk = fin.read(_CHUNK)
        if not chunk:
            break
        fout.write(dec.update(chunk))
    fout.write(dec.finalize())


# --------------------------------------------------------------------------- #
#  PUBLIC API                                                                 #
# --------------------------------------------------------------------------- #
def encrypt_folder(folder_path: str, output_file: str, password: str):
    if not os.path.exists(folder_path):
        raise FileNotFoundError(f"Thư mục không tồn tại: {folder_path}")

    temp_zip_fd, temp_zip_path = tempfile.mkstemp(suffix=".zip")
    os.close(temp_zip_fd)
    try:
        shutil.make_archive(temp_zip_path[:-4], "zip", folder_path)
        with open(temp_zip_path, "rb") as fin, open(output_file, "wb") as fout:
            _stream_encrypt(fin, fout, password)
    finally:
        if os.path.exists(temp_zip_path):
            os.remove(temp_zip_path)


def decrypt_file(input_file: str, output_folder: str, password: str):
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File không tồn tại: {input_file}")
    os.makedirs(output_folder, exist_ok=True)

    temp_zip_fd, temp_zip_path = tempfile.mkstemp(suffix=".zip")
    os.close(temp_zip_fd)
    try:
        with open(input_file, "rb") as fin, open(temp_zip_path, "wb") as fout:
            _stream_decrypt(fin, fout, password)
        try:
            shutil.unpack_archive(temp_zip_path, output_folder, "zip")
        except Exception:
            raise ValueError("Sai mật khẩu hoặc file bị hỏng.")
    finally:
        if os.path.exists(temp_zip_path):
            os.remove(temp_zip_path)


def decrypt_to_memory(input_file: str, password: str, max_size_mb: float = 500.0) -> tuple:
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File không tồn tại: {input_file}")

    file_size_mb = os.path.getsize(input_file) / (1024 * 1024)
    if file_size_mb > max_size_mb:
        path = decrypt_to_zip(input_file, password)
        return path, False

    buf = io.BytesIO()
    with open(input_file, "rb") as fin:
        _stream_decrypt(fin, buf, password)
    buf.seek(0)

    try:
        with zipfile.ZipFile(buf, "r"):
            pass
    except zipfile.BadZipFile:
        raise ValueError("Sai mật khẩu hoặc file bị hỏng.")
    buf.seek(0)
    return buf, True


def decrypt_to_zip(input_file: str, password: str) -> str:
    if not os.path.exists(input_file):
        raise FileNotFoundError(f"File không tồn tại: {input_file}")

    temp_zip_fd, temp_zip_path = tempfile.mkstemp(suffix=".zip")
    os.close(temp_zip_fd)
    try:
        with open(input_file, "rb") as fin, open(temp_zip_path, "wb") as fout:
            _stream_decrypt(fin, fout, password)
        try:
            with zipfile.ZipFile(temp_zip_path, "r"):
                pass
        except zipfile.BadZipFile:
            raise ValueError("Sai mật khẩu hoặc file bị hỏng.")
        return temp_zip_path
    except Exception:
        if os.path.exists(temp_zip_path):
            os.remove(temp_zip_path)
        raise


def encrypt_from_zip_and_folder(
    old_zip_source,
    folder_path: str,
    output_file: str,
    password: str,
    deleted_files: set = None,
):
    if deleted_files is None:
        deleted_files = set()

    if isinstance(old_zip_source, (str, bytes, os.PathLike)):
        if not os.path.exists(old_zip_source):
            raise FileNotFoundError(f"File zip gốc không tồn tại: {old_zip_source}")
        def _open_old():
            return zipfile.ZipFile(old_zip_source, "r")
    else:
        def _open_old():
            old_zip_source.seek(0)
            return zipfile.ZipFile(old_zip_source, "r")

    updated_files = set()
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            abs_path = os.path.join(root, file)
            rel_path = os.path.relpath(abs_path, folder_path)
            updated_files.add(rel_path.replace(os.sep, "/"))

    # SpooledTemporaryFile tự động xả sang đĩa tạm khi vượt 200 MB để chống OOM
    with tempfile.SpooledTemporaryFile(max_size=_SPOOL_LIMIT_BYTES, mode="w+b") as zip_buf:
        with zipfile.ZipFile(zip_buf, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as new_zip:
            for root, dirs, files in os.walk(folder_path):
                for file in files:
                    abs_path = os.path.join(root, file)
                    rel_path = os.path.relpath(abs_path, folder_path)
                    new_zip.write(abs_path, rel_path)

            with _open_old() as old_zip:
                for item in old_zip.infolist():
                    if (
                        item.filename in updated_files
                        or item.filename in deleted_files
                        or item.filename.endswith("/")
                    ):
                        continue
                    with old_zip.open(item) as src, new_zip.open(item, "w") as dst:
                        shutil.copyfileobj(src, dst, _CHUNK)

        zip_buf.seek(0)
        with open(output_file, "wb") as fout:
            _stream_encrypt(zip_buf, fout, password)
