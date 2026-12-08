# Báo cáo cá nhân Day 22 OMS

- Họ tên: Đỗ Hoàng Anh
- MSSV: 2A202603187
- Nhóm: ChillCungAi, L2, ca sáng (`class-a`)

## Phần việc phụ trách

Báo cáo này trình bày phần việc tôi được giao ban đầu (TV2), trước khi nhóm phân lại việc.

**OMS Job 2**, 5 ảnh `d22_wa06`–`d22_wa10`, 9 box:

| Ảnh | Nhãn |
|---|---|
| `d22_wa06` | `child_seat` trống ở S3 |
| `d22_wa07` | `child_seat` trống ở S3 |
| `d22_wa08` | `child_seat` và `person` (child) ở S3, `person` (adult) ở S5 |
| `d22_wa09` | `child_seat` ở S3, `person` (adult) ở S5 |
| `d22_wa10` | `item` (hộp) ở S3, `item` (túi) ở S5 |

**Pose Job 2**, 4 ảnh, 5 người:

| Ảnh | Skeleton |
|---|---|
| `d22_wa08` | Trẻ ở S3, người lớn ở S5 |
| `d22_wa09` | Người lớn ở S5 |
| `d22_wa13` | Trẻ ở S3 |
| `d22_wa20` | Trẻ ở S5 |


## Đóng góp và kiểm chéo

**OMS**

Tôi phụ trách nhãn OMS cho 5 ảnh `d22_wa06`–`d22_wa10`, gồm 9 box: 4 `child_seat`, 3 `person` và 2 `item`.

- `d22_wa06`, `d22_wa07`: mỗi ảnh một `child_seat` trống ở S3.
- `d22_wa08`: `child_seat` ở S3 (`occluded` vì đứa trẻ che một phần ghế); `person` ở S3 (`child`, `not_fastened`, bật `can_review`); `person` ở S5 (`adult`, `not_fastened`).
- `d22_wa09`: `child_seat` ở S3; `person` ở S5 (`adult`, `not_fastened`, bật `can_review`).
- `d22_wa10`: `item` (hộp) ở S3 và `item` (túi) ở S5.

**Pose**

- Tôi phụ trách pose 17 điểm cho 5 người trên 4 ảnh: `d22_wa08` (trẻ ở S3, người lớn ở S5), `d22_wa09` (người lớn ở S5), `d22_wa13` (trẻ ở S3) và `d22_wa20` (trẻ ở S5).


**Ca khó: `d22_wa09`**

Ảnh rất tối, người ở S5 đổ nghiêng sang mép phải và một phần đầu ra ngoài khung. Tôi chọn `not_fastened` vì đoạn dây nhìn thấy vẫn treo thẳng bên cột xe, không vắt qua người. Tôi giữ `can_review` để reviewer xem lại. Ghế trẻ ở S3 gần như chìm trong bóng tối. Khi tăng sáng không thấy dấu hiệu có trẻ, nên tôi chỉ gán `child_seat`.

Về pose, người ở S5 có phần lớn khuôn mặt và chân nằm ngoài khung. Nhãn nháp có dưới 6 điểm visible nên thuộc `UNCERTAIN_SCOPE`, cần người phụ trách quyết định.

**Kiểm chéo**

Tôi kiểm chéo phần việc của Nguyễn Hoài Nam (MSSV 2A202603186) và không phát hiện lỗi.

## Bằng chứng

- OMS: `exports/before/oms.xml`, các ảnh `d22_wa06`–`d22_wa10`.

