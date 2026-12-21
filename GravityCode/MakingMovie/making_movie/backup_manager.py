"""On-demand fail-closed project backup & verified snapshot restore for MakingMovie Studio."""

from __future__ import annotations

import json
import os
import py_compile
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import zipfile
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from typing import Any


PROJECT_LOG_MAX_BYTES = 15 * 1024  # 15,360 bytes (< 15 KB)
DEFAULT_MIN_FREE_GIB = 0.5
SNAPSHOT_MANIFEST_VERSION = 1

EXCLUDED_DIR_NAMES: frozenset[str] = frozenset(
    {
        ".git",
        "__pycache__",
        ".pytest_cache",
        "venv",
        ".venv",
        "env",
        "node_modules",
        "logs",
        "tmp",
        "backups",
        "FlowBrowserProfiles",
        "_chrome_flow_profile",
    }
)

EXCLUDED_SECRET_FILES: frozenset[str] = frozenset(
    {
        "_secrets.json",
        "_local_bridge_config.json",
        "gemini_keys.json",
        "key.txt",
        ".env",
        "quota_tokens.json",
    }
)

EXCLUDED_FILE_SUFFIXES: frozenset[str] = frozenset({".pyc", ".pyo"})

# Top-level allowlist for lightweight source/docs/addon/test backup
INCLUDED_TOPLEVEL_DIRS: frozenset[str] = frozenset(
    {
        "making_movie",
        "MakingMovieFlowAddon",
        "tests",
        "docs",
    }
)

INCLUDED_TOPLEVEL_FILES: frozenset[str] = frozenset(
    {
        "app.py",
        "cli.py",
        "run_online_flow_test.py",
        "README.md",
        "ProjectLog.md",
        ".gitignore",
    }
)

_SAFE_LABEL_RE = re.compile(r"[^a-zA-Z0-9_-]+")


class PreBackupCheckError(RuntimeError):
    """Raised when fail-closed pre-backup hygiene or syntax checks fail."""


class SnapshotVerificationError(ValueError):
    """Raised when snapshot manifest or SHA-256 checksum verification fails."""


def _creationflags() -> int:
    if os.name != "nt":
        return 0
    return getattr(subprocess, "CREATE_NO_WINDOW", 0)


def _sanitize_label(label: str | None) -> str:
    cleaned = _SAFE_LABEL_RE.sub("_", str(label or "manual").strip()).strip("_")
    return (cleaned or "manual")[:48]


def _sha256_file(path: Path) -> str:
    h = sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def _sha256_bytes(data: bytes) -> str:
    return sha256(data).hexdigest()


def _is_excluded_rel_path(rel_path: Path) -> bool:
    parts_lower = [p.lower() for p in rel_path.parts]
    excluded_dirs_lower = {d.lower() for d in EXCLUDED_DIR_NAMES}
    for part in parts_lower[:-1]:
        if part in excluded_dirs_lower:
            return True
    name_lower = rel_path.name.lower()
    if name_lower in excluded_dirs_lower:
        return True
    if name_lower in {s.lower() for s in EXCLUDED_SECRET_FILES}:
        return True
    if rel_path.suffix.lower() in EXCLUDED_FILE_SUFFIXES:
        return True
    return False


def _is_external_heavy_data_path(path: Path) -> bool:
    try:
        resolved = str(path.resolve()).lower()
    except OSError:
        resolved = str(path).lower()
    return "makingmoviedata" in resolved


def _is_junction_path(path: Path) -> bool:
    is_junc = getattr(os.path, "isjunction", None)
    if callable(is_junc):
        try:
            return bool(is_junc(str(path)))
        except OSError:
            return True
    return False


def _is_unsafe_fs_link(path: Path, root: Path) -> bool:
    """Return True if path is a symlink, Windows NTFS junction, or resolves outside root."""
    try:
        if path.is_symlink() or _is_junction_path(path):
            return True
    except OSError:
        return True
    try:
        resolved = path.resolve()
    except OSError:
        return True
    return not resolved.is_relative_to(root)


