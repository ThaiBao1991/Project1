# Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python

> **Mã khóa:** `k6_blockchain_web3` · **Tổng số ngày:** 54 ngày (~60 phút/ngày)
> **Tiên quyết khóa:** k1_core_library
> **Mục tiêu:** Đi từ bản chất toán học mật mã (SHA-256, AES-GCM, secp256k1, ECDSA/Ed25519, BIP-39, Merkle/MPT) đến tự xây mạng Blockchain P2P (UTXO/Account, PoW/PoS, Fork/Reorg, SPV), tự lập trình ZK-SNARK (R1CS/QAP/Groth16) và phát triển/kiểm toán phòng thủ Smart Contract Vyper, Web3.py & Solana.

> **Lưu ý phần cứng / môi trường:** 100% bài học chạy cục bộ trên máy cá nhân thông thường (Anvil/Titanoboa/Localnet) — không cần nạp tiền thật hay kết nối Mainnet. | Mọi bài kiểm toán bảo mật tuân thủ tuyệt đối nguyên tắc phòng thủ 100% trong phòng lab cục bộ.

# Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python

## Day 1 — Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Hàm Băm Mật Mã, Xác Thực Thông Điệp & Mã Hóa Đối Xứng An Toàn | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thí nghiệm thay đổi 1 bit đầu vào làm đảo ~50% bit đầu ra; phân biệt SHA3-256 chuẩn NIST vs Keccak-256 của Ethereum.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 2: Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id` (Dùng `hmac.compare_digest` chống rò rỉ thời gian so sánh và biến mật khẩu người dùng thành khóa mã hóa ví an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `hash_integrity_lab.py` đo hiệu ứng tuyết lở, kiểm tra toàn vẹn tệp và tính mã băm Keccak-256
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `hash_integrity_lab.py` đo hiệu ứng tuyết lở, kiểm tra toàn vẹn tệp và tính mã băm Keccak-256; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thí nghiệm thay đổi 1 bit đầu vào làm đảo ~50% bit đầu ra; phân biệt SHA3-256 chuẩn NIST v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thí nghiệm thay đổi 1 bit đầu vào làm đảo ~50% bit đầu ra
- Bài 2: phân biệt SHA3-256 chuẩn NIST vs Keccak-256 của Ethereum.
- Sản phẩm đầu ra kiểm chứng: Công cụ `hash_integrity_lab.py` đo hiệu ứng tuyết lở, kiểm tra toàn vẹn tệp và tính mã băm Keccak-256

**Tags:** #k6_blockchain_web3 #day1 #sha256 #keccak256 #cryptographic_hash

---

