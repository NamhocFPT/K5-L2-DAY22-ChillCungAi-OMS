# Báo cáo nhóm Day 22 OMS

## Seat map và bộ dữ liệu

Nhóm ChillCungAi, L2 ca sáng (`class-a`), dùng gói `class-a-student`, ảnh `d22_wa01.jpg`–`d22_wa20.jpg`, seat map `zoe_rear_v1`/`zoe_rear` và dữ liệu SVIRO theo giấy phép `CC-BY-NC-SA-4.0`. Bộ OMS gồm 20 ảnh; pose gồm 8 ảnh bắt buộc theo manifest.

## Before/after và ca khó

Bản before có 41 box và 9 pose. Reviewer Nguyễn Quang Thức đối chiếu OMS độc lập ở `w11, w13, w15, w17`. Đã xử lý: `w13` person ở S3; `w13` và `w15` không giữ `can_review`; `w09` xoá `child_seat` vì không đủ cơ sở, giữ person adult ở S5. Pose `w09` có person xác định được nhưng dưới 6 keypoint visible; ghi `R_SCOPE` và bằng chứng trong review log để Coach đối chiếu.

## QC và quyết định bàn giao

Đã điền [`qc/qc_form.csv`](../../qc/qc_form.csv) và [`qc/review_log.csv`](../../qc/review_log.csv). After có 40 box, 9 pose, `n_error=0`; các cờ child `can_review=false` đã được reviewer xem xét và ghi `ignored`, còn `R_SCOPE` của `w09` ghi `confirmed`. Đề xuất: **Release — pending Coach confirmation**; Coach cần xác nhận tỷ lệ lỗi box/thuộc tính theo gold.

## Phân công và lệnh chạy lại

Phân công theo [`TEAM.md`](../../TEAM.md). Lệnh:

```text
python -m oms_lab install-pack --pack work/class-a-student
python -m oms_lab normalize --input exports/before --manifest work/images.jsonl --out work/before
python -m oms_lab check --input work/before --out reports/before --config config/lab.yaml
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
```

After: `n_images=20`, `n_boxes=40`, `n_poses=9`, `n_error=0`, `n_review=9`. Trước khi nộp, chạy `python -m oms_lab strip-metadata` và `python -m oms_lab verify-submission`.

## Bonus — checklist QC trực quan

Nhóm có công cụ riêng [`src/bonus_qc.py`](../../src/bonus_qc.py). Công cụ đọc OMS XML và pose XML, tạo checklist theo từng ảnh ở dạng CSV/HTML, cảnh báo child chưa bật `can_review`, ghế trẻ không có child và pose dưới scope. Reviewer dùng checklist để mở ảnh gốc, xác nhận bằng mắt và ghi quyết định vào `qc/review_log.csv`. Công cụ chỉ phát hiện tín hiệu cấu trúc từ XML, không tự kết luận người/tuổi/belt đúng sai.

Lệnh chạy lại:

```text
\.venv\Scripts\python.exe src/bonus_qc.py --input exports/after/oms.xml --pose exports/after/pose.xml --out reports/bonus_qc
\.venv\Scripts\python.exe -m pytest tests/test_bonus_qc.py -q
```

Đầu ra: `reports/bonus_qc/review_checklist.csv` và `reports/bonus_qc/review_checklist.html`. Test tình huống liên quan đến ghế trẻ trống và pose chưa đủ scope đã pass.
