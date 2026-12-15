# Giáo trình: Khóa 6: Mật Mã Học Thực Chiến, Tự Xây Blockchain Từ Con Số 0, ZK-SNARK & Web3/Vyper Python

- **Lĩnh vực:** Python Cryptography Blockchain Zero Knowledge Smart Contracts Web3
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 5 Chương · 54 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Tự lập trình được toán học đường cong elliptic secp256k1, ví HD BIP-39/32 và cây Merkle/Patricia Trie bằng Python.
- Xây dựng hoàn chỉnh mạng Blockchain P2P đa nút chạy thực tế trên máy cá nhân với UTXO, PoW/PoS, Reorg và SPV.
- Hiểu và cài đặt được luồng ZK-SNARK (Schnorr, R1CS, QAP, Bilinear Pairing BN128, Groth16 tối giản).
- Viết, kiểm thử fuzzing và kiểm toán phòng thủ hợp đồng thông minh Vyper cùng backend Web3.py/Solana.

## Chương 1: Chương 1: Mật Mã Học Ứng Dụng Từ Bản Chất Toán Học Bằng Python (Day 1–11 · Độ khó 2/5)
> **Mục tiêu:** Hiểu sâu và tự lập trình các viên gạch mật mã học cốt lõi tạo nên Blockchain, tiền mã hóa, chữ ký số và ví HD hiện đại.
### Unit: Hàm Băm Mật Mã, Xác Thực Thông Điệp & Mã Hóa Đối Xứng An Toàn (4 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàm Băm Mật Mã (`SHA-256`, `SHA-3/Keccak-256`, `BLAKE2`): Hiệu Ứng Tuyết Lở & Kháng Va Chạm
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Tin Nhắn `HMAC` (Chống Timing Attack) & Dẫn Xuất Khóa `PBKDF2`/`scrypt`/`Argon2id`
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mã Hóa Xác Thực Hiện Đại `AEAD` (`AES-256-GCM` & `ChaCha20-Poly1305`) & Nguyên Tắc Không Tái Dùng Nonce
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Số Học Đồng Dư, Định Lý Fermat/Euler & Tự Lập Trình `RSA` (Kèm Cảnh Báo Padding `OAEP`/`PSS`)
### Unit: Mật Mã Đường Cong Elliptic (`secp256k1`), Ví HD (`BIP-39/32`) & Cấu Trúc Dữ Liệu `Merkle` (7 ngày · chiến lược `component`)
- **Day 5** [concept · 60p · 🖼️ `diagram_mermaid`]: Mật Mã Đường Cong Elliptic (`ECC` Trên `secp256k1`) — Tự Viết Phép Cộng Điểm & Nhân Vô Hướng Thuần Python
- **Day 6** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chữ Ký Số `ECDSA` (RFC 6979 Deterministic Nonce) & `Ed25519`: Ký, Xác Minh & Lỗi Lộ Khóa Khi Trùng `k`
- **Day 7** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Từ Khóa Công Khai Đến Địa Chỉ Ví: `Base58Check` (Bitcoin), `Bech32` & Checksum `EIP-55` (Ethereum)
- **Day 8** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ví Phân Cấp Xác Định (`HD Wallet`): 12–24 Từ Ghi Nhớ `BIP-39`, Seed & Nhánh Dẫn Xuất `BIP-32`/`BIP-44`
- **Day 9** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cây Băm `Merkle Tree` & Chứng Minh Thành Viên (`Merkle Proof`) Trong Độ Phức Tạp $O(\log N)$
- **Day 10** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc Lưu Trạng Thái `Merkle Patricia Trie (MPT)` Của Ethereum & Định Hướng `Verkle Tree`
- **Day 11** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Tổng Hợp Mật Mã Học Nền Tảng Cho Blockchain

