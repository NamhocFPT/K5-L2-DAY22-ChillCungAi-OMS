# Công cụ bonus — checklist QC trực quan

`bonus_qc.py` tạo checklist theo từng ảnh để reviewer đối chiếu nhanh với ảnh gốc.
Nó bổ sung cho checker của lab bằng cách gom người, trẻ, ghế trẻ, pose và cảnh báo
vào CSV/HTML; công cụ không tự quyết định nhãn cuối.

Chạy từ gốc repo:

```text
\.venv\Scripts\python.exe src/bonus_qc.py --input exports/after/oms.xml --pose exports/after/pose.xml --out reports/bonus_qc
```

Đầu ra:

- `reports/bonus_qc/review_checklist.csv`
- `reports/bonus_qc/review_checklist.html`

Reviewer mở ảnh tương ứng, kiểm tra các dòng `REVIEW`, rồi ghi quyết định vào
`qc/review_log.csv`. Giới hạn: công cụ chỉ phát hiện tín hiệu cấu trúc từ XML;
không thể nhìn ảnh để xác định người/tuổi/belt đúng hay sai.

Test:

```text
\.venv\Scripts\python.exe -m pytest tests/test_bonus_qc.py -q
```
