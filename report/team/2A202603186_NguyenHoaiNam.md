# Báo cáo cá nhân Day 22 OMS

- **Họ tên:** Nguyễn Hoài Nam
- **MSSV:** 2A202603186
- **Vai trò:** TV1 (Trưởng nhóm) — Nhóm ChillCungAi (L2, Ca sáng `class-a`)

## Phần việc phụ trách

- **Thiết lập & quản lý repo:** Fork repo public `K5-L2-DAY22-ChillCungAi-OMS`, tạo môi trường `.venv`, chạy `pytest -q` (33/33 pass), `oms_lab preflight`, cài gói `class-a-student` (`install-pack`), cập nhật `TEAM.md` và `qc/pack_manifest.jsonl`.
- **Thiết lập CVAT & điều phối:** Tạo task CVAT theo đúng schema (`cvat_oms_labels.json`, `cvat_pose_labels.json`), nạp `work_noisy.xml` và điều phối phần việc cho 4 thành viên.
- **Gán nhãn lần 1:**
  - OMS Job 1: `d22_wa01.jpg` – `d22_wa05.jpg` (5 ảnh trống, gán `person`, `child_seat`, `item`, seat map `zoe_rear`, `belt`, `can_review`).
  - Pose 17 Job 1: `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg` (4 ảnh).
- **Gán độc lập lần 2:** Pose 17 trên 3 ảnh `d22_wa08.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg` (làm độc lập ở task riêng).
- **Kiểm tra & bàn giao:** Export `exports/before/pose.xml`, chạy `normalize` và `check` cho `exports/before/`, và phụ trách bước `strip-metadata`, `verify-submission`, gắn tag `day22-submission` khi hoàn tất.

## Đóng góp và kiểm chéo

- **Kiểm chéo Pose lần 2:** Gán độc lập 3 ảnh Pose (`d22_wa08.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`) để đối chiếu với bản Pose lần 1 của TV2 (Đỗ Hoàng Anh).
- **Ca đã xử lý:** Khi chạy checker lần đầu trên `exports/before/pose.xml`, phát hiện 2 lỗi `E_POSE_GEOM` trên ảnh `d22_wa09.jpg` (điểm 16 và điểm 17 — cổ chân phải/trái ảnh nằm ngoài khung hình nhưng chưa bật cờ `outside=1`). Đã cập nhật bật trạng thái `outside` cho 2 điểm này trên CVAT và export lại `exports/before/pose.xml`, đưa số `ERROR` về `0`.

## Bằng chứng

- **Ảnh tham gia gán/kiểm:** `d22_wa01.jpg`–`d22_wa05.jpg` (OMS); `d22_wa01.jpg`, `d22_wa03.jpg`, `d22_wa04.jpg`, `d22_wa05.jpg` (Pose lần 1); `d22_wa08.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg` (Pose lần 2); kiểm tra lỗi `d22_wa09.jpg`.
- **Tệp & commit liên quan:**
  - [TEAM.md](../../TEAM.md) và `qc/pack_manifest.jsonl` (commit `71cb9f3`).
  - `exports/before/pose.xml` (commit `c6b2945`) và `reports/before/issues.csv` (`n_images=20`, `n_boxes=41`, `n_poses=9`, `n_error=0`, `n_review=10`).
