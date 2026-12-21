# Windows Shell, Port Registry, Skill Security & Verification

1. **Windows PowerShell 5.1**: Never chain commands with `&&` or `||` (use `; if ($LASTEXITCODE -eq 0) { ... }`). Pipe inline Python via `@' ... '@ | python -B -X utf8 -`. Save `.bat` launchers as pure ASCII with CRLF (`\r\n`).
2. **System Localhost Port Registry (Do Not Collide)**:
   - `5678`: `AskCpl` Exercise & Offline Studio Server
   - `5688`: `AskCpl` / Universal 0-API Web AI Bridge (`client-first` for MCP)
   - `5690`: `VocabularyApp` Bridge Server
   - `8765`: `MafiosoOffline` Local Server
   - `9222`: Chrome DevTools Protocol (CDP)
   - `11434`: `Ollama` Local Server
   - Terminate spawned test servers/processes cleanly before finishing.
3. **Third-Party Skill & License Hygiene**: Never run `npx skills add` into Global. Pin third-party skills in `SharedAIHub/packs/`, scan for shell/credential hazards, and record attributions (`CC-BY-4.0`, `CC-BY-SA-4.0`, `MIT`, `Apache-2.0`) in `THIRD_PARTY_NOTICES.md`.
4. **Root-Cause & Visual/Binary Proof**: Diagnose root causes before patching. For UI, Game, Video, PDF/Office, or APK tasks, verify real rendered output (screenshots/frames/`ffprobe`/DOM `0` broken images/`0` leaks), never syntax checks alone.