def collect_snapshot_files(repo_root: Path | str) -> list[Path]:
    """Collect lightweight repo files eligible for snapshot, enforcing strict exclusions."""
    root = Path(repo_root).resolve()
    candidates: list[Path] = []
    seen_rel: set[str] = set()
    excluded_dirs_lower = {x.lower() for x in EXCLUDED_DIR_NAMES}

    def _add_file(fp: Path) -> None:
        if _is_unsafe_fs_link(fp, root) or not fp.is_file():
            return
        if _is_external_heavy_data_path(fp):
            return
        try:
            rel = fp.relative_to(root)
        except ValueError:
            return
        if _is_excluded_rel_path(rel):
            return
        rel_posix = rel.as_posix()
        if rel_posix not in seen_rel:
            seen_rel.add(rel_posix)
            candidates.append(fp)

    for fname in sorted(INCLUDED_TOPLEVEL_FILES):
        _add_file(root / fname)

    for bat_file in sorted(root.glob("*.bat")):
        _add_file(bat_file)

    for dname in sorted(INCLUDED_TOPLEVEL_DIRS):
        sub_dir = root / dname
        if not sub_dir.is_dir() or _is_unsafe_fs_link(sub_dir, root):
            continue
        for dirpath, dirnames, filenames in os.walk(sub_dir, followlinks=False):
            # Prune excluded directories, symlinks, NTFS junctions, and escapes in-place
            dirnames[:] = sorted(
                dn
                for dn in dirnames
                if dn.lower() not in excluded_dirs_lower
                and not _is_unsafe_fs_link(Path(dirpath) / dn, root)
            )
            for fn in sorted(filenames):
                _add_file(Path(dirpath) / fn)

    candidates.sort(key=lambda p: p.relative_to(root).as_posix())
    return candidates


def _iter_repo_py_files(root: Path) -> list[Path]:
    py_files: list[Path] = []
    excluded_lower = {d.lower() for d in EXCLUDED_DIR_NAMES}
    for dirpath, dirnames, filenames in os.walk(root, followlinks=False):
        dirnames[:] = sorted(
            dn
            for dn in dirnames
            if dn.lower() not in excluded_lower
            and not _is_unsafe_fs_link(Path(dirpath) / dn, root)
        )
        for fn in sorted(filenames):
            if fn.endswith(".py"):
                fp = Path(dirpath) / fn
                if not _is_unsafe_fs_link(fp, root):
                    py_files.append(fp)
    return py_files


