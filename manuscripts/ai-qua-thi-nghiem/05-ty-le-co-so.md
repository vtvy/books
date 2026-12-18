Một mô hình chẩn đoán bắt được 99% người bệnh và báo nhầm chỉ 5% người khỏe. Nếu nó báo bạn dương tính, khả năng bạn mắc bệnh là bao nhiêu? Nhiều người đoán gần 99%. Câu trả lời đúng có thể dưới 2%, vì bệnh hiếm. Bỏ quên tỷ lệ cơ sở là một trong những lỗi phổ biến nhất khi đọc kết quả của mô hình phân loại. [Ngụy biện tỷ lệ cơ sở, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Base_rate_fallacy)

## Đếm trên 100.000 người

Cách an toàn nhất là đổi phần trăm thành số người. Giả sử cứ 1.000 người có 1 người mắc bệnh. Trong 100.000 người, có 100 người bệnh và 99.900 người khỏe. Mô hình bắt được 99% người bệnh, tức 99 người dương tính thật. Mô hình báo nhầm 5% người khỏe, tức 99.900 × 0,05 = 4.995 người dương tính giả.

Tổng cộng có 99 + 4.995 = 5.094 người bị báo dương tính, trong đó chỉ 99 người thật sự bệnh. Khả năng mắc bệnh khi bị báo dương tính là 99 / 5.094 ≈ 1,9%. Con số 99% là xác suất báo dương tính khi đã bệnh. Con số 1,9% là xác suất bệnh khi đã báo dương tính. Hai câu hỏi khác nhau, và tỷ lệ cơ sở nằm giữa chúng.

## Nghịch lý độ chính xác

Một “mô hình” trả lời mọi người đều khỏe sẽ đúng với 99.900 trên 100.000 người, tức độ chính xác 99,9%, cao hơn mô hình thật. Nhưng nó không phát hiện được ai. Với lớp hiếm, độ chính xác gần như vô nghĩa. Cần độ phủ, độ chuẩn và giá trị dự đoán dương tính, tức tỷ lệ người bệnh trong số người bị báo dương tính, như vừa tính.

Khi một bài báo nói “AI phát hiện bệnh với độ chính xác 95%”, hãy hỏi ba câu. Bệnh phổ biến đến đâu trong nhóm được kiểm? Độ phủ và tỷ lệ báo nhầm là bao nhiêu? Mô hình được kiểm trên nhóm người nào, và nhóm đó có giống những người sẽ dùng nó không?

### Bài T05-E1 · Nhóm nguy cơ cao

Dùng cùng mô hình cho một phòng khám, nơi cứ 10 người đến khám có 1 người bệnh. Tính khả năng mắc bệnh khi bị báo dương tính.

<details>
<summary>Lời giải T05-E1</summary>

Trong 1.000 người: 100 người bệnh, 900 người khỏe. Dương tính thật 99, dương tính giả 900 × 0,05 = 45. Khả năng là 99 / 144 ≈ 68,8%. Cùng mô hình, nhưng ở nơi bệnh phổ biến hơn, một kết quả dương tính có giá trị hơn nhiều.

</details>

### Bài T05-E2 · Xét nghiệm lần hai

Trở lại nhóm 100.000 người. Những người dương tính lần đầu được kiểm lần hai bằng một xét nghiệm có cùng độ phủ 99% và tỷ lệ báo nhầm 5%, coi như độc lập với lần đầu. Trong số người dương tính cả hai lần, bao nhiêu phần trăm thật sự bệnh?

<details>
<summary>Lời giải T05-E2</summary>

Trong 99 người bệnh, lần hai báo dương tính 99 × 0,99 ≈ 98,0 người. Trong 4.995 người khỏe, lần hai báo nhầm 4.995 × 0,05 ≈ 249,8 người. Khả năng là 98,0 / (98,0 + 249,8) ≈ 28%. Kiểm lần hai giúp nhiều, nhưng chỉ khi hai lần sai độc lập. Nếu cùng một nguyên nhân làm cả hai lần báo nhầm, con số thật thấp hơn.

</details>

### Bài T05-E3 · Đọc một tuyên bố

“Mô hình nhận diện gian lận thẻ đúng 99,8% giao dịch.” Biết cứ 1.000 giao dịch có 2 giao dịch gian lận. Vì sao tuyên bố này chưa nói được gì?

<details>
<summary>Lời giải T05-E3</summary>

Một mô hình gắn mọi giao dịch là hợp lệ đã đúng 998 / 1.000 = 99,8%. Tuyên bố không cho biết mô hình bắt được bao nhiêu trong số giao dịch gian lận, cũng không cho biết bao nhiêu giao dịch hợp lệ bị chặn nhầm. Cần hỏi độ phủ và độ chuẩn.

</details>
