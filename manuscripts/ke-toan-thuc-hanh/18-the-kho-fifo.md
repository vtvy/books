Hai hộp giấy in trông giống nhau, nhưng mua ở hai mức giá. Khi một hộp được dùng, kế toán cần xác định bao nhiêu giá trị rời khỏi kho và bao nhiêu còn lại. Bài này dùng FIFO trong hệ thống theo dõi liên tục. Mỗi lần xuất dùng giá của lớp nhập sớm nhất còn số dư. Đơn vị tiền trong bài là nghìn đồng, các hộp cùng quy cách, mọi giá đã gồm chi phí mua được tính vào kho theo giả định. [FIFO và LIFO, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/FIFO_and_LIFO_accounting)

## Dựng lại thẻ kho

Đầu kỳ có 8 hộp giá 50. Ngày 3 nhập 6 hộp giá 60. Ngày 5 xuất 10 hộp cho lớp học. Ghi riêng hai dòng xuất trên cùng phiếu. Dòng đầu lấy hết 8 hộp đầu kỳ, trị giá 400. Dòng sau lấy 2 hộp giá 60, trị giá 120. Tổng chi phí vật tư của lớp là 520. Trên thẻ còn một lớp gồm 4 hộp giá 60, trị giá 240. Đối chiếu cả lượng (8 + 6 = 10 + 4) và tiền (400 + 360 = 520 + 240).

Ngày 8 nhập thêm 5 hộp giá 48. Ngày 9 xuất 6 hộp. Phải dùng nốt 4 hộp giá 60 rồi mới lấy 2 hộp giá 48. Giá xuất là 336, còn 3 hộp trị giá 144. Giá nhập giảm đã tác động một phần vào lần xuất thứ hai. Nếu nhân 6 với đơn giá mới nhất thì phiếu xuất chỉ ghi 288. Khi ấy, số hộp có thể vẫn khớp với kiểm kê dù giá trị tồn bị ghi cao 48.

## Từ chứng từ đến sổ

Với mỗi lần nhập, lưu mã phiếu, thời điểm thực nhận, số lượng và đơn giá. Với lần xuất, giữ liên kết đến lớp giá đã dùng. Trong ví dụ, bút toán cho lần xuất thứ hai tăng chi phí vật tư 336 và giảm tồn kho 336. Nếu giấy được dùng để sản xuất sản phẩm còn dở dang, nơi tập hợp chi phí cần xét theo mục đích sử dụng thực tế. Cuối kỳ, người soát có thể đi ngược từ số tồn về phiếu nhập còn dư.

### Bài K18-E1 · Kiểm chéo toàn kỳ

Từ đầu kỳ đến hết ngày 9, tổng giá trị sẵn có, tổng xuất và tồn là bao nhiêu?

<details>
<summary>Lời giải K18-E1</summary>

Nguồn vật tư bằng 400 + 360 + 240 = 1.000. Hai phiếu xuất cộng 520 + 336 = 856. Số dư 144 khớp 3 × 48. Kiểm lượng độc lập được 19 hộp sẵn có trừ 16 hộp đã xuất bằng 3.

</details>

### Bài K18-E2 · Phiếu đến muộn

Có chứng từ bổ sung cho 2 hộp giá 55 thực nhận ngày 4. Tính lại riêng phiếu ngày 9.

<details>
<summary>Lời giải K18-E2</summary>

Ngày 5 vẫn dùng 8 hộp đầu và 2 hộp của ngày 3. Trước ngày 9 còn lần lượt 4 × 60, 2 × 55 và 5 × 48. Xuất 6 hộp đầu có giá 350. Sau xuất còn 5 × 48 = 240. Lưu dấu lần điều chỉnh và chứng từ giải thích ngày thực nhận.

</details>

### Bài K18-E3 · Kiểm kê thiếu

Theo số liệu ban đầu, cuối ngày 9 chỉ đếm được 2 hộp. Có đủ căn cứ kết luận nguyên nhân chưa?

<details>
<summary>Lời giải K18-E3</summary>

Chênh lượng là 1 hộp. Lớp còn lại giá 48 nên chênh giá trị là 48. Kiểm lại vị trí, đơn vị đếm và chứng từ quanh giờ khóa sổ. Một phiếu xuất đang chờ ghi và một hộp bị mất cho cùng kết quả đếm nhưng dẫn đến hai hồ sơ xử lý khác nhau.

</details>