## Chương 2: Chương 2: Tự Xây Dựng Hệ Thống Blockchain Hoàn Chỉnh Từ Con Số 0 Bằng Python (Day 12–24 · Độ khó 2/5)
> **Mục tiêu:** Tự tay lập trình đầy đủ các thành phần lõi của một mạng Blockchain chạy thực tế: UTXO, Account, PoW, PoS, Mempool, P2P Gossip và Light Client.
### Unit: Sổ Cái Phân Tán, Mô Hình Giao Dịch & Cơ Chế Đồng Thuận (`PoW` / `PoS`) (6 ngày · chiến lược `component`)
- **Day 12** [concept · 60p · 🖼️ `diagram_mermaid`]: Cấu Trúc `Block Header`, Liên Kết Chuỗi Băm, Khối Nguyên Thủy (Genesis) & Kiểm Định Toàn Vẹn Chuỗi
- **Day 13** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Giao Dịch `UTXO` Kiểu Bitcoin: Đầu Vào/Đầu Ra, Tiền Thối (Change) & Chống Chi Tiêu Hai Lần (Double-Spend)
- **Day 14** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mô Hình `Account-Balance` Kiểu Ethereum: `Nonce` Chống Phát Lại (Replay) & Tính Phí Gas
- **Day 15** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đồng Thuận `Proof-of-Work (PoW)` & Thuật Toán Tự Điều Chỉnh Độ Khó (`Difficulty Retargeting`)
- **Day 16** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đồng Thuận `Proof-of-Stake (PoS)` Mô Phỏng: Đặt Cọc (Stake), Chọn Đề Xuất VRF, Bỏ Phiếu & Phạt (`Slashing`)
- **Day 17** [concept · 60p · 🖼️ `diagram_mermaid`]: Hàng Đợi Giao Dịch Chờ (`Mempool`), Ưu Tiên Phí (`Fee Market`) & Thay Thế Phí Cao Hơn (`RBF`)
### Unit: Mạng Đồng Đẳng `P2P Gossip`, Xử Lý Phân Nhánh (`Fork/Reorg`), Light Client `SPV` & Ngôn Ngữ `Script` (7 ngày · chiến lược `component`)
- **Day 18** [concept · 60p · 🖼️ `diagram_mermaid`]: Mạng Đồng Đẳng `P2P Gossip` Với `asyncio`: Khám Phá Nút (Peer Discovery), Handshake & Lan Truyền Khối/Giao Dịch
- **Day 19** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Phân Nhánh Tạm Thời (`Fork`), Quy Tắc Chuỗi Dài Nhất (`Heavy Chain`) & Tái Tổ Chức Sổ Cái (`Chain Reorg`)
- **Day 20** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ví Nhẹ `SPV Light Client`: Chỉ Tải Header Khối & Xác Minh Giao Dịch Bằng `Merkle Proof`
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Viết Máy Ảo Ngăn Xếp `Mini-Script` Kiểu Bitcoin: `P2PKH`, Đa Chữ Ký (`Multisig 2-of-3`) & Khóa Thời Gian (`Timelock`)
- **Day 22** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Lớp 2 (`Layer 2`): Hợp Đồng `HTLC` & Kênh Thanh Toán Hai Chiều (Nguyên Lý `Lightning Network`)
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Ví Lạnh Ký Ngoại Tuyến (`Air-Gapped Signing`), Xuất Giao Dịch PSBT & Trình Duyệt Khối (`Block Explorer`)
- **Day 24** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Đánh Đổi Tam Nan Blockchain (Phi Tập Trung — Bảo Mật — Mở Rộng)

