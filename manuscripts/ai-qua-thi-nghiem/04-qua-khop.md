Một mô hình đủ linh hoạt có thể đi qua đúng mọi điểm dữ liệu huấn luyện. Nghe như hoàn hảo, nhưng thường là dấu hiệu nó đã học thuộc cả nhiễu. Hiện tượng này gọi là quá khớp. Bài này so một đường thẳng với một đa thức bậc ba trên bốn điểm, dùng bảng hiệu để tính đa thức bằng tay, rồi thử cả hai trên một điểm mới. [Quá khớp, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Overfitting)

## Hai mô hình trên bốn điểm

Bốn điểm huấn luyện: (1; 2), (2; 4), (3; 5), (4; 8). Đường bình phương nhỏ nhất theo cách ở T01 là y = 1,9 x. Dự đoán 1,9; 3,8; 5,7; 7,6, phần dư 0,1; 0,2; −0,7; 0,4. Sai số bình phương trung bình trên tập huấn luyện là (0,01 + 0,04 + 0,49 + 0,16) / 4 = 0,175.

Có đúng một đa thức bậc ba đi qua cả bốn điểm, nên sai số huấn luyện của nó bằng 0. Không cần giải hệ phương trình để dùng nó. Với các x cách đều, lập bảng hiệu: dãy giá trị 2, 4, 5, 8. Hiệu bậc một 2, 1, 3. Hiệu bậc hai −1, 2. Hiệu bậc ba 3. Đa thức bậc ba có hiệu bậc ba không đổi, nên muốn tính giá trị tiếp theo, chỉ cần cộng ngược từ dưới lên.

## Thử trên điểm mới

Một điểm mới chưa dùng để huấn luyện: x = 5, y = 9,8. Đường thẳng dự đoán 1,9 × 5 = 9,5, lệch 0,3. Đa thức bậc ba: hiệu bậc ba vẫn là 3, nên hiệu bậc hai tiếp theo là 2 + 3 = 5, hiệu bậc một tiếp theo là 3 + 5 = 8, và giá trị tại x = 5 là 8 + 8 = 16. Đa thức lệch 6,2.

Mô hình có sai số huấn luyện bằng 0 lại đoán tệ nhất. Đa thức đã dùng hết độ linh hoạt để đi qua cái lồi lõm ngẫu nhiên ở điểm (3; 5). Vì vậy dữ liệu luôn được chia ra: tập huấn luyện để khớp, tập kiểm tra giữ riêng để đo. Chỉ số báo cáo phải lấy trên tập kiểm tra.

### Bài T04-E1 · Xa hơn nữa

Dùng bảng hiệu, tính giá trị đa thức bậc ba tại x = 6. So với đường thẳng.

<details>
<summary>Lời giải T04-E1</summary>

Từ x = 5, hiệu bậc hai tiếp theo là 5 + 3 = 8, hiệu bậc một là 8 + 8 = 16, giá trị là 16 + 16 = 32. Đường thẳng cho 1,9 × 6 = 11,4. Càng ra xa vùng dữ liệu, đa thức càng vọt nhanh, vì số hạng x³ lấn át.

</details>

### Bài T04-E2 · Học thuộc đề

Một học sinh chỉ học thuộc lời giải của 20 đề cũ và làm đúng 100% khi làm lại các đề ấy. Liên hệ với quá khớp. Cần đo thế nào để biết học sinh thật sự giỏi?

<details>
<summary>Lời giải T04-E2</summary>

Làm đúng đề đã thuộc giống sai số huấn luyện bằng 0: chỉ cho biết học sinh nhớ dữ liệu đã thấy. Cần cho làm đề mới chưa thấy, tức tập kiểm tra. Nếu điểm trên đề mới thấp hơn hẳn, học sinh đã “quá khớp” với đề cũ.

</details>

### Bài T04-E3 · Rò rỉ tập kiểm tra

Một nhóm thử 50 mô hình khác nhau, mỗi lần nhìn điểm trên tập kiểm tra, rồi báo mô hình có điểm cao nhất. Vì sao điểm báo cáo có thể quá lạc quan?

<details>
<summary>Lời giải T04-E3</summary>

Khi chọn mô hình theo điểm trên tập kiểm tra, tập kiểm tra đã thành một phần của quá trình chọn. Trong 50 lần thử, có mô hình được điểm cao một phần nhờ may với đúng tập ấy. Cách làm đúng là chia ba: tập huấn luyện, tập kiểm định để chọn mô hình, và tập kiểm tra chỉ mở một lần ở cuối.

</details>
