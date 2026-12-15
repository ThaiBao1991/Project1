# Giáo trình: Khóa 2 ★ TRỌNG TÂM: Toán AI + ML/DL + Tự Xây, Train, Distill, Align & Triển Khai AI/LLM (2025–2026) Từ Số 0

- **Lĩnh vực:** Artificial Intelligence, Deep Learning & Building LLMs From Scratch
- **Nhóm ngành (Archetype):** software_it
- **Tổng thời lượng:** 10 Chương · 186 Ngày (~60 phút/ngày)

## Mục tiêu đầu ra toàn khóa
- Hiểu sâu và tự code Toán AI (Linear Algebra, Gradient/AdamW, Entropy/KL) và Classical ML/XGBoost
- Tự viết Autograd Engine (micrograd), BPE Tokenizer tiếng Việt và kiến trúc LLM 2026 (RoPE, GQA, SwiGLU, MLA, Fine-Grained MoE, MTP, Mamba SSM)
- Thành thạo Pretraining, Scaling Laws, Debug NaN, FlashAttention/Triton, FP8, Distributed DDP/FSDP và Post-Training (LoRA/Unsloth/DPO/GRPO/Distillation)
- Biết mổ xẻ mô hình (Logit Lens/SAE), mở rộng Multimodal (Flow Matching/VLM), nén GGUF/INT4, chạy vLLM/SGLang và xây RAG + MCP/A2A Agents

## Chương 1: Chương 1: Toán Học AI Trực Quan Bằng Code Từ Con Số 0 (NumPy & Hình Học) (Day 1–22 · Độ khó 2/5)
> **Mục tiêu:** Xây trực giác hình học & code thực thi cho Đại số tuyến tính, Giải tích Gradient và Xác suất/Thông tin.
### Unit: NumPy & Đại Số Tuyến Tính Thực Chiến Cho Mạng Nơ-ron (7 ngày · chiến lược `component`)
- **Day 1** [concept · 60p · 🖼️ `diagram_mermaid`]: NumPy `ndarray`: Shape, Stride, Dtype (`fp32`/`fp16`/`bf16`) & Bộ Nhớ Liên Tục
- **Day 2** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Broadcasting, Vectorization & Ký Hiệu `np.einsum` (Xóa Bỏ Vòng Lặp Chậm)
- **Day 3** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vector, Chuẩn L1/L2, Tích Vô Hướng (Dot Product) & Độ Tương Đồng Cosine
- **Day 4** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Nhân Ma Trận Là Biến Đổi Không Gian & Tầng Tuyến Tính `y = xW^T + b`
- **Day 5** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hạng Ma Trận (Rank), Ma Trận Nghịch Đảo, Hệ Phương Trình & Lý Do Ra Đời LoRA
- **Day 6** [concept · 60p · 🖼️ `diagram_mermaid`]: Trị Riêng (Eigenvalues), Phân Rã Giá Trị Kỳ Dị (SVD) & PCA Từ Con Số 0
- **Day 7** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Chuẩn Hóa Vector (L2 Norm, LayerNorm, RMSNorm) & Softmax Ổn Định Số Học
### Unit: Giải tích Vi phân, Gradient & Tối ưu hóa (6 ngày · chiến lược `component`)
- **Day 8** [concept · 60p · 🖼️ `diagram_mermaid`]: Đạo Hàm Số Học, Ý Nghĩa Độ Dốc & Kiểm Tra Gradient (Gradient Checking)
- **Day 9** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Đạo Hàm Riêng, Vector Gradient & Ma Trận Jacobian Trên Hàm Nhiều Biến
- **Day 10** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quy Tắc Dây Chuyền (Chain Rule) & Đồ Thị Tính Toán (Computational Graph)
- **Day 11** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gradient Descent, Learning Rate, SGD & Momentum Từ Con Số 0
- **Day 12** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: RMSProp, Adam & AdamW (Decoupled Weight Decay) — Bộ Tối Ưu Chuẩn Của LLM
- **Day 13** [concept · 60p · 🖼️ `diagram_mermaid`]: Lịch Trình Learning Rate: Warmup Tuyến Tính, Cosine Decay & Gradient Clipping
### Unit: Xác suất, Thống kê & Lý thuyết Thông tin Cho Ngôn Ngữ Máy (9 ngày · chiến lược `component`)
- **Day 14** [concept · 60p · 🖼️ `diagram_mermaid`]: Xác Suất Có Điều Kiện, Định Lý Bayes & Phân Loại Naive Bayes Từ 0
- **Day 15** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Phối Chuẩn (Gaussian), Categorical, Bernoulli & Khởi Tạo Trọng Số Xavier/Kaiming
- **Day 16** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Ước Lượng Hợp Lý Cực Đại (MLE) & Negative Log-Likelihood (NLL)
- **Day 17** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Shannon Entropy, Cross-Entropy Loss & Perplexity Trong Đánh Giá LLM
- **Day 18** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: KL-Divergence & Ứng Dụng Trong VAE, Distillation & RLHF/GRPO
- **Day 19** [concept · 60p · 🖼️ `diagram_mermaid`]: Lấy Mẫu Xác Suất: Temperature, Top-k, Top-p (Nucleus) & Monte Carlo
- **Day 20** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kiểm Định Giả Thuyết, Khoảng Tin Cậy Bootstrap & Đánh Giá Mô Hình Khách Quan
- **Day 21** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Trực Quan Hóa Toán AI: Đường Cong Loss, Histogram Gradient & Bản Đồ Nhiệt Attention
- **Day 22** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 1: Kiểm Chứng Nền Tảng Toán Học AI Bằng Code