## Day 2 — Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Hàm Băm Mật Mã, Xác Thực Thông Điệp & Mã Hóa Đối Xứng An Toàn | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng `hmac.compare_digest` chống rò rỉ thời gian so sánh và biến mật khẩu người dùng thành khóa mã hóa ví an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm): Thí nghiệm thay đổi 1 bit đầu vào làm đảo ~50% bit đầu ra; phân biệt SHA3-256 chuẩn NIST vs Keccak-2
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 3: Mã Hóa Xác Thực Hiện Đại `AEAD` (`AES-256-GCM` & `ChaCha20-Poly1305`) & Nguyên Tắc Không Tái Dùng Nonce (Hiểu tại sao chế độ ECB/CBC thô dễ bị chỉnh sửa bản mã; dùng thư viện `cryptography` tạo tệp mã hóa chống giả mạo.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `wallet_keystore_kdf.py` mã hóa khóa riêng bằng Argon2id/scrypt theo chuẩn Keystore JSON v3
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `wallet_keystore_kdf.py` mã hóa khóa riêng bằng Argon2id/scrypt theo chuẩn Keystore JSON v3; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng `hmac.compare_digest` chống rò rỉ thời gian so sánh và biến mật khẩu người dùng thành
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng `hmac.compare_digest` chống rò rỉ thời gian so sánh và biến mật khẩu người dùng thành khóa mã hóa ví an toàn.
- Bài 2: Triển khai & kiểm chứng Module `wallet_keystore_kdf.py` mã hóa khóa riêng bằng Argon2id/scrypt theo chuẩn Keystore JSON v3
- Sản phẩm đầu ra kiểm chứng: Module `wallet_keystore_kdf.py` mã hóa khóa riêng bằng Argon2id/scrypt theo chuẩn Keystore JSON v3

**Tags:** #k6_blockchain_web3 #day2 #hmac #argon2id #kdf

---

## Day 3 — Mã Hóa Xác Thực Hiện Đại `AEAD` (`AES-256-GCM` & `ChaCha20-Poly1305`) & Nguyên Tắc Không Tái Dùng Nonce
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Hàm Băm Mật Mã, Xác Thực Thông Điệp & Mã Hóa Đối Xứng An Toàn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu tại sao chế độ ECB/CBC thô dễ bị chỉnh sửa bản mã; dùng thư viện `cryptography` tạo tệp mã hóa chống giả mạo.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm): Thí nghiệm thay đổi 1 bit đầu vào làm đảo ~50% bit đầu ra; phân biệt SHA3-256 chuẩn NIST vs Keccak-2; Day 2 (Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id`): Dùng `hmac.compare_digest` chống rò rỉ thời gian so sánh và biến mật khẩu người dùng thành khóa mã h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 4: Số Học Đồng Dư, Định Lý Fermat/Euler & Tự Lập Trình `RSA` (Kèm Cảnh Báo Padding `OAEP`/`PSS`) (Cài thuật toán Euclid mở rộng tìm nghịch đảo modulo, sinh khóa RSA giáo dục và giải thích lý do thực tế phải dùng OAEP/P)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Tiện ích `vault_aead_cipher.py` mã hóa/giải mã tệp tin kèm phát hiện tức thì nếu bị sửa dù chỉ 1 byte
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Tiện ích `vault_aead_cipher.py` mã hóa/giải mã tệp tin kèm phát hiện tức thì nếu bị sửa dù chỉ 1 byte; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu tại sao chế độ ECB/CBC thô dễ bị chỉnh sửa bản mã; dùng thư viện `cryptography` tạo t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mã Hóa Xác Thực Hiện Đại `AEAD` (`AES-256-GCM` & `ChaCha20-Poly1305`) & Nguyên Tắc Không Tái Dùng Nonce
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu tại sao chế độ ECB/CBC thô dễ bị chỉnh sửa bản mã
- Bài 2: dùng thư viện `cryptography` tạo tệp mã hóa chống giả mạo.
- Sản phẩm đầu ra kiểm chứng: Tiện ích `vault_aead_cipher.py` mã hóa/giải mã tệp tin kèm phát hiện tức thì nếu bị sửa dù chỉ 1 byte

**Tags:** #k6_blockchain_web3 #day3 #aes_gcm #chacha20 #aead

---

## Day 4 — Số Học Đồng Dư, Định Lý Fermat/Euler & Tự Lập Trình `RSA` (Kèm Cảnh Báo Padding `OAEP`/`PSS`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Hàm Băm Mật Mã, Xác Thực Thông Điệp & Mã Hóa Đối Xứng An Toàn | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài thuật toán Euclid mở rộng tìm nghịch đảo modulo, sinh khóa RSA giáo dục và giải thích lý do thực tế phải dùng OAEP/PSS.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 1 (Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm): Thí nghiệm thay đổi 1 bit đầu vào làm đảo ~50% bit đầu ra; phân biệt SHA3-256 chuẩn NIST vs Keccak-2; Day 2 (Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id`): Dùng `hmac.compare_digest` chống rò rỉ thời gian so sánh và biến mật khẩu người dùng thành khóa mã h; Day 3 (Mã Hóa Xác Thực Hiện Đại `AEAD` (`AES-256-GCM` & `ChaCha20-Poly1305`) & Nguyên Tắc Không Tái Dùng Nonce): Hiểu tại sao chế độ ECB/CBC thô dễ bị chỉnh sửa bản mã; dùng thư viện `cryptography` tạo tệp mã hóa 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `rsa_math_from_scratch.py` sinh cặp khóa nhỏ minh họa toán học + so sánh với `cryptography` OAEP chuẩn sản xuất
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `rsa_math_from_scratch.py` sinh cặp khóa nhỏ minh họa toán học + so sánh với `cryptography` OAEP chuẩn sản xuất; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài thuật toán Euclid mở rộng tìm nghịch đảo modulo, sinh khóa RSA giáo dục và giải thích
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Số Học Đồng Dư, Định Lý Fermat/Euler & Tự Lập Trình `RSA` (Kèm Cảnh Báo Padding `OAEP`/`PSS`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài thuật toán Euclid mở rộng tìm nghịch đảo modulo, sinh khóa RSA giáo dục và giải thích lý do thực tế phải dùng OAEP/PSS.
- Bài 2: Triển khai & kiểm chứng Script `rsa_math_from_scratch.py` sinh cặp khóa nhỏ minh họa toán học + so sánh với `cryptography` OAEP chuẩn sản xuất
- Sản phẩm đầu ra kiểm chứng: Script `rsa_math_from_scratch.py` sinh cặp khóa nhỏ minh họa toán học + so sánh với `cryptography` OAEP chuẩn sản xuất

**Tags:** #k6_blockchain_web3 #day4 #modular_arithmetic #rsa #number_theory

---

## Day 5 — Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ khóa riêng 256-bit.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 6: Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k` (Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn an toàn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `secp256k1_pure.py` tự tính khóa công khai khớp 100% vector kiểm thử chuẩn Bitcoin/Ethereum
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `secp256k1_pure.py` tự tính khóa công khai khớp 100% vector kiểm thử chuẩn Bitcoin/Ethereum; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ khóa riêng 256-bit.
- Bài 2: Triển khai & kiểm chứng Module `secp256k1_pure.py` tự tính khóa công khai khớp 100% vector kiểm thử chuẩn Bitcoin/Ethereum
- Sản phẩm đầu ra kiểm chứng: Module `secp256k1_pure.py` tự tính khóa công khai khớp 100% vector kiểm thử chuẩn Bitcoin/Ethereum

**Tags:** #k6_blockchain_web3 #day5 #ecc #secp256k1 #finite_field

---

## Day 6 — Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn an toàn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python): Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ khóa riêng 2
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 7: Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum) (Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự địa chỉ ví.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `signature_safety_lab.py` ký/xác minh giao dịch với `coincurve`/`PyNaCl` và bài học kiểm chứng lỗi trùng nonce
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `signature_safety_lab.py` ký/xác minh giao dịch với `coincurve`/`PyNaCl` và bài học kiểm chứng lỗi trùng nonce; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn an toàn.
- Bài 2: Triển khai & kiểm chứng Demo `signature_safety_lab.py` ký/xác minh giao dịch với `coincurve`/`PyNaCl` và bài học kiểm chứng lỗi trùng nonce
- Sản phẩm đầu ra kiểm chứng: Demo `signature_safety_lab.py` ký/xác minh giao dịch với `coincurve`/`PyNaCl` và bài học kiểm chứng lỗi trùng nonce

**Tags:** #k6_blockchain_web3 #day6 #ecdsa #ed25519 #rfc6979

---

## Day 7 — Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự địa chỉ ví.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python): Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ khóa riêng 2; Day 6 (Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`): Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 8: Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44` (Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed duy nhất.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `multi_chain_address.py` sinh địa chỉ chuẩn xác cho Bitcoin Bech32 và Ethereum EIP-55 kèm kiểm định checksum
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `multi_chain_address.py` sinh địa chỉ chuẩn xác cho Bitcoin Bech32 và Ethereum EIP-55 kèm kiểm định checksum; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự địa chỉ ví.
- Bài 2: Triển khai & kiểm chứng Module `multi_chain_address.py` sinh địa chỉ chuẩn xác cho Bitcoin Bech32 và Ethereum EIP-55 kèm kiểm định checksum
- Sản phẩm đầu ra kiểm chứng: Module `multi_chain_address.py` sinh địa chỉ chuẩn xác cho Bitcoin Bech32 và Ethereum EIP-55 kèm kiểm định checksum

**Tags:** #k6_blockchain_web3 #day7 #eip55 #bech32 #base58check

---

## Day 8 — Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed duy nhất.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python): Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ khóa riêng 2; Day 6 (Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`): Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn ; Day 7 (Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)): Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 9: Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$ (Tổ chức hàng nghìn giao dịch thành 1 gốc `merkle_root` 32 byte và chứng minh 1 giao dịch thuộc khối không cần tải toàn b)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `hd_wallet_bip39.py` tạo cụm 12 từ chuẩn, dẫn xuất nhiều tài khoản `m/44'/60'/0'/0/i` và kiểm thử vector BIP
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `hd_wallet_bip39.py` tạo cụm 12 từ chuẩn, dẫn xuất nhiều tài khoản `m/44'/60'/0'/0/i` và kiểm thử vector BIP; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed duy nhất.
- Bài 2: Triển khai & kiểm chứng Công cụ `hd_wallet_bip39.py` tạo cụm 12 từ chuẩn, dẫn xuất nhiều tài khoản `m/44'/60'/0'/0/i` và kiểm thử vector BIP
- Sản phẩm đầu ra kiểm chứng: Công cụ `hd_wallet_bip39.py` tạo cụm 12 từ chuẩn, dẫn xuất nhiều tài khoản `m/44'/60'/0'/0/i` và kiểm thử vector BIP

**Tags:** #k6_blockchain_web3 #day8 #bip39 #bip32 #hd_wallet

---

## Day 9 — Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổ chức hàng nghìn giao dịch thành 1 gốc `merkle_root` 32 byte và chứng minh 1 giao dịch thuộc khối không cần tải toàn bộ khối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 5 (Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python): Cài toán học trường hữu hạn $y^2 \equiv x^3 + 7 \pmod p$ để tự suy ra khóa công khai từ khóa riêng 2; Day 6 (Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`): Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn ; Day 7 (Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)): Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự; Day 8 (Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`): Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed duy nhất.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 10: Cấu Trúc Lưu Trạng Thái `Merkle Patricia Trie (MPT)` Của Ethereum & Định Hướng `Verkle Tree` (Hiểu cách Ethereum lưu số dư/bộ nhớ hợp đồng toàn cầu thành một mã băm `stateRoot` duy nhất có thể cập nhật nhanh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `merkle_engine.py` xây cây, xuất bằng chứng Merkle Proof và xác minh bằng chứng dưới 1ms
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `merkle_engine.py` xây cây, xuất bằng chứng Merkle Proof và xác minh bằng chứng dưới 1ms; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổ chức hàng nghìn giao dịch thành 1 gốc `merkle_root` 32 byte và chứng minh 1 giao dịch t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổ chức hàng nghìn giao dịch thành 1 gốc `merkle_root` 32 byte và chứng minh 1 giao dịch thuộc khối không cần tải toàn bộ khối.
- Bài 2: Triển khai & kiểm chứng Thư viện `merkle_engine.py` xây cây, xuất bằng chứng Merkle Proof và xác minh bằng chứng dưới 1ms
- Sản phẩm đầu ra kiểm chứng: Thư viện `merkle_engine.py` xây cây, xuất bằng chứng Merkle Proof và xác minh bằng chứng dưới 1ms

**Tags:** #k6_blockchain_web3 #day9 #merkle_tree #merkle_proof #data_integrity

---

## Day 10 — Cấu Trúc Lưu Trạng Thái `Merkle Patricia Trie (MPT)` Của Ethereum & Định Hướng `Verkle Tree`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách Ethereum lưu số dư/bộ nhớ hợp đồng toàn cầu thành một mã băm `stateRoot` duy nhất có thể cập nhật nhanh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 6 (Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`): Mô phỏng thảm họa tái dùng số ngẫu nhiên `k` làm lộ khóa riêng (sự cố PS3/ví cổ) và cài ký số chuẩn ; Day 7 (Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)): Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự; Day 8 (Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`): Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed duy nhất.; Day 9 (Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$): Tổ chức hàng nghìn giao dịch thành 1 gốc `merkle_root` 32 byte và chứng minh 1 giao dịch thuộc khối 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 11: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Mật Mã Học Nền Tảng Cho Blockchain (Hệ thống hóa lựa chọn thuật toán (SHA-256 vs Argon2, AES-GCM, ECDSA vs Ed25519, BIP-39, Merkle) qua 15 bài tập kèm đáp á)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Cài đặt rút gọn `mini_patricia_trie.py` hỗ trợ chèn/cập nhật khóa-giá trị và tính nhất quán `state_root`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Cài đặt rút gọn `mini_patricia_trie.py` hỗ trợ chèn/cập nhật khóa-giá trị và tính nhất quán `state_root`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách Ethereum lưu số dư/bộ nhớ hợp đồng toàn cầu thành một mã băm `stateRoot` duy nhấ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cấu Trúc Lưu Trạng Thái `Merkle Patricia Trie (MPT)` Của Ethereum & Định Hướng `Verkle Tree`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách Ethereum lưu số dư/bộ nhớ hợp đồng toàn cầu thành một mã băm `stateRoot` duy nhất có thể cập nhật nhanh.
- Bài 2: Triển khai & kiểm chứng Cài đặt rút gọn `mini_patricia_trie.py` hỗ trợ chèn/cập nhật khóa-giá trị và tính nhất quán `state_root`
- Sản phẩm đầu ra kiểm chứng: Cài đặt rút gọn `mini_patricia_trie.py` hỗ trợ chèn/cập nhật khóa-giá trị và tính nhất quán `state_root`

**Tags:** #k6_blockchain_web3 #day10 #merkle_patricia_trie #state_root #verkle

---

## Day 11 — Ôn Tập Tích Lũy Chương 1: Tổng Hợp Mật Mã Học Nền Tảng Cho Blockchain
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python | Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa lựa chọn thuật toán (SHA-256 vs Argon2, AES-GCM, ECDSA vs Ed25519, BIP-39, Merkle) qua 15 bài tập kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 7 (Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)): Nén khóa công khai 33-byte, băm RIPEMD160/Keccak-256 và mã hóa checksum giúp phát hiện gõ nhầm ký tự; Day 8 (Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`): Sinh cụm từ khôi phục từ entropy chuẩn `secrets`, tạo cây hàng triệu địa chỉ từ 1 cụm seed duy nhất.; Day 9 (Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$): Tổ chức hàng nghìn giao dịch thành 1 gốc `merkle_root` 32 byte và chứng minh 1 giao dịch thuộc khối ; Day 10 (Cấu Trúc Lưu Trạng Thái `Merkle Patricia Trie (MPT)` Của Ethereum & Định Hướng `Verkle Tree`): Hiểu cách Ethereum lưu số dư/bộ nhớ hợp đồng toàn cầu thành một mã băm `stateRoot` duy nhất có thể c
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ test `test_crypto_primitives.py` xác minh toàn bộ vector kiểm thử chuẩn của chương 1
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ test `test_crypto_primitives.py` xác minh toàn bộ vector kiểm thử chuẩn của chương 1; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa lựa chọn thuật toán (SHA-256 vs Argon2, AES-GCM, ECDSA vs Ed25519, BIP-39, Me
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Mật Mã Học Nền Tảng Cho Blockchain
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa lựa chọn thuật toán (SHA-256 vs Argon2, AES-GCM, ECDSA vs Ed25519, BIP-39, Merkle) qua 15 bài tập kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Bộ test `test_crypto_primitives.py` xác minh toàn bộ vector kiểm thử chuẩn của chương 1
- Sản phẩm đầu ra kiểm chứng: Bộ test `test_crypto_primitives.py` xác minh toàn bộ vector kiểm thử chuẩn của chương 1

**Tags:** #k6_blockchain_web3 #day11 #review #cryptography #merkle

---

# Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python

## Day 12 — Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó và nonce.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 13: Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend) (Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu ra + phí.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `chain_core.py` tạo chuỗi khối, lưu đĩa bằng SQLite và phát hiện tức thì bất kỳ sửa đổi nào ở khối cũ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `chain_core.py` tạo chuỗi khối, lưu đĩa bằng SQLite và phát hiện tức thì bất kỳ sửa đổi nào ở khối cũ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó và nonce.
- Bài 2: Triển khai & kiểm chứng Module `chain_core.py` tạo chuỗi khối, lưu đĩa bằng SQLite và phát hiện tức thì bất kỳ sửa đổi nào ở khối cũ
- Sản phẩm đầu ra kiểm chứng: Module `chain_core.py` tạo chuỗi khối, lưu đĩa bằng SQLite và phát hiện tức thì bất kỳ sửa đổi nào ở khối cũ

**Tags:** #k6_blockchain_web3 #day12 #blockchain_core #block_header #genesis

---

## Day 13 — Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu ra + phí.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 12 (Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi): Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó và nonce.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 14: Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas (So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contract) với quản lý nonce tuần tự.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `utxo_ledger.py` tạo/xác minh giao dịch UTXO có trả tiền thối và chặn triệt để double-spend
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `utxo_ledger.py` tạo/xác minh giao dịch UTXO có trả tiền thối và chặn triệt để double-spend; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >=
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu ra + phí.
- Bài 2: Triển khai & kiểm chứng Engine `utxo_ledger.py` tạo/xác minh giao dịch UTXO có trả tiền thối và chặn triệt để double-spend
- Sản phẩm đầu ra kiểm chứng: Engine `utxo_ledger.py` tạo/xác minh giao dịch UTXO có trả tiền thối và chặn triệt để double-spend

**Tags:** #k6_blockchain_web3 #day13 #utxo #double_spend #bitcoin_model

---

## Day 14 — Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contract) với quản lý nonce tuần tự.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 12 (Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi): Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó và nonce.; Day 13 (Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)): Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu r
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 15: Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`) (Cài đặt thợ đào tìm nonce thỏa mục tiêu băm và tự tăng/giảm độ khó theo thời gian trung bình tạo khối.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Engine `account_state_machine.py` thực thi giao dịch chuyển khoản kèm cơ chế trừ gas và hoàn trả khi lỗi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Engine `account_state_machine.py` thực thi giao dịch chuyển khoản kèm cơ chế trừ gas và hoàn trả khi lỗi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contrac
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contract) với quản lý nonce tuần tự.
- Bài 2: Triển khai & kiểm chứng Engine `account_state_machine.py` thực thi giao dịch chuyển khoản kèm cơ chế trừ gas và hoàn trả khi lỗi
- Sản phẩm đầu ra kiểm chứng: Engine `account_state_machine.py` thực thi giao dịch chuyển khoản kèm cơ chế trừ gas và hoàn trả khi lỗi

**Tags:** #k6_blockchain_web3 #day14 #account_model #nonce #gas_metering

---

