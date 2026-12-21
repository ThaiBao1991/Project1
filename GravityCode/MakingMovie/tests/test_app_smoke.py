"""Smoke tests for app.py (headless import safety, Python 3.14 geometry, 6 tabs, UIQueueDispatcher)."""

from __future__ import annotations

import gc
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path
from unittest import mock

from mywork_shared import sanitize_geometry

import app


class TestAppSmoke(unittest.TestCase):
    def test_headless_import_creates_no_tk_window(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        probe = (
            "import tkinter, app\n"
            "assert tkinter._default_root is None, 'import app must not create a Tk root!'\n"
            "assert app.APP_GEOMETRY == '1280x800'\n"
            "assert ' ' not in app.APP_GEOMETRY\n"
            "assert len(app.TAB_NAMES) == 6\n"
            "assert callable(app.MakingMovieStudioApp)\n"
            "assert callable(app.launch_studio)\n"
        )
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-c", probe],
            cwd=str(repo_root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )
        self.assertEqual(
            proc.returncode,
            0,
            msg=f"Headless import failed:\nstdout={proc.stdout}\nstderr={proc.stderr}",
        )

    def test_geometry_and_theme_constants(self) -> None:
        self.assertEqual(app.APP_GEOMETRY, "1280x800")
        self.assertNotIn(" ", app.APP_GEOMETRY)
        self.assertEqual(sanitize_geometry("1280 x 800"), "1280x800")
        for key in ("base", "mantle", "surface", "text", "accent", "green", "red"):
            self.assertIn(key, app.THEME)
            self.assertTrue(app.THEME[key].startswith("#"))

    def test_studio_window_construction_tabs_dispatcher_and_clean_exit(self) -> None:
        studio = app.MakingMovieStudioApp(initial_lang="vi")
        try:
            studio.root.withdraw()
            self.assertEqual(studio.geometry_str, "1280x800")
            self.assertNotIn(" ", studio.geometry_str)

            for tab_name in app.TAB_NAMES:
                tab_widget = studio.tabview.tab(tab_name)
                self.assertIsNotNone(tab_widget)

            posted: list[str] = []
            studio.dispatcher.post(posted.append, "ping_from_queue")
            studio.append_log("[Test] UIQueueDispatcher smoke check")
            studio.root.update_idletasks()
            # Trigger dispatcher drain directly in addition to Tk event loop
            studio.dispatcher._drain()
            studio.root.update()
            self.assertIn("ping_from_queue", posted)
        finally:
            studio.dispatcher.stop()
            studio.root.destroy()
            gc.collect()

    def test_flow_ledger_handlers_do_not_call_tk_var_get_on_worker_thread(self) -> None:
        studio = app.MakingMovieStudioApp(initial_lang="vi")
        try:
            studio.root.withdraw()
            with tempfile.TemporaryDirectory() as tmp_dir:
                studio.var_data_root.set(tmp_dir)
                studio.var_flow_slot.set("slot_1")
                studio.var_acct_authuser.set("0")
                studio.var_acct_tier.set("ultra")
                studio.var_acct_credits.set("12000")
                studio.var_acct_label.set("WorkerSafeTest")

                worker_violations: list[tuple[str, str]] = []
                guarded_names = (
                    "var_data_root",
                    "var_flow_pool_policy",
                    "var_allow_watermarked_free",
                    "var_ledger_summary",
                )
                patchers = []
                for var_name in guarded_names:
                    var_obj = getattr(studio, var_name)
                    orig_get = var_obj.get

                    def _guarded_get(
                        _orig=orig_get,
                        _name=var_name,
                    ):
                        if threading.current_thread() is not threading.main_thread():
                            worker_violations.append((_name, threading.current_thread().name))
                            raise AssertionError(f"{_name}.get() called on worker thread")
                        return _orig()

                    p = mock.patch.object(var_obj, "get", side_effect=_guarded_get)
                    p.start()
                    patchers.append(p)

                try:
                    for method_name in (
                        "_on_add_flow_account",
                        "_on_refresh_flow_accounts",
                        "_on_reset_flow_accounts",
                    ):
                        ran_on_worker: list[bool] = []
                        worker_errors: list[BaseException] = []

                        def _run_on_worker(
                            task_name: str,
                            fn,
                            _ran=ran_on_worker,
                            _errs=worker_errors,
                        ) -> None:
                            def _target() -> None:
                                _ran.append(threading.current_thread() is not threading.main_thread())
                                try:
                                    fn()
                                except BaseException as exc:  # pragma: no cover - surfaced below
                                    _errs.append(exc)

                            t = threading.Thread(
                                target=_target,
                                name=f"test-worker-{task_name}",
                                daemon=True,
                            )
                            t.start()
                            t.join(timeout=5.0)
                            self.assertFalse(t.is_alive(), f"{method_name} worker timed out")

                        with mock.patch.object(studio, "_run_background", side_effect=_run_on_worker):
                            getattr(studio, method_name)()

                        self.assertEqual(ran_on_worker, [True], f"{method_name} did not run on worker thread")
                        self.assertEqual(worker_errors, [], f"{method_name} raised on worker: {worker_errors}")
                        self.assertEqual(
                            worker_violations,
                            [],
                            f"{method_name} touched Tk var .get() off main thread: {worker_violations}",
                        )

                    studio.dispatcher._drain()
                    studio.root.update_idletasks()
                    self.assertIn("1 tài khoản", studio.var_ledger_summary.get())
                    self.assertIn("slot_1:u0", studio.flow_table_box.get("1.0", "end"))
                finally:
                    for p in patchers:
                        p.stop()
        finally:
            studio.dispatcher.stop()
            studio.root.destroy()
            gc.collect()


if __name__ == "__main__":
    unittest.main()
