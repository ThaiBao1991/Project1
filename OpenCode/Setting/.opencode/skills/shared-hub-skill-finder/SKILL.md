---
name: shared-hub-skill-finder
description: Discover and apply any of the 340+ skills in SharedAIHub (including disabled-by-default Domain Packs like pack-google-ai-dev, pack-google-cloud, pack-google-ads, and pack-project-specific). Use when starting a new project, auditing available skills, choosing a tech stack, or working with Google Cloud, Gemini API, Genkit, Firebase, BigQuery, GKE, or Google Ads.
---

# SharedAIHub Skill Finder & Project Recommender

`SharedAIHub` keeps heavy or specialized Domain Packs (`pack-google-ai-dev`, `pack-google-cloud`, `pack-google-ads`, `pack-project-specific`) **`disabled: true` by default** in `~/.gemini/config/plugins/` so everyday sessions stay fast and free of prompt bloat.

All skills remain stored locally at `~/.shared-ai-hub/` and indexed in `~/.shared-ai-hub/SKILLS_CATALOG.md` and `~/.shared-ai-hub/SKILLS_CATALOG.json`.

## When to Run This

1. **Starting a new project or onboarding into an unfamiliar repo**: Detect stack markers (`package.json`, `requirements.txt`, `project.godot`, `firebase.json`, `Dockerfile`, `*.tf`, etc.) and recommend matching Domain Packs.
2. **Choosing or building with Google technologies**: Gemini API (`gemini-api`, `gemini-interactions-api`, `gemini-live-api`, `gemini-agents-api`), Genkit (`developing-genkit-python/js/dart/go`), Firebase, Cloud Run, Cloud SQL, AlloyDB, BigQuery, GKE, Google Sign-In, Analytics, LiteRT, or Google Ads / Mobile Ads.
3. **Looking up what skills exist across the whole hub**: Search by keyword across both active and on-demand packs.

## Commands

```powershell
# 1. Auto-recommend packs & skills for a project directory
python -B -X utf8 ~/.shared-ai-hub/tools/hub_doctor.py --suggest-for "<project_dir>"

# 2. Search across all 340+ skills (active + on-demand packs)
python -B -X utf8 ~/.shared-ai-hub/tools/hub_doctor.py --find gemini firebase cloud-run

# 3. Attach one or more Domain Packs to a project permanently (0-copy)
python -B -X utf8 ~/.shared-ai-hub/tools/hub_doctor.py --apply-pack pack-google-ai-dev --target "<project_dir>"
```

## Frontend / giao diện

- Có brief mơ hồ, ảnh, luồng, lỗi hiển thị hoặc yêu cầu cải thiện frontend: đọc `packs/pack-web-desktop-ui/frontend-delivery-loop/SKILL.md` trước để chuyển yêu cầu thành tiêu chí thử, rồi chọn skill phù hợp.
- HTML tĩnh/offline: dùng thiết kế, accessibility và kiểm browser; không gợi ý React chỉ vì dự án dùng JavaScript.
- Đã có React/Next.js: có thể dùng `vercel-composition-patterns` để phân rã component và `react-best-practices` cho hiệu năng. Không bật pack khác hay chạy lệnh từ upstream nếu không cần.
- Khi AI báo xong: kiểm theo `packs/pack-learning-roadmaps/verification-before-completion/SKILL.md` và nêu bằng chứng, phần chưa kiểm.

## Using a Discovered Skill Immediately

- You do **not** need to enable a pack globally just to read one skill: read `~/.shared-ai-hub/packs/<pack>/<skill>/SKILL.md` (and its `references/`) directly with `read_file`.
- To make a pack always active in Antigravity across all projects, toggle it on in Antigravity's Plugins Manager UI (`~/.gemini/config/plugins/<pack>/plugin.json`).
- To regenerate the master index after adding new skills, run:
  `python -B -X utf8 ~/.shared-ai-hub/tools/hub_doctor.py --build-catalog`
