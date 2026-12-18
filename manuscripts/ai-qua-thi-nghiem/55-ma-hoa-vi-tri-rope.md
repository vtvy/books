Điểm attention ở T15 là tích vô hướng của query và key, và nó không biết token nào đứng trước token nào. Nếu không thêm thông tin vị trí, câu “chó cắn người” và “người cắn chó” trông như nhau. GPT-2 ở T16 học một bảng vectơ cho mỗi vị trí. Phần lớn mô hình ngôn ngữ lớn hiện nay dùng một cách khác: mã hóa vị trí bằng phép quay, gọi là RoPE. Bài này tính tay phép quay đó. [Bài báo RoFormer, nơi giới thiệu RoPE](https://arxiv.org/abs/2104.09864)

## Vị trí là một góc quay

Su và cộng sự năm 2021 chia query và key thành từng cặp hai số, mỗi cặp coi như một vectơ trên mặt phẳng. Token ở vị trí m có mỗi cặp được quay một góc m × θ. Khi tính tích vô hướng giữa query ở vị trí m và key ở vị trí n, hai góc quay trừ nhau, nên điểm chỉ phụ thuộc vào khoảng cách m − n, không phụ thuộc vị trí tuyệt đối. Mô hình vì vậy hiểu “cách nhau 3 token” theo cùng một cách ở đầu hay ở cuối văn bản.

Mỗi cặp dùng một tần số θ khác nhau, θᵢ = 10.000^(−2i/d) với d là số chiều. Cặp tần số cao quay nhanh, phân biệt tốt các token gần nhau. Cặp tần số thấp quay chậm, mã hóa khoảng cách xa. Khi lấy trung bình trên mọi cặp, điểm có xu hướng giảm khi khoảng cách tăng, một tính chất các tác giả gọi là suy giảm theo khoảng cách.

![Đường điểm trung bình của RoPE theo khoảng cách m − n từ 1 đến 10.000 trên thang log, với d = 128. Điểm khoảng 0,97 ở khoảng cách 1, 0,67 ở 10, 0,48 ở 100, 0,16 ở 1.000, rồi dao động quanh 0.](hinh/t55-rope.svg)

## Liên hệ với ngữ cảnh dài

Với d = 128, cặp chậm nhất quay một vòng sau khoảng 54.000 token. Nếu mô hình chỉ được huấn luyện trên văn bản ngắn, nó chưa từng thấy các góc ứng với khoảng cách rất xa. Nhiều cách kéo dài ngữ cảnh hiện nay hoạt động bằng cách co các góc này lại, để vị trí mới vẫn rơi vào vùng góc mô hình đã quen. Đây là một phần lý do ngữ cảnh dài ở T26 cần cả thay đổi kiến trúc lẫn huấn luyện thêm trên văn bản dài.

### Bài T55-E1 · Quay một vectơ

Query của một cặp là q = (1; 0), θ = 0,5 radian. Tính q sau khi quay ở vị trí m = 3.

<details>
<summary>Lời giải T55-E1</summary>

Góc quay 3 × 0,5 = 1,5 radian. q sau khi quay = (cos 1,5; sin 1,5) ≈ (0,071; 0,997). Độ dài vectơ vẫn là 1. Phép quay chỉ đổi hướng, không đổi độ lớn, nên không làm méo thông tin trong query.

</details>

### Bài T55-E2 · Chỉ khoảng cách mới quan trọng

Cho q = k = (1; 0), θ = 0,5. Tính điểm attention khi query ở vị trí 3 và key ở vị trí 1, rồi khi query ở vị trí 10 và key ở vị trí 8. So sánh hai kết quả.

<details>
<summary>Lời giải T55-E2</summary>

Sau khi quay, tích vô hướng của hai vectơ đơn vị bằng cos của hiệu hai góc. Trường hợp 1: cos(3 × 0,5 − 1 × 0,5) = cos 1 ≈ 0,540. Trường hợp 2: cos(10 × 0,5 − 8 × 0,5) = cos 1 ≈ 0,540. Hai kết quả bằng nhau vì khoảng cách đều là 2. Đây là tính chất vị trí tương đối của RoPE.

</details>

### Bài T55-E3 · Bước sóng nhanh nhất và chậm nhất

Với d = 128 và cơ số 10.000, tính θ của cặp nhanh nhất (i = 0) và chậm nhất (i = 63), rồi tính số token để mỗi cặp quay đủ một vòng 2π.

<details>
<summary>Lời giải T55-E3</summary>

Cặp nhanh nhất: θ₀ = 10.000⁰ = 1, quay một vòng sau 2π ≈ 6,3 token. Cặp chậm nhất: θ₆₃ = 10.000^(−126/128) ≈ 1,15 × 10⁻⁴, quay một vòng sau 2π / θ₆₃ ≈ 54.400 token. Cặp nhanh phân biệt từng token liền kề, cặp chậm cho biết hai token cách nhau vài nghìn hay vài chục nghìn token.

</details>
