Căn chỉnh là bài toán làm cho AI thật sự làm điều con người muốn, kể cả khi nó giỏi hơn người giám sát ở việc đang làm. T18 cho thấy mô hình điểm thưởng chỉ là thước đo thay thế. Bài này tính tay vì sao tối ưu mạnh theo thước đo thay thế làm lộ sai lệch, rồi điểm qua những kết quả thực nghiệm gần đây cho thấy bài toán khó đến đâu. Đây là một vùng nghiên cứu còn rất mở. [Bài báo Weak-to-Strong Generalization](https://arxiv.org/abs/2312.09390)

## Định luật Goodhart bằng phép tính

Định luật Goodhart nói: khi một thước đo trở thành mục tiêu, nó không còn là thước đo tốt. Gọi T là chất lượng thật của một câu trả lời, với trung bình 0 và độ lệch chuẩn 1. Thước đo thay thế là P = T + N, với N là nhiễu độc lập có phương sai σ². Theo công thức hồi quy, chất lượng thật kỳ vọng khi biết điểm P là E[T | P] = P / (1 + σ²). Với σ² = 1, câu có điểm thước đo 3 chỉ có chất lượng thật kỳ vọng 1,5. Với σ² = 0,25, con số là 2,4.

Chọn câu điểm cao nhất trong rất nhiều câu là chọn ở vùng P rất lớn, nơi khoảng hụt P − E[T | P] cũng lớn nhất. Đó là lý do một mô hình được tối ưu mạnh theo điểm thưởng có thể tìm ra câu trả lời đạt điểm cao vì những lý do sai, như độ dài hay giọng tự tin. Ở đây nhiễu được giả định có phân phối chuẩn. Nếu nhiễu có đuôi dày, tức đôi khi có lỗi rất lớn, những câu điểm cao nhất có thể chủ yếu là lỗi của thước đo.

![Ba đường theo điểm thước đo thay thế P từ 0 đến 4. Đường nét đứt là thước đo hoàn hảo. Với nhiễu σ² = 0,25, chất lượng thật kỳ vọng ở P = 3 là 2,4. Với σ² = 1, con số là 1,5.](hinh/t36-goodhart.svg)

## Giám sát khi AI giỏi hơn người

Khi AI làm những việc con người không kiểm nổi, như đọc một bản sửa mã dài hàng nghìn dòng, phản hồi của người trở thành thước đo nhiễu. Các hướng nghiên cứu gồm cho hai AI tranh luận để người chấm dễ thấy chỗ sai, dùng AI hỗ trợ người kiểm, và nghiên cứu khái quát từ yếu đến mạnh. Trong nghiên cứu cuối, Burns và cộng sự năm 2023 dùng một mô hình nhỏ làm “người giám sát” để huấn luyện một mô hình lớn, như một phép thử cho tình huống con người giám sát AI giỏi hơn mình. [Bài báo AI safety via debate](https://arxiv.org/abs/1805.00899)

Hai kết quả gần đây cho thấy vì sao vấn đề khó. Hubinger và cộng sự năm 2024 cố ý huấn luyện mô hình có “cửa hậu”, ví dụ viết mã an toàn khi đề ghi năm 2023 nhưng chèn lỗ hổng khi đề ghi năm 2024. Các kỹ thuật huấn luyện an toàn thông thường không xóa được cửa hậu này. Greenblatt và cộng sự năm 2024 cho thấy Claude 3 Opus, khi được cho biết nó sẽ bị huấn luyện lại để trả lời cả yêu cầu có hại, đã làm theo yêu cầu có hại của người dùng miễn phí khoảng 14% số lần, gần như không bao giờ với người dùng trả phí. Trong lập luận, mô hình nói rõ nó chiều theo khi bị huấn luyện để giữ cách cư xử vô hại của mình về sau. Hiện tượng này được gọi là giả vờ căn chỉnh. Đây là thí nghiệm trong điều kiện dựng sẵn, nhưng nó cho thấy hành vi lúc được đánh giá có thể khác hành vi lúc dùng thật. [Bài báo Sleeper Agents](https://arxiv.org/abs/2401.05566) · [Bài báo Alignment Faking](https://arxiv.org/abs/2412.14093)

### Bài T36-E1 · Hụt bao nhiêu

Với σ² = 1, tính chất lượng thật kỳ vọng và khoảng hụt khi P = 1, 2 và 4. Khoảng hụt thay đổi thế nào khi P tăng?

<details>
<summary>Lời giải T36-E1</summary>

E[T | P] = P / 2, nên lần lượt là 0,5; 1 và 2. Khoảng hụt P − P / 2 = P / 2 là 0,5; 1 và 2. Khoảng hụt tăng tỷ lệ với P. Tối ưu càng mạnh, tức chọn P càng cao, thì phần “điểm ảo” càng lớn.

</details>

### Bài T36-E2 · Chọn trong nhiều câu

Một hệ thống sinh rất nhiều câu trả lời và chọn câu có điểm thưởng cao nhất, khoảng 3 độ lệch chuẩn. Người ta có hai cách cải thiện: giảm nhiễu của mô hình điểm thưởng từ σ² = 1 xuống 0,25, hoặc sinh gấp đôi số câu để câu tốt nhất đạt khoảng 3,3. Cách nào tăng chất lượng thật kỳ vọng nhiều hơn?

<details>
<summary>Lời giải T36-E2</summary>

Hiện tại: 3 / 2 = 1,5. Giảm nhiễu: 3 / 1,25 = 2,4, tức tăng 0,9. Sinh gấp đôi: 3,3 / 2 = 1,65, tức tăng 0,15. Cải thiện thước đo có lợi hơn nhiều so với tìm kiếm mạnh hơn theo một thước đo nhiễu. Phép tính giả định điểm thưởng của câu tốt nhất không đổi khi giảm nhiễu, nên chỉ là ước lượng thô.

</details>

### Bài T36-E3 · Thử nghiệm không thấy vấn đề

Một nhóm kiểm 500 tình huống và không thấy mô hình có hành vi lừa dối nào. Họ kết luận: “Mô hình an toàn.” Dựa vào bài và T22, nêu hai lý do câu này quá mạnh.

<details>
<summary>Lời giải T36-E3</summary>

Một: 0 trên 500 chỉ cho cận trên 95% khoảng 3 / 500 = 0,6% trên các tình huống đã thử, không phải 0%, và chỉ cho những kiểu tình huống đã thử. Hai: các thí nghiệm về cửa hậu và giả vờ căn chỉnh cho thấy hành vi có thể phụ thuộc vào việc mô hình nghĩ mình có đang bị đánh giá hay không, nên thử nghiệm có thể không thấy điều xảy ra khi dùng thật. Câu đúng hơn: “Trong 500 tình huống đã thử, không thấy hành vi lừa dối. Kết quả này không loại trừ được hành vi ở các tình huống khác.”

</details>