## Chương 3: Chương 3: Nhập Môn Bằng Chứng Không Tiết Lộ (`Zero-Knowledge Proofs` & `ZK-SNARK` Bằng Python) (Day 25–32 · Độ khó 2/5)
> **Mục tiêu:** Giải mã bí ẩn đằng sau công nghệ mật mã nóng nhất thế giới Web3/Quyền riêng tư bằng cách tự lập trình toán học ZK từng bước trên Python.
### Unit: Trực Giác ZK, Giao Thức `Schnorr` & Chuyển Đổi Sang `R1CS` / `QAP` (4 ngày · chiến lược `component`)
- **Day 25** [concept · 60p · 🖼️ `diagram_mermaid`]: Giao Thức `Schnorr` Không Tiết Lộ & Biến Đổi `Fiat-Shamir` (Chứng Minh Biết Khóa Riêng Không Lộ Khóa)
- **Day 26** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đa Thức Trên Trường Hữu Hạn $F_p$, Định Lý `Schwartz-Zippel` & Nội Suy `Lagrange`
- **Day 27** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biểu Diễn Bài Toán Thành Mạch Số Học & Hệ Ràng Buộc `R1CS` (Rank-1 Constraint System)
- **Day 28** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Biến Đổi `R1CS` Sang `QAP` (Quadratic Arithmetic Program) & Kiểm Tra Chia Hết Cho Đa Thức Mục Tiêu $Z(x)$
### Unit: Cặp Song Tuyến (`Bilinear Pairing`), Mô Phỏng `Groth16` & Ứng Dụng ZK Thực Tế (4 ngày · chiến lược `component`)
- **Day 29** [concept · 60p · 🖼️ `diagram_mermaid`]: Ghép Cặp Đường Cong Elliptic (`Bilinear Pairing` Trên `BN128`/`BLS12-381` Với `py_ecc`)
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Cài Đặt `Groth16` Tối Giản Bằng Python: `Trusted Setup`, Sinh Bằng Chứng (`Prover`) & Xác Minh (`Verifier`)
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ứng Dụng ZK Thực Chiến: Chứng Minh Thành Viên Trong `Merkle Tree`, Kiểm Chứng Tuổi/Số Dư & Khái Niệm `ZK-Rollup`
- **Day 32** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Luồng Đầy Đủ `Bài Toán → R1CS → QAP → Pairing → Groth16`

## Chương 4: Chương 4: Smart Contract Bằng Python (`Vyper`/`Titanoboa`/`Ape`), `Web3.py`, Solana & Kiểm Toán Phòng Thủ (Day 33–46 · Độ khó 2/5)
> **Mục tiêu:** Lập trình hợp đồng thông minh bằng ngôn ngữ Vyper đậm chất Python, kết nối Ethereum/Solana và phòng thủ lỗ hổng bảo mật Web3.
### Unit: Hợp Đồng Thông Minh Bằng `Vyper` & Kiểm Thử Siêu Tốc Với `Titanoboa` / `Ape` (6 ngày · chiến lược `component`)
- **Day 33** [concept · 60p · 🖼️ `diagram_mermaid`]: Bên Trong Máy Ảo `EVM`: Stack/Memory/Storage Slot, Chi Phí Gas, `ABI Encoding` & Function Selector 4-Byte
- **Day 34** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Ngôn Ngữ Hợp Đồng `Vyper` (Pythonic Smart Contract): Biến Trạng Thái, `HashMap`, `@external`, `Event` & Bảo Vệ Tràn Số
- **Day 35** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Triển Khai Chuẩn Token `ERC-20` Bằng `Vyper`: `transfer`, `approve/transferFrom` & Giới Hạn Quyền Đúc (Mint/Burn)
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Triển Khai Tài Sản Số `ERC-721` (NFT) Bằng `Vyper`: `tokenURI`, Metadata IPFS & Chuẩn Bản Quyền `ERC-2981`
- **Day 37** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cơ Chế Sàn Phi Tập Trung (`AMM` $x \cdot y = k$) & Quản Trị `DAO` Bỏ Phiếu Khóa Thời Gian (`Timelock`) Bằng `Vyper`
- **Day 38** [concept · 60p · 🖼️ `diagram_mermaid`]: Framework `Ape` + Kiểm Thử Bất Biến (`Stateful Fuzzing`) Với `Hypothesis` Tìm Lỗi Logic Hợp Đồng
### Unit: `Web3.py`, Lắng Nghe Sự Kiện/Indexer, `Solana` Python & Kiểm Toán Bảo Mật Phòng Thủ (8 ngày · chiến lược `component`)
- **Day 39** [concept · 60p · 🖼️ `diagram_mermaid`]: `Web3.py`: Kết Nối Node Cục Bộ (`Anvil`/`Hardhat`), Giao Dịch `EIP-1559`, Ước Lượng Gas & Ký Offline
- **Day 40** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xây Dựng Bộ Lập Chỉ Mục Sự Kiện (`Event Indexer`) Lưu PostgreSQL/SQLite & Chịu Đựng Reorg
- **Day 41** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trải Nghiệm Ví Thế Hệ Mới (`EIP-712` Typed Data Signing & Khái Niệm `Account Abstraction ERC-4337`)
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Sinh Thái `Solana` Bằng Python (`solders` & `solana-py`): Account Model, PDA & Giao Dịch Tốc Độ Cao
- **Day 43** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Xác Thực Không Mật Khẩu `Sign-In With Ethereum (SIWE)` Cho Ứng Dụng Web `FastAPI`
- **Day 44** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Phòng Thủ Smart Contract — Phần 1/2: Chặn `Reentrancy`, Sai Phân Quyền & Lỗi Gọi Ngoài (Lab Cục Bộ)
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Toán Phòng Thủ Smart Contract — Phần 2/2: Bảo Vệ `Oracle` (TWAP), Chống Trượt Giá & Phòng Thủ `MEV` (Lab Cục Bộ)
- **Day 46** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Quy Trình Phát Triển & Kiểm Định Hợp Đồng Thông Minh An Toàn

