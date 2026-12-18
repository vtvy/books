Với đường thẳng ở T01 có công thức tính thẳng ra đáp số. Với mô hình lớn có hàng triệu tham số thì không có công thức như vậy. Máy tìm tham số bằng cách thử một giá trị, đo sai số, rồi nhích tham số theo hướng làm sai số giảm. Cách đó gọi là gradient descent, tức đi xuống dốc. Bài này đi từng bước bằng tay với một tham số duy nhất, rồi xem bước quá dài làm hỏng việc thế nào. [Gradient descent, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Gradient_descent)

## Hàm mất mát và độ dốc

Ba điểm dữ liệu (1; 2), (2; 4,1), (3; 5,9) gần nằm trên đường y = w x đi qua gốc. Ta cần chọn w. Hàm mất mát là sai số bình phương trung bình: L(w) = [(w − 2)² + (2w − 4,1)² + (3w − 5,9)²] / 3. Với w = 0, L = (4 + 16,81 + 34,81) / 3 ≈ 18,54.

Độ dốc của L theo w là L′(w) = (2/3) × [1(w − 2) + 2(2w − 4,1) + 3(3w − 5,9)] = (2/3)(14w − 27,9). Độ dốc âm nghĩa là tăng w thì L giảm. Mỗi bước, cập nhật w mới = w − η × L′(w), trong đó η là tốc độ học. Điểm thấp nhất là nơi độ dốc bằng 0, tức w* = 27,9 / 14 ≈ 1,993.

## Đi từng bước

Bắt đầu từ w = 0, chọn η = 0,1. Độ dốc tại 0 là (2/3)(−27,9) = −18,6, nên w mới = 0 + 0,1 × 18,6 = 1,86. Tại 1,86, độ dốc là (2/3)(26,04 − 27,9) = −1,24, nên w mới = 1,86 + 0,124 = 1,984. Bước thứ ba cho 1,9923, bước thứ tư 1,9928. Mỗi bước, khoảng cách tới w* chỉ còn khoảng 1/15 so với bước trước. Mất mát giảm từ 18,54 xuống còn khoảng 0,006 khi w gần w*.

Tốc độ học quá lớn làm mỗi bước vọt qua đáy. Với hàm này, khoảng cách tới đáy nhân với (1 − η × 28/3) sau mỗi bước. Hệ số đó có độ lớn nhỏ hơn 1 khi η < 6/28 ≈ 0,214. Vượt ngưỡng, w dao động ngày càng xa. Mô hình thật có nhiều tham số, nhưng cùng hiện tượng ấy là lý do người huấn luyện phải chọn và theo dõi tốc độ học.

### Bài T02-E1 · Bước đầu tiên

Bắt đầu từ w = 3 với η = 0,1. Tính độ dốc và w sau một bước.

<details>
<summary>Lời giải T02-E1</summary>

L′(3) = (2/3)(42 − 27,9) = (2/3)(14,1) = 9,4. Độ dốc dương nên phải giảm w: w mới = 3 − 0,1 × 9,4 = 2,06. Bước đi ngược chiều độ dốc, nên dù xuất phát từ bên nào của đáy, w cũng tiến về 1,993.

</details>

### Bài T02-E2 · Bước quá dài

Bắt đầu từ w = 0 với η = 0,25. Tính hai bước đầu. Chuyện gì xảy ra?

<details>
<summary>Lời giải T02-E2</summary>

Bước 1: w = 0 + 0,25 × 18,6 = 4,65. Độ dốc tại 4,65 là (2/3)(65,1 − 27,9) = 24,8, nên bước 2: w = 4,65 − 0,25 × 24,8 = −1,55. Khoảng cách tới đáy đi từ 1,99 lên 2,66 rồi 3,54, đổi dấu mỗi bước. Với η = 0,25, hệ số nhân là 1 − 0,25 × 28/3 ≈ −1,33, độ lớn lớn hơn 1, nên w phân kỳ.

</details>

### Bài T02-E3 · Dừng khi nào

Người huấn luyện dừng khi mất mát trên dữ liệu huấn luyện thôi giảm. Nêu một lý do việc này chưa đủ để nói mô hình tốt.

<details>
<summary>Lời giải T02-E3</summary>

Mất mát thấp trên dữ liệu huấn luyện chỉ cho biết mô hình khớp dữ liệu nó đã thấy. Mô hình có thể khớp cả nhiễu và đoán kém trên dữ liệu mới. Cần đo trên một tập kiểm tra riêng, như chương T04.

</details>
