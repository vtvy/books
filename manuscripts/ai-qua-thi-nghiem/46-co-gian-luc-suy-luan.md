Luật co giãn ở T17 nói về tính toán lúc huấn luyện. Từ năm 2024, câu hỏi mới là: nếu dùng thêm tính toán lúc trả lời, có thay được một phần việc làm mô hình lớn hơn không? Snell và cộng sự năm 2024 đo điều này trên bài toán, và kết luận rằng câu trả lời phụ thuộc vào độ khó của từng câu hỏi. Bài này tính tay vì sao. [Bài báo của Snell và cộng sự](https://arxiv.org/abs/2408.03314)

## Mô hình nhỏ nghĩ lâu, hay mô hình lớn nghĩ một lần

Chạy một mô hình N tham số tốn khoảng 2N FLOP cho mỗi token. Một câu trả lời 500 token của mô hình 98 tỷ tham số tốn 2 × 9,8 × 10¹⁰ × 500 ≈ 9,8 × 10¹³ FLOP. Mô hình 7 tỷ tham số, nhỏ hơn 14 lần, viết được 14 câu trả lời với cùng lượng tính toán. Nếu có bộ kiểm tốt và mỗi câu của mô hình nhỏ đúng với xác suất 0,15, xác suất có ít nhất một câu đúng là 1 − 0,85¹⁴ ≈ 0,90. Nếu mô hình lớn chỉ đúng 50% một lần, mô hình nhỏ thắng. Nhưng với bài rất khó, khi mô hình nhỏ chỉ đúng 1%, 14 lần thử chỉ cho khoảng 13%, và mô hình lớn có thể thắng.

![Ba đường xác suất có ít nhất một mẫu đúng theo số mẫu k, từ 1 đến 32. Đường nét đứt ở k = 14 đánh dấu cùng FLOPs với mô hình lớn gấp 14 lần. Ở đó bài vừa sức với p = 0,15 đạt 90%, bài khó với p = 0,05 khoảng 51%, bài rất khó với p = 0,01 chỉ 13%.](hinh/t46-tinh-toan-suy-luan.svg)

Snell và cộng sự tìm thấy đúng mẫu hình này. Khi phân bổ tính toán lúc suy luận theo độ khó của từng câu hỏi, họ đạt hiệu quả cao hơn hơn 4 lần so với cách lấy N mẫu rồi chọn câu tốt nhất. Trong một so sánh cùng số FLOP, ở những bài mà mô hình nhỏ có tỷ lệ thành công đáng kể, tính toán lúc suy luận giúp nó vượt một mô hình lớn hơn 14 lần. Với bài quá khó, tăng kích thước mô hình vẫn hiệu quả hơn.

## Huấn luyện một lần, trả lời nhiều lần

Tính toán lúc suy luận được trả mỗi lần có người hỏi. Mô hình 7 tỷ tham số học trên 2 nghìn tỷ token tốn khoảng 6 × 7 × 10⁹ × 2 × 10¹² = 8,4 × 10²² FLOP để huấn luyện. Nếu nó trả lời 1 tỷ câu hỏi, mỗi câu 14 mẫu dài 500 token, tính toán lúc suy luận là 10⁹ × 14 × 500 × 2 × 7 × 10⁹ ≈ 9,8 × 10²² FLOP, ngang với huấn luyện. Vì vậy các nhóm phát triển phải cân giữa ba thứ: kích thước mô hình, lượng dữ liệu huấn luyện, và lượng tính toán dành cho mỗi câu trả lời. Đây là một vùng nghiên cứu còn rất mới, và luật co giãn cho cả ba thứ cùng lúc chưa được xác lập chắc chắn.

### Bài T46-E1 · Cùng FLOP

Một mô hình lớn gấp 8 lần mô hình nhỏ. Với cùng lượng tính toán, mô hình nhỏ lấy được bao nhiêu mẫu? Nếu mỗi mẫu đúng với xác suất 0,2 và bộ kiểm hoàn hảo, xác suất có ít nhất một mẫu đúng là bao nhiêu?

<details>
<summary>Lời giải T46-E1</summary>

8 mẫu, vì mỗi token của mô hình lớn tốn gấp 8 lần. 1 − 0,8⁸ ≈ 1 − 0,168 = 0,832. Nếu mô hình lớn đúng dưới 83% với một lần trả lời, mô hình nhỏ cùng bộ kiểm có lợi hơn.

</details>

### Bài T46-E2 · Không có bộ kiểm

Không có bộ kiểm, mô hình nhỏ phải bỏ phiếu đa số như ở T27. Với 15 mẫu và mỗi mẫu đúng với xác suất 0,6, độ đúng của bỏ phiếu khoảng 0,787. Với p = 0,4 thì khoảng 0,213. So với trường hợp có bộ kiểm hoàn hảo cùng 15 mẫu.

<details>
<summary>Lời giải T46-E2</summary>

Có bộ kiểm: p = 0,6 cho 1 − 0,4¹⁵ ≈ 1,000, còn p = 0,4 cho 1 − 0,6¹⁵ ≈ 0,9995. Không có bộ kiểm: 0,787 và 0,213. Bộ kiểm quyết định rất nhiều. Đó là lý do tính toán lúc suy luận hiệu quả nhất ở toán và lập trình, nơi đáp án kiểm được.

</details>

### Bài T46-E3 · Khi nào suy luận đắt hơn huấn luyện

Với mô hình trong bài, mỗi câu hỏi dùng 14 mẫu 500 token. Phải trả lời bao nhiêu câu hỏi thì tổng tính toán lúc suy luận gấp đôi tính toán huấn luyện? Nếu chỉ dùng 1 mẫu cho mỗi câu thì sao?

<details>
<summary>Lời giải T46-E3</summary>

Mỗi câu hỏi tốn 14 × 500 × 2 × 7 × 10⁹ = 9,8 × 10¹³ FLOP. Gấp đôi huấn luyện là 1,68 × 10²³ FLOP, tức khoảng 1,7 tỷ câu hỏi. Với 1 mẫu, mỗi câu tốn 7 × 10¹² FLOP, cần khoảng 24 tỷ câu hỏi. Với mô hình được dùng rộng rãi, chi phí trả lời có thể vượt chi phí huấn luyện, như bài điện năng ở T34.

</details>