## Day 15 — Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài đặt thợ đào tìm nonce thỏa mục tiêu băm và tự tăng/giảm độ khó theo thời gian trung bình tạo khối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 12 (Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi): Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó và nonce.; Day 13 (Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)): Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu r; Day 14 (Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas): So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contract) với quả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 16: Đồng Thuận `Proof-of-Stake (PoS)` Mô Phỏng: Đặt Cọc (Stake), Chọn Đề Xuất VRF, Bỏ Phiếu & Phạt (`Slashing`) (Mô phỏng cơ chế chọn người đề xuất khối theo tỷ lệ cổ phần, chốt hoàn tất (finality) và phạt khi ký hai nhánh mâu thuẫn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pow_miner.py` đào khối trên CPU kèm biểu đồ giữ ổn định tốc độ tạo khối mục tiêu 3 giây/khối
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pow_miner.py` đào khối trên CPU kèm biểu đồ giữ ổn định tốc độ tạo khối mục tiêu 3 giây/khối; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài đặt thợ đào tìm nonce thỏa mục tiêu băm và tự tăng/giảm độ khó theo thời gian trung bì
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài đặt thợ đào tìm nonce thỏa mục tiêu băm và tự tăng/giảm độ khó theo thời gian trung bình tạo khối.
- Bài 2: Triển khai & kiểm chứng Module `pow_miner.py` đào khối trên CPU kèm biểu đồ giữ ổn định tốc độ tạo khối mục tiêu 3 giây/khối
- Sản phẩm đầu ra kiểm chứng: Module `pow_miner.py` đào khối trên CPU kèm biểu đồ giữ ổn định tốc độ tạo khối mục tiêu 3 giây/khối

**Tags:** #k6_blockchain_web3 #day15 #proof_of_work #difficulty_retargeting #mining

---

## Day 16 — Đồng Thuận `Proof-of-Stake (PoS)` Mô Phỏng: Đặt Cọc (Stake), Chọn Đề Xuất VRF, Bỏ Phiếu & Phạt (`Slashing`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Mô phỏng cơ chế chọn người đề xuất khối theo tỷ lệ cổ phần, chốt hoàn tất (finality) và phạt khi ký hai nhánh mâu thuẫn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 12 (Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi): Thiết kế định dạng khối chuẩn gồm phiên bản, `prev_hash`, `merkle_root`, timestamp, độ khó và nonce.; Day 13 (Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)): Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu r; Day 14 (Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas): So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contract) với quả; Day 15 (Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`)): Cài đặt thợ đào tìm nonce thỏa mục tiêu băm và tự tăng/giảm độ khó theo thời gian trung bình tạo khố
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 17: Hàng Đợi Giao Dịch Chờ (`Mempool`), Ưu Tiên Phí (`Fee Market`) & Thay Thế Phí Cao Hơn (`RBF`) (Sắp xếp giao dịch chờ theo tỷ lệ phí/byte, giới hạn dung lượng mempool và chống ngập giao dịch rác (dust spam).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ mô phỏng `pos_consensus_sim.py` chạy 12 validator giả lập xử lý chốt khối và kích hoạt phạt khi có nút gian lận
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ mô phỏng `pos_consensus_sim.py` chạy 12 validator giả lập xử lý chốt khối và kích hoạt phạt khi có nút gian lận; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Mô phỏng cơ chế chọn người đề xuất khối theo tỷ lệ cổ phần, chốt hoàn tất (finality) và ph
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đồng Thuận `Proof-of-Stake (PoS)` Mô Phỏng: Đặt Cọc (Stake), Chọn Đề Xuất VRF, Bỏ Phiếu & Phạt (`Slashing`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Mô phỏng cơ chế chọn người đề xuất khối theo tỷ lệ cổ phần, chốt hoàn tất (finality) và phạt khi ký hai nhánh mâu thuẫn.
- Bài 2: Triển khai & kiểm chứng Bộ mô phỏng `pos_consensus_sim.py` chạy 12 validator giả lập xử lý chốt khối và kích hoạt phạt khi có nút gian lận
- Sản phẩm đầu ra kiểm chứng: Bộ mô phỏng `pos_consensus_sim.py` chạy 12 validator giả lập xử lý chốt khối và kích hoạt phạt khi có nút gian lận

**Tags:** #k6_blockchain_web3 #day16 #proof_of_stake #slashing #finality

---

## Day 17 — Hàng Đợi Giao Dịch Chờ (`Mempool`), Ưu Tiên Phí (`Fee Market`) & Thay Thế Phí Cao Hơn (`RBF`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Sắp xếp giao dịch chờ theo tỷ lệ phí/byte, giới hạn dung lượng mempool và chống ngập giao dịch rác (dust spam).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 13 (Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)): Quản lý tập UTXO chưa tiêu, xác minh chữ ký chủ sở hữu đầu vào và đảm bảo tổng đầu vào >= tổng đầu r; Day 14 (Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas): So sánh đánh đổi giữa UTXO (song song, ẩn danh hơn) và Account (dễ lập trình Smart Contract) với quả; Day 15 (Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`)): Cài đặt thợ đào tìm nonce thỏa mục tiêu băm và tự tăng/giảm độ khó theo thời gian trung bình tạo khố; Day 16 (Đồng Thuận `Proof-of-Stake (PoS)` Mô Phỏng: Đặt Cọc (Stake), Chọn Đề Xuất VRF, Bỏ Phiếu & Phạt (`Slashing`)): Mô phỏng cơ chế chọn người đề xuất khối theo tỷ lệ cổ phần, chốt hoàn tất (finality) và phạt khi ký 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `mempool_manager.py` gom khối tối ưu lợi nhuận phí và hỗ trợ cập nhật giao dịch Replace-By-Fee
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `mempool_manager.py` gom khối tối ưu lợi nhuận phí và hỗ trợ cập nhật giao dịch Replace-By-Fee; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Sắp xếp giao dịch chờ theo tỷ lệ phí/byte, giới hạn dung lượng mempool và chống ngập giao
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hàng Đợi Giao Dịch Chờ (`Mempool`), Ưu Tiên Phí (`Fee Market`) & Thay Thế Phí Cao Hơn (`RBF`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Sắp xếp giao dịch chờ theo tỷ lệ phí/byte, giới hạn dung lượng mempool và chống ngập giao dịch rác (dust spam).
- Bài 2: Triển khai & kiểm chứng Module `mempool_manager.py` gom khối tối ưu lợi nhuận phí và hỗ trợ cập nhật giao dịch Replace-By-Fee
- Sản phẩm đầu ra kiểm chứng: Module `mempool_manager.py` gom khối tối ưu lợi nhuận phí và hỗ trợ cập nhật giao dịch Replace-By-Fee

**Tags:** #k6_blockchain_web3 #day17 #mempool #fee_market #rbf

---

## Day 18 — Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin nhắn vô tận bằng bộ nhớ đệm ID.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 19: Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`) (Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và áp nhánh thắng.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Daemon `p2p_node.py` chạy 4 nút trên 4 cổng localhost tự kết nối mạng lưới và lan truyền giao dịch tức thì
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Daemon `p2p_node.py` chạy 4 nút trên 4 cổng localhost tự kết nối mạng lưới và lan truyền giao dịch tức thì; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin nhắn vô tận bằng bộ nhớ đệm ID.
- Bài 2: Triển khai & kiểm chứng Daemon `p2p_node.py` chạy 4 nút trên 4 cổng localhost tự kết nối mạng lưới và lan truyền giao dịch tức thì
- Sản phẩm đầu ra kiểm chứng: Daemon `p2p_node.py` chạy 4 nút trên 4 cổng localhost tự kết nối mạng lưới và lan truyền giao dịch tức thì

**Tags:** #k6_blockchain_web3 #day18 #p2p_network #gossip_protocol #asyncio

---

## Day 19 — Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và áp nhánh thắng.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch): Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin nhắn vô tậ
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 20: Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof` (Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao dịch.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bài test mạng `test_chain_reorg.py` cố ý chia đôi mạng 4 nút rồi nối lại chứng minh cả 4 nút hội tụ về đúng 1 chuỗi
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bài test mạng `test_chain_reorg.py` cố ý chia đôi mạng 4 nút rồi nối lại chứng minh cả 4 nút hội tụ về đúng 1 chuỗi; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và áp nhánh thắng.
- Bài 2: Triển khai & kiểm chứng Bài test mạng `test_chain_reorg.py` cố ý chia đôi mạng 4 nút rồi nối lại chứng minh cả 4 nút hội tụ về đúng 1 chuỗi
- Sản phẩm đầu ra kiểm chứng: Bài test mạng `test_chain_reorg.py` cố ý chia đôi mạng 4 nút rồi nối lại chứng minh cả 4 nút hội tụ về đúng 1 chuỗi

**Tags:** #k6_blockchain_web3 #day19 #chain_reorg #fork_choice #consensus

---

## Day 20 — Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao dịch.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch): Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin nhắn vô tậ; Day 19 (Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)): Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và á
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 21: Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`) (Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa chi tiêu theo điều kiện lập t)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Ứng dụng `spv_wallet_client.py` đồng bộ chỉ Block Header từ Full Node và kiểm chứng thanh toán qua Merkle Proof
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Ứng dụng `spv_wallet_client.py` đồng bộ chỉ Block Header từ Full Node và kiểm chứng thanh toán qua Merkle Proof; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao dịch.
- Bài 2: Triển khai & kiểm chứng Ứng dụng `spv_wallet_client.py` đồng bộ chỉ Block Header từ Full Node và kiểm chứng thanh toán qua Merkle Proof
- Sản phẩm đầu ra kiểm chứng: Ứng dụng `spv_wallet_client.py` đồng bộ chỉ Block Header từ Full Node và kiểm chứng thanh toán qua Merkle Proof

**Tags:** #k6_blockchain_web3 #day20 #spv #light_client #merkle_verification

---

## Day 21 — Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa chi tiêu theo điều kiện lập trình.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch): Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin nhắn vô tậ; Day 19 (Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)): Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và á; Day 20 (Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`): Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 22: Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`) (Chuyển hàng nghìn giao dịch tức thì ngoài chuỗi (off-chain) bằng Hash Time-Locked Contract và chỉ ghi tổng kết lên chuỗi)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Trình thực thi `mini_script_vm.py` xác minh thành công giao dịch Đa chữ ký 2/3 người và giao dịch Khóa thời gian
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Trình thực thi `mini_script_vm.py` xác minh thành công giao dịch Đa chữ ký 2/3 người và giao dịch Khóa thời gian; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa chi tiêu theo điều kiện lập trình.
- Bài 2: Triển khai & kiểm chứng Trình thực thi `mini_script_vm.py` xác minh thành công giao dịch Đa chữ ký 2/3 người và giao dịch Khóa thời gian
- Sản phẩm đầu ra kiểm chứng: Trình thực thi `mini_script_vm.py` xác minh thành công giao dịch Đa chữ ký 2/3 người và giao dịch Khóa thời gian

**Tags:** #k6_blockchain_web3 #day21 #bitcoin_script #multisig #timelock

---

## Day 22 — Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển hàng nghìn giao dịch tức thì ngoài chuỗi (off-chain) bằng Hash Time-Locked Contract và chỉ ghi tổng kết lên chuỗi chính.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 18 (Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch): Xây nút mạng không máy chủ trung tâm tự trao đổi danh sách bạn đồng đẳng và chống lặp tin nhắn vô tậ; Day 19 (Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)): Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và á; Day 20 (Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`): Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao ; Day 21 (Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)): Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa chi tiêu 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 23: Ví Lạnh Ký Ngoại Tuyến (`Air-Gapped Signing`), Xuất Giao Dịch PSBT & Trình Duyệt Khối (`Block Explorer`) (Tách biệt hoàn toàn máy giữ khóa riêng (offline) với máy phát giao dịch lên mạng (online) và dựng giao diện tra cứu khối)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Mô phỏng `mini_payment_channel.py` mở kênh, trao đổi 20 bản cập nhật cam kết có chữ ký và đóng kênh giải ngân chuẩn xác
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Mô phỏng `mini_payment_channel.py` mở kênh, trao đổi 20 bản cập nhật cam kết có chữ ký và đóng kênh giải ngân chuẩn xác; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển hàng nghìn giao dịch tức thì ngoài chuỗi (off-chain) bằng Hash Time-Locked Contract
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển hàng nghìn giao dịch tức thì ngoài chuỗi (off-chain) bằng Hash Time-Locked Contract và chỉ ghi tổng kết lên chuỗi chính.
- Bài 2: Triển khai & kiểm chứng Mô phỏng `mini_payment_channel.py` mở kênh, trao đổi 20 bản cập nhật cam kết có chữ ký và đóng kênh giải ngân chuẩn xác
- Sản phẩm đầu ra kiểm chứng: Mô phỏng `mini_payment_channel.py` mở kênh, trao đổi 20 bản cập nhật cam kết có chữ ký và đóng kênh giải ngân chuẩn xác

**Tags:** #k6_blockchain_web3 #day22 #htlc #payment_channels #layer2

---

## Day 23 — Ví Lạnh Ký Ngoại Tuyến (`Air-Gapped Signing`), Xuất Giao Dịch PSBT & Trình Duyệt Khối (`Block Explorer`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tách biệt hoàn toàn máy giữ khóa riêng (offline) với máy phát giao dịch lên mạng (online) và dựng giao diện tra cứu khối.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 19 (Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)): Xử lý tình huống 2 thợ đào tìm thấy khối cùng lúc: hoàn tác an toàn UTXO/mempool của nhánh thua và á; Day 20 (Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`): Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao ; Day 21 (Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)): Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa chi tiêu ; Day 22 (Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`)): Chuyển hàng nghìn giao dịch tức thì ngoài chuỗi (off-chain) bằng Hash Time-Locked Contract và chỉ gh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 24: Ôn Tập Tích Lũy Chương 2: Đánh Đổi Tam Nan Blockchain (Phi Tập Trung — Bảo Mật — Mở Rộng) (Phân tích 15 tình huống lỗi thiết kế sổ cái (reorg mất giao dịch, double-spend, tắc mempool) kèm đáp án sửa lỗi.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ công cụ `cold_wallet_cli.py` + `mini_explorer_api.py` ký ngoại tuyến và tra cứu địa chỉ/khối/giao dịch
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ công cụ `cold_wallet_cli.py` + `mini_explorer_api.py` ký ngoại tuyến và tra cứu địa chỉ/khối/giao dịch; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tách biệt hoàn toàn máy giữ khóa riêng (offline) với máy phát giao dịch lên mạng (online)
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ví Lạnh Ký Ngoại Tuyến (`Air-Gapped Signing`), Xuất Giao Dịch PSBT & Trình Duyệt Khối (`Block Explorer`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tách biệt hoàn toàn máy giữ khóa riêng (offline) với máy phát giao dịch lên mạng (online) và dựng giao diện tra cứu khối.
- Bài 2: Triển khai & kiểm chứng Bộ công cụ `cold_wallet_cli.py` + `mini_explorer_api.py` ký ngoại tuyến và tra cứu địa chỉ/khối/giao dịch
- Sản phẩm đầu ra kiểm chứng: Bộ công cụ `cold_wallet_cli.py` + `mini_explorer_api.py` ký ngoại tuyến và tra cứu địa chỉ/khối/giao dịch

**Tags:** #k6_blockchain_web3 #day23 #cold_wallet #block_explorer #offline_signing

---

## Day 24 — Ôn Tập Tích Lũy Chương 2: Đánh Đổi Tam Nan Blockchain (Phi Tập Trung — Bảo Mật — Mở Rộng)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python | Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích 15 tình huống lỗi thiết kế sổ cái (reorg mất giao dịch, double-spend, tắc mempool) kèm đáp án sửa lỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 20 (Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`): Cho phép thiết bị cấu hình yếu xác nhận tiền đã vào khối mà không cần lưu hàng trăm GB dữ liệu giao ; Day 21 (Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)): Cài tập lệnh ngăn xếp phi-Turing (không vòng lặp nhằm ngăn nguy cơ treo vô hạn) để mở khóa chi tiêu ; Day 22 (Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`)): Chuyển hàng nghìn giao dịch tức thì ngoài chuỗi (off-chain) bằng Hash Time-Locked Contract và chỉ gh; Day 23 (Ví Lạnh Ký Ngoại Tuyến (`Air-Gapped Signing`), Xuất Giao Dịch PSBT & Trình Duyệt Khối (`Block Explorer`)): Tách biệt hoàn toàn máy giữ khóa riêng (offline) với máy phát giao dịch lên mạng (online) và dựng gi
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Chạy kiểm thử tích hợp mạng 4 nút `PyChain` đào 20 khối, chuyển tiền chéo và xác minh nhất quán toàn mạng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Chạy kiểm thử tích hợp mạng 4 nút `PyChain` đào 20 khối, chuyển tiền chéo và xác minh nhất quán toàn mạng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích 15 tình huống lỗi thiết kế sổ cái (reorg mất giao dịch, double-spend, tắc mempoo
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 2: Đánh Đổi Tam Nan Blockchain (Phi Tập Trung — Bảo Mật — Mở Rộng)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích 15 tình huống lỗi thiết kế sổ cái (reorg mất giao dịch, double-spend, tắc mempool) kèm đáp án sửa lỗi.
- Bài 2: Triển khai & kiểm chứng Chạy kiểm thử tích hợp mạng 4 nút `PyChain` đào 20 khối, chuyển tiền chéo và xác minh nhất quán toàn mạng
- Sản phẩm đầu ra kiểm chứng: Chạy kiểm thử tích hợp mạng 4 nút `PyChain` đào 20 khối, chuyển tiền chéo và xác minh nhất quán toàn mạng

**Tags:** #k6_blockchain_web3 #day24 #review #blockchain_architecture #p2p

---

# Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python)

## Day 25 — Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Trực Giác ZK, Giao Thức `Schnorr` & Chuyển Đổi Sang `R1CS` / `QAP` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu 3 tính chất Completeness, Soundness, Zero-Knowledge và dùng hàm băm thay người kiểm tra tương tác.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 26: Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange` (Hiểu nền tảng toán học giúp nén hàng triệu phép tính thành kiểm tra 1 điểm ngẫu nhiên duy nhất với xác suất gian lận gần)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `schnorr_nizk.py` sinh và xác minh bằng chứng không tiết lộ phi tương tác (NIZK) bằng Python thuần
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `schnorr_nizk.py` sinh và xác minh bằng chứng không tiết lộ phi tương tác (NIZK) bằng Python thuần; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu 3 tính chất Completeness, Soundness, Zero-Knowledge và dùng hàm băm thay người kiểm t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu 3 tính chất Completeness, Soundness, Zero-Knowledge và dùng hàm băm thay người kiểm tra tương tác.
- Bài 2: Triển khai & kiểm chứng Module `schnorr_nizk.py` sinh và xác minh bằng chứng không tiết lộ phi tương tác (NIZK) bằng Python thuần
- Sản phẩm đầu ra kiểm chứng: Module `schnorr_nizk.py` sinh và xác minh bằng chứng không tiết lộ phi tương tác (NIZK) bằng Python thuần

**Tags:** #k6_blockchain_web3 #day25 #zero_knowledge #schnorr_protocol #fiat_shamir

---

## Day 26 — Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Trực Giác ZK, Giao Thức `Schnorr` & Chuyển Đổi Sang `R1CS` / `QAP` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu nền tảng toán học giúp nén hàng triệu phép tính thành kiểm tra 1 điểm ngẫu nhiên duy nhất với xác suất gian lận gần 0.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)): Hiểu 3 tính chất Completeness, Soundness, Zero-Knowledge và dùng hàm băm thay người kiểm tra tương t
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 27: Biểu Diễn Bài Toán Thành Mạch Số Học & Hệ Ràng Buộc `R1CS` (Rank-1 Constraint System) (Chuyển một hàm kiểm tra bí mật (ví dụ $x^3 + x + 5 = 35$) thành 3 ma trận $(A, B, C)$ và vector nhân chứng (witness) $s$)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Thư viện `finite_field_poly.py` cài cộng/nhân/chia đa thức trên $F_p$ và nội suy Lagrange chính xác tuyệt đối
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Thư viện `finite_field_poly.py` cài cộng/nhân/chia đa thức trên $F_p$ và nội suy Lagrange chính xác tuyệt đối; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu nền tảng toán học giúp nén hàng triệu phép tính thành kiểm tra 1 điểm ngẫu nhiên duy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu nền tảng toán học giúp nén hàng triệu phép tính thành kiểm tra 1 điểm ngẫu nhiên duy nhất với xác suất gian lận gần 0.
- Bài 2: Triển khai & kiểm chứng Thư viện `finite_field_poly.py` cài cộng/nhân/chia đa thức trên $F_p$ và nội suy Lagrange chính xác tuyệt đối
- Sản phẩm đầu ra kiểm chứng: Thư viện `finite_field_poly.py` cài cộng/nhân/chia đa thức trên $F_p$ và nội suy Lagrange chính xác tuyệt đối

**Tags:** #k6_blockchain_web3 #day26 #finite_field #lagrange_interpolation #schwartz_zippel

---

## Day 27 — Biểu Diễn Bài Toán Thành Mạch Số Học & Hệ Ràng Buộc `R1CS` (Rank-1 Constraint System)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Trực Giác ZK, Giao Thức `Schnorr` & Chuyển Đổi Sang `R1CS` / `QAP` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Chuyển một hàm kiểm tra bí mật (ví dụ $x^3 + x + 5 = 35$) thành 3 ma trận $(A, B, C)$ và vector nhân chứng (witness) $s$.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)): Hiểu 3 tính chất Completeness, Soundness, Zero-Knowledge và dùng hàm băm thay người kiểm tra tương t; Day 26 (Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange`): Hiểu nền tảng toán học giúp nén hàng triệu phép tính thành kiểm tra 1 điểm ngẫu nhiên duy nhất với x
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 28: Biến Đổi `R1CS` Sang `QAP` (Quadratic Arithmetic Program) & Kiểm Tra Chia Hết Cho Đa Thức Mục Tiêu $Z(x)$ (Biến hàng loạt ràng buộc R1CS thành đúng 1 đẳng thức đa thức $A(x)B(x) - C(x) = H(x)Z(x)$ kiểm tra chỉ tại 1 điểm ẩn.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ biên dịch mini `r1cs_builder.py` biến biểu thức toán học thành ma trận R1CS và kiểm tra thỏa mãn $(As) \circ (Bs) = Cs$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ biên dịch mini `r1cs_builder.py` biến biểu thức toán học thành ma trận R1CS và kiểm tra thỏa mãn $(As) \circ (Bs) = Cs$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Chuyển một hàm kiểm tra bí mật (ví dụ $x^3 + x + 5 = 35$) thành 3 ma trận $(A, B, C)$ và v
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biểu Diễn Bài Toán Thành Mạch Số Học & Hệ Ràng Buộc `R1CS` (Rank-1 Constraint System)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Chuyển một hàm kiểm tra bí mật (ví dụ $x^3 + x + 5 = 35$) thành 3 ma trận $(A, B, C)$ và vector nhân chứng (witness) $s$.
- Bài 2: Triển khai & kiểm chứng Bộ biên dịch mini `r1cs_builder.py` biến biểu thức toán học thành ma trận R1CS và kiểm tra thỏa mãn $(As) \circ (Bs) = Cs$
- Sản phẩm đầu ra kiểm chứng: Bộ biên dịch mini `r1cs_builder.py` biến biểu thức toán học thành ma trận R1CS và kiểm tra thỏa mãn $(As) \circ (Bs) = Cs$

**Tags:** #k6_blockchain_web3 #day27 #r1cs #arithmetic_circuit #witness

---

## Day 28 — Biến Đổi `R1CS` Sang `QAP` (Quadratic Arithmetic Program) & Kiểm Tra Chia Hết Cho Đa Thức Mục Tiêu $Z(x)$
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Trực Giác ZK, Giao Thức `Schnorr` & Chuyển Đổi Sang `R1CS` / `QAP` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Biến hàng loạt ràng buộc R1CS thành đúng 1 đẳng thức đa thức $A(x)B(x) - C(x) = H(x)Z(x)$ kiểm tra chỉ tại 1 điểm ẩn.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 25 (Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)): Hiểu 3 tính chất Completeness, Soundness, Zero-Knowledge và dùng hàm băm thay người kiểm tra tương t; Day 26 (Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange`): Hiểu nền tảng toán học giúp nén hàng triệu phép tính thành kiểm tra 1 điểm ngẫu nhiên duy nhất với x; Day 27 (Biểu Diễn Bài Toán Thành Mạch Số Học & Hệ Ràng Buộc `R1CS` (Rank-1 Constraint System)): Chuyển một hàm kiểm tra bí mật (ví dụ $x^3 + x + 5 = 35$) thành 3 ma trận $(A, B, C)$ và vector nhân
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `qap_transformer.py` chuyển ma trận R1CS sang đa thức QAP và tính thương $H(x)$ không dư khi nhân chứng đúng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `qap_transformer.py` chuyển ma trận R1CS sang đa thức QAP và tính thương $H(x)$ không dư khi nhân chứng đúng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Biến hàng loạt ràng buộc R1CS thành đúng 1 đẳng thức đa thức $A(x)B(x) - C(x) = H(x)Z(x)$
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Biến Đổi `R1CS` Sang `QAP` (Quadratic Arithmetic Program) & Kiểm Tra Chia Hết Cho Đa Thức Mục Tiêu $Z(x)$
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Biến hàng loạt ràng buộc R1CS thành đúng 1 đẳng thức đa thức $A(x)B(x) - C(x) = H(x)Z(x)$ kiểm tra chỉ tại 1 điểm ẩn.
- Bài 2: Triển khai & kiểm chứng Module `qap_transformer.py` chuyển ma trận R1CS sang đa thức QAP và tính thương $H(x)$ không dư khi nhân chứng đúng
- Sản phẩm đầu ra kiểm chứng: Module `qap_transformer.py` chuyển ma trận R1CS sang đa thức QAP và tính thương $H(x)$ không dư khi nhân chứng đúng

**Tags:** #k6_blockchain_web3 #day28 #qap #zk_snark #polynomial_division

---

## Day 29 — Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Cặp Song Tuyến (`Bilinear Pairing`), Mô Phỏng `Groth16` & Ứng Dụng ZK Thực Tế | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Dùng tính chất $e(aG_1, bG_2) = e(G_1, G_2)^{ab}$ để kiểm tra phép nhân trên số mũ đã giấu kín mà không cần biết $a, b$.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 30: Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`) (Ghép QAP và Pairing BN128 thành một hệ thống ZK-SNARK thu nhỏ chạy thật: sinh proof kích thước cố định và verify độc lập)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Demo `bn128_pairing_check.py` dùng `py_ecc.bn128` kiểm chứng đẳng thức bậc hai ẩn không tiết lộ nghiệm
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Demo `bn128_pairing_check.py` dùng `py_ecc.bn128` kiểm chứng đẳng thức bậc hai ẩn không tiết lộ nghiệm; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Dùng tính chất $e(aG_1, bG_2) = e(G_1, G_2)^{ab}$ để kiểm tra phép nhân trên số mũ đã giấu
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Dùng tính chất $e(aG_1, bG_2) = e(G_1, G_2)^{ab}$ để kiểm tra phép nhân trên số mũ đã giấu kín mà không cần biết $a, b$.
- Bài 2: Triển khai & kiểm chứng Demo `bn128_pairing_check.py` dùng `py_ecc.bn128` kiểm chứng đẳng thức bậc hai ẩn không tiết lộ nghiệm
- Sản phẩm đầu ra kiểm chứng: Demo `bn128_pairing_check.py` dùng `py_ecc.bn128` kiểm chứng đẳng thức bậc hai ẩn không tiết lộ nghiệm

**Tags:** #k6_blockchain_web3 #day29 #bilinear_pairing #bn128 #py_ecc

---

## Day 30 — Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Cặp Song Tuyến (`Bilinear Pairing`), Mô Phỏng `Groth16` & Ứng Dụng ZK Thực Tế | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ghép QAP và Pairing BN128 thành một hệ thống ZK-SNARK thu nhỏ chạy thật: sinh proof kích thước cố định và verify độc lập.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)): Dùng tính chất $e(aG_1, bG_2) = e(G_1, G_2)^{ab}$ để kiểm tra phép nhân trên số mũ đã giấu kín mà kh
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 31: Ứng Dụng ZK Thực Chiến: Chứng Minh Thành Viên Trong `Merkle Tree`, Kiểm Chứng Tuổi/Số Dư & Khái Niệm `ZK-Rollup` (Thiết kế kiến trúc ứng dụng thực tế không lộ danh tính (bỏ phiếu ẩn danh, xác minh điều kiện KYC mà không lưu giấy tờ).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hệ thống `toy_groth16_snark.py` chứng minh biết nghiệm bí mật phương trình bậc 3 và verify đạt True/False chuẩn xác
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hệ thống `toy_groth16_snark.py` chứng minh biết nghiệm bí mật phương trình bậc 3 và verify đạt True/False chuẩn xác; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ghép QAP và Pairing BN128 thành một hệ thống ZK-SNARK thu nhỏ chạy thật: sinh proof kích t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ghép QAP và Pairing BN128 thành một hệ thống ZK-SNARK thu nhỏ chạy thật: sinh proof kích thước cố định và verify độc lập.
- Bài 2: Triển khai & kiểm chứng Hệ thống `toy_groth16_snark.py` chứng minh biết nghiệm bí mật phương trình bậc 3 và verify đạt True/False chuẩn xác
- Sản phẩm đầu ra kiểm chứng: Hệ thống `toy_groth16_snark.py` chứng minh biết nghiệm bí mật phương trình bậc 3 và verify đạt True/False chuẩn xác

**Tags:** #k6_blockchain_web3 #day30 #groth16 #zk_prover #zk_verifier

---

## Day 31 — Ứng Dụng ZK Thực Chiến: Chứng Minh Thành Viên Trong `Merkle Tree`, Kiểm Chứng Tuổi/Số Dư & Khái Niệm `ZK-Rollup`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Cặp Song Tuyến (`Bilinear Pairing`), Mô Phỏng `Groth16` & Ứng Dụng ZK Thực Tế | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thiết kế kiến trúc ứng dụng thực tế không lộ danh tính (bỏ phiếu ẩn danh, xác minh điều kiện KYC mà không lưu giấy tờ).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)): Dùng tính chất $e(aG_1, bG_2) = e(G_1, G_2)^{ab}$ để kiểm tra phép nhân trên số mũ đã giấu kín mà kh; Day 30 (Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`)): Ghép QAP và Pairing BN128 thành một hệ thống ZK-SNARK thu nhỏ chạy thật: sinh proof kích thước cố đị
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 32: Ôn Tập Tích Lũy Chương 3: Luồng Đầy Đủ `Bài Toán → R1CS → QAP → Pairing → Groth16` (Hệ thống hóa ưu/nhược điểm của SNARK vs STARK, rủi ro Trusted Setup và 12 câu hỏi kiểm chứng kiến thức ZK kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bản mẫu `zk_private_membership.py` kết hợp Merkle Proof + Commitment chứng minh thuộc danh sách hợp lệ ẩn danh
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bản mẫu `zk_private_membership.py` kết hợp Merkle Proof + Commitment chứng minh thuộc danh sách hợp lệ ẩn danh; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thiết kế kiến trúc ứng dụng thực tế không lộ danh tính (bỏ phiếu ẩn danh, xác minh điều ki
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ứng Dụng ZK Thực Chiến: Chứng Minh Thành Viên Trong `Merkle Tree`, Kiểm Chứng Tuổi/Số Dư & Khái Niệm `ZK-Rollup`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thiết kế kiến trúc ứng dụng thực tế không lộ danh tính (bỏ phiếu ẩn danh, xác minh điều kiện KYC mà không lưu giấy tờ).
- Bài 2: Triển khai & kiểm chứng Bản mẫu `zk_private_membership.py` kết hợp Merkle Proof + Commitment chứng minh thuộc danh sách hợp lệ ẩn danh
- Sản phẩm đầu ra kiểm chứng: Bản mẫu `zk_private_membership.py` kết hợp Merkle Proof + Commitment chứng minh thuộc danh sách hợp lệ ẩn danh

**Tags:** #k6_blockchain_web3 #day31 #zk_rollup #privacy_preserving #merkle_zk

---

## Day 32 — Ôn Tập Tích Lũy Chương 3: Luồng Đầy Đủ `Bài Toán → R1CS → QAP → Pairing → Groth16`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) | Unit: Cặp Song Tuyến (`Bilinear Pairing`), Mô Phỏng `Groth16` & Ứng Dụng ZK Thực Tế | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hệ thống hóa ưu/nhược điểm của SNARK vs STARK, rủi ro Trusted Setup và 12 câu hỏi kiểm chứng kiến thức ZK kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 29 (Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)): Dùng tính chất $e(aG_1, bG_2) = e(G_1, G_2)^{ab}$ để kiểm tra phép nhân trên số mũ đã giấu kín mà kh; Day 30 (Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`)): Ghép QAP và Pairing BN128 thành một hệ thống ZK-SNARK thu nhỏ chạy thật: sinh proof kích thước cố đị; Day 31 (Ứng Dụng ZK Thực Chiến: Chứng Minh Thành Viên Trong `Merkle Tree`, Kiểm Chứng Tuổi/Số Dư & Khái Niệm `ZK-Rollup`): Thiết kế kiến trúc ứng dụng thực tế không lộ danh tính (bỏ phiếu ẩn danh, xác minh điều kiện KYC mà 
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Sơ đồ Mermaid tổng thể + bộ test `test_zk_pipeline.py` xác minh toàn bộ luồng R1CS → QAP → Groth16
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Sơ đồ Mermaid tổng thể + bộ test `test_zk_pipeline.py` xác minh toàn bộ luồng R1CS → QAP → Groth16; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hệ thống hóa ưu/nhược điểm của SNARK vs STARK, rủi ro Trusted Setup và 12 câu hỏi kiểm chứ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 3: Luồng Đầy Đủ `Bài Toán → R1CS → QAP → Pairing → Groth16`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hệ thống hóa ưu/nhược điểm của SNARK vs STARK, rủi ro Trusted Setup và 12 câu hỏi kiểm chứng kiến thức ZK kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Sơ đồ Mermaid tổng thể + bộ test `test_zk_pipeline.py` xác minh toàn bộ luồng R1CS → QAP → Groth16
- Sản phẩm đầu ra kiểm chứng: Sơ đồ Mermaid tổng thể + bộ test `test_zk_pipeline.py` xác minh toàn bộ luồng R1CS → QAP → Groth16

**Tags:** #k6_blockchain_web3 #day32 #review #zk_snark #cryptography

---

# Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ

## Day 33 — Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE` tốn gas gấp trăm lần bộ nhớ tạm.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 34: Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số (Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc định, có sẵn `@nonreen)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Công cụ `evm_abi_inspector.py` tự mã hóa/giải mã lời gọi hàm EVM và giải thích bố cục storage slot
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Công cụ `evm_abi_inspector.py` tự mã hóa/giải mã lời gọi hàm EVM và giải thích bố cục storage slot; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE` tốn gas gấp trăm lần bộ nhớ tạm.
- Bài 2: Triển khai & kiểm chứng Công cụ `evm_abi_inspector.py` tự mã hóa/giải mã lời gọi hàm EVM và giải thích bố cục storage slot
- Sản phẩm đầu ra kiểm chứng: Công cụ `evm_abi_inspector.py` tự mã hóa/giải mã lời gọi hàm EVM và giải thích bố cục storage slot

**Tags:** #k6_blockchain_web3 #day33 #evm #abi_encoding #gas_optimization

---

## Day 34 — Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc định, có sẵn `@nonreentrant`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte): Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE` tốn gas 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 35: Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn) (Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử tức thì với `titanoboa`.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hợp đồng `crowdfund_vault.vy` quản lý gây quỹ minh bạch có thời hạn, hoàn tiền tự động và phát sự kiện
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hợp đồng `crowdfund_vault.vy` quản lý gây quỹ minh bạch có thời hạn, hoàn tiền tự động và phát sự kiện; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc định, có sẵn `@nonreentrant`).
- Bài 2: Triển khai & kiểm chứng Hợp đồng `crowdfund_vault.vy` quản lý gây quỹ minh bạch có thời hạn, hoàn tiền tự động và phát sự kiện
- Sản phẩm đầu ra kiểm chứng: Hợp đồng `crowdfund_vault.vy` quản lý gây quỹ minh bạch có thời hạn, hoàn tiền tự động và phát sự kiện

**Tags:** #k6_blockchain_web3 #day34 #vyper #smart_contract #ethereum

---

## Day 35 — Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử tức thì với `titanoboa`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte): Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE` tốn gas ; Day 34 (Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số): Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc đị
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 36: Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981` (Đúc chứng chỉ học tập NFT có siêu dữ liệu JSON chuẩn, quản lý chủ sở hữu an toàn và mô phỏng lưu metadata IPFS cục bộ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hợp đồng `academy_token.vy` kèm 15 test unit bằng `pytest` + `titanoboa` xác minh mọi luồng chuyển/phê duyệt
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hợp đồng `academy_token.vy` kèm 15 test unit bằng `pytest` + `titanoboa` xác minh mọi luồng chuyển/phê duyệt; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử tức thì với `titanoboa`.
- Bài 2: Triển khai & kiểm chứng Hợp đồng `academy_token.vy` kèm 15 test unit bằng `pytest` + `titanoboa` xác minh mọi luồng chuyển/phê duyệt
- Sản phẩm đầu ra kiểm chứng: Hợp đồng `academy_token.vy` kèm 15 test unit bằng `pytest` + `titanoboa` xác minh mọi luồng chuyển/phê duyệt

**Tags:** #k6_blockchain_web3 #day35 #erc20 #vyper #titanoboa

---

## Day 36 — Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đúc chứng chỉ học tập NFT có siêu dữ liệu JSON chuẩn, quản lý chủ sở hữu an toàn và mô phỏng lưu metadata IPFS cục bộ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte): Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE` tốn gas ; Day 34 (Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số): Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc đị; Day 35 (Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)): Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử tức thì v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 37: Cơ Chế Sàn Phi Tập Trung (`AMM` $x \cdot y = k$) & Quản Trị `DAO` Bỏ Phiếu Khóa Thời Gian (`Timelock`) Bằng `Vyper` (Hiểu toán học đường cong sản phẩm hằng số, trượt giá (slippage), tổn thất tạm thời và quy trình đề xuất/bỏ phiếu DAO.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hợp đồng `certificate_nft.vy` + script sinh metadata JSON và kiểm thử sở hữu/chuyển nhượng bằng `titanoboa`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hợp đồng `certificate_nft.vy` + script sinh metadata JSON và kiểm thử sở hữu/chuyển nhượng bằng `titanoboa`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đúc chứng chỉ học tập NFT có siêu dữ liệu JSON chuẩn, quản lý chủ sở hữu an toàn và mô phỏ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đúc chứng chỉ học tập NFT có siêu dữ liệu JSON chuẩn, quản lý chủ sở hữu an toàn và mô phỏng lưu metadata IPFS cục bộ.
- Bài 2: Triển khai & kiểm chứng Hợp đồng `certificate_nft.vy` + script sinh metadata JSON và kiểm thử sở hữu/chuyển nhượng bằng `titanoboa`
- Sản phẩm đầu ra kiểm chứng: Hợp đồng `certificate_nft.vy` + script sinh metadata JSON và kiểm thử sở hữu/chuyển nhượng bằng `titanoboa`

**Tags:** #k6_blockchain_web3 #day36 #erc721 #nft #ipfs_metadata #vyper

---

## Day 37 — Cơ Chế Sàn Phi Tập Trung (`AMM` $x \cdot y = k$) & Quản Trị `DAO` Bỏ Phiếu Khóa Thời Gian (`Timelock`) Bằng `Vyper`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu toán học đường cong sản phẩm hằng số, trượt giá (slippage), tổn thất tạm thời và quy trình đề xuất/bỏ phiếu DAO.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 33 (Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte): Hiểu cách dữ liệu được đóng gói thành lời gọi nhị phân EVM và tại sao thao tác ghi `SSTORE` tốn gas ; Day 34 (Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số): Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc đị; Day 35 (Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)): Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử tức thì v; Day 36 (Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981`): Đúc chứng chỉ học tập NFT có siêu dữ liệu JSON chuẩn, quản lý chủ sở hữu an toàn và mô phỏng lưu met
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 38: Framework `Ape` + Kiểm Thử Bất Biến (`Stateful Fuzzing`) Với `Hypothesis` Tìm Lỗi Logic Hợp Đồng (Tự động sinh hàng nghìn chuỗi giao dịch ngẫu nhiên kiểm tra các bất biến tài chính (tổng cung không đổi, không thể rút q)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hợp đồng `mini_constant_product_amm.vy` hỗ trợ nạp thanh khoản, hoán đổi 2 token và kiểm chứng bất biến $x \cdot y \ge k$
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hợp đồng `mini_constant_product_amm.vy` hỗ trợ nạp thanh khoản, hoán đổi 2 token và kiểm chứng bất biến $x \cdot y \ge k$; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu toán học đường cong sản phẩm hằng số, trượt giá (slippage), tổn thất tạm thời và quy
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Cơ Chế Sàn Phi Tập Trung (`AMM` $x \cdot y = k$) & Quản Trị `DAO` Bỏ Phiếu Khóa Thời Gian (`Timelock`) Bằng `Vyper`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu toán học đường cong sản phẩm hằng số, trượt giá (slippage), tổn thất tạm thời và quy trình đề xuất/bỏ phiếu DAO.
- Bài 2: Triển khai & kiểm chứng Hợp đồng `mini_constant_product_amm.vy` hỗ trợ nạp thanh khoản, hoán đổi 2 token và kiểm chứng bất biến $x \cdot y \ge k$
- Sản phẩm đầu ra kiểm chứng: Hợp đồng `mini_constant_product_amm.vy` hỗ trợ nạp thanh khoản, hoán đổi 2 token và kiểm chứng bất biến $x \cdot y \ge k$

**Tags:** #k6_blockchain_web3 #day37 #amm #defi_math #dao_governance #vyper

---

## Day 38 — Framework `Ape` + Kiểm Thử Bất Biến (`Stateful Fuzzing`) Với `Hypothesis` Tìm Lỗi Logic Hợp Đồng
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tự động sinh hàng nghìn chuỗi giao dịch ngẫu nhiên kiểm tra các bất biến tài chính (tổng cung không đổi, không thể rút quá số dư).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 34 (Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số): Học cú pháp Vyper thiết kế riêng cho tính dễ kiểm toán (không kế thừa phức tạp, chống tràn số mặc đị; Day 35 (Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)): Viết hợp đồng token chuẩn tương thích ví Web3, xử lý trường hợp biên phê duyệt và kiểm thử tức thì v; Day 36 (Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981`): Đúc chứng chỉ học tập NFT có siêu dữ liệu JSON chuẩn, quản lý chủ sở hữu an toàn và mô phỏng lưu met; Day 37 (Cơ Chế Sàn Phi Tập Trung (`AMM` $x \cdot y = k$) & Quản Trị `DAO` Bỏ Phiếu Khóa Thời Gian (`Timelock`) Bằng `Vyper`): Hiểu toán học đường cong sản phẩm hằng số, trượt giá (slippage), tổn thất tạm thời và quy trình đề x
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Bộ fuzz test `test_vault_invariants.py` chạy 500 chuỗi giao dịch ngẫu nhiên phát hiện lỗi biên logic trên máy cục bộ
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Bộ fuzz test `test_vault_invariants.py` chạy 500 chuỗi giao dịch ngẫu nhiên phát hiện lỗi biên logic trên máy cục bộ; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tự động sinh hàng nghìn chuỗi giao dịch ngẫu nhiên kiểm tra các bất biến tài chính (tổng c
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Framework `Ape` + Kiểm Thử Bất Biến (`Stateful Fuzzing`) Với `Hypothesis` Tìm Lỗi Logic Hợp Đồng
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tự động sinh hàng nghìn chuỗi giao dịch ngẫu nhiên kiểm tra các bất biến tài chính (tổng cung không đổi, không thể rút quá số dư).
- Bài 2: Triển khai & kiểm chứng Bộ fuzz test `test_vault_invariants.py` chạy 500 chuỗi giao dịch ngẫu nhiên phát hiện lỗi biên logic trên máy cục bộ
- Sản phẩm đầu ra kiểm chứng: Bộ fuzz test `test_vault_invariants.py` chạy 500 chuỗi giao dịch ngẫu nhiên phát hiện lỗi biên logic trên máy cục bộ

**Tags:** #k6_blockchain_web3 #day38 #ape_framework #stateful_fuzzing #hypothesis

---

## Day 39 — `Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: concept (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều giao dịch và xử lý biên lai Receipt.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 40: Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg (Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xảy ra reorg nhẹ.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Client `web3_contract_cli.py` triển khai hợp đồng Vyper lên Anvil cục bộ, gửi giao dịch EIP-1559 và đọc kết quả
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Client `web3_contract_cli.py` triển khai hợp đồng Vyper lên Anvil cục bộ, gửi giao dịch EIP-1559 và đọc kết quả; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều g
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: `Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều giao dịch và xử lý biên lai Receipt.
- Bài 2: Triển khai & kiểm chứng Client `web3_contract_cli.py` triển khai hợp đồng Vyper lên Anvil cục bộ, gửi giao dịch EIP-1559 và đọc kết quả
- Sản phẩm đầu ra kiểm chứng: Client `web3_contract_cli.py` triển khai hợp đồng Vyper lên Anvil cục bộ, gửi giao dịch EIP-1559 và đọc kết quả

**Tags:** #k6_blockchain_web3 #day39 #web3py #eip1559 #anvil

---

## Day 40 — Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xảy ra reorg nhẹ.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (`Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline): Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều giao dịch v
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 41: Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`) (Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas hộ (`Paymaster`).)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `chain_event_indexer.py` theo dõi toàn bộ giao dịch Token ERC-20 cục bộ và mở API truy vấn lịch sử số dư
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `chain_event_indexer.py` theo dõi toàn bộ giao dịch Token ERC-20 cục bộ và mở API truy vấn lịch sử số dư; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xảy ra reorg nhẹ.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `chain_event_indexer.py` theo dõi toàn bộ giao dịch Token ERC-20 cục bộ và mở API truy vấn lịch sử số dư
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `chain_event_indexer.py` theo dõi toàn bộ giao dịch Token ERC-20 cục bộ và mở API truy vấn lịch sử số dư

**Tags:** #k6_blockchain_web3 #day40 #event_indexer #get_logs #web3_backend

---

## Day 41 — Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas hộ (`Paymaster`).
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (`Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline): Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều giao dịch v; Day 40 (Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg): Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xả
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 42: Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao (Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi giao dịch trên localnet/devnet.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `eip712_order_signer.py` tạo và xác minh chữ ký dữ liệu cấu trúc chuẩn `eth_account` trên Python
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `eip712_order_signer.py` tạo và xác minh chữ ký dữ liệu cấu trúc chuẩn `eth_account` trên Python; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas hộ (`Paymaster`).
- Bài 2: Triển khai & kiểm chứng Module `eip712_order_signer.py` tạo và xác minh chữ ký dữ liệu cấu trúc chuẩn `eth_account` trên Python
- Sản phẩm đầu ra kiểm chứng: Module `eip712_order_signer.py` tạo và xác minh chữ ký dữ liệu cấu trúc chuẩn `eth_account` trên Python

**Tags:** #k6_blockchain_web3 #day41 #eip712 #erc4337 #typed_signing

---

## Day 42 — Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi giao dịch trên localnet/devnet.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (`Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline): Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều giao dịch v; Day 40 (Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg): Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xả; Day 41 (Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)): Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas h
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 43: Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI` (Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên backend cấp JWT.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `solana_devnet_wallet.py` tạo cặp khóa `solders`, truy vấn số dư và chuyển SOL thử nghiệm trên local validator
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `solana_devnet_wallet.py` tạo cặp khóa `solders`, truy vấn số dư và chuyển SOL thử nghiệm trên local validator; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi gia
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM
- Bài 2: tạo ví Ed25519 và gửi giao dịch trên localnet/devnet.
- Sản phẩm đầu ra kiểm chứng: Script `solana_devnet_wallet.py` tạo cặp khóa `solders`, truy vấn số dư và chuyển SOL thử nghiệm trên local validator

**Tags:** #k6_blockchain_web3 #day42 #solana #solders #ed25519

---

## Day 43 — Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: pitfalls_debug (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên backend cấp JWT.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 39 (`Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline): Tương tác với hợp đồng đã triển khai trên mạng cục bộ Anvil, quản lý nonce khi gửi nhiều giao dịch v; Day 40 (Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg): Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xả; Day 41 (Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)): Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas h; Day 42 (Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao): Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi giao dịch trê
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 44: Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ) (Phân tích bản chất lỗi gọi đệ quy rút tiền trên mạng thử cục bộ và vá chặt bằng mẫu Checks-Effects-Interactions + `@nonr)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `siwe_auth_service.py` cung cấp luồng đăng nhập bằng chữ ký ví hoàn chỉnh kèm kiểm thử tự động
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `siwe_auth_service.py` cung cấp luồng đăng nhập bằng chữ ký ví hoàn chỉnh kèm kiểm thử tự động; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên backend cấp JWT.
- Bài 2: Triển khai & kiểm chứng Module `siwe_auth_service.py` cung cấp luồng đăng nhập bằng chữ ký ví hoàn chỉnh kèm kiểm thử tự động
- Sản phẩm đầu ra kiểm chứng: Module `siwe_auth_service.py` cung cấp luồng đăng nhập bằng chữ ký ví hoàn chỉnh kèm kiểm thử tự động

**Tags:** #k6_blockchain_web3 #day43 #siwe #eip4361 #web3_auth

---

## Day 44 — Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: lab_practice (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Phân tích bản chất lỗi gọi đệ quy rút tiền trên mạng thử cục bộ và vá chặt bằng mẫu Checks-Effects-Interactions + `@nonreentrant`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 40 (Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg): Quét log sự kiện theo lô (batch `get_logs`), lưu con trỏ khối đã đồng bộ và tự động lùi xử lý nếu xả; Day 41 (Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)): Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas h; Day 42 (Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao): Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi giao dịch trê; Day 43 (Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`): Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên backend c
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 45: Kiểm Toán Phòng Thủ Smart Contract — Phần 2/2: Bảo Vệ `Oracle` (TWAP), Chống Trượt Giá & Phòng Thủ `MEV` (Lab Cục Bộ) (Hiểu rủi ro dùng giá tức thời của 1 bể thanh khoản làm Oracle; thiết kế phòng thủ bằng giá trung bình thời gian TWAP và )
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab phòng thủ `audit_lab_part1/` gồm hợp đồng lỗi cục bộ + bản vá chuẩn + test Titanoboa xác nhận khóa chặt lỗ hổng
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab phòng thủ `audit_lab_part1/` gồm hợp đồng lỗi cục bộ + bản vá chuẩn + test Titanoboa xác nhận khóa chặt lỗ hổng; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Phân tích bản chất lỗi gọi đệ quy rút tiền trên mạng thử cục bộ và vá chặt bằng mẫu Checks
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ)
- **Cảnh báo / Lưu ý đặc thù:** 100% lab cục bộ / phòng thủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Phân tích bản chất lỗi gọi đệ quy rút tiền trên mạng thử cục bộ và vá chặt bằng mẫu Checks-Effects-Interactions + `@nonreentrant`.
- Bài 2: Triển khai & kiểm chứng Lab phòng thủ `audit_lab_part1/` gồm hợp đồng lỗi cục bộ + bản vá chuẩn + test Titanoboa xác nhận khóa chặt lỗ hổng
- Sản phẩm đầu ra kiểm chứng: Lab phòng thủ `audit_lab_part1/` gồm hợp đồng lỗi cục bộ + bản vá chuẩn + test Titanoboa xác nhận khóa chặt lỗ hổng

**Tags:** #k6_blockchain_web3 #day44 #defensive_audit #reentrancy_guard #access_control

---

## Day 45 — Kiểm Toán Phòng Thủ Smart Contract — Phần 2/2: Bảo Vệ `Oracle` (TWAP), Chống Trượt Giá & Phòng Thủ `MEV` (Lab Cục Bộ)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: worked_example (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hiểu rủi ro dùng giá tức thời của 1 bể thanh khoản làm Oracle; thiết kế phòng thủ bằng giá trung bình thời gian TWAP và giới hạn `minAmountOut`.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 41 (Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)): Ký dữ liệu có cấu trúc dễ đọc (`EIP-712`) chống lừa ký mù và hiểu cơ chế ví thông minh trả phí gas h; Day 42 (Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao): Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi giao dịch trê; Day 43 (Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`): Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên backend c; Day 44 (Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ)): Phân tích bản chất lỗi gọi đệ quy rút tiền trên mạng thử cục bộ và vá chặt bằng mẫu Checks-Effects-I
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 46: Ôn Tập Tích Lũy Chương 4: Quy Trình Phát Triển & Kiểm Định Hợp Đồng Thông Minh An Toàn (Tổng hợp checklist kiểm toán trước triển khai Testnet/Mainnet và giải 15 tình huống lỗi Web3 thực tế kèm đáp án.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Lab phòng thủ `audit_lab_part2/` mô phỏng biến động giá tức thời cục bộ và chứng minh cơ chế TWAP + slippage guard bảo vệ tài sản
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Lab phòng thủ `audit_lab_part2/` mô phỏng biến động giá tức thời cục bộ và chứng minh cơ chế TWAP + slippage guard bảo vệ tài sản; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hiểu rủi ro dùng giá tức thời của 1 bể thanh khoản làm Oracle; thiết kế phòng thủ bằng giá
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Kiểm Toán Phòng Thủ Smart Contract — Phần 2/2: Bảo Vệ `Oracle` (TWAP), Chống Trượt Giá & Phòng Thủ `MEV` (Lab Cục Bộ)
- **Cảnh báo / Lưu ý đặc thù:** 100% lab cục bộ / phòng thủ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hiểu rủi ro dùng giá tức thời của 1 bể thanh khoản làm Oracle
- Bài 2: thiết kế phòng thủ bằng giá trung bình thời gian TWAP và giới hạn `minAmountOut`.
- Sản phẩm đầu ra kiểm chứng: Lab phòng thủ `audit_lab_part2/` mô phỏng biến động giá tức thời cục bộ và chứng minh cơ chế TWAP + slippage guard bảo vệ tài sản

**Tags:** #k6_blockchain_web3 #day45 #oracle_security #twap #slippage_guard

---

## Day 46 — Ôn Tập Tích Lũy Chương 4: Quy Trình Phát Triển & Kiểm Định Hợp Đồng Thông Minh An Toàn
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ | Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ | Loại bài: review (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Tổng hợp checklist kiểm toán trước triển khai Testnet/Mainnet và giải 15 tình huống lỗi Web3 thực tế kèm đáp án.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 42 (Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao): Hiểu sự khác biệt giữa tài khoản/chương trình Solana so với EVM; tạo ví Ed25519 và gửi giao dịch trê; Day 43 (Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`): Thay thế mật khẩu truyền thống bằng thử thách nonce 1 lần và xác minh chữ ký EIP-4361 trên backend c; Day 44 (Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ)): Phân tích bản chất lỗi gọi đệ quy rút tiền trên mạng thử cục bộ và vá chặt bằng mẫu Checks-Effects-I; Day 45 (Kiểm Toán Phòng Thủ Smart Contract — Phần 2/2: Bảo Vệ `Oracle` (TWAP), Chống Trượt Giá & Phòng Thủ `MEV` (Lab Cục Bộ)): Hiểu rủi ro dùng giá tức thời của 1 bể thanh khoản làm Oracle; thiết kế phòng thủ bằng giá trung bìn
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Checklist kiểm toán phòng thủ 20 điểm áp dụng kiểm tra lại toàn bộ hợp đồng đã viết trong Chương 4
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Checklist kiểm toán phòng thủ 20 điểm áp dụng kiểm tra lại toàn bộ hợp đồng đã viết trong Chương 4; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Tổng hợp checklist kiểm toán trước triển khai Testnet/Mainnet và giải 15 tình huống lỗi We
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Ôn Tập Tích Lũy Chương 4: Quy Trình Phát Triển & Kiểm Định Hợp Đồng Thông Minh An Toàn
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Tổng hợp checklist kiểm toán trước triển khai Testnet/Mainnet và giải 15 tình huống lỗi Web3 thực tế kèm đáp án.
- Bài 2: Triển khai & kiểm chứng Checklist kiểm toán phòng thủ 20 điểm áp dụng kiểm tra lại toàn bộ hợp đồng đã viết trong Chương 4
- Sản phẩm đầu ra kiểm chứng: Checklist kiểm toán phòng thủ 20 điểm áp dụng kiểm tra lại toàn bộ hợp đồng đã viết trong Chương 4

**Tags:** #k6_blockchain_web3 #day46 #review #smart_contract_security #web3py

---

# Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày)

## Day 47 — Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector chuẩn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 48: Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite (Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vững trên đĩa.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `pychain/crypto/` kèm bộ kiểm thử tự động xác minh sinh khóa, ký và giải mã Keystore
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `pychain/crypto/` kèm bộ kiểm thử tự động xác minh sinh khóa, ký và giải mã Keystore; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector ch
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector chuẩn.
- Bài 2: Triển khai & kiểm chứng Gói `pychain/crypto/` kèm bộ kiểm thử tự động xác minh sinh khóa, ký và giải mã Keystore
- Sản phẩm đầu ra kiểm chứng: Gói `pychain/crypto/` kèm bộ kiểm thử tự động xác minh sinh khóa, ký và giải mã Keystore

**Tags:** #k6_blockchain_web3 #day47 #capstone #hd_wallet #crypto

---

## Day 48 — Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vững trên đĩa.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)): Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector chuẩn.
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 49: Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`) (Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục nút mới tham gia.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Gói `pychain/ledger/` đào và xác minh liên tục chuỗi 30 khối với giao dịch chuyển tiền đa đầu vào/ra
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Gói `pychain/ledger/` đào và xác minh liên tục chuỗi 30 khối với giao dịch chuyển tiền đa đầu vào/ra; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vững trên đĩa.
- Bài 2: Triển khai & kiểm chứng Gói `pychain/ledger/` đào và xác minh liên tục chuỗi 30 khối với giao dịch chuyển tiền đa đầu vào/ra
- Sản phẩm đầu ra kiểm chứng: Gói `pychain/ledger/` đào và xác minh liên tục chuỗi 30 khối với giao dịch chuyển tiền đa đầu vào/ra

**Tags:** #k6_blockchain_web3 #day48 #capstone #utxo #pow

---

## Day 49 — Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục nút mới tham gia.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)): Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector chuẩn.; Day 48 (Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite): Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vữn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 50: Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`) (Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof không cần tải toàn bộ ch)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Script `run_local_testnet.py` chạy cụm 4 nút kèm test tách-nhập mạng chứng minh đồng thuận hội tụ 100%
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Script `run_local_testnet.py` chạy cụm 4 nút kèm test tách-nhập mạng chứng minh đồng thuận hội tụ 100%; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục nút mới tham gia.
- Bài 2: Triển khai & kiểm chứng Script `run_local_testnet.py` chạy cụm 4 nút kèm test tách-nhập mạng chứng minh đồng thuận hội tụ 100%
- Sản phẩm đầu ra kiểm chứng: Script `run_local_testnet.py` chạy cụm 4 nút kèm test tách-nhập mạng chứng minh đồng thuận hội tụ 100%

**Tags:** #k6_blockchain_web3 #day49 #capstone #p2p_gossip #reorg

---

## Day 50 — Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof không cần tải toàn bộ chuỗi.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)): Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector chuẩn.; Day 48 (Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite): Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vữn; Day 49 (Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)): Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 51: Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh (Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà không lộ địa chỉ ví cụ thể.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `pychain/explorer/` + `spv_client.py` xác minh giao dịch thành công bằng Merkle Proof
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `pychain/explorer/` + `spv_client.py` xác minh giao dịch thành công bằng Merkle Proof; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof không cần tải toàn bộ chuỗi.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `pychain/explorer/` + `spv_client.py` xác minh giao dịch thành công bằng Merkle Proof
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `pychain/explorer/` + `spv_client.py` xác minh giao dịch thành công bằng Merkle Proof

**Tags:** #k6_blockchain_web3 #day50 #capstone #spv #explorer

---

## Day 51 — Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà không lộ địa chỉ ví cụ thể.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 47 (Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)): Đóng gói lớp ví an toàn có mã hóa tệp khóa, sao lưu 12 từ khôi phục và kiểm định vector chuẩn.; Day 48 (Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite): Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vữn; Day 49 (Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)): Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục ; Day 50 (Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)): Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof khôn
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 52: Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ (Viết hợp đồng giao dịch trung gian tự động giải ngân có trọng tài và khóa thời gian hoàn tiền, kiểm thử bằng Titanoboa +)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Module `pychain/zk_vote/` sinh và xác minh phiếu hợp lệ ẩn danh kèm ngăn bỏ phiếu hai lần bằng `nullifier`
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Module `pychain/zk_vote/` sinh và xác minh phiếu hợp lệ ẩn danh kèm ngăn bỏ phiếu hai lần bằng `nullifier`; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà kh
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà không lộ địa chỉ ví cụ thể.
- Bài 2: Triển khai & kiểm chứng Module `pychain/zk_vote/` sinh và xác minh phiếu hợp lệ ẩn danh kèm ngăn bỏ phiếu hai lần bằng `nullifier`
- Sản phẩm đầu ra kiểm chứng: Module `pychain/zk_vote/` sinh và xác minh phiếu hợp lệ ẩn danh kèm ngăn bỏ phiếu hai lần bằng `nullifier`

**Tags:** #k6_blockchain_web3 #day51 #capstone #zk_proof #nullifier

---

## Day 52 — Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Viết hợp đồng giao dịch trung gian tự động giải ngân có trọng tài và khóa thời gian hoàn tiền, kiểm thử bằng Titanoboa + Fuzzing.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 48 (Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite): Hoàn thiện bộ máy đồng thuận cục bộ có chống chi tiêu hai lần, tính phí giao dịch và lưu trữ bền vữn; Day 49 (Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)): Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục ; Day 50 (Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)): Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof khôn; Day 51 (Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh): Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà không lộ địa
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 53: Capstone Ngày 7/8: Backend `Web3.py` Event Indexer + Đăng Nhập Ví `SIWE` (Kết nối hợp đồng Vyper với bộ lập chỉ mục sự kiện SQLite và API FastAPI xác thực bằng chữ ký ví SIWE.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Hợp đồng `pychain_contracts/escrow.vy` vượt qua 100% unit test và 300 kịch bản fuzzing bất biến
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Hợp đồng `pychain_contracts/escrow.vy` vượt qua 100% unit test và 300 kịch bản fuzzing bất biến; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Viết hợp đồng giao dịch trung gian tự động giải ngân có trọng tài và khóa thời gian hoàn t
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Viết hợp đồng giao dịch trung gian tự động giải ngân có trọng tài và khóa thời gian hoàn tiền, kiểm thử bằng Titanoboa + Fuzzing.
- Bài 2: Triển khai & kiểm chứng Hợp đồng `pychain_contracts/escrow.vy` vượt qua 100% unit test và 300 kịch bản fuzzing bất biến
- Sản phẩm đầu ra kiểm chứng: Hợp đồng `pychain_contracts/escrow.vy` vượt qua 100% unit test và 300 kịch bản fuzzing bất biến

**Tags:** #k6_blockchain_web3 #day52 #capstone #vyper #escrow

---

## Day 53 — Capstone Ngày 7/8: Backend `Web3.py` Event Indexer + Đăng Nhập Ví `SIWE`
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Kết nối hợp đồng Vyper với bộ lập chỉ mục sự kiện SQLite và API FastAPI xác thực bằng chữ ký ví SIWE.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 49 (Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)): Khởi chạy cụm 4 nút trên máy cục bộ tự lan truyền giao dịch, giải quyết xung đột nhánh và khôi phục ; Day 50 (Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)): Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof khôn; Day 51 (Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh): Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà không lộ địa; Day 52 (Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ): Viết hợp đồng giao dịch trung gian tự động giải ngân có trọng tài và khóa thời gian hoàn tiền, kiểm 
- **Ngày kế tiếp (KHÔNG ăn lấn phạm vi):** Day 54: Capstone Ngày 8/8: Kiểm Toán Phòng Thủ Toàn Hệ Thống, Diễn Tập Sự Cố & Tài Liệu Portfolio (Rà soát lỗ hổng mật mã, double-spend, reentrancy, kiểm thử tự động toàn diện và viết tài liệu kiến trúc hoàn chỉnh.)
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Dịch vụ `pychain_dapp_backend/` đồng bộ đầy đủ trạng thái đơn ký quỹ thời gian thực
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Dịch vụ `pychain_dapp_backend/` đồng bộ đầy đủ trạng thái đơn ký quỹ thời gian thực; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Kết nối hợp đồng Vyper với bộ lập chỉ mục sự kiện SQLite và API FastAPI xác thực bằng chữ
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 7/8: Backend `Web3.py` Event Indexer + Đăng Nhập Ví `SIWE`
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Kết nối hợp đồng Vyper với bộ lập chỉ mục sự kiện SQLite và API FastAPI xác thực bằng chữ ký ví SIWE.
- Bài 2: Triển khai & kiểm chứng Dịch vụ `pychain_dapp_backend/` đồng bộ đầy đủ trạng thái đơn ký quỹ thời gian thực
- Sản phẩm đầu ra kiểm chứng: Dịch vụ `pychain_dapp_backend/` đồng bộ đầy đủ trạng thái đơn ký quỹ thời gian thực

**Tags:** #k6_blockchain_web3 #day53 #capstone #web3py #siwe

---

## Day 54 — Capstone Ngày 8/8: Kiểm Toán Phòng Thủ Toàn Hệ Thống, Diễn Tập Sự Cố & Tài Liệu Portfolio
**Prompt:**
YÊU CẦU BẮT BUỘC: LUÔN TRẢ LỜI HOÀN TOÀN BẰNG TIẾNG VIỆT CHUẨN, CHÍNH XÁC, CHI TIẾT ĐỂ HỌC & NGHIÊN CỨU OFFLINE.
Khóa học: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python | Chương: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) | Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ | Loại bài: capstone (~60 phút).
- **Phạm vi hôm nay (`in_scope`):** Rà soát lỗ hổng mật mã, double-spend, reentrancy, kiểm thử tự động toàn diện và viết tài liệu kiến trúc hoàn chỉnh.
- **Đã học ở ngày trước trong cùng Unit (KHÔNG giảng lại dài dòng):** Day 50 (Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)): Cung cấp API tra cứu khối/giao dịch/số dư và ứng dụng ví nhẹ xác minh tiền về bằng Merkle Proof khôn; Day 51 (Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh): Gắn lớp chứng minh không tiết lộ cho phép người dùng xác nhận thuộc danh sách hợp lệ mà không lộ địa; Day 52 (Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ): Viết hợp đồng giao dịch trung gian tự động giải ngân có trọng tài và khóa thời gian hoàn tiền, kiểm ; Day 53 (Capstone Ngày 7/8: Backend `Web3.py` Event Indexer + Đăng Nhập Ví `SIWE`): Kết nối hợp đồng Vyper với bộ lập chỉ mục sự kiện SQLite và API FastAPI xác thực bằng chữ ký ví SIWE
- **Sản phẩm / Code ví dụ bắt buộc (`concrete_project`):** Báo cáo kiểm toán phòng thủ `SECURITY_AUDIT.md` + bộ test toàn hệ thống đạt 100% PASS
- **Tiêu chí hoàn thành:** Hoàn thành và chạy kiểm chứng sản phẩm: Báo cáo kiểm toán phòng thủ `SECURITY_AUDIT.md` + bộ test toàn hệ thống đạt 100% PASS; Giải thích rõ bản chất & xử lý tối thiểu 2 edge case của phạm vi: Rà soát lỗ hổng mật mã, double-spend, reentrancy, kiểm thử tự động toàn diện và viết tài l
- **Sơ đồ Mermaid minh họa bắt buộc:** Sơ đồ kiến trúc / luồng dữ liệu minh họa trực quan cho: Capstone Ngày 8/8: Kiểm Toán Phòng Thủ Toàn Hệ Thống, Diễn Tập Sự Cố & Tài Liệu Portfolio
(⚠️ QUAN TRỌNG: TUYỆT ĐỐI KHÔNG tạo bài test/quiz tương tác chờ tôi trả lời hay hỏi ngược. HÃY IN RA TOÀN BỘ bài giảng, code chạy được, sơ đồ, bài tập VÀ ĐÁP ÁN CHI TIẾT CÙNG LÚC để tôi tự học offline và đối chiếu.)

**Bài tập:**
- Bài 1: Rà soát lỗ hổng mật mã, double-spend, reentrancy, kiểm thử tự động toàn diện và viết tài liệu kiến trúc hoàn chỉnh.
- Bài 2: Triển khai & kiểm chứng Báo cáo kiểm toán phòng thủ `SECURITY_AUDIT.md` + bộ test toàn hệ thống đạt 100% PASS
- Sản phẩm đầu ra kiểm chứng: Báo cáo kiểm toán phòng thủ `SECURITY_AUDIT.md` + bộ test toàn hệ thống đạt 100% PASS

**Tags:** #k6_blockchain_web3 #day54 #capstone #defensive_audit #release

---
