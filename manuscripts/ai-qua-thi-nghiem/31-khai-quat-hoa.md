Phần này đi tới những câu hỏi lý thuyết còn mở. Câu đầu tiên là vì sao mạng nơ-ron khổng lồ lại khái quát hóa được. Theo T04, mô hình quá nhiều tham số sẽ quá khớp. Thế mà các mạng có nhiều tham số hơn số mẫu huấn luyện vẫn làm tốt trên dữ liệu mới. Bài này xem ba quan sát làm lung lay cách hiểu cũ: mạng học thuộc được nhãn ngẫu nhiên, đường lỗi giảm kép, và hiện tượng “grokking”. [Bài báo của Zhang và cộng sự](https://arxiv.org/abs/1611.03530)

## Học thuộc cả nhãn ngẫu nhiên

Năm 2016, Zhang và cộng sự lấy một bộ ảnh, xáo trộn nhãn hoàn toàn ngẫu nhiên, rồi huấn luyện đúng những mạng vẫn dùng cho bộ ảnh gốc. Mạng vẫn đạt gần 100% trên tập huấn luyện, tức học thuộc được cả những nhãn vô nghĩa. Trên tập kiểm tra, nó chỉ đúng ở mức đoán mò. Với 10 lớp, mức đó là khoảng 10%. Cùng một kiến trúc, cùng cách huấn luyện, khi nhãn thật thì khái quát tốt, khi nhãn ngẫu nhiên thì không. Vậy khả năng khái quát không nằm riêng ở kiến trúc hay số tham số. Nó phụ thuộc cả vào dữ liệu và cách thuật toán huấn luyện chọn nghiệm trong vô số nghiệm khớp dữ liệu. Các cận lý thuyết cổ điển dựa trên độ “giàu” của họ mô hình thường cho kết quả vô dụng với mạng lớn.

## Giảm kép và grokking

Belkin và cộng sự năm 2019 vẽ lỗi kiểm tra theo độ phức tạp của mô hình và thấy một đường lạ. Lúc đầu lỗi giảm rồi tăng như sách giáo khoa. Lỗi đạt đỉnh quanh ngưỡng nội suy, nơi mô hình vừa đủ sức khớp đúng mọi mẫu huấn luyện. Sau đó lỗi lại giảm khi mô hình lớn thêm. Nakkiran và cộng sự cùng năm thấy hiện tượng này ở mạng sâu, theo cả kích thước mô hình lẫn số bước huấn luyện. [Bài báo của Belkin và cộng sự](https://arxiv.org/abs/1812.11118) · [Bài báo về giảm kép sâu](https://arxiv.org/abs/1912.02292)

![Đường minh họa. Lỗi huấn luyện giảm về 0 ở ngưỡng nội suy, nơi số tham số bằng số mẫu. Lỗi kiểm tra giảm nhẹ, vọt lên đỉnh ở ngưỡng đó, rồi giảm xuống thấp hơn trước.](hinh/t31-giam-kep.svg)

Một cách hiểu trực giác: đúng ở ngưỡng, chỉ có một cách khớp mọi điểm, thường là một đường cong vặn vẹo. Khi có nhiều tham số hơn, có vô số cách khớp, và gradient descent có xu hướng chọn cách “trơn” nhất. Grokking, do Power và cộng sự mô tả năm 2022, là một biến thể theo thời gian. Trên bài toán số học nhỏ, mạng học thuộc tập huấn luyện từ sớm, rồi rất lâu sau mới đột ngột khái quát được. [Bài báo về grokking](https://arxiv.org/abs/2201.02177) Ngành vẫn chưa có một lý thuyết đầy đủ giải thích khi nào và vì sao mạng lớn khái quát tốt.

### Bài T31-E1 · Khoảng cách khái quát

Một mạng đạt 100% trên tập huấn luyện nhãn ngẫu nhiên 10 lớp và 10% trên tập kiểm tra. Khi nhãn thật, nó đạt 100% và 95%. Tính khoảng cách giữa độ đúng huấn luyện và kiểm tra trong hai trường hợp. Điều này nói gì về việc chỉ nhìn độ đúng huấn luyện?

<details>
<summary>Lời giải T31-E1</summary>

Nhãn ngẫu nhiên: khoảng cách 90 điểm phần trăm. Nhãn thật: 5 điểm. Độ đúng huấn luyện bằng nhau ở cả hai, nên nó không cho biết gì về khả năng khái quát. Phải đo trên dữ liệu mô hình chưa thấy, như ở T04.

</details>

### Bài T31-E2 · Ngưỡng nội suy

Có 10 điểm dữ liệu với hoành độ khác nhau. Đa thức bậc mấy có thể đi qua đúng cả 10 điểm? Đa thức bậc 20 có bao nhiêu cách đi qua cả 10 điểm? Nếu chọn trong đó đa thức có hệ số nhỏ nhất, điều gì có thể xảy ra?

<details>
<summary>Lời giải T31-E2</summary>

Đa thức bậc 9 có 10 hệ số, đúng bằng số điểm, nên có duy nhất một đa thức đi qua cả 10 điểm. Đó là ngưỡng nội suy, và đường này thường dao động mạnh giữa các điểm. Đa thức bậc 20 có 21 hệ số nhưng chỉ có 10 ràng buộc, nên có vô số cách đi qua. Chọn đa thức có hệ số nhỏ nhất thường cho đường êm hơn, ít dao động hơn. Đây là một phiên bản thu nhỏ của giảm kép.

</details>

### Bài T31-E3 · Dừng sớm hay huấn luyện tiếp

Một nhóm thấy lỗi kiểm tra bắt đầu tăng sau 1.000 bước và dừng huấn luyện. Dựa vào giảm kép và grokking, nêu một lý do nên thử huấn luyện tiếp, và một lý do không nên.

<details>
<summary>Lời giải T31-E3</summary>

Nên thử tiếp: giảm kép theo số bước và grokking cho thấy lỗi kiểm tra có thể giảm lại sau một đỉnh, nhất là khi có điều chuẩn hóa như phạt trọng số. Không nên: không có gì bảo đảm lỗi sẽ giảm lại trên bài toán này, và huấn luyện tiếp tốn tính toán. Cách làm có căn cứ là chạy thử dài hơn trên một mô hình nhỏ, lưu mô hình ở nhiều thời điểm, rồi chọn theo lỗi trên tập kiểm định.

</details>
