Bài tổng hợp cuối cùng vẽ lại bản đồ những gì sách đã đi qua ở phần biên. Các giới hạn của AI hiện nay không cùng một loại. Có giới hạn được chứng minh bằng toán, nhưng chỉ đúng dưới những giả định nhất định. Có giới hạn được đo trong thí nghiệm, nhưng có thể thay đổi khi kỹ thuật thay đổi. Và có những câu hỏi ngành chưa trả lời được. Báo cáo An toàn AI Quốc tế đầu tiên, công bố năm 2025 với sự đóng góp của 100 chuyên gia, là một nỗ lực tổng hợp bằng chứng hiện có về năng lực, rủi ro và an toàn của AI tiên tiến. Ban cố vấn của báo cáo gồm đại diện do 30 nước, Liên Hợp Quốc, OECD và EU đề cử. Bài này luyện cách đặt một tuyên bố vào đúng ô, rồi dùng các phép tính của sách để đánh giá một hệ thống. [International AI Safety Report](https://arxiv.org/abs/2501.17805)

## Bản đồ

![Sơ đồ ba cột. Đã chứng minh, với giả định: ảo giác tối thiểu ở mô hình hiệu chuẩn, độ sâu tuần tự cố định khi trả lời ngay, thước đo nhiễu bị tối ưu quá mức. Đo được trong thí nghiệm: lời nguyền đảo chiều, sụp đổ khi thay dữ liệu, trích xuất dữ liệu huấn luyện, cửa hậu khó xóa và giả vờ căn chỉnh. Còn mở: vì sao mạng lớn khái quát được, dự báo kỹ năng của mô hình sau, đọc hết những gì xảy ra bên trong, giám sát AI giỏi hơn người.](hinh/t42-ban-do-gioi-han.svg)

## Cách làm

Với mỗi tuyên bố, hỏi ba câu. Nó dựa trên chứng minh, thí nghiệm hay dự đoán? Nếu là chứng minh, giả định là gì, và hệ thống thật có thỏa giả định đó không? Nếu là thí nghiệm, đã thử trên mô hình nào, bao nhiêu mẫu, và kết quả có thể thay đổi khi mô hình mới ra không? Sau đó dùng các phép tính đã học: khoảng tin cậy ở T10, quy tắc ba ở T36, cách chấm có phạt ở T39, sửa điểm vì nhiễm dữ liệu ở T35.

### Bài T42-E1 · Đặt tuyên bố vào ô

Xếp mỗi tuyên bố vào một trong ba nhóm: đã chứng minh với giả định, đo được trong thí nghiệm, còn mở. (a) GPT-4 trả lời câu hỏi ngược kém hơn câu hỏi xuôi. (b) Mô hình hiệu chuẩn phải bịa một tỷ lệ tối thiểu với sự thật chỉ xuất hiện một lần. (c) Mô hình năm sau sẽ tự nghiên cứu được khoa học. (d) Huấn luyện thay dữ liệu bằng dữ liệu tổng hợp làm phân phối co lại. (e) Transformer trả lời ngay có độ sâu tuần tự cố định.

<details>
<summary>Lời giải T42-E1</summary>

(a) Đo được trong thí nghiệm, với 79% so với 33% ở T38. (b) Đã chứng minh, với giả định mô hình hiệu chuẩn và sự thật tùy ý, ở T39. (c) Còn mở: đây là dự đoán, không phải kết quả, và theo T32 và T35 kỹ năng rất khó dự báo. (d) Đo được trong thí nghiệm, kèm một phần lý thuyết trên mô hình đơn giản, ở T40. Nó cũng phụ thuộc giả định thay hay tích lũy dữ liệu. (e) Đã chứng minh, vì đây là tính chất của kiến trúc. Còn việc vì thế mà có những bài không giải được thì dựa trên giả thuyết của lý thuyết độ phức tạp, ở T38.

</details>

### Bài T42-E2 · Sửa một tiêu đề báo

Một tiêu đề viết: “Toán học chứng minh AI sẽ mãi mãi bịa chuyện.” Dựa vào T39, viết lại cho chính xác.

<details>
<summary>Lời giải T42-E2</summary>

“Một chứng minh cho thấy mô hình ngôn ngữ được hiệu chuẩn tốt sau huấn luyện trước sẽ bịa với tỷ lệ tối thiểu ở những sự thật hiếm, như ngày sinh của người ít được nhắc tới. Huấn luyện thêm, tra cứu nguồn và dạy mô hình nói ‘không biết’ có thể giảm tỷ lệ này.” Câu mới nêu giả định, loại sự thật bị ảnh hưởng, và cách giảm.

</details>

### Bài T42-E3 · Đánh giá một bot trả lời câu hỏi

Một bot được thử trên 400 câu hỏi. Nó trả lời 300 câu, đúng 270, sai 30, và nói “không biết” ở 100 câu. Tính điểm với chấm đúng sai và với chấm có phạt t = 0,75. Tính độ đúng trên những câu đã trả lời và khoảng tin cậy 95% gần đúng. Nếu 20% đề đã có trên mạng, nên làm gì thêm?

<details>
<summary>Lời giải T42-E3</summary>

Chấm đúng sai: 270 / 400 = 67,5%. Có phạt 3 điểm: (270 − 3 × 30) / 400 = 180 / 400 = 0,45. Độ đúng trên câu đã trả lời: 270 / 300 = 90%. Sai số chuẩn √(0,9 × 0,1 / 300) ≈ 0,017, nên khoảng tin cậy 95% là khoảng 90% ± 3,4 điểm. Với 20% đề có thể bị nhiễm, nên báo cáo riêng điểm trên phần sạch như ở T35, và nếu được thì viết thêm đề mới mà bot chưa thể thấy.

</details>
