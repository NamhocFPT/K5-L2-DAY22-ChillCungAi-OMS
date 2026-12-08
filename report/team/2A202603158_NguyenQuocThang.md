# Báo cáo cá nhân Day 22 OMS

- **Họ tên:** Nguyễn Quốc Thắng
- **MSSV:** 2A202603158
- **Vai trò:** TV3 — Nhóm ChillCungAi (L2, Ca sáng `class-a`)

## Phần việc phụ trách

- **Cài đặt và kiểm tra trên máy cá nhân:** tạo `.venv`, chạy `pytest -q` (33/33 pass) và `oms_lab preflight` (`problems: []`). Cài gói `class-a-student` bằng `install-pack`. `qc/pack_manifest.jsonl` sinh ra trùng nội dung với bản trưởng nhóm đã commit.
- **Phân tích prelabel `w11`–`w20`:** chạy `normalize` và `check` trên `data/prelabels/work_noisy.xml` (10 ảnh, 19 box), sau đó đối chiếu từng ảnh để tìm các lỗi checker không phát hiện được. Kết quả là danh sách lỗi prelabel cho báo cáo nhóm (bảng ở mục dưới).
- **Gán độc lập lần 2 trên CVAT local:**
  - OMS: `d22_wa08.jpg`, `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg`.
  - Pose 17: `d22_wa08.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg`.
  - Gán trong task riêng, không mở XML vòng 1 trước khi export.

## Đóng góp và kiểm chéo

### Lỗi prelabel `work_noisy.xml`

Checker báo 3 ERROR và 1 REVIEW. Đối chiếu ảnh tìm thêm các lỗi không có trong báo cáo checker.

| Ảnh | Annotation | Lỗi trong prelabel | Hướng sửa | Checker |
|---|---|---|---|---|
| `d22_wa11.jpg` | `-b1` | person `seat=S1` | S3. Camera không thấy S1 | `E_SEAT_LAYOUT` |
| `d22_wa11.jpg` | — | thiếu người lớn bên phải ảnh | thêm person S5 | không |
| `d22_wa12.jpg` | `-b1` | thùng carton gán `person` | đổi thành `item` S5 | không |
| `d22_wa12.jpg` | `-b2` | person thiếu `belt`; ảnh tối, có thể là ghế trẻ | tăng sáng, kiểm lại lớp | `E_SCHEMA` |
| `d22_wa13.jpg` | — | thiếu trẻ trên ghế trẻ S3 | thêm person child, `can_review` | không |
| `d22_wa14.jpg` | `-b1`, `-b2` | hai box trùng một người | xoá `-b2`. Không phải người lớn bế trẻ | `R_DUP_SEAT` |
| `d22_wa15.jpg` | `-b2` | trẻ trên ghế trẻ gán `adult` | `child` + `can_review` | không |
| `d22_wa15.jpg` | — | thiếu `child_seat` S5 | thêm box | không |
| `d22_wa16.jpg` | `-b2` | person S3 ở vùng có vẻ trống | tăng sáng, xoá nếu không có người | không |
| `d22_wa17.jpg` | — | thiếu trẻ ở S3 | thêm person child | không |
| `d22_wa18.jpg` | — | thiếu trẻ sơ sinh trong nôi S3 | thêm person child | không |
| `d22_wa19.jpg` | `-b1` | ba lô gán `person` | đổi thành `item` S3 | không |
| `d22_wa19.jpg` | `-b2` | thiếu `belt` | `not_fastened` (quai yếm không phải dây an toàn) | `E_SCHEMA` |
| `d22_wa20.jpg` | — | thiếu trẻ ở S5 | thêm person child | không |

Prelabel lỗi nhiều nhất ở hai kiểu: **bỏ sót trẻ** (5 ảnh) và **đồ vật bị gán thành người** (2 ảnh). Checker chỉ phát hiện 4/14 vấn đề, vì nó không biết ảnh thiếu người hay sai lớp. Theo rubric, bỏ sót trẻ dẫn thẳng tới Rework, nên nhóm phải đếm người và ghế trẻ bằng mắt trên từng ảnh.

### Ca đã giải quyết

`d22_wa14.jpg`: checker báo `R_DUP_SEAT` (hai person cùng S3). Mở ảnh thấy S3 chỉ có một người lớn, không có trẻ được bế. Hai box gần trùng nhau (`0,81–424,639` và `4,85–420,635`), nên đây là box nhân đôi, không phải ngoại lệ "người lớn bế trẻ" trong guideline. Cách xử lý: xoá một box, giữ box còn lại với `belt=not_fastened` vì dây an toàn treo cạnh vai, không chéo qua người.

### Kết quả gán lần 2

[CẦN CẬP NHẬT sau khi review xong trên CVAT: số box từng lớp, các điểm khác bản vòng 1 do reviewer ghi nhận.]

## Bằng chứng

- **Ảnh liên quan:** `d22_wa11.jpg`–`d22_wa20.jpg` (phân tích prelabel); `d22_wa08.jpg`, `d22_wa11.jpg`, `d22_wa13.jpg`, `d22_wa15.jpg`, `d22_wa17.jpg` (OMS lần 2); `d22_wa08.jpg`, `d22_wa13.jpg`, `d22_wa20.jpg` (Pose lần 2).
- **Lệnh chạy lại phân tích prelabel:**

  ```text
  python -m oms_lab normalize --input data/prelabels/work_noisy.xml --manifest work/images.jsonl --out work/noisy
  python -m oms_lab check --input work/noisy --out reports/noisy --config config/lab.yaml
  ```

  Kết quả: `n_images=10`, `n_boxes=19`, `n_error=3`, `n_review=1`.
- **Bản gán lần 2:** đã gửi reviewer (TV4) để đối chiếu. [CẦN CẬP NHẬT: tên tệp hoặc vị trí reviewer lưu.]
- **Công cụ hỗ trợ:**
  - Dùng Claude Code (AI) để chạy checker, đọc ảnh và lập danh sách lỗi prelabel ở trên.
  - Nhãn nháp vòng 2 được sinh bằng YOLO11m và YOLO11m-pose, rồi tự review và sửa trên CVAT. Khi chuyển pose sang định dạng của lab, mỗi cặp điểm COCO trái/phải được gán lại ID theo phía ảnh: điểm nằm bên phải ảnh nhận ID chẵn.
  - Mọi nhãn cuối cùng do thành viên kiểm lại trên ảnh.
