Khi GPT-3 ra đời năm 2020, người ta thấy nó làm được những việc mới chỉ nhờ vài ví dụ trong prompt, không cần huấn luyện thêm. Sau đó nhiều báo cáo nói về khả năng “đột sinh”: một kỹ năng gần như bằng 0 ở mô hình nhỏ rồi bật lên ở mô hình lớn. Nếu đúng như vậy, ta khó đoán trước mô hình sau sẽ làm được gì. Bài này tính tay vì sao một phần các bước nhảy đó có thể đến từ cách chấm điểm. [Bài báo GPT-3](https://arxiv.org/abs/2005.14165)

## Học trong ngữ cảnh

Bài báo GPT-3 có tựa “Language Models are Few-Shot Learners”, tức mô hình ngôn ngữ học được từ vài ví dụ. Trong prompt, người ta viết vài cặp như “mèo → cat, chó → dog”, rồi đến “nhà →”, và mô hình điền “house”. Không trọng số nào thay đổi. Mô hình dùng attention ở T15 để nhận ra quy luật trong ngữ cảnh và áp dụng tiếp. Hiện tượng này gọi là học trong ngữ cảnh, và nó mạnh lên rõ rệt theo kích thước mô hình. Cơ chế bên trong vẫn đang được nghiên cứu.

## Đột sinh hay ảo ảnh của thước đo

Schaeffer và cộng sự năm 2023 đưa ra một lời giải thích khác cho các bước nhảy. Nhiều bài kiểm tra chấm theo kiểu khớp chính xác: câu trả lời chỉ được điểm nếu đúng hoàn toàn. Giả sử một đáp án dài 10 token và mô hình đúng mỗi token với xác suất p, độc lập. Xác suất đúng cả đáp án là p¹⁰. Khi p tăng đều từ 0,5 lên 0,99 theo kích thước mô hình, p¹⁰ đi từ 0,001 lên 0,904. Trên biểu đồ, p¹⁰ nằm gần 0 rất lâu rồi vọt lên, trong khi p tăng trơn tru. [Bài báo của Schaeffer và cộng sự](https://arxiv.org/abs/2304.15004)

![Hai đường theo kích thước mô hình minh họa từ 10⁸ đến 10¹³ tham số. Độ đúng từng token tăng đều 50%, 70%, 80%, 90%, 95%, 99%. Độ đúng cả 10 token gần 0 rồi lên 34,9% và 90%.](hinh/t32-dot-sinh.svg)

Các tác giả chỉ ra rằng khi đổi sang thước đo liên tục, như điểm từng token hay log xác suất, nhiều bước nhảy biến thành đường cong êm. Điều này không có nghĩa mọi khả năng đều dự đoán được. Người dùng cuối thường quan tâm đúng tới đáp án hoàn chỉnh. Một số bước nhảy vẫn còn được tranh luận. Bài học thực hành là: khi đọc tin “mô hình bỗng làm được X”, hãy hỏi X được chấm bằng thước đo nào.

### Bài T32-E1 · Đáp án dài hơn

Với p = 0,9, tính xác suất đúng hoàn toàn với đáp án dài 1, 10 và 30 token. Để đúng 50% với đáp án 30 token, p cần bằng bao nhiêu?

<details>
<summary>Lời giải T32-E1</summary>

0,9; 0,9¹⁰ ≈ 0,349; 0,9³⁰ ≈ 0,042. Cần p³⁰ = 0,5, tức p = 0,5^(1/30) ≈ 0,977. Đáp án càng dài, bước nhảy của thước đo khớp chính xác càng dốc và càng đến muộn.

</details>

### Bài T32-E2 · Hai thước đo

Hai mô hình trả lời 4 câu hỏi, mỗi đáp án 10 token. Mô hình nhỏ đúng lần lượt 6, 7, 8 và 9 token. Mô hình lớn đúng 9, 9, 10 và 10 token. Tính cho mỗi mô hình: tỷ lệ khớp chính xác, và tỷ lệ token đúng trung bình.

<details>
<summary>Lời giải T32-E2</summary>

Mô hình nhỏ: khớp chính xác 0 / 4 = 0%, token đúng (6 + 7 + 8 + 9) / 40 = 75%. Mô hình lớn: khớp chính xác 2 / 4 = 50%, token đúng 38 / 40 = 95%. Theo khớp chính xác, khả năng “bật” từ 0 lên 50%. Theo token, nó tăng từ 75% lên 95%. Cả hai đúng, nhưng kể hai câu chuyện khác nhau.

</details>

### Bài T32-E3 · Dự báo kỹ năng

Một nhóm muốn biết mô hình sau, lớn gấp 10 lần, có làm được một bài toán nhiều bước hay không. Hiện tại tỷ lệ khớp chính xác là 2%. Nên theo dõi thêm chỉ số gì để dự báo tốt hơn?

<details>
<summary>Lời giải T32-E3</summary>

Theo dõi một thước đo liên tục đi kèm: xác suất mô hình gán cho đáp án đúng, tỷ lệ bước đúng trong lời giải, hay điểm từng phần. Nếu các thước đo này tăng đều qua nhiều kích thước, có thể ngoại suy rồi đổi ngược ra tỷ lệ khớp chính xác. Ví dụ, nếu bài cần 10 bước và mỗi bước đúng với xác suất 0,68, thì 0,68¹⁰ ≈ 0,02. Nếu mỗi bước lên 0,85, tỷ lệ khớp chính xác sẽ khoảng 0,85¹⁰ ≈ 0,20. Dự báo vẫn có thể sai nếu xu hướng bị gãy.

</details>