## Chương 2: Chương 2: Machine Learning Cổ Điển & Kỹ Nghệ Dữ Liệu Bảng (Day 23–39 · Độ khó 2/5)
> **Mục tiêu:** Nắm tư duy học máy, chống overfitting, tiền xử lý đặc trưng và các thuật toán mạnh nhất cho dữ liệu bảng.
### Unit: Quy trình Học máy & Thuật toán Tuyến tính / Cây quyết định (6 ngày · chiến lược `component`)
- **Day 23** [concept · 60p · 🖼️ `diagram_mermaid`]: Bản Chất Học Máy: Train/Val/Test, Bias-Variance & Chống Data Leakage
- **Day 24** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Hồi Quy Tuyến Tính, Ridge (L2) & Lasso (L1) Từ Số 0 Và Với `scikit-learn`
- **Day 25** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Loại Logistic, Precision/Recall, F1, ROC-AUC & Dữ Liệu Mất Cân Bằng
- **Day 26** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `scikit-learn` `Pipeline`, `ColumnTransformer` & Cross-Validation Phân Tầng
- **Day 27** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Cây Quyết Định (Gini/Entropy) & Rừng Ngẫu Nhiên (Random Forest)
- **Day 28** [concept · 60p · 🖼️ `diagram_mermaid`]: KNN, Cây KD-Tree & Support Vector Machine (Margin & Kernel Trick)
### Unit: Gradient Boosting, Học không giám sát, Chuỗi thời gian & Optuna (11 ngày · chiến lược `component`)
- **Day 29** [concept · 60p · 🖼️ `diagram_mermaid`]: Nguyên Lý Gradient Boosting: Học Nối Tiếp Phần Dư (Residual Fitting)
- **Day 30** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Thực Chiến `XGBoost`, `LightGBM` & `CatBoost` Với Early Stopping
- **Day 31** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kỹ Nghệ Đặc Trưng (Feature Engineering): Biến Thời Gian, Tương Tác & Target Encoding
- **Day 32** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Phân Cụm Không Giám Sát: Tự Code K-Means++, DBSCAN & Hierarchical Clustering
- **Day 33** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giảm Chiều Phi Tuyến (`t-SNE`/`UMAP`) & Phát Hiện Bất Thường (`Isolation Forest`)
- **Day 34** [concept · 60p · 🖼️ `diagram_mermaid`]: Dự Báo Chuỗi Thời Gian: Chia Tập Theo Thời Gian, Lag Features & `statsmodels`/SARIMA
- **Day 35** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Siêu Tham Số Tự Động Với `Optuna` & Ghi Nhật Ký Thí Nghiệm `MLflow`
- **Day 36** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hiệu Chỉnh Xác Suất (Calibration) & Xếp Chồng Mô Hình (Stacking Ensemble)
- **Day 37** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hệ Thống Gợi Ý (Recommender): Lọc Cộng Tác SVD & Hai Tháp (Two-Tower)
- **Day 38** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Dự Án Nhỏ Chương 2: Hệ Thống Dự Báo & Giải Thích Rủi Ro Hoàn Chỉnh
- **Day 39** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 2: Bản Đồ Thuật Toán Học Máy Cổ Điển

