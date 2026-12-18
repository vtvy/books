Báo cáo tuần ghi 4 người dùng ở tuần 1 và 4 người ở tuần 2. Bảng tổng hợp hai tuần ghi 8. Bảng kênh lại ghi email 4, mạng xã hội 5, tổng 9. Khi đối chiếu với danh sách mã người dùng, nhóm chỉ thấy 6 người. Số người dùng duy nhất không cộng được qua tuần hay qua kênh, vì một người có thể xuất hiện ở nhiều ô. Bài này dựng lại các số từ dữ liệu cấp người dùng. [HyperLogLog, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/HyperLogLog)

## Dựng bảng từ từng lượt ghé

Dữ liệu giả gồm sáu mã người dùng đã được ẩn danh. A ghé qua email ở cả hai tuần. B ghé qua mạng xã hội ở tuần 1. C ghé qua cả hai kênh ở tuần 1. D ghé qua mạng xã hội ở tuần 2. E ghé qua cả hai kênh ở tuần 2. F ghé qua mạng xã hội ở tuần 1 và qua email ở tuần 2.

| Ô | Mã người dùng | Đếm |
|---|---|---:|
| Tuần 1 · email | A, C | 2 |
| Tuần 1 · mạng xã hội | B, C, F | 3 |
| Tuần 2 · email | A, E, F | 3 |
| Tuần 2 · mạng xã hội | D, E | 2 |

Bốn ô cộng được 10. Đây là số cặp người–tuần–kênh khác nhau, không phải số người. Tuần 1 gồm A, B, C, F nên có 4 người, tuần 2 gồm A, D, E, F nên cũng có 4 người. Hai tuần có 6 người vì A và F xuất hiện ở cả hai. Kênh email có A, C, E, F, mạng xã hội có B, C, D, E, F. Ba người C, E, F dùng cả hai kênh, nên tổng là 4 + 5 − 3 = 6.

## Đặt tên cột theo đúng đơn vị đếm

Mỗi cột cần ghi rõ đơn vị: lượt ghé, cặp người–tuần hay người dùng duy nhất trong khoảng nào. Dòng tổng của cột người dùng duy nhất phải đếm lại từ danh sách mã người dùng. Khi chỉ cần số gần đúng trên dữ liệu rất lớn, có thể lưu cấu trúc ước lượng gộp được như HyperLogLog cho từng ô. Báo cáo khi ấy ghi rõ sai số. Mã người dùng ẩn danh vẫn là dữ liệu cần thời hạn lưu giữ và quyền truy cập.

### Bài M19-E1 · Quay lại tuần sau

Trong số người dùng tuần 1, bao nhiêu phần trăm quay lại ở tuần 2?

<details>
<summary>Lời giải M19-E1</summary>

Tuần 1 có A, B, C, F. Người có mặt ở cả hai tuần là A và F. Tỷ lệ quay lại là 2/4 = 50%. Mẫu số là người dùng tuần 1, không phải 6 người của cả hai tuần.

</details>

### Bài M19-E2 · Tỷ lệ đăng ký theo kênh

C và F đăng ký. Một bảng ghi “tỷ lệ đăng ký 2/9 = 22%” với 9 là tổng hai kênh. Sửa và nêu thêm một chỉ số theo kênh.

<details>
<summary>Lời giải M19-E2</summary>

Tỷ lệ trên người dùng duy nhất là 2/6 ≈ 33%. Theo kênh, email có 2 trong 4 người đăng ký (C, F) và mạng xã hội có 2 trong 5. Hai dòng này cộng lại không bằng tổng, vì C và F nằm ở cả hai kênh. Ghi chú điều này ngay dưới bảng.

</details>

### Bài M19-E3 · Chỉ còn bảng tuần

Hai tuần sau chỉ còn bảng tổng hợp: tuần 3 có 5 người, tuần 4 có 3 người, không còn mã người dùng. Số người dùng duy nhất của hai tuần này là bao nhiêu?

<details>
<summary>Lời giải M19-E3</summary>

Không tính được chính xác. Số ấy ít nhất là 5, khi mọi người tuần 4 cũng có ở tuần 3, và nhiều nhất là 8, khi hai tuần không trùng ai. Báo cáo khoảng 5–8 và ghi nguyên nhân. Từ kỳ sau, lưu mã ẩn danh hoặc cấu trúc ước lượng theo tuần.

</details>
