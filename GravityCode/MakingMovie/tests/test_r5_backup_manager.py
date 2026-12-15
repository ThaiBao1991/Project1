"""Unit & security tests for making_movie.backup_manager (on-demand guard, fail-closed checks, exclusions, SHA256 verify, zip-slip restore)."""

from __future__ import annotations

import json
import os
import stat
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

from making_movie import backup_manager


def _make_mini_repo(root: Path) -> Path:
    (root / "making_movie").mkdir(parents=True, exist_ok=True)
    (root / "making_movie" / "__init__.py").write_text("__version__ = '4.0.0'\n", encoding="utf-8")
    (root / "making_movie" / "mod.py").write_text("VALUE = 42\n", encoding="utf-8")

    (root / "MakingMovieFlowAddon").mkdir(parents=True, exist_ok=True)
    (root / "MakingMovieFlowAddon" / "manifest.json").write_text(
        json.dumps({"manifest_version": 3, "name": "MM"}),
        encoding="utf-8",
    )
    (root / "MakingMovieFlowAddon" / "worker.js").write_text(
        "const mmReady = true;\n", encoding="utf-8"
    )
    # Secret & runtime files that MUST be excluded
    (root / "MakingMovieFlowAddon" / "_local_bridge_config.json").write_text(
        '{"token": "secret_bridge_token"}', encoding="utf-8"
    )
    (root / "_secrets.json").write_text('{"hf_token": "hf_secret"}', encoding="utf-8")
    (root / "gemini_keys.json").write_text('{"k": "AIzaSecret"}', encoding="utf-8")
    (root / "key.txt").write_text("secret_key", encoding="utf-8")
    (root / ".env").write_text("SECRET=1", encoding="utf-8")
    (root / "quota_tokens.json").write_text("{}", encoding="utf-8")

    for excluded_dir, fname in (
        (".git", "config"),
        ("making_movie/__pycache__", "mod.cpython-314.pyc"),
        ("venv/Lib", "site.py"),
        ("logs", "run.log"),
        ("tmp", "scratch.txt"),
        ("FlowBrowserProfiles/slot_1", "Cookies"),
        ("backups/old_snap", "payload.zip"),
    ):
        d = root / excluded_dir
        d.mkdir(parents=True, exist_ok=True)
        (d / fname).write_text("excluded", encoding="utf-8")

    (root / "tests").mkdir(parents=True, exist_ok=True)
    (root / "tests" / "test_ok.py").write_text("import unittest\n", encoding="utf-8")
    (root / "docs").mkdir(parents=True, exist_ok=True)
    (root / "docs" / "note.md").write_text("# Docs\n", encoding="utf-8")
    (root / "app.py").write_text("APP_GEOMETRY = '1280x800'\n", encoding="utf-8")
    (root / "cli.py").write_text("def main(): return 0\n", encoding="utf-8")
    (root / "README.md").write_text("# MakingMovie\n", encoding="utf-8")
    (root / "ProjectLog.md").write_text("# MakingMovie ProjectLog\n", encoding="utf-8")
    (root / ".gitignore").write_text("backups/\n", encoding="utf-8")
    return root