## Chương 3: Chương 3: Tự Code Autograd (`micrograd`) & Làm Chủ PyTorch / JAX (Day 40–56 · Độ khó 2/5)
> **Mục tiêu:** Tự tay viết động cơ vi phân tự động bằng Python thuần để hiểu 100% phép màu bên dưới PyTorch, rồi thành thạo PyTorch & JAX.
### Unit: Tự Code Động Cơ Autograd & Mạng Nơ-ron Bằng Python Thuần (`micrograd`) (4 ngày · chiến lược `component`)
- **Day 40** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 1/4: Lớp `Value`, Đồ Thị Tính Toán & Phép Cộng/Nhân/Lũy Thừa
- **Day 41** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 2/4: Sắp Xếp Topo & Phương Thức `.backward()` Tổng Quát
- **Day 42** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 3/4: Xây `Neuron`, `Layer`, `MLP` & Vòng Lặp Huấn Luyện
- **Day 43** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code `micrograd` — Phần 4/4: Nâng Cấp Lên `TinyTensor` Autograd Trên Mảng NumPy
### Unit: PyTorch Chuyên Sâu & Khái Niệm Phần Cứng GPU (13 ngày · chiến lược `component`)
- **Day 44** [concept · 60p · 🖼️ `diagram_mermaid`]: PyTorch `Tensor`, Device CPU/CUDA/MPS, `autograd` & Tránh Lỗi Rò Đồ Thị (`.detach()`)
- **Day 45** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `nn.Module`, `nn.Parameter`, `register_buffer`, Hooks & Quản Lý `state_dict`
- **Day 46** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `Dataset`, `IterableDataset`, `DataLoader`, `collate_fn` & pin_memory
- **Day 47** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vòng Lặp Huấn Luyện Chuẩn Công Nghiệp: Checkpoint, Resume, Grad Accumulation & Early Stopping
- **Day 48** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Hàm Kích Hoạt (`ReLU`/`GELU`/`SiLU`/`SwiGLU`), Dropout, BatchNorm vs LayerNorm vs RMSNorm
- **Day 49** [concept · 60p · 🖼️ `diagram_mermaid`]: Mixed Precision Training (`torch.amp`: FP16/BF16, `GradScaler`) & Định Dạng Số Thực AI
- **Day 50** [worked_example · 60p · 🖼️ `diagram_mermaid`]: `torch.compile` (TorchDynamo + Inductor) & `torch.profiler` Tìm Điểm Nghẽn
- **Day 51** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Viết `torch.autograd.Function` Tùy Chỉnh & Gradient Checkpointing (Tiết Kiệm VRAM)
- **Day 52** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Thiết Kế Hàm Mất Mát: Focal Loss, Label Smoothing, Contrastive (InfoNCE) & Triplet Loss
- **Day 53** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Học Biểu Diễn (Embedding Space), Hard Negative Mining & Đánh Giá Không Gian Vector
- **Day 54** [concept · 60p · 🖼️ `diagram_mermaid`]: Nhập Môn `JAX` & `Flax` (Lập Trình Hàm Thuần Khiết, `jit`, `vmap`, grad)
- **Day 55** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phần Cứng GPU Cho Kỹ Sư AI: SM, Warp, SRAM vs HBM & Arithmetic Intensity
- **Day 56** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 3: Nối `micrograd` Với Kiến Trúc PyTorch 2.x & Phần Cứng

## Chương 4: Chương 4: Thị Giác Máy Tính (CV), Âm Thanh AI (Speech) & Nền Tảng Chuỗi (Day 57–76 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ xử lý ảnh/video AI, nhận dạng & tổng hợp giọng nói, và tiến hóa kiến trúc xử lý chuỗi trước Transformer.
### Unit: Computer Vision Từ CNN Đến Vision Transformer, YOLO & SAM (10 ngày · chiến lược `component`)
- **Day 57** [concept · 60p · 🖼️ `diagram_mermaid`]: Xử Lý Ảnh Số Với `OpenCV` & `Albumentations`: Không Gian Màu, Bộ Lọc & Augmentation
- **Day 58** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tầng Tích Chập 2D (`Conv2d`), Pooling & Kiến Trúc Residual (`ResNet`)
- **Day 59** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vision Transformer (`ViT`): Cắt Ảnh Thành Patch Tokens & Positional Embedding 2D
- **Day 60** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Tự Giám Sát Thị Giác (`DINOv2` / `MAE` — Masked Autoencoders): Học Đặc Trưng Không Cần Nhãn
- **Day 61** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Phát Hiện Vật Thể Thời Gian Thực Với `YOLO` (Ultralytics), IoU & Non-Max Suppression
- **Day 62** [concept · 60p · 🖼️ `diagram_mermaid`]: Theo Dõi Đa Vật Thể Trong Video (`ByteTrack` + Bộ Lọc `Kalman`) & Nhận Diện Hành Động
- **Day 63** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Phân Đoạn Ảnh Tương Tác Với `SAM 2` (Segment Anything Ảnh & Video) & Semantic Segmentation
- **Day 64** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: OCR & Trích Xuất Tài Liệu Tiếng Việt (`PaddleOCR` / `EasyOCR` + Layout Parsing)
- **Day 65** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Đa Phương Thức `CLIP` & `SigLIP`: Ghép Không Gian Ảnh–Văn Bản Để Tìm Ảnh Bằng Chữ
- **Day 66** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mạng Nơ-ron Đồ Thị (`GNN`: GCN, GraphSAGE & GAT Với `PyTorch Geometric`) Cho Mạng Xã Hội & Phân Tử
### Unit: Âm Thanh AI (ASR/TTS) & Tiến Hóa Mô Hình Chuỗi (RNN → Attention) (10 ngày · chiến lược `component`)
- **Day 67** [concept · 60p · 🖼️ `diagram_mermaid`]: Âm Thanh Số Cho AI: Sóng Âm, STFT, Mel-Spectrogram & `torchaudio`/`librosa`
- **Day 68** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhận Dạng Giọng Nói Tiếng Việt Với `Whisper` / `faster-whisper` & VAD (`Silero VAD`)
- **Day 69** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tổng Hợp Giọng Nói Hiện Đại (Neural TTS, Codec Audio & Vocoder)
- **Day 70** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: NLP Truyền Thống & Word Embeddings: TF-IDF, Skip-Gram Word2Vec Từ Con Số 0
- **Day 71** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Chuỗi `RNN`, `LSTM` & `GRU`: Trạng Thái Ẩn & Vấn Đề Nút Cổ Chai Ngữ Cảnh
- **Day 72** [concept · 60p · 🖼️ `diagram_mermaid`]: Seq2Seq & Sự Ra Đời Của Cơ Chế Chú Ý (Bahdanau / Luong Attention)
- **Day 73** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Nhập Môn Học Tăng Cường (`RL`) — Phần 1/3: `MDP`, Hàm Giá Trị, `Q-Learning` & `DQN`
- **Day 74** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Tăng Cường (`RL`) — Phần 2/3: `Policy Gradient (REINFORCE)`, Baseline & `Actor-Critic (A2C)`
- **Day 75** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Học Tăng Cường (`RL`) — Phần 3/3: Thiết Kế Hàm Thưởng (`Reward Shaping`) & Tránh Lách Luật Thưởng
- **Day 76** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 4: Liên Kết Vision, Speech, Sequence & RL