def run_pre_backup_checks(
    repo_root: Path | str,
    *,
    min_free_gib: float = DEFAULT_MIN_FREE_GIB,
    run_tests: bool = False,
) -> dict[str, Any]:
    """Run fail-closed quality, syntax, manifest, BOM, secret-exclusion, and disk checks."""
    root = Path(repo_root).resolve()
    errors: list[str] = []
    checks: dict[str, Any] = {}

    # 1. py_compile across repo .py files (excluding backups/, .git/, __pycache__/, venvs, FlowBrowserProfiles/)
    py_files = _iter_repo_py_files(root)
    py_errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="mm_pycompile_") as tmp_comp:
        for idx, py_f in enumerate(py_files):
            cfile = Path(tmp_comp) / f"m_{idx}.pyc"
            try:
                py_compile.compile(str(py_f), cfile=str(cfile), doraise=True)
            except py_compile.PyCompileError as exc:
                py_errors.append(f"{py_f.relative_to(root).as_posix()}: {exc.msg}")
    checks["py_compile"] = {"ok": len(py_errors) == 0, "file_count": len(py_files), "errors": py_errors}
    if py_errors:
        errors.append(f"py_compile failed ({len(py_errors)} file(s)): {py_errors[0]}")

    # 2. node --check across MakingMovieFlowAddon/*.js + manifest.json manifest_version == 3
    addon_dir = root / "MakingMovieFlowAddon"
    addon_safe = addon_dir.is_dir() and not _is_unsafe_fs_link(addon_dir, root)
    js_files = (
        [p for p in sorted(addon_dir.glob("*.js")) if not _is_unsafe_fs_link(p, root)]
        if addon_safe
        else []
    )
    js_errors: list[str] = []
    node_bin = shutil.which("node")
    if js_files and not node_bin:
        js_errors.append("node executable not found on PATH for JS syntax check")
    elif node_bin:
        for js_f in js_files:
            proc = subprocess.run(
                [node_bin, "--check", str(js_f)],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                creationflags=_creationflags(),
                timeout=15,
            )
            if proc.returncode != 0:
                js_errors.append(f"{js_f.name}: {(proc.stderr or proc.stdout).strip()}")

    manifest_ok = False
    manifest_err = ""
    manifest_file = addon_dir / "manifest.json"
    if addon_safe and manifest_file.is_file() and not _is_unsafe_fs_link(manifest_file, root):
        try:
            m_data = json.loads(manifest_file.read_text(encoding="utf-8"))
            if isinstance(m_data, dict) and m_data.get("manifest_version") == 3:
                manifest_ok = True
            else:
                manifest_err = f"manifest_version must be 3, got {m_data.get('manifest_version') if isinstance(m_data, dict) else type(m_data).__name__}"
        except Exception as exc:
            manifest_err = f"invalid manifest.json: {exc}"
    else:
        manifest_err = "MakingMovieFlowAddon/manifest.json missing"

    checks["addon_js_and_manifest"] = {
        "ok": len(js_errors) == 0 and manifest_ok,
        "js_count": len(js_files),
        "js_errors": js_errors,
        "manifest_v3_ok": manifest_ok,
        "manifest_error": manifest_err,
    }
    if js_errors:
        errors.append(f"node --check failed: {js_errors[0]}")
    if not manifest_ok:
        errors.append(f"MV3 manifest check failed: {manifest_err}")

    # 3. ProjectLog.md exists, valid UTF-8 without BOM, size < 15,360 bytes
    proj_log = root / "ProjectLog.md"
    log_ok = False
    log_size = 0
    log_err = ""
    if not proj_log.is_file() or _is_unsafe_fs_link(proj_log, root):
        log_err = "ProjectLog.md does not exist"
    else:
        raw_log = proj_log.read_bytes()
        log_size = len(raw_log)
        if raw_log.startswith(b"\xef\xbb\xbf"):
            log_err = "ProjectLog.md contains forbidden UTF-8 BOM"
        elif log_size >= PROJECT_LOG_MAX_BYTES:
            log_err = f"ProjectLog.md size {log_size} bytes >= limit {PROJECT_LOG_MAX_BYTES} bytes"
        else:
            try:
                raw_log.decode("utf-8")
                log_ok = True
            except UnicodeDecodeError as exc:
                log_err = f"ProjectLog.md is not valid UTF-8: {exc}"
    checks["project_log"] = {"ok": log_ok, "size_bytes": log_size, "max_bytes": PROJECT_LOG_MAX_BYTES, "error": log_err}
    if not log_ok:
        errors.append(log_err)

    # 4. Excluded secret filenames are never staged
    staged_files = collect_snapshot_files(root)
    staged_rel_names = [p.relative_to(root).as_posix() for p in staged_files]
    leaked_secrets = [
        rel
        for rel in staged_rel_names
        if Path(rel).name.lower() in {s.lower() for s in EXCLUDED_SECRET_FILES}
    ]
    checks["secrets_exclusion"] = {
        "ok": len(leaked_secrets) == 0,
        "staged_count": len(staged_files),
        "leaked_files": leaked_secrets,
    }
    if leaked_secrets:
        errors.append(f"Forbidden secret files in snapshot candidates: {leaked_secrets}")

    # 5. Destination drive headroom
    backups_parent = root / "backups"
    check_path = backups_parent if backups_parent.exists() else root
    usage = shutil.disk_usage(check_path)
    free_gib = usage.free / (1024**3)
    disk_ok = free_gib >= float(min_free_gib)
    checks["disk_headroom"] = {
        "ok": disk_ok,
        "free_gib": round(free_gib, 3),
        "min_free_gib": float(min_free_gib),
    }
    if not disk_ok:
        errors.append(f"Insufficient disk headroom: {free_gib:.2f} GiB < {float(min_free_gib):.2f} GiB")

    # 6. Optional full unittest suite
    if run_tests:
        proc = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "-m", "unittest", "discover", "-s", "tests"],
            cwd=str(root),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            creationflags=_creationflags(),
            timeout=300,
        )
        tests_ok = proc.returncode == 0
        checks["unittest"] = {
            "ok": tests_ok,
            "returncode": proc.returncode,
            "tail": "\n".join((proc.stdout + "\n" + proc.stderr).strip().splitlines()[-8:]),
        }
        if not tests_ok:
            errors.append(f"unittest suite failed (exit={proc.returncode})")
    else:
        checks["unittest"] = {"ok": True, "skipped": True}

    return {
        "ok": len(errors) == 0,
        "repo_root": str(root),
        "errors": errors,
        "checks": checks,
    }


