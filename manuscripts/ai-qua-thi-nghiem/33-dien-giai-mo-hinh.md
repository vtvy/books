Ta biết từng phép tính trong một mô hình ngôn ngữ, nhưng chưa hiểu rõ mô hình làm gì. Lĩnh vực khả năng diễn giải cơ chế tìm cách đọc các vectơ bên trong thành những khái niệm con người hiểu được. Bài này tính tay hiện tượng chồng chập, lý do một nơ-ron thường không ứng với đúng một khái niệm, rồi xem cách bộ tự mã hóa thưa tách các khái niệm ra. [Bài báo Toy Models of Superposition](https://arxiv.org/abs/2209.10652)

## Chồng chập

Nếu mỗi khái niệm có riêng một chiều, mô hình d chiều chỉ biểu diễn được d khái niệm. Elhage và cộng sự năm 2022 chỉ ra rằng mô hình có thể xếp nhiều khái niệm hơn số chiều, bằng cách cho chúng những hướng gần vuông góc nhưng không hẳn. Họ gọi hiện tượng này là chồng chập. Ví dụ nhỏ nhất: ba khái niệm trong không gian hai chiều, ba vectơ đơn vị cách nhau 120°. Tích vô hướng giữa hai vectơ bất kỳ là cos 120° = −0,5.

Khi chỉ khái niệm “mèo” bật, chiếu lên hướng “thời tiết” cho −0,5. Qua ReLU, giá trị âm thành 0, nên đọc ra đúng: không có thời tiết. Khi “mèo” và “thời tiết” cùng bật, chiếu lên hướng “mèo” cho 1 − 0,5 = 0,5 thay vì 1, và chiếu lên hướng “mã Python” cho −1, bị ReLU lọc. Mô hình đọc sai mức độ của “mèo”. Chồng chập chỉ có lợi khi các khái niệm thưa, tức hiếm khi cùng bật. Nếu mỗi khái niệm bật với xác suất 5% và độc lập, hai khái niệm cụ thể cùng bật chỉ với xác suất 0,25%.

![Ba vectơ trong mặt phẳng, cách nhau 120°, mang nhãn mèo, thời tiết và mã Python. Ghi chú: tích của hai hướng bất kỳ là −0,5. Khi chỉ một đặc trưng bật, ReLU lọc phần chồng lấn về 0. Khi hai đặc trưng cùng bật, có lỗi.](hinh/t33-chong-chap.svg)

## Bộ tự mã hóa thưa

Nếu khái niệm nằm chồng lên nhau, nhìn từng nơ-ron sẽ thấy một mớ hỗn hợp. Bộ tự mã hóa thưa được huấn luyện để viết lại mỗi vectơ bên trong mô hình thành tổ hợp của rất ít hướng, lấy từ một từ điển lớn hơn nhiều so với số chiều. Năm 2024, Anthropic huấn luyện bộ tự mã hóa thưa với tới khoảng 34 triệu đặc trưng trên Claude 3 Sonnet. Nhiều đặc trưng dễ đọc, như một đặc trưng bật với mọi nhắc tới cầu Cổng Vàng, bằng nhiều ngôn ngữ và cả trong ảnh. Khi khuếch đại đặc trưng đó, mô hình nói về cây cầu trong mọi câu trả lời. [Scaling Monosemanticity, Anthropic](https://transformer-circuits.pub/2024/scaling-monosemanticity/index.html)

Đây mới là bước đầu. Bộ tự mã hóa không tái tạo hết vectơ gốc, và phần sai số còn lại chưa được giải thích. Không phải đặc trưng nào cũng dễ đặt tên. Hiểu một đặc trưng cũng chưa phải là hiểu cách nhiều đặc trưng phối hợp thành một chuỗi lập luận. Năm 2025, Anthropic bắt đầu lần theo những chuỗi ấy trên Claude 3.5 Haiku, bằng đồ thị cho thấy đặc trưng nào đẩy đặc trưng nào. Với câu “thủ phủ của bang có Dallas là”, họ thấy một bước trung gian bên trong, đặc trưng “Texas”, trước khi mô hình trả lời Austin. Khi làm thơ, mô hình chọn trước từ gieo vần rồi mới viết dòng thơ. Nhưng chính nhóm tác giả cho biết cách này chỉ cho lời giải thích thỏa đáng ở khoảng một phần tư số câu họ thử. [Bài On the Biology of a Large Language Model](https://transformer-circuits.pub/2025/attribution-graphs/biology.html) Lĩnh vực này hy vọng một ngày kiểm được mô hình từ bên trong, như kiểm xem nó có đang nói dối không, thay vì chỉ nhìn đầu ra.

### Bài T33-E1 · Ba khái niệm cùng bật

Cả ba khái niệm cùng bật với cường độ 1. Tính vectơ tổng và giá trị chiếu lên từng hướng. Mô hình đọc ra gì?

<details>
<summary>Lời giải T33-E1</summary>

Ba vectơ đơn vị cách nhau 120° cộng lại bằng vectơ 0. Chiếu lên mọi hướng đều là 1 − 0,5 − 0,5 = 0. Mô hình đọc ra như không có khái niệm nào. Đây là trường hợp xấu nhất của chồng chập, và là lý do nó chỉ dùng được khi các khái niệm hiếm khi cùng xuất hiện.

</details>

### Bài T33-E2 · Bao nhiêu cặp va chạm

Một mô hình xếp 1.000 khái niệm, mỗi khái niệm bật với xác suất 1% trên mỗi token, độc lập. Trung bình mỗi token có bao nhiêu khái niệm bật? Có khoảng bao nhiêu cặp khái niệm cùng bật?

<details>
<summary>Lời giải T33-E2</summary>

Trung bình 1.000 × 0,01 = 10 khái niệm bật. Số cặp trong 1.000 khái niệm là 1.000 × 999 / 2 = 499.500. Mỗi cặp cùng bật với xác suất 0,0001, nên trung bình khoảng 50 cặp mỗi token. Mỗi cặp gây một chút nhiễu nếu hai hướng không vuông góc. Mô hình phải đánh đổi giữa xếp thêm khái niệm và chịu thêm nhiễu.

</details>

### Bài T33-E3 · Đọc một tuyên bố

Một bài báo viết: “Các nhà nghiên cứu đã đọc được suy nghĩ của AI.” Dựa vào bài, sửa câu cho chính xác hơn.

<details>
<summary>Lời giải T33-E3</summary>

“Các nhà nghiên cứu đã tách ra hàng triệu đặc trưng bên trong một mô hình. Nhiều đặc trưng ứng với khái niệm dễ hiểu, và khuếch đại chúng làm thay đổi hành vi của mô hình. Phương pháp chưa giải thích hết những gì xảy ra bên trong, và chưa đọc được toàn bộ quá trình lập luận.” Câu mới nêu cả kết quả lẫn giới hạn.

</details>
