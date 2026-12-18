Phần lớn học máy bắt đầu từ một việc giản dị: tìm một quy luật khớp với dữ liệu đã có, rồi dùng nó để đoán trường hợp mới. Cách đơn giản nhất là khớp một đường thẳng. Bài này khớp đường thẳng cho năm học sinh bằng phương pháp bình phương nhỏ nhất, đọc phần dư và hỏi khi nào không nên tin dự đoán. [Bình phương nhỏ nhất, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Ordinary_least_squares)

## Khớp đường thẳng bằng tay

Năm học sinh ghi số giờ tự học mỗi tuần x và điểm kiểm tra y: (2; 55), (4; 62), (6; 70), (8; 74), (10; 84). Ta tìm đường y = a + b x sao cho tổng bình phương khoảng cách theo chiều dọc từ các điểm tới đường là nhỏ nhất. Công thức là b = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)² và a = ȳ − b x̄.

Trung bình x̄ = 6 giờ, ȳ = 69 điểm. Các độ lệch của x là −4, −2, 0, 2, 4. Các độ lệch của y là −14, −7, 1, 5, 15. Tổng tích là 56 + 14 + 0 + 10 + 60 = 140. Tổng bình phương độ lệch x là 16 + 4 + 0 + 4 + 16 = 40. Vậy b = 140 / 40 = 3,5 điểm mỗi giờ và a = 69 − 3,5 × 6 = 48. Đường khớp là y = 48 + 3,5 x.

## Phần dư và độ khớp

Phần dư là điểm thật trừ điểm dự đoán. Đường dự đoán 55, 62, 69, 76, 83, nên phần dư là 0, 0, 1, −2, 1. Tổng phần dư bằng 0, điều luôn đúng với đường bình phương nhỏ nhất có hệ số a. Tổng bình phương phần dư là 6. Tổng bình phương độ lệch của y quanh trung bình là 196 + 49 + 1 + 25 + 225 = 496. Tỷ số R² = 1 − 6 / 496 ≈ 0,988 cho biết đường thẳng giải thích gần hết độ biến thiên của điểm trong năm học sinh này.

R² cao không có nghĩa là học thêm một giờ sẽ làm tăng 3,5 điểm cho bất kỳ ai. Đường thẳng chỉ mô tả năm học sinh đã có. Học sinh học nhiều có thể cũng ngủ đủ hơn hay được kèm thêm. Dữ liệu quan sát cho thấy liên hệ, chưa cho thấy nguyên nhân.

### Bài T01-E1 · Dự đoán trong khoảng

Dùng đường khớp, dự đoán điểm của một học sinh tự học 7 giờ mỗi tuần.

<details>
<summary>Lời giải T01-E1</summary>

y = 48 + 3,5 × 7 = 72,5 điểm. 7 giờ nằm trong khoảng 2–10 giờ của dữ liệu, nên đây là nội suy. Với năm điểm dữ liệu, nên nói “khoảng 72 điểm” thay vì 72,5.

</details>

### Bài T01-E2 · Dự đoán ngoài khoảng

Dự đoán điểm cho học sinh tự học 15 giờ và 30 giờ. Kết quả nói gì về ngoại suy?

<details>
<summary>Lời giải T01-E2</summary>

15 giờ cho 48 + 52,5 = 100,5 điểm, 30 giờ cho 153 điểm. Cả hai vượt thang điểm 100. Đường thẳng không biết thang điểm có trần. Mô hình chỉ đáng tin trong vùng có dữ liệu, ở đây là 2–10 giờ.

</details>

### Bài T01-E3 · Từ liên hệ đến khuyến nghị

Một bạn kết luận: “Ai học thêm 2 giờ mỗi tuần sẽ được thêm 7 điểm.” Sửa câu cho đúng với dữ liệu.

<details>
<summary>Lời giải T01-E3</summary>

“Trong năm học sinh này, mỗi giờ tự học thêm đi kèm trung bình khoảng 3,5 điểm cao hơn.” Câu mới chỉ mô tả dữ liệu đã có. Muốn biết học thêm có làm tăng điểm hay không, cần một thí nghiệm có đối chứng, hoặc ít nhất là dữ liệu về các yếu tố khác như giờ ngủ và học thêm.

</details>
