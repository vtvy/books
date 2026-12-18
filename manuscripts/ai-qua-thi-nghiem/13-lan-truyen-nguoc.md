Ở T02, ta xuống dốc trên một hàm hai tham số và tự viết đạo hàm. Một mạng thật có hàng triệu đến hàng nghìn tỷ trọng số, nên cần một cách tính mọi đạo hàm cùng lúc. Cách đó là lan truyền ngược: đi xuôi để tính giá trị, rồi đi ngược để nhân các đạo hàm theo quy tắc dây chuyền. Bài này làm tay một vòng trên mạng hai trọng số, rồi xem điều gì xảy ra khi tốc độ học quá lớn hoặc gradient quá nhỏ. [Lan truyền ngược, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Backpropagation)

## Một vòng xuôi và ngược

Mạng có đầu vào x, tính z = w₁x, h = ReLU(z), rồi dự đoán ŷ = w₂h. Loss là L = (ŷ − y)² / 2. Lấy x = 2, y = 2, w₁ = 0,5 và w₂ = 1,5. Đi xuôi: z = 1, h = 1, ŷ = 1,5, L = (1,5 − 2)² / 2 = 0,125.

Đi ngược, mỗi bước nhân thêm một đạo hàm cục bộ. ∂L/∂ŷ = ŷ − y = −0,5. Vì ŷ = w₂h nên ∂L/∂w₂ = −0,5 × h = −0,5 và ∂L/∂h = −0,5 × w₂ = −0,75. ReLU có đạo hàm 1 khi z > 0, nên ∂L/∂z = −0,75. Cuối cùng ∂L/∂w₁ = −0,75 × x = −1,5. Mỗi đạo hàm dùng lại kết quả của bước sau nó, nên cả mạng chỉ cần một lượt ngược. Đó là lý do lan truyền ngược nhanh, và vì sao bài báo năm 1986 của Rumelhart, Hinton và Williams làm phương pháp này phổ biến.

![Sơ đồ năm ô từ x đến loss. Mũi tên xanh đi xuôi với các giá trị z = 1, h = 1, ŷ = 1,5, L = 0,125. Mũi tên cam đi ngược với các gradient −0,5, −0,75 và −0,75. Gradient của hai trọng số là −1,5 và −0,5.](hinh/t13-lan-truyen-nguoc.svg)

## Cập nhật và hai cái bẫy

Với tốc độ học 0,1, mỗi trọng số trừ đi 0,1 lần gradient của nó: w₁ = 0,5 + 0,15 = 0,65 và w₂ = 1,5 + 0,05 = 1,55. Đi xuôi lại: h = 1,3, ŷ = 2,015, L ≈ 0,0001. Chỉ một bước mà loss giảm hơn một nghìn lần.

Cái bẫy thứ nhất là tốc độ học quá lớn, như ở T02. Cái bẫy thứ hai là gradient biến mất. Đạo hàm của sigmoid lớn nhất chỉ bằng 0,25. Qua mười lớp sigmoid, gradient có thể bị nhân với 0,25 mười lần, tức nhỏ hơn một phần triệu, nên các lớp đầu gần như không học. ReLU, kết nối tắt (residual) và cách khởi tạo trọng số cẩn thận giúp mạng sâu tránh được điều này. Kết nối tắt xuất hiện ở mọi khối transformer trong T16.

### Bài T13-E1 · Nơ-ron chết

Đổi w₁ thành −0,5, giữ các số khác. Tính ŷ, L và ∂L/∂w₁. Trọng số w₁ có học được không?

<details>
<summary>Lời giải T13-E1</summary>

z = −1, nên h = ReLU(−1) = 0 và ŷ = 0. L = (0 − 2)² / 2 = 2. Đạo hàm của ReLU khi z < 0 bằng 0, nên ∂L/∂z = 0 và ∂L/∂w₁ = 0. Dù loss lớn, w₁ không được cập nhật. Đây là hiện tượng “nơ-ron chết” của ReLU. Với mọi đầu vào làm z âm, nơ-ron không truyền gradient về.

</details>

### Bài T13-E2 · Tốc độ học 0,5

Làm lại bước cập nhật từ w₁ = 0,5 và w₂ = 1,5 với tốc độ học 0,5. Loss mới là bao nhiêu?

<details>
<summary>Lời giải T13-E2</summary>

w₁ = 0,5 + 0,5 × 1,5 = 1,25 và w₂ = 1,5 + 0,5 × 0,5 = 1,75. Đi xuôi: h = 2,5, ŷ = 4,375, L = (2,375)² / 2 ≈ 2,82. Loss tăng từ 0,125 lên 2,82, vì bước quá dài nên vượt qua đáy. Gradient chỉ cho hướng, còn độ dài bước phải chọn riêng.

</details>

### Bài T13-E3 · Gradient biến mất

Đạo hàm lớn nhất của sigmoid là 0,25. Qua 10 lớp sigmoid, gradient bị nhân tối đa với bao nhiêu? Với 20 lớp thì sao?

<details>
<summary>Lời giải T13-E3</summary>

0,25¹⁰ ≈ 9,5 × 10⁻⁷, nhỏ hơn một phần triệu. 0,25²⁰ ≈ 9,1 × 10⁻¹³. Đây là giới hạn trên, vì trọng số cũng nhân vào, nhưng nó cho thấy vì sao mạng sâu dùng sigmoid ở mọi lớp rất khó huấn luyện.

</details>
