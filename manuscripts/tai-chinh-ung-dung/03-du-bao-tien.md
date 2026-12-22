## Lập lịch theo ngày tiền thực sự đổi tay

Dự báo ngắn hạn dùng tuần, nhìn từ tiền đầu kỳ tới tiền cuối kỳ. Mỗi khoản thu có ngày dự kiến, đối tác, căn cứ và mức tin cậy. Khoản chi gồm cam kết đã ký, lương, chi phí thường xuyên, thuế dự kiến và lịch trả nợ nếu có. Tách phần tiền đã dành riêng để nhìn đúng số dùng được.

Ví dụ triệu đồng. Tiền đầu tuần 1 là 10. Mức tiền cần giữ là 4.

| Dòng | Tuần 1 | Tuần 2 | Tuần 3 | Tuần 4 |
|---|---:|---:|---:|---:|
| Tiền đầu tuần | 10 | 8 | 3 | 7 |
| Thu | 3 | 4 | 9 | 2 |
| Chi | 5 | 9 | 5 | 4 |
| Tiền cuối tuần | 8 | 3 | 7 | 5 |
| Chênh với mức cần giữ | 4 | −1 | 3 | 1 |

Tuần 2 thiếu 1 triệu so với mức cần giữ. Nếu 3 triệu trong khoản thu tuần 2 dời sang tuần 3, tiền cuối tuần 2 là 0 và tuần 3 vẫn về 7. Vì mốc thanh toán có ngày cụ thể, hãy thử bảng theo ngày ở tuần 2. Ví dụ trả 9 trước khi nhận 1 thì điểm thấp có thể là −1 dù cuối tuần bằng 0.

### Khi dự báo lệch

Mỗi thứ Hai, thay tuần hoàn tất bằng số thực tế. Tách chênh lệch do số tiền, do ngày và do khoản mới. Nếu khách báo trả chậm, cập nhật kỳ thu và giữ một cột lịch cũ để đo sai số. Với tuần sắp thấp hơn ngưỡng, đối chiếu lịch nhận, làm việc về kỳ hạn và thử dời khoản chi tùy chọn trước ngày thiếu.

### Tự kiểm tra

Nếu chỉ dời được 2 triệu chi từ tuần 2 sang tuần 4 trong kịch bản thu chậm, tiền cuối tuần lần lượt 8, 2, 9 và 5. Mức cần giữ vẫn bị vi phạm ở tuần 2. Tìm thêm hành động đặt trước tuần 2 và chỉ ra số ảnh hưởng từng tuần, gồm tuần phải trả phần đã dời.

### Bài F03-E1 · Thay tuần 1 bằng số thực tế

Tuần 1 đã qua: thu thực tế 2, chi thực tế 5,5. Các tuần sau giữ như bảng đầu chương. Tính lại tiền cuối mỗi tuần. Tuần nào thấp hơn mức cần giữ 4? Tách chênh lệch của tuần 1.

<details>
<summary>Lời giải F03-E1</summary>

Tiền cuối tuần lần lượt là 10 + 2 − 5,5 = 6,5; 1,5; 5,5; 3,5. Tuần 2 và tuần 4 thấp hơn 4, thiếu 2,5 và 0,5.

Tuần 1 thấp hơn dự báo 1,5: thu ít hơn 1 và chi nhiều hơn 0,5. Trước đây tuần 4 an toàn, giờ thì không. Nếu 1 triệu chưa thu chỉ đến chậm, hãy đặt nó vào tuần có căn cứ sẽ nhận, và các tuần sau đó sẽ tăng lên 1.

</details>

### Bài F03-E2 · Bốn ngày trong tuần 2

Tuần 2 mở đầu với 8. Thứ Hai trả lương 5, thứ Ba thu 1, thứ Năm trả nhà cung cấp 4, thứ Sáu thu 3. Tính số dư sau mỗi ngày. Nếu dời khoản trả 4 sang thứ Sáu, sau khi đã nhận 3, thì điểm thấp nhất là bao nhiêu?

<details>
<summary>Lời giải F03-E2</summary>

Lịch gốc: 3; 4; 0; 3. Điểm thấp nhất là 0 vào thứ Năm, dù bảng tuần chỉ ghi 3.

Dời sang thứ Sáu: 3; 4; 4; rồi 4 + 3 − 4 = 3. Điểm thấp nhất tăng lên 3 mà không cần thêm tiền, chỉ đổi thứ tự. Mức này vẫn dưới 4, và nếu khách trả chậm một ngày thì khoản chi thứ Sáu lại đưa số dư về 0.

</details>

### Bài F03-E3 · Chiết khấu 2% để trả sớm

Nhà cung cấp đề nghị: trả khoản 5 của tuần 3 ngay trong tuần 2 thì được giảm 2%. Theo bảng gốc, tiền cuối tuần 2 và tuần 3 thành bao nhiêu? Có nên nhận không?

<details>
<summary>Lời giải F03-E3</summary>

Trả sớm 5 × 0,98 = 4,9. Tuần 2: 3 − 4,9 = −1,9. Tuần 3: −1,9 + 9 = 7,1, chỉ hơn bản gốc 0,1.

Với số tiền hiện có thì không nhận được, vì tuần 2 âm. Muốn vẫn giữ mức 4 ở tuần 2, xưởng phải có thêm 5,9 triệu từ nguồn khác, để đổi lấy 100 nghìn. Chỉ nên xét lại nếu có thể trả sớm một phần hoặc có khoản thu chắc chắn đến trước.

</details>