## Chương 5: Chương 5: Đồ Án Tổng Hợp Khóa 6 — `PyChain Ecosystem`: Blockchain P2P + Ví HD + Bằng Chứng ZK + Hợp Đồng `Vyper` (8 Ngày) (Day 47–54 · Độ khó 2/5)
> **Mục tiêu:** Tích hợp toàn bộ mật mã học, mạng Blockchain tự xây, mô-đun ZK và ứng dụng Web3 thành một hệ sinh thái giáo dục chạy hoàn chỉnh 100% trên máy cá nhân.
### Unit: Đồ Án `PyChain Ecosystem` — Tích Hợp Đầy Đủ (8 ngày · chiến lược `component`)
- **Day 47** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 1/8: Thư Viện Mật Mã `pychain_crypto` (HD Wallet BIP-39, ECDSA, Keystore Argon2id)
- **Day 48** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 2/8: Nhân Sổ Cái `UTXO` + `Mempool` + `PoW` Điều Chỉnh Độ Khó & Lưu Trữ SQLite
- **Day 49** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 3/8: Cụm Mạng `P2P Gossip` 4 Nút + Tự Động Đồng Bộ & Xử Lý Phân Nhánh (`Reorg`)
- **Day 50** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 4/8: Ví Nhẹ `SPV Light Client` & Giao Diện Tra Cứu Khối (`Block Explorer`)
- **Day 51** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 5/8: Tích Hợp Mô-Đun `ZK Proof` Xác Minh Quyền Bỏ Phiếu/Thành Viên Ẩn Danh
- **Day 52** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 6/8: Hợp Đồng Ký Quỹ (`Escrow`) & Chứng Chỉ Số Bằng `Vyper` Trên Anvil Cục Bộ
- **Day 53** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 7/8: Backend `Web3.py` Event Indexer + Đăng Nhập Ví `SIWE`
- **Day 54** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Ngày 8/8: Kiểm Toán Phòng Thủ Toàn Hệ Thống, Diễn Tập Sự Cố & Tài Liệu Portfolio
