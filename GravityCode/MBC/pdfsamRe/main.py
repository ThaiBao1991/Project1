"""PDFsam Py — Desktop GUI Entry Point."""

from __future__ import annotations

import sys

from app.bootstrap import configure_utf8_console, ensure_dependencies


def main() -> int:
    configure_utf8_console()
    ensure_dependencies(include_optional=True, allow_gui_dialog=True)

    from app.config import ConfigManager
    from app.ui.main_window import MainWindow

    cfg = ConfigManager()
    app = MainWindow(config=cfg)
    try:
        app.mainloop()
    except KeyboardInterrupt:
        app._on_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
