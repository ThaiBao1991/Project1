# Global AI Working Rules V2 (`SharedAIHub` Canonical)

Applies across all workspaces on this machine (`Antigravity`, `Codex`, `OpenCode`). Project-local `AGENTS.md` files add project-specific boundaries only and take precedence when narrower.

## 1. Core Workflow & Gate Checklists

- **KI & Log First**: Check relevant Knowledge Items (explicitly note if none exist) and read the tail/recent entries of the target project's `ProjectLog.md` before changing code. Keep active `ProjectLog.md` lean (`< 15 KB` when starting new logs; archive older history to `docs/archive/` only when requested).
- **Gate 1 — Pre-Code (Mandatory Before Non-Trivial Edits)**:
  1. Confirm `ProjectLog.md` & relevant KIs were checked.
  2. List exact files to create, edit, or remove.
  3. State the approach, risks, and verification commands, then wait for explicit user approval (`ok`, `go`, `approved`).
- **No Silent Scope Creep**: Do not modify unrelated subprojects, rewrite Git history, or delete user data/models without explicit permission.
- **Gate 2 — Post-Code (Definition of Done)**:
  1. Syntax/build check passes (`python -B -X utf8 -m py_compile`, `node --check`, etc.).
  2. Real user flow & realistic edge cases (empty, Unicode/CJK, timeout, permissions) verified.
  3. Regression check on callers; zero debug leftovers or temporary scratch files.
  4. Honest evidence-based report (commands run, observed output, and any unverified UI/hardware item).
  5. Update target `ProjectLog.md` immediately; register reusable cross-project skills in `~/Desktop/Project/Python/Python MyWork/SharedAIHub` and run `hub_doctor.py --check`.
- **Secrets Guard**: Never commit `gemini_keys.json`, `key.txt`, `settings.json` with tokens, or `.env`.
