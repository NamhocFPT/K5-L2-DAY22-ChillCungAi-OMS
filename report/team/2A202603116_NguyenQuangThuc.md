# Báo cáo cá nhân Day 22 OMS

- **Họ tên:** Nguyễn Quang Thức
- **MSSV:** 2A202603116
- **Vai trò:** TV4 — Reviewer, nhóm ChillCungAi (L2, ca sáng `class-a`)

## Phần việc phụ trách

- Gán OMS độc lập lần hai cho `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg`.
- Đối chiếu với `exports/before/oms.xml`, chốt bất đồng và cập nhật `exports/after/oms.xml`.
- Review các cờ `can_review` trên `w04, w05, w08, w09, w13, w15, w17, w18, w20`.
- Chạy normalize/check/compare và điền `qc_form.csv`, `review_log.csv`.

## Đóng góp và kiểm chéo

- `w13`: xác nhận person child ở S3; giữ `can_review=false`.
- `w15`: xác nhận child ở S5; quyết định `can_review=false`.
- `w09`: xoá `child_seat` vì không đủ cơ sở nhìn thấy, giữ person adult ở S5.
- Pose `w09`: person nhận diện được nhưng không đủ 6 keypoint visible để đạt scope pose; ghi `R_SCOPE` và bằng chứng trong review log để Coach đối chiếu.
- Các cảnh báo child còn lại đã được xem xét bằng mắt và ghi `ignored`; không còn ERROR.

## Bằng chứng

- Bản độc lập: `work/oms_independent_thuc_w11_w13_w15_w17_fixed.zip`.
- Bản final: `exports/after/oms.xml`, `exports/after/pose.xml`.
- QC: `qc/qc_form.csv`, `qc/review_log.csv`.
- After: `n_images=20`, `n_boxes=40`, `n_poses=9`, `n_error=0`, `n_review=9`.

## Lệnh chạy lại

```text
python -m oms_lab normalize --input exports/after --manifest work/images.jsonl --out work/after
python -m oms_lab check --input work/after --out reports/after --config config/lab.yaml
python -m oms_lab compare --before reports/before --after reports/after --out reports/compare
```

Đề xuất QC: **Release — pending Coach confirmation**.
