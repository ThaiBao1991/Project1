# Audit toàn bộ — 2026-12-12 06:31:23

Thời gian chạy: **185s** · FAIL: **0** · WARN: **2**

## 1. Tiến độ media

| Khóa | Ngày local | Còn | % | Uploaded |
|---|---:|---:|---:|---|
| tiếng_nhật | 725/2520 | 1795 | 28.77% | ✅ |
| tiếng_anh | 0/2520 | 2520 | 0.0% | ✅ |
| tiếng_hàn_quốc | 0/2520 | 2520 | 0.0% | ✅ |
| tiếng_nga | 0/2520 | 2520 | 0.0% | ✅ |
| tiếng_pháp | 0/2520 | 2520 | 0.0% | ✅ |
| tiếng_tây_ban_nha | 0/2520 | 2520 | 0.0% | ✅ |
| tiếng_đức | 0/2520 | 2520 | 0.0% | ✅ |
| tiếng_trung | 0/2520 | 2520 | 0.0% | ✅ |

## 2. Dung lượng

| Nhóm | GB | File |
|---|---:|---:|
| data/media | 10.23 | 655304 |
| data/audio | 0.14 | 8395 |
| data/ai_courses | 0.73 | 12 |
| web/data | 0.61 | 20177 |
| web | 0.67 | 23605 |
| publish | 0.00 | 0 |
| media/tiếng_trung | 0.19 | 18863 |
| media/Tiếng Hàn Quốc | 1.29 | 63080 |
| media/Tiếng Tây Ban Nha | 0.92 | 65757 |
| media/Tiếng Đức | 1.09 | 65553 |
| media/Tiếng Nga | 1.29 | 66196 |
| media/Tiếng Anh | 1.22 | 64805 |
| media/Tiếng Trung | 0.49 | 58168 |
| media/Tiếng Pháp | 1.11 | 64703 |
| media/tiếng_anh | 0.27 | 16369 |
| media/tiếng_đức | 0.20 | 16015 |
| media/tiếng_hàn_quốc | 0.32 | 17329 |
| media/tiếng_nga | 0.31 | 16118 |
| media/tiếng_nhật | 1.09 | 88970 |
| media/tiếng_pháp | 0.25 | 16328 |
| media/tiếng_tây_ban_nha | 0.20 | 16151 |
| media/_cards | 0.01 | 899 |

- Ghi chú: dung lượng media lấy từ manifest (fast); dùng `--full-storage` để walk toàn bộ file.

- MP3: 454166 file, 10.03 GB; bitrate mẫu: {}
- Tiết kiệm dự kiến khi nén 32 kbps: **0.00 GB**
- File tạm/rác: **0.34 GB**
- Repo GitHub: {'error': '<urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get issuer certificate (_ssl.c:1002)>'}

## 3. Nội dung

| Khóa | Ngày | Mẫu câu | Câu thông dụng | Ngữ pháp | Hội thoại | Quiz G/C | Template | Script lỗi |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| tiếng_nhật | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_anh | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_hàn_quốc | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_nga | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_pháp | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_tây_ban_nha | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_đức | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |
| tiếng_trung | 2520 | 4 | 5 | 2 | 1 | 3/3 | 0 | 0 |

## 4. Toàn vẹn media

```
{"manifest_items": 656001, "days_with_map": 20083, "refs": 633541, "missing": 0, "examples": []}
```

## 5. Online

```
{}
```

## 6. Test

```
{}
```

## 7. Git

```
{'count': 'count: 70415\nsize: 6.06 GiB\nin-pack: 80379\npacks: 10\nsize-pack: 9.03 GiB\nprune-packable: 6\ngarbage: 0\nsize-garbage: 0 bytes', 'status': 'M GravityCode/VocabularyApp/VocabApp.py\n M GravityCode/VocabularyApp/ai/bridge_server.py\n M GravityCode/VocabularyApp/ai/course_db.py\n M GravityCode/VocabularyApp/ai/media_resolver.py\n M GravityCode/VocabularyApp/database/review_store.py\n M GravityCode/VocabularyApp/docs/AUDIT_REPORT.md\n M GravityCode/VocabularyApp/docs/AUDIT_WORKFLOW.md\n M GravityCode/VocabularyApp/docs/UPGRADE_PLAN.md\n M GravityCode/VocabularyApp/projectLog.md\n M GravityCode/VocabularyApp/tools/audit_all.py\n M GravityCode/VocabularyApp/tools/deploy_pages.py\n M GravityCode/VocabularyApp/tools/enrich_course_content.py\n M GravityCode/VocabularyApp/tools/export_days_keep_media.py\n M GravityCode/VocabularyApp/tools/publish_online.py\n M GravityCode/VocabularyApp/tools/reconcile_manifest.py\n M GravityCode/VocabularyApp/tools/test_3mode.py\n M GravityCode/VocabularyApp/tools/test_content_quality.py\n M GravityCode/VocabularyApp/tools/test_study_sync.py\n M GravityCode/VocabularyApp/tools/test_ui_toolbar.py\n M GravityCode/VocabularyApp/tools/upload_media_api.py\n M GravityCode/VocabularyApp/tools/verify_online.py\n M GravityCode/VocabularyApp/web/data-config.js\n M GravityCode/VocabularyApp/web/index.html\n M GravityCode/VocabularyApp/web/script.js\n M GravityCode/VocabularyApp/web/style.css\n M GravityCode/VocabularyApp/web/sw.js\n?? GravityCode/VocabularyApp/.agents/skills/vocab_media_pipeline/\n?? GravityCode/VocabularyApp/ai/study_pilot.py\n?? GravityCode/VocabularyApp/tools/audit_learning_quality.py\n?? GravityCode/VocabularyApp/tools/build_pilot_audio.py\n?? GravityCode/VocabularyApp/tools/lesson_edits/\n?? GravityCode/VocabularyApp/tools/test_learning_quality.py\n?? GravityCode/VocabularyApp/web/course-audio/\n?? GravityCode/VocabularyApp/web/lesson.js\n?? GravityCode/VocabularyApp/web/lessons/', 'last': '212c332f1 feat(dialogue): tu dong hoa hang ngay, dung sach khi het API\n8f8e2571b chore(dialogue): tam dung, luu moc 284/1311 hoi thoai\n732bd7795 perf(dialogue-audio): them workers, chi synth song song, uu tien thap'}
```

## 8. Kết luận

- Không có FAIL.
- WARN: File tạm/rác: 0.34 GB có thể xoá
- WARN: VocabularyApp còn file chưa commit
