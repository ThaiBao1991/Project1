# Hardware Preservation, Disk Ceiling & 0-Card Free Waterfall

1. **Cloud-First, Local-Last (Protect Laptop CPU/GPU/NVMe)**:
   - Machine limits: RTX 3050 Ti Laptop (`4 GB VRAM`) and tight NVMe free space (`C:` ~23 GB, `D:` ~14 GB).
   - Never run local GPU model training/fine-tuning (use **Kaggle Free `2x T4` 30h/wk** and export `<= 2.2 GB` `Q4_K_M` GGUF).
   - Restrict local Ollama (`127.0.0.1:11434`) to `<= 3B Q4_K_M` models with `OLLAMA_KEEP_ALIVE=2m`, and serialize local GPU jobs (`Ollama`, `Godot --write-movie`, `FFmpeg NVENC`) via `mywork_shared.gpu_mutex`.
   - Do not install packages/models `> 300 MB` without reporting exact size and getting user confirmation; clean temp build/frame artifacts immediately.
2. **Ultra-Independent 0-Card Routing**:
   - **Text/Code**: Google AI Studio Free (Flash/Gemma) -> Groq Free -> Cloudflare Workers AI (`10k Neurons/day`) -> NVIDIA NIM -> Mistral Experiment -> OpenRouter `:free` (overflow) -> Web Bridge (`5688`) -> Local Ollama (`<=3B`).
   - **Commercial-Safe Media**: Cloudflare `flux-1-schnell` + Pexels/Pixabay (auto-attribution & `<=24h` cache) + Kenney/PolyHaven CC0 + `Hyperframes` (Apache-2.0) + `Manim CE` (MIT) + portable `Godot 4.5.1 --write-movie` + `Kokoro-82M` (Apache-2.0) / `sherpa_onnx` / `edge-tts` + `FFmpeg h264_nvenc`. Avoid `Remotion` (`>3` cap), `piper1-gpl` (GPL-3.0), commercial `Suno Free`, and broken 0-key `Pollinations`.
