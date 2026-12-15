# Archive Legacy — AskCpl Obsolete Root Files

Các tệp trong thư mục này đã được **di chuyển (không xóa vĩnh viễn)** ra khỏi thư mục gốc `AskCpl/` trong đợt nâng cấp độ tin cậy Production (2026-12-04) để giữ thư mục gốc gọn gàng và tránh nhầm lẫn với bộ giáo trình chuẩn V6.

## Cấu trúc lưu trữ

| Thư mục | Nội dung | Bản thay thế chính thức (Canonical) |
|---|---|---|
| `archive_legacy/AskCpl_modified.py` | Bản sao thử nghiệm cũ của `AskCpl.py` | `AskCpl.py` |
| `archive_legacy/checkpoints/` | 11 tệp `.progress.json` & `.invalid_macro*.txt` cũ của bản sinh *Thiên Công Khai Vật* | `thuvien_giaotrinh_v6/ready_to_load/03_civilization_complete_1132d.v6.json` |
| `archive_legacy/roadmaps/` | 27 tệp `roadmap_*.md` / `.toc.md` / `.skeleton.json` thế hệ cũ (v1–v5) | Bộ 14 Học viện V6 chuẩn `strict_pacing` 100/100 tại `thuvien_giaotrinh_v6/ready_to_load/` |
| `archive_legacy/generators/` | 18 script `generate_*_roadmap.py` thế hệ cũ | `thuvien_giaotrinh_v6/generate_all_academies_v6.py`, `python_academy_v6/`, `javascript_academy_v6/`, `civilization_reboot_v6/` |
| `archive_legacy/scripts/` | 4 script tiện ích rời cũ (`audit.py`, `clean_links.py`, `fetch_wiki_links.py`, `fix_index.js`) | `curriculum_auditor.py`, `nav_injector.py`, `offline_exporter.py`, `health_doctor.py` |

> **Lưu ý:** Toàn bộ tệp vẫn còn nguyên vẹn tại đây để đối chiếu lịch sử khi cần. Các test hồi quy cũ (`test_roadmap_audit.py`, `test_roadmap_pipeline.py`) đã tự động hỗ trợ tìm tệp mẫu trong `archive_legacy/roadmaps/`.