## Chương 5: Chương 5: Từ Bigram → MLP (`makemore`) → Tự Code BPE Tokenizer Tiếng Việt/UTF-8 (Day 77–88 · Độ khó 2/5)
> **Mục tiêu:** Đi đúng lộ trình Andrej Karpathy: xây mô hình ngôn ngữ từng viên gạch và tự viết bộ tách từ BPE hoàn chỉnh.
### Unit: Xây Mô Hình Ngôn Ngữ Từ Số 0 (`makemore` 5 Giai Đoạn) (6 ngày · chiến lược `component`)
- **Day 77** [concept · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Ngôn Ngữ Bigram (Bảng Đếm Xác Suất) & Đo NLL Trên Tên Tiếng Việt
- **Day 78** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Biến Bảng Đếm Thành Mạng Nơ-ron 1 Tầng (One-Hot + Softmax + Cross-Entropy)
- **Day 79** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Ngôn Ngữ MLP (Kiến Trúc Bengio 2003): Bảng Embedding & Cửa Sổ Ngữ Cảnh
- **Day 80** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Chẩn Đoán Bệnh Lý Huấn Luyện: Dead Neurons, Bão Hòa `tanh` & Tự Code `BatchNorm1d`
- **Day 81** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Backprop Ninja: Tự Viết Đạo Hàm Ngược Thủ Công Qua Cross-Entropy, Linear & BatchNorm
- **Day 82** [concept · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Phân Cấp Kiểu WaveNet: Mở Rộng Cửa Sổ Ngữ Cảnh Bằng Tích Chập Giãn Nở
### Unit: Tự Code Bộ Tách Từ BPE Tokenizer Chuẩn GPT-4 / Tiếng Việt UTF-8 (6 ngày · chiến lược `component`)
- **Day 83** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 1/5: Mã Hóa Byte-Level UTF-8 & Đếm Cặp Byte Phổ Biến
- **Day 84** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 2/5: Thuật Toán Huấn Luyện `BasicBPE` (Encode & Decode)
- **Day 85** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 3/5: Pre-Tokenization Bằng Regex Kiểu GPT-4 & Xử Lý Dấu Tiếng Việt
- **Day 86** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 4/5: Special Tokens (`<|bos|>`, `<|eos|>`, ChatML) & Lưu Tải Tệp
- **Day 87** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Code Tokenizer — Phần 5/5: Đối Chiếu `tiktoken`, `SentencePiece` & HuggingFace `tokenizers` (Rust)
- **Day 88** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 5: Trình Phân Tích Tokenizer & Mô Hình Ngôn Ngữ Sơ Khai

## Chương 6: Chương 6: Tự Code Kiến Trúc LLM 2025–2026 Từ Số 0 (GPT → LLaMA → DeepSeek MLA/MoE/MTP & Mamba) (Day 89–109 · Độ khó 2/5)
> **Mục tiêu:** Tự viết bằng PyTorch thuần mọi khối kiến trúc từ GPT cổ điển đến LLaMA-3, DeepSeek-V3 (MLA + Fine-Grained MoE + MTP) và Mamba SSM.
### Unit: Tự Code GPT & LLaMA-3 Hiện Đại Từ Con Số 0 (6 Phần Chặt Chẽ) (8 ngày · chiến lược `component`)
- **Day 89** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 1/6: Token Embedding, Weight Tying & `RMSNorm`
- **Day 90** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 2/6: Scaled Dot-Product Attention 1-Head & Mặt Nạ Nhân Quả (Causal Mask)
- **Day 91** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 3A/7: Toán Học Phép Xoay Vị Trí `RoPE` (Complex Rotation & Extrapolation)
- **Day 92** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 3B/7: Grouped-Query Attention (`GQA`) & Tối Ưu Dung Lượng KV-Cache
- **Day 93** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 4/7: `SwiGLU` Feed-Forward, Residual Stream & Ghép Transformer Block
- **Day 94** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 5/7: Lắp Ráp Mô Hình `MiniLLaMA` Hoàn Chỉnh, Đếm Tham Số & Tính FLOPs
- **Day 95** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 6/7: Cài Đặt `KV-Cache` & Vòng Sinh Văn Bản Tăng Tốc 10×
- **Day 96** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code Transformer — Phần 7/7: Giải Mã Nâng Cao — `Beam Search`, `Min-P`, `Repetition Penalty` & Dừng Chuỗi (`Stop Sequences`)
### Unit: Kiến Trúc LLM Đột Phá 2025–2026: MLA, Fine-Grained MoE, MTP, Long-Context & Mamba SSM (13 ngày · chiến lược `component`)
- **Day 97** [concept · 60p · 🖼️ `diagram_mermaid`]: Multi-Head Latent Attention (`MLA`) — Phần 1/2: Nén `KV` Hạng Thấp & Phép Hấp Thụ Ma Trận (`Matrix Absorption`)
- **Day 98** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Multi-Head Latent Attention (`MLA`) — Phần 2/2: Cài Đặt Hoàn Chỉnh `MLA` Kèm `Decoupled RoPE`
- **Day 99** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mixture-of-Experts (`MoE`) — Phần 1/3: Router Top-k, Chuyên Gia Thưa & Chi Phí Active Params
- **Day 100** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mixture-of-Experts (`MoE`) — Phần 2/3: Fine-Grained Experts, Shared Experts & Cân Bằng Tải Không Phụ Trợ
- **Day 101** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Mixture-of-Experts (`MoE`) — Phần 3/3: Capacity Factor, Token Dropping & Phân Tích Chuyên Môn Hóa
- **Day 102** [concept · 60p · 🖼️ `diagram_mermaid`]: Multi-Token Prediction (`MTP`): Dự Đoán Nhiều Token Cùng Lúc Khi Pretrain
- **Day 103** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mở Rộng Ngữ Cảnh Siêu Dài (Long-Context): YaRN, NTK-RoPE Scaling & Sliding Window Attention
- **Day 104** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ngoài Transformer — Phần 1/3: State Space Models (`SSM`) & Định Luật Tuyến Tính $O(N)$
- **Day 105** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ngoài Transformer — Phần 2/3: Selective Scan (`Mamba`) Phụ Thuộc Đầu Vào
- **Day 106** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Ngoài Transformer — Phần 3/3: Mô Hình Lai Hybrid (Mamba + Attention Kiểu Jamba/Nemotron)
- **Day 107** [concept · 60p · 🖼️ `diagram_mermaid`]: Ánh Xạ & Nạp Trọng Số Thực Từ Mô Hình Mã Nguồn Mở (GPT-2 / Qwen / LLaMA Safetensors)
- **Day 108** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Sinh Văn Bản Không Giảm Chất Lượng: Speculative Decoding Từ Số 0
- **Day 109** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 6: Bảng So Sánh Toàn Cảnh Kiến Trúc LLM 2019–2026

## Chương 7: Chương 7: Dữ Liệu Huấn Luyện, Pretraining Hoàn Chỉnh, Triton GPU, FP8 & Train Phân Tán (CS336) (Day 110–131 · Độ khó 2/5)
> **Mục tiêu:** Làm chủ toàn bộ hạ tầng huấn luyện LLM thực thụ: từ lọc dữ liệu quy mô lớn, định luật Scaling Laws, kernel GPU đến train nhiều GPU.
### Unit: Kỹ Nghệ Dữ Liệu Pretraining (Data Engineering At Scale) (5 ngày · chiến lược `component`)
- **Day 110** [concept · 60p · 🖼️ `diagram_mermaid`]: Thu Thập, Làm Sạch Văn Bản Web & Bộ Lọc Chất Lượng Heuristic (Kiểu FineWeb)
- **Day 111** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Khử Trùng Lặp Quy Mô Lớn Bằng Exact Hash & `MinHash LSH` (Near-Deduplication)
- **Day 112** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Pha Trộn Nguồn Dữ Liệu (Code/Wiki/Sách/VN), Token Sharding & Sequence Packing
- **Day 113** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Bộ Lọc Chất Lượng Bằng Mô Hình Nhỏ (`FastText` / `DeBERTa` Classifier Kiểu `FineWeb-Edu`)
- **Day 114** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Đọc Luồng Dữ Liệu Tốc Độ Cao (`WebDataset` / `StreamingDataset`) & Kiểm Tra Nhiễm Tập Test (Decontamination)
### Unit: Pretraining Thực Chiến, Scaling Laws & Gỡ Lỗi Huấn Luyện (7 ngày · chiến lược `component`)
- **Day 115** [concept · 60p · 🖼️ `diagram_mermaid`]: Định Luật Quy Mô (`Scaling Laws` — Chinchilla & Overtraining Kiểu `LLaMA-3`/`Qwen`)
- **Day 116** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Kích Thước Batch Tới Hạn (`Critical Batch Size`), `Gradient Noise Scale` & Mở Rộng Batch An Toàn
- **Day 117** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vòng Lặp Pretraining Hoàn Chỉnh Cho Mini-LLM Tiếng Việt/Anh (10M–30M Tham Số)
- **Day 118** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Gỡ Lỗi Thực Tế Khi Tự Train LLM: `NaN Loss`, Loss Spike, Gradient Explosion & `z-loss`
- **Day 119** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Chuyển Giao Siêu Tham Số Từ Mô Hình Nhỏ Sang Lớn Với `muP` (Maximal Update Parametrization)
- **Day 120** [concept · 60p · 🖼️ `diagram_mermaid`]: Lịch Trình Dữ Liệu (Data Curriculum) & Pha Anneal/Mid-Training (Kéo Dài Ngữ Cảnh & Dữ Liệu Chất Lượng Cao)
- **Day 121** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Pha Huấn Luyện Mở Rộng Ngữ Cảnh Dài (`Continued Pretraining` 4K → 32K/128K + `Ring Attention`)
### Unit: Triton GPU Kernels, FlashAttention-3, FP8 & Train Phân Tán Nhiều GPU (DDP/FSDP/DeepSpeed) (10 ngày · chiến lược `component`)
- **Day 122** [concept · 60p · 🖼️ `diagram_mermaid`]: Lập Trình GPU Bằng Python Với `Triton` — Phần 1/3: Vector Add & Fused Softmax Kernel
- **Day 123** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lập Trình GPU Với `Triton` — Phần 2/3: Fused `RMSNorm` + `Cross-Entropy` Tiết Kiệm Hàng GB VRAM
- **Day 124** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: FlashAttention (v2 & v3) — Phần 3/3: Online Softmax & Tiling Trong SRAM
- **Day 125** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện `FP8` (E4M3/E5M2) & FlashAttention-3 Bất Đồng Bộ Trên Phần Cứng Mới
- **Day 126** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Giao Tiếp Tập Thể Đa GPU (`NCCL`/`Gloo`): All-Reduce, Reduce-Scatter, All-Gather & Ring Topology
- **Day 127** [concept · 60p · 🖼️ `diagram_mermaid`]: Data Parallelism (`DDP`): Đồng Bộ Gradient, `DistributedSampler` & Chồng Lấp Giao Tiếp
- **Day 128** [worked_example · 60p · 🖼️ `diagram_mermaid`]: ZeRO (Stage 1/2/3), PyTorch `FSDP2` & `DeepSpeed`: Chia Nhỏ Trạng Thái Optimizer & Trọng Số
- **Day 129** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: 3D/4D Parallelism: Tensor Parallel (Megatron), Pipeline Parallel (1F1B) & Expert Parallel (`EP` Cho MoE)
- **Day 130** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Vận Hành Cụm Huấn Luyện Dài Ngày: `Async Checkpointing`, Tự Phục Hồi Khi Chết Nút & Giám Sát `MFU`
- **Day 131** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 7: Thiết Kế Bản Vẽ Hạ Tầng Pretraining Từ A→Z

## Chương 8: Chương 8: Post-Training, Fine-Tuning (LoRA/Unsloth), Căn Chỉnh Suy Luận (DPO/GRPO) & Chưng Cất (Day 132–147 · Độ khó 2/5)
> **Mục tiêu:** Biến Base LLM chỉ biết nối chữ thành Trợ lý AI thông minh, biết tuân lệnh, biết tự suy luận từng bước và gọn nhẹ.
### Unit: SFT, LoRA/QLoRA & Tăng Tốc Fine-Tuning Với `Unsloth` (6 ngày · chiến lược `component`)
- **Day 132** [concept · 60p · 🖼️ `diagram_mermaid`]: Supervised Fine-Tuning (`SFT`): Định Dạng Hội Thoại ChatML, Mask Loss Phần Prompt
- **Day 133** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Tự Code `LoRA` Từ Con Số 0 Bằng PyTorch: Tầng Nhánh Hạng Thấp $A, B$ & Hợp Nhất Trọng Số
- **Day 134** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `QLoRA` (4-bit NormalFloat NF4 + Double Quantization) & `bitsandbytes`
- **Day 135** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tăng Tốc Fine-Tune Gấp 2× & Giảm 60% VRAM Với `Unsloth`
- **Day 136** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Tạo Dữ Liệu Tổng Hợp Chất Lượng Cao (Synthetic Data) & Lọc Tiến Hóa (Evol-Instruct / Rejection Sampling)
- **Day 137** [concept · 60p · 🖼️ `diagram_mermaid`]: Chưng Cất Tri Thức (Knowledge Distillation): Logit KD & Sequence Distillation Kiểu DeepSeek-R1-Distill
### Unit: Căn Chỉnh AI & Huấn Luyện Mô Hình Suy Luận: RLHF, DPO & GRPO / RLVR (DeepSeek-R1) (10 ngày · chiến lược `component`)
- **Day 138** [concept · 60p · 🖼️ `diagram_mermaid`]: Dữ Liệu Sở Thích (Chosen vs Rejected) & Mô Hình Phần Thưởng (Bradley-Terry Reward Model)
- **Day 139** [worked_example · 60p · 🖼️ `diagram_mermaid`]: RLHF Với `PPO`: Policy, Reference, Critic, GAE & Phạt KL Chống Reward Hacking
- **Day 140** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Tự Code `DPO` (Direct Preference Optimization) & Biến Thể `SimPO` / `ORPO`
- **Day 141** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện Mô Hình Biết Suy Luận — Phần 1/2: Thuật Toán `GRPO` & Nhóm Advantage Không Cần Critic
- **Day 142** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Huấn Luyện Mô Hình Biết Suy Luận — Phần 2/2: Thiết Kế Môi Trường Phần Thưởng Kiểm Chứng (`RLVR` Toán/Code/Format)
- **Day 143** [concept · 60p · 🖼️ `diagram_mermaid`]: Phần Thưởng Theo Bước (`Process Reward Model — PRM`) & Dữ Liệu Suy Luận Có Kiểm Chứng Từng Dòng
- **Day 144** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Suy Luận Tại Thời Điểm Chạy (`Test-Time Compute`): Best-of-N, Self-Consistency & Tree Search
- **Day 145** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Hợp Nhất Trọng Số Mô Hình Không Cần Train Lại (`Model Merging`: SLERP, TIES, DARE & `mergekit`)
- **Day 146** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Đánh Giá LLM Khách Quan: `lm-eval-harness`, `pass@k` Cho Code & LLM-as-a-Judge Chống Thiên Lệch
- **Day 147** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 8: Chọn Chiến Lược SFT vs LoRA vs DPO vs GRPO vs Distillation

## Chương 9: Chương 9: Mechanistic Interpretability, An Toàn AI, Đa Phương Thức (Flow Matching) & Serving Tối Ưu (Day 148–165 · Độ khó 2/5)
> **Mục tiêu:** Mổ xẻ bên trong não bộ AI, bảo vệ mô hình, mở rộng sang ảnh/âm thanh/video và nén chạy siêu nhanh trên phần cứng thật.
### Unit: Mechanistic Interpretability & An Toàn AI Thực Chiến (4 ngày · chiến lược `component`)
- **Day 148** [concept · 60p · 🖼️ `diagram_mermaid`]: Mechanistic Interpretability — Phần 1/3: Residual Stream, `Logit Lens` & `TransformerLens`
- **Day 149** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mechanistic Interpretability — Phần 2/4: `Activation Patching` & Định Vị Mạch Nhân Quả (`Induction Heads`)
- **Day 150** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Mechanistic Interpretability — Phần 3/4: `Sparse Autoencoders (SAE)` & Lái Đặc Trưng (`Feature Steering`)
- **Day 151** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: An Toàn AI & Phòng Thủ — Phần 4/4: Chống Prompt Injection, Kiểm Định Trích Dẫn & Red-Teaming Phòng Thủ
### Unit: AI Sinh Đa Phương Thức 2025–2026: Flow Matching, DiT & Vision-Language Models (VLM) (6 ngày · chiến lược `component`)
- **Day 152** [concept · 60p · 🖼️ `diagram_mermaid`]: Autoencoder & Variational Autoencoder (`VAE`): Nén Ảnh Vào Không Gian Ẩn + Reparameterization Trick
- **Day 153** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Mô Hình Khuếch Tán (`DDPM`/`DDIM`): Thêm Nhiễu Thuận, Dự Đoán Nhiễu Ngược & `Classifier-Free Guidance (CFG)`
- **Day 154** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Flow Matching (Rectified Flow) & Diffusion Transformer (`DiT`) — Chuẩn Sinh Ảnh/Video 2026
- **Day 155** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Kiến Trúc Vision-Language Model (`VLM` Kiểu LLaVA/Qwen-VL): `SigLIP` Encoder & `Dynamic Resolution`
- **Day 156** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Native Multimodal / Omni AI: Token Hóa Âm Thanh (`RVQ`) & Video Chung 1 Transformer
- **Day 157** [concept · 60p · 🖼️ `diagram_mermaid`]: Tinh Chỉnh Mô Hình Sinh Ảnh Bằng `LoRA` (`Diffusers`) & Đánh Giá Chất Lượng (`FID`/`CLIPScore`)
### Unit: Lượng Tử Hóa (Quantization) & Engine Suy Luận Tốc Độ Cao (`llama.cpp`, `vLLM`, `SGLang`) (8 ngày · chiến lược `component`)
- **Day 158** [concept · 60p · 🖼️ `diagram_mermaid`]: Lượng Tử Hóa Trọng Số — Phần 1/2: Symmetric/Asymmetric `INT8` & Group-Wise `INT4` Từ Con Số 0
- **Day 159** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Lượng Tử Hóa Nâng Cao — Phần 2/2: `AWQ` (Bảo Vệ Kênh Nhạy Cảm), `GPTQ`, `FP8` & Lượng Tử Hóa `KV-Cache`
- **Day 160** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Định Dạng `GGUF` & Chạy LLM Cục Bộ Bằng `llama.cpp` / `Ollama` (CPU + Hybrid GPU Offload)
- **Day 161** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: `vLLM` & PagedAttention + Continuous Batching: Phục Vụ Hàng Chục Người Dùng Đồng Thời
- **Day 162** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: `SGLang` & RadixAttention + Constrained Decoding (JSON Schema / FSM)
- **Day 163** [concept · 60p · 🖼️ `diagram_mermaid`]: Tối Ưu Phục Vụ Production: `TTFT` vs `TPOT`, `Prefill-Decode Disaggregation` & Kiểm Thử Tải LLM
- **Day 164** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Xuất Mô Hình Sang `ONNX Runtime` & Tối Ưu Graph Cho Edge / Desktop Offline
- **Day 165** [review · 60p · 🖼️ `diagram_mermaid`]: Ôn Tập Tích Lũy Chương 9: Interpretability, Multimodal & Tối Ưu Serving

## Chương 10: Chương 10: Search Engine/RAG, MCP + A2A Agents & Capstone 14 Ngày Tự Xây Mini-LLM Tiếng Việt (Day 166–186 · Độ khó 2/5)
> **Mục tiêu:** Xây dựng hệ tìm kiếm lai, Agent theo chuẩn MCP & A2A 2026 và hoàn tất dự án Capstone tự xây + train + triển khai AI của riêng bạn.
### Unit: Search Engine Từ 0, Hybrid RAG, MCP & A2A Multi-Agent (7 ngày · chiến lược `component`)
- **Day 166** [concept · 60p · 🖼️ `diagram_mermaid`]: Tự Code Search Engine: `BM25` + Vector Dense Search + Reciprocal Rank Fusion (`RRF`) + Reranker
- **Day 167** [worked_example · 60p · 🖼️ `diagram_mermaid`]: RAG Chuẩn Sản Xuất: Semantic Chunking, Trích Dẫn Nguồn Bắt Buộc & Đánh Giá Faithfulness
- **Day 168** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Model Context Protocol (`MCP` — 'USB-C Cho AI'): Tự Viết MCP Server & Client Bằng Python SDK
- **Day 169** [lab_practice · 60p · 🖼️ `diagram_mermaid`]: Quản Lý Bộ Nhớ Dài Hạn & Kỹ Nghệ Ngữ Cảnh Cho Agent (`Context Compaction`, Episodic & Semantic Memory)
- **Day 170** [pitfalls_debug · 60p · 🖼️ `diagram_mermaid`]: Agentic Workflows (`LangGraph` / `PydanticAI`) & Giao Thức `A2A` (Agent2Agent)
- **Day 171** [concept · 60p · 🖼️ `diagram_mermaid`]: Sandbox Thực Thi Code An Toàn & Đánh Giá Trajectory Của Agent
- **Day 172** [worked_example · 60p · 🖼️ `diagram_mermaid`]: Giám Sát Ứng Dụng AI Production: Truy Vết Gọi Tool (`OpenTelemetry` GenAI), Đệm Ngữ Nghĩa & Tối Ưu Chi Phí Token
### Unit: Capstone Khóa 2 (14 Ngày): Tự Xây, Pretrain, Fine-Tune, Căn Chỉnh & Đóng Gói `VietMiniLLM` Từ Số 0 (14 ngày · chiến lược `component`)
- **Day 173** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 1/14: Thiết Kế Kiến Trúc `VietMiniLLM`, Ngân Sách Tham Số & Kế Hoạch Dữ Liệu
- **Day 174** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 2/14: Xây Đường Ống Làm Sạch & Khử Trùng Dữ Liệu Tiếng Việt (`MinHash`)
- **Day 175** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 3/14: Huấn Luyện Bộ Tách Từ `VietBPE` (8K–16K Vocab) & Đóng Gói Memmap Shards
- **Day 176** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 4/14: Cài Đặt Lõi `VietMiniLLM` (RMSNorm + RoPE + GQA + SwiGLU + Tùy Chọn MLA/MoE)
- **Day 177** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 5/14: Xây Trainer Pretraining (AdamW, WSD LR, BF16, Grad Accum, Resume Checkpoint)
- **Day 178** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 6/14: Chạy Pretraining Thực Tế & Phân Tích Biểu Đồ Hội Tụ Perplexity
- **Day 179** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 7/14: Chuẩn Hóa Tập Dữ Liệu SFT Hội Thoại & Lọc Mẫu Chất Lượng
- **Day 180** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 8/14: Fine-Tune SFT + `LoRA` Tự Viết Để Mô Hình Biết Trả Lời Theo Lệnh
- **Day 181** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 9/14: Căn Chỉnh Ưu Tiên Với `DPO` & Thử Nghiệm `GRPO` Có Hàm Thưởng Kiểm Chứng
- **Day 182** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 10/14: Mổ Xẻ Mô Hình Tự Train Bằng Logit Lens & Bản Đồ Attention
- **Day 183** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 11/14: Lượng Tử Hóa INT8/INT4 & Xuất Trọng Số Gọn Nhẹ Chạy CPU Nhanh
- **Day 184** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 12/14: Nối `VietMiniLLM` Với Hybrid Search RAG & 1 MCP Tool Cục Bộ
- **Day 185** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 13/14: Chạy Bộ Đánh Giá Tự Động (Perplexity, Accuracy, Latency) & Server API Cục Bộ
- **Day 186** [capstone · 60p · 🖼️ `diagram_mermaid`]: Capstone Khóa 2 — Ngày 14/14: Đóng Gói Model Card, Tài Liệu Tái Lập (Reproducibility) & Tổng Kết Khóa 2
