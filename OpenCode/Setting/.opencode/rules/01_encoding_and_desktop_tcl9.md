# Encoding, Python 3.14 (Tcl 9.0) & Packaging Standards

1. **UTF-8 Everywhere**: Open all text files with `encoding="utf-8"`, run Python with `-X utf8` (and `-B` for read-only probes), and reconfigure `sys.stdout`/`sys.stderr` to UTF-8 on Windows.
2. **Modern Base64 UTF-8 (JS)**: Always use chunked `TextEncoder` / `TextDecoder` (`0x8000` chunk loop) before `btoa` / after `atob`. Never use raw `atob()` on UTF-8 JSON or deprecated `escape()`/`unescape()`.
3. **Python 3.14 + Tcl/Tk 9.0 Safety**:
   - Geometry strings MUST NOT contain spaces around `x` (use `"1280x800"`, never `"1280 x 800"`).
   - Never touch Tkinter widgets/`StringVar` or call `.after()` from worker threads (`0xc0000005` crash in `tcl9tk90.dll`); push to `queue.SimpleQueue`/`Queue` and poll on the main thread.
   - Use dark `ttk.Treeview` or paginated batches for lists `> 50` rows, and cancel pending `after` callbacks on close.
4. **Dual-Python Packaging & PyMuPDF**: Invoke PyInstaller via `sys.executable -m PyInstaller` (bare `pyinstaller` on PATH points to Python 3.11 instead of 3.14). Write `.pth` files to user site-packages (`site.getusersitepackages()`), never Admin-locked `C:\Python314\Lib\site-packages`. Import PyMuPDF via `import pymupdf` (avoid deprecated `import fitz`).