def create_snapshot(
    repo_root: Path | str,
    *,
    label: str = "manual",
    explicit_user_request: bool = False,
    run_tests: bool = False,
    min_free_gib: float = DEFAULT_MIN_FREE_GIB,
) -> dict[str, Any]:
    """Create a fail-closed, on-demand snapshot under <repo_root>/backups/."""
    if explicit_user_request is not True:
        raise PermissionError(
            "On-demand backup guard: create_snapshot requires explicit_user_request=True."
        )

    root = Path(repo_root).resolve()
    check_report = run_pre_backup_checks(
        root, min_free_gib=min_free_gib, run_tests=run_tests
    )
    if not check_report["ok"]:
        raise PreBackupCheckError(
            "Pre-backup checks failed (aborted before creating snapshot): "
            + "; ".join(check_report["errors"])
        )

    files = collect_snapshot_files(root)
    if not files:
        raise PreBackupCheckError("No snapshot candidate files found under repo_root.")

    safe_label = _sanitize_label(label)
    ts_utc = datetime.now(timezone.utc)
    stamp = ts_utc.strftime("%Y%m%d_%H%M%S")
    backups_root = root / "backups"
    snap_dir = backups_root / f"{stamp}_{safe_label}"
    suffix_i = 1
    while snap_dir.exists():
        snap_dir = backups_root / f"{stamp}_{safe_label}_{suffix_i}"
        suffix_i += 1
    snap_dir.mkdir(parents=True, exist_ok=False)

    archive_name = "payload.zip"
    archive_path = snap_dir / archive_name
    manifest_path = snap_dir / "manifest.json"

    file_entries: list[dict[str, Any]] = []
    total_uncompressed = 0

    try:
        with zipfile.ZipFile(
            archive_path, mode="w", compression=zipfile.ZIP_DEFLATED, compresslevel=6
        ) as zf:
            for fp in files:
                rel_posix = fp.relative_to(root).as_posix()
                data = fp.read_bytes()
                size_b = len(data)
                digest = _sha256_bytes(data)
                total_uncompressed += size_b

                zinfo = zipfile.ZipInfo(rel_posix, date_time=(2026, 1, 1, 0, 0, 0))
                zinfo.compress_type = zipfile.ZIP_DEFLATED
                zinfo.external_attr = (0o100644 & 0xFFFF) << 16
                zf.writestr(zinfo, data)

                file_entries.append(
                    {
                        "rel_path": rel_posix,
                        "size_bytes": size_b,
                        "sha256": digest,
                    }
                )

        archive_sha256 = _sha256_file(archive_path)
        total_compressed = archive_path.stat().st_size

        manifest = {
            "version": SNAPSHOT_MANIFEST_VERSION,
            "created_at_utc": ts_utc.replace(microsecond=0).isoformat(),
            "label": safe_label,
            "repo_root": str(root),
            "archive_file": archive_name,
            "archive_sha256": archive_sha256,
            "total_files": len(file_entries),
            "total_uncompressed_bytes": total_uncompressed,
            "total_compressed_bytes": total_compressed,
            "pre_checks": check_report["checks"],
            "files": file_entries,
        }
        manifest_path.write_text(
            json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    except Exception:
        shutil.rmtree(snap_dir, ignore_errors=True)
        raise

    return {
        "ok": True,
        "label": safe_label,
        "snapshot_name": snap_dir.name,
        "snapshot_dir": str(snap_dir),
        "archive_path": str(archive_path),
        "manifest_path": str(manifest_path),
        "archive_sha256": archive_sha256,
        "total_files": len(file_entries),
        "total_uncompressed_bytes": total_uncompressed,
        "total_compressed_bytes": total_compressed,
    }


def resolve_snapshot_dir(repo_root: Path | str, snapshot_ref: Path | str) -> Path:
    """Resolve either a direct snapshot directory path or a name/label under <repo_root>/backups/."""
    raw = str(snapshot_ref or "").strip()
    if not raw:
        raise FileNotFoundError("Snapshot reference cannot be empty.")
    cand = Path(raw)
    if cand.is_dir() and (cand / "manifest.json").is_file():
        return cand.resolve()

    backups_root = Path(repo_root).resolve() / "backups"
    direct = backups_root / raw
    if direct.is_dir() and (direct / "manifest.json").is_file():
        return direct.resolve()

    if backups_root.is_dir():
        matches = sorted(
            (
                d
                for d in backups_root.iterdir()
                if d.is_dir()
                and (d / "manifest.json").is_file()
                and (d.name == raw or d.name.endswith(f"_{raw}") or raw in d.name)
            ),
            key=lambda p: p.name,
            reverse=True,
        )
        if matches:
            return matches[0].resolve()

    raise FileNotFoundError(f"Snapshot not found: {snapshot_ref}")


def list_snapshots(repo_root: Path | str) -> list[dict[str, Any]]:
    """List existing snapshots under <repo_root>/backups/ without creating anything."""
    backups_root = Path(repo_root).resolve() / "backups"
    if not backups_root.is_dir():
        return []
    out: list[dict[str, Any]] = []
    for d in sorted(backups_root.iterdir(), key=lambda p: p.name, reverse=True):
        if not d.is_dir():
            continue
        m_file = d / "manifest.json"
        if not m_file.is_file():
            continue
        try:
            m = json.loads(m_file.read_text(encoding="utf-8"))
        except Exception:
            continue
        out.append(
            {
                "snapshot_name": d.name,
                "snapshot_dir": str(d),
                "created_at_utc": m.get("created_at_utc", ""),
                "label": m.get("label", ""),
                "total_files": int(m.get("total_files", 0)),
                "total_compressed_bytes": int(m.get("total_compressed_bytes", 0)),
                "archive_sha256": m.get("archive_sha256", ""),
            }
        )
    return out


def _validate_zip_member_rel_path(member_name: str, zinfo: zipfile.ZipInfo) -> Path:
    if not member_name or "\x00" in member_name:
        raise SnapshotVerificationError(f"Unsafe zip member name: {member_name!r}")
    if member_name.startswith(("/", "\\")):
        raise SnapshotVerificationError(f"Absolute path blocked in snapshot: {member_name!r}")
    if re.match(r"^[a-zA-Z]:", member_name):
        raise SnapshotVerificationError(f"Drive-prefixed path blocked in snapshot: {member_name!r}")
    mode = (zinfo.external_attr >> 16) & 0o170000
    if mode == stat.S_IFLNK:
        raise SnapshotVerificationError(f"Symlink entry blocked in snapshot: {member_name!r}")
    norm = member_name.replace("\\", "/")
    parts = [p for p in norm.split("/") if p != ""]
    if not parts or any(p in (".", "..") for p in parts):
        raise SnapshotVerificationError(f"Zip-slip path traversal blocked: {member_name!r}")
    rel = Path(*parts)
    if _is_excluded_rel_path(rel):
        raise SnapshotVerificationError(f"Forbidden/excluded file inside snapshot: {member_name!r}")
    return rel


def verify_snapshot(
    snapshot_dir: Path | str,
    *,
    repo_root: Path | str | None = None,
) -> dict[str, Any]:
    """Verify manifest.json, payload.zip SHA-256, and every member SHA-256."""
    errors: list[str] = []
    if repo_root is not None:
        try:
            sdir = resolve_snapshot_dir(repo_root, snapshot_dir)
        except FileNotFoundError as exc:
            return {
                "ok": False,
                "snapshot_dir": str(snapshot_dir),
                "archive_path": "",
                "archive_sha256": "",
                "expected_files": 0,
                "verified_files": 0,
                "errors": [str(exc)],
            }
    else:
        sdir = Path(snapshot_dir).resolve()

    manifest_path = sdir / "manifest.json"
    if not manifest_path.is_file():
        return {
            "ok": False,
            "snapshot_dir": str(sdir),
            "archive_path": "",
            "archive_sha256": "",
            "expected_files": 0,
            "verified_files": 0,
            "errors": [f"manifest.json missing in {sdir}"],
        }
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return {
            "ok": False,
            "snapshot_dir": str(sdir),
            "archive_path": "",
            "archive_sha256": "",
            "expected_files": 0,
            "verified_files": 0,
            "errors": [f"Corrupt manifest.json in {sdir}: {exc}"],
        }

    archive_name = str(manifest.get("archive_file") or "payload.zip")
    if "/" in archive_name or "\\" in archive_name or ".." in archive_name:
        return {
            "ok": False,
            "snapshot_dir": str(sdir),
            "archive_path": "",
            "archive_sha256": "",
            "expected_files": int(manifest.get("total_files", 0) or 0),
            "verified_files": 0,
            "errors": [f"Unsafe archive_file path in manifest.json: {archive_name!r}"],
        }
    archive_path = (sdir / archive_name).resolve()
    if archive_path.parent != sdir:
        return {
            "ok": False,
            "snapshot_dir": str(sdir),
            "archive_path": str(archive_path),
            "archive_sha256": "",
            "expected_files": int(manifest.get("total_files", 0) or 0),
            "verified_files": 0,
            "errors": [f"Archive path escapes snapshot directory: {archive_name!r}"],
        }
    if not archive_path.is_file():
        return {
            "ok": False,
            "snapshot_dir": str(sdir),
            "archive_path": str(archive_path),
            "archive_sha256": "",
            "expected_files": int(manifest.get("total_files", 0) or 0),
            "verified_files": 0,
            "errors": [f"Snapshot archive missing: {archive_path}"],
        }

    actual_archive_sha = _sha256_file(archive_path)
    expected_archive_sha = str(manifest.get("archive_sha256") or "")
    if not expected_archive_sha or actual_archive_sha != expected_archive_sha:
        errors.append(
            f"Archive SHA-256 mismatch: expected={expected_archive_sha}, actual={actual_archive_sha}"
        )

    expected_files = manifest.get("files")
    if not isinstance(expected_files, list):
        errors.append("manifest.json 'files' must be a list")
        expected_files = []

    expected_map: dict[str, dict[str, Any]] = {}
    for item in expected_files:
        if not isinstance(item, dict) or not item.get("rel_path"):
            errors.append("Invalid file entry in manifest.json")
            continue
        expected_map[str(item["rel_path"])] = item

    expected_total = int(manifest.get("total_files", -1))
    if len(expected_map) != expected_total:
        errors.append(
            f"manifest.json total_files count mismatch: expected={expected_total}, listed={len(expected_map)}"
        )

    verified_count = 0
    try:
        with zipfile.ZipFile(archive_path, "r") as zf:
            infos = zf.infolist()
            actual_names = {zi.filename for zi in infos}
            if actual_names != set(expected_map.keys()):
                missing = sorted(set(expected_map.keys()) - actual_names)
                extra = sorted(actual_names - set(expected_map.keys()))
                errors.append(
                    f"Archive member mismatch (missing={missing[:3]}, extra={extra[:3]})"
                )
            for zi in infos:
                try:
                    _validate_zip_member_rel_path(zi.filename, zi)
                except SnapshotVerificationError as exc:
                    errors.append(str(exc))
                    continue
                exp = expected_map.get(zi.filename)
                if exp is None:
                    continue
                raw = zf.read(zi.filename)
                if len(raw) != int(exp.get("size_bytes", -1)):
                    errors.append(
                        f"Size mismatch for {zi.filename}: expected={exp.get('size_bytes')}, actual={len(raw)}"
                    )
                    continue
                digest = _sha256_bytes(raw)
                if digest != str(exp.get("sha256") or ""):
                    errors.append(
                        f"SHA-256 mismatch for {zi.filename}: expected={exp.get('sha256')}, actual={digest}"
                    )
                    continue
                verified_count += 1
    except zipfile.BadZipFile as exc:
        errors.append(f"Bad zip archive {archive_path}: {exc}")

    return {
        "ok": len(errors) == 0,
        "snapshot_dir": str(sdir),
        "archive_path": str(archive_path),
        "archive_sha256": actual_archive_sha,
        "expected_files": len(expected_map),
        "verified_files": verified_count,
        "errors": errors,
        "label": manifest.get("label", ""),
        "created_at_utc": manifest.get("created_at_utc", ""),
    }


def restore_snapshot(
    snapshot_dir: Path | str,
    target_dir: Path | str,
    *,
    overwrite: bool = False,
    repo_root: Path | str | None = None,
) -> dict[str, Any]:
    """Verify snapshot integrity and extract cleanly to target_dir with zip-slip & git guards."""
    ver = verify_snapshot(snapshot_dir, repo_root=repo_root)
    if not ver.get("ok"):
        raise SnapshotVerificationError(
            "Snapshot verification failed: " + "; ".join(ver.get("errors") or ["unknown error"])
        )
    sdir = Path(ver["snapshot_dir"])
    archive_path = Path(ver["archive_path"])
    raw_target = Path(target_dir)
    if raw_target.is_symlink() or _is_junction_path(raw_target):
        raise SnapshotVerificationError(f"Refusing to restore into symlink/junction target: {raw_target}")
    target = raw_target.resolve()

    if target.exists():
        if not target.is_dir():
            raise FileExistsError(f"Restore target exists and is not a directory: {target}")
        if any(target.iterdir()) and not overwrite:
            raise FileExistsError(
                f"Restore target directory is non-empty (pass overwrite=True to allow): {target}"
            )
    else:
        target.mkdir(parents=True, exist_ok=True)

    restored_files = 0
    skipped_protected: list[str] = []

    with zipfile.ZipFile(archive_path, "r") as zf:
        for zi in zf.infolist():
            rel = _validate_zip_member_rel_path(zi.filename, zi)
            if (
                ".git" in rel.parts
                or rel.name.lower() in {s.lower() for s in EXCLUDED_SECRET_FILES}
            ):
                skipped_protected.append(rel.as_posix())
                continue
            dest = (target / rel).resolve()
            if dest != target and target not in dest.parents:
                raise SnapshotVerificationError(f"Target escape blocked: {zi.filename}")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(zf.read(zi.filename))
            restored_files += 1

    return {
        "ok": True,
        "snapshot_dir": str(sdir),
        "target_dir": str(target),
        "restored_files": restored_files,
        "skipped_protected": skipped_protected,
        "archive_sha256": ver["archive_sha256"],
    }


class BackupManager:
    """Object-oriented facade for on-demand fail-closed backups & verified restores."""

    def __init__(self, repo_root: Path | str) -> None:
        self.repo_root = Path(repo_root).resolve()

    def run_pre_backup_checks(
        self,
        *,
        min_free_gib: float = DEFAULT_MIN_FREE_GIB,
        run_tests: bool = False,
    ) -> dict[str, Any]:
        return run_pre_backup_checks(
            self.repo_root, min_free_gib=min_free_gib, run_tests=run_tests
        )

    def create_snapshot(
        self,
        *,
        label: str = "manual",
        explicit_user_request: bool = False,
        run_tests: bool = False,
        min_free_gib: float = DEFAULT_MIN_FREE_GIB,
    ) -> dict[str, Any]:
        return create_snapshot(
            self.repo_root,
            label=label,
            explicit_user_request=explicit_user_request,
            run_tests=run_tests,
            min_free_gib=min_free_gib,
        )

    def list_snapshots(self) -> list[dict[str, Any]]:
        return list_snapshots(self.repo_root)

    def verify_snapshot(self, snapshot_ref: Path | str) -> dict[str, Any]:
        sdir = resolve_snapshot_dir(self.repo_root, snapshot_ref)
        return verify_snapshot(sdir)

    def restore_snapshot(
        self,
        snapshot_ref: Path | str,
        target_dir: Path | str,
        *,
        overwrite: bool = False,
    ) -> dict[str, Any]:
        sdir = resolve_snapshot_dir(self.repo_root, snapshot_ref)
        return restore_snapshot(sdir, target_dir, overwrite=overwrite)


__all__ = [
    "BackupManager",
    "DEFAULT_MIN_FREE_GIB",
    "EXCLUDED_DIR_NAMES",
    "EXCLUDED_FILE_SUFFIXES",
    "EXCLUDED_SECRET_FILES",
    "INCLUDED_TOPLEVEL_DIRS",
    "INCLUDED_TOPLEVEL_FILES",
    "PROJECT_LOG_MAX_BYTES",
    "PreBackupCheckError",
    "SNAPSHOT_MANIFEST_VERSION",
    "SnapshotVerificationError",
    "collect_snapshot_files",
    "create_snapshot",
    "list_snapshots",
    "resolve_snapshot_dir",
    "restore_snapshot",
    "run_pre_backup_checks",
    "verify_snapshot",
]