class TestR5BackupManager(unittest.TestCase):
    def test_no_forbidden_imports_and_no_auto_execution_on_import(self) -> None:
        for mod_name in ("cv2", "scipy", "pytest", "gradio_client"):
            self.assertNotIn(mod_name, sys.modules)
        with tempfile.TemporaryDirectory() as td:
            repo = _make_mini_repo(Path(td) / "repo")
            # Listing snapshots does not create anything new (only pre-seeded unmanifested old_snap exists)
            self.assertEqual(backup_manager.list_snapshots(repo), [])
            self.assertEqual(
                [p.name for p in (repo / "backups").iterdir()],
                ["old_snap"],
            )

    def test_refuses_without_explicit_user_request(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            repo = _make_mini_repo(Path(td) / "repo")
            with self.assertRaises(PermissionError):
                backup_manager.create_snapshot(repo)
            with self.assertRaises(PermissionError):
                backup_manager.create_snapshot(repo, explicit_user_request=False)
            self.assertEqual(backup_manager.list_snapshots(repo), [])
            self.assertEqual(
                [p.name for p in (repo / "backups").iterdir()],
                ["old_snap"],
            )

    def test_fail_closed_pre_checks_abort_before_writing_snapshot(self) -> None:
        # 1. Python syntax error
        with tempfile.TemporaryDirectory() as td:
            repo = _make_mini_repo(Path(td) / "repo_bad_py")
            (repo / "making_movie" / "broken.py").write_text("def bad(:\n", encoding="utf-8")
            with self.assertRaises(backup_manager.PreBackupCheckError):
                backup_manager.create_snapshot(repo, explicit_user_request=True)
            self.assertEqual([p.name for p in (repo / "backups").iterdir()], ["old_snap"])

        # 2. ProjectLog.md BOM and >= 15 KB limit
        with tempfile.TemporaryDirectory() as td:
            repo = _make_mini_repo(Path(td) / "repo_bom_log")
            (repo / "ProjectLog.md").write_bytes(b"\xef\xbb\xbf# BOM Log\n")
            with self.assertRaises(backup_manager.PreBackupCheckError):
                backup_manager.create_snapshot(repo, explicit_user_request=True)
            self.assertEqual([p.name for p in (repo / "backups").iterdir()], ["old_snap"])

            (repo / "ProjectLog.md").write_bytes(b"a" * backup_manager.PROJECT_LOG_MAX_BYTES)
            with self.assertRaises(backup_manager.PreBackupCheckError):
                backup_manager.create_snapshot(repo, explicit_user_request=True)
            self.assertEqual([p.name for p in (repo / "backups").iterdir()], ["old_snap"])

        # 3. Invalid manifest_version & JS syntax error
        with tempfile.TemporaryDirectory() as td:
            repo = _make_mini_repo(Path(td) / "repo_bad_addon")
            (repo / "MakingMovieFlowAddon" / "manifest.json").write_text(
                '{"manifest_version": 2}', encoding="utf-8"
            )
            (repo / "MakingMovieFlowAddon" / "worker.js").write_text(
                "function broken( {", encoding="utf-8"
            )
            with self.assertRaises(backup_manager.PreBackupCheckError):
                backup_manager.create_snapshot(repo, explicit_user_request=True)
            self.assertEqual([p.name for p in (repo / "backups").iterdir()], ["old_snap"])

        # 4. Unattainable disk headroom
        with tempfile.TemporaryDirectory() as td:
            repo = _make_mini_repo(Path(td) / "repo_low_disk")
            with self.assertRaises(backup_manager.PreBackupCheckError):
                backup_manager.create_snapshot(
                    repo, explicit_user_request=True, min_free_gib=999999.0
                )
            self.assertEqual([p.name for p in (repo / "backups").iterdir()], ["old_snap"])

    def test_snapshot_exclusions_sha256_verify_tamper_and_restore(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            repo = _make_mini_repo(base / "repo")
            res = backup_manager.create_snapshot(
                repo, label="V4 Release!", explicit_user_request=True
            )
            self.assertTrue(res["ok"])
            snap_dir = Path(res["snapshot_dir"])
            self.assertTrue((snap_dir / "manifest.json").is_file())
            self.assertTrue((snap_dir / "payload.zip").is_file())

            with zipfile.ZipFile(snap_dir / "payload.zip", "r") as zf:
                names = set(zf.namelist())
            self.assertIn("making_movie/mod.py", names)
            self.assertIn("ProjectLog.md", names)
            for forbidden in (
                ".git/config",
                "making_movie/__pycache__/mod.cpython-314.pyc",
                "venv/Lib/site.py",
                "logs/run.log",
                "tmp/scratch.txt",
                "FlowBrowserProfiles/slot_1/Cookies",
                "backups/old_snap/payload.zip",
                "_secrets.json",
                "MakingMovieFlowAddon/_local_bridge_config.json",
                "gemini_keys.json",
                "key.txt",
                ".env",
                "quota_tokens.json",
            ):
                self.assertNotIn(forbidden, names)

            ver = backup_manager.verify_snapshot(snap_dir)
            self.assertTrue(ver["ok"])
            self.assertEqual(ver["verified_files"], ver["expected_files"])

            # Restore to empty target works byte-for-byte
            restore_dir = base / "restored"
            rest = backup_manager.restore_snapshot(snap_dir, restore_dir)
            self.assertTrue(rest["ok"])
            self.assertEqual(
                (restore_dir / "making_movie" / "mod.py").read_text(encoding="utf-8"),
                "VALUE = 42\n",
            )
            # Refuses non-empty target without overwrite=True
            with self.assertRaises(FileExistsError):
                backup_manager.restore_snapshot(snap_dir, restore_dir, overwrite=False)
            rest_ow = backup_manager.restore_snapshot(snap_dir, restore_dir, overwrite=True)
            self.assertTrue(rest_ow["ok"])

            # Tampering with payload.zip causes SHA-256 verification failure & blocks restore
            tampered_zip = snap_dir / "payload.zip"
            with zipfile.ZipFile(tampered_zip, "w", compression=zipfile.ZIP_DEFLATED) as zf:
                zf.writestr("making_movie/mod.py", "VALUE = 999\n")
            ver_bad = backup_manager.verify_snapshot(snap_dir)
            self.assertFalse(ver_bad["ok"])
            with self.assertRaises(backup_manager.SnapshotVerificationError):
                backup_manager.restore_snapshot(snap_dir, base / "restored_bad")

    def test_zip_slip_symlink_and_protected_path_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            for idx, bad_name in enumerate(
                [
                    "../escape.txt",
                    "/abs/escape.txt",
                    "C:/drive_escape.txt",
                    ".git/HEAD",
                    "_secrets.json",
                    "MakingMovieFlowAddon/_local_bridge_config.json",
                ]
            ):
                snap = base / f"bad_snap_{idx}"
                snap.mkdir(parents=True, exist_ok=True)
                zpath = snap / "payload.zip"
                payload = b"evil"
                with zipfile.ZipFile(zpath, "w") as zf:
                    zf.writestr(bad_name, payload)
                manifest = {
                    "version": 1,
                    "archive_file": "payload.zip",
                    "archive_sha256": backup_manager._sha256_file(zpath),
                    "total_files": 1,
                    "files": [
                        {
                            "rel_path": bad_name,
                            "size_bytes": len(payload),
                            "sha256": backup_manager._sha256_bytes(payload),
                        }
                    ],
                }
                (snap / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
                ver = backup_manager.verify_snapshot(snap)
                self.assertFalse(ver["ok"], f"Should reject unsafe member {bad_name!r}")
                with self.assertRaises(backup_manager.SnapshotVerificationError):
                    backup_manager.restore_snapshot(snap, base / f"target_{idx}")

            # Symlink zip member blocked
            snap_sym = base / "bad_snap_symlink"
            snap_sym.mkdir(parents=True, exist_ok=True)
            zpath = snap_sym / "payload.zip"
            with zipfile.ZipFile(zpath, "w") as zf:
                zi = zipfile.ZipInfo("docs/link.txt")
                zi.external_attr = (stat.S_IFLNK | 0o777) << 16
                zf.writestr(zi, b"/etc/passwd")
            manifest = {
                "version": 1,
                "archive_file": "payload.zip",
                "archive_sha256": backup_manager._sha256_file(zpath),
                "total_files": 1,
                "files": [
                    {
                        "rel_path": "docs/link.txt",
                        "size_bytes": len(b"/etc/passwd"),
                        "sha256": backup_manager._sha256_bytes(b"/etc/passwd"),
                    }
                ],
            }
            (snap_sym / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
            ver_sym = backup_manager.verify_snapshot(snap_sym)
            self.assertFalse(ver_sym["ok"])
            with self.assertRaises(backup_manager.SnapshotVerificationError):
                backup_manager.restore_snapshot(snap_sym, base / "target_sym")

    @unittest.skipUnless(os.name == "nt", "NTFS junction test requires Windows")
    def test_windows_ntfs_junction_escape_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            repo = _make_mini_repo(base / "repo")
            outside = base / "outside_dir"
            outside.mkdir(parents=True, exist_ok=True)
            (outside / "secret_escape.txt").write_text("TOP_SECRET_OUTSIDE", encoding="utf-8")
            (outside / "broken_outside.py").write_text("def invalid_py(:\n", encoding="utf-8")

            junc_docs = repo / "docs" / "junc_escape"
            junc_top = repo / "junc_top_escape"
            try:
                for link_path in (junc_docs, junc_top):
                    proc = subprocess.run(
                        ["cmd", "/c", "mklink", "/J", str(link_path), str(outside)],
                        capture_output=True,
                        text=True,
                        check=False,
                    )
                    if proc.returncode != 0:
                        self.skipTest(f"mklink /J unavailable in environment: {proc.stderr or proc.stdout}")

                is_junc_fn = getattr(os.path, "isjunction", None)
                if callable(is_junc_fn):
                    self.assertTrue(is_junc_fn(str(junc_docs)))
                    self.assertTrue(is_junc_fn(str(junc_top)))

                staged = backup_manager.collect_snapshot_files(repo)
                staged_rel = {p.relative_to(repo.resolve()).as_posix() for p in staged}
                self.assertFalse(
                    any("junc_escape" in rel or "secret_escape" in rel or "broken_outside" in rel for rel in staged_rel),
                    f"Junction files leaked into collect_snapshot_files: {staged_rel}",
                )

                checks = backup_manager.run_pre_backup_checks(repo)
                self.assertTrue(
                    checks["ok"],
                    f"Pre-backup checks traversed junction into broken_outside.py: {checks['errors']}",
                )

                snap = backup_manager.create_snapshot(
                    repo, label="junction_guard", explicit_user_request=True
                )
                self.assertTrue(snap["ok"])
                with zipfile.ZipFile(Path(snap["archive_path"]), "r") as zf:
                    zip_names = set(zf.namelist())
                self.assertFalse(
                    any("junc_escape" in n or "secret_escape" in n or "broken_outside" in n for n in zip_names),
                    f"Junction files leaked into payload.zip: {zip_names}",
                )
            finally:
                for link_path in (junc_docs, junc_top):
                    if link_path.exists():
                        try:
                            os.rmdir(link_path)
                        except OSError:
                            pass


if __name__ == "__main__":
    unittest.main()
