Phần này đi từ các mô hình nhỏ ở những chương trước tới cách ChatGPT, Claude và các agent được xây. Viên gạch đầu tiên là một nơ-ron nhân tạo: nhân mỗi đầu vào với một trọng số, cộng lại, thêm độ lệch rồi cho qua một hàm kích hoạt. Bài này tính tay vài nơ-ron, cho thấy một nơ-ron không giải được bài XOR, và ghép hai lớp để giải nó. [Perceptron, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Perceptron)

## Tổng có trọng số và hàm kích hoạt

Một nơ-ron có hai đầu vào tính z = w₁x₁ + w₂x₂ + b, rồi trả về f(z). Với hàm bậc thang, f(z) = 1 nếu z ≥ 0, ngược lại bằng 0. Đặt w₁ = w₂ = 1 và b = −1,5, ta được cổng AND. Với (0, 0), z = −1,5 nên ra 0. Với (0, 1) hay (1, 0), z = −0,5 nên ra 0. Chỉ (1, 1) cho z = 0,5 và ra 1.

Hàm bậc thang nhảy đột ngột, nên không lấy đạo hàm để học bằng gradient descent như ở T02 được. Mạng hiện đại dùng các hàm trơn hơn. Hàm sigmoid σ(z) = 1 / (1 + e^(−z)) cho giá trị từ 0 đến 1, với σ(0) = 0,5 và σ(2) ≈ 0,881. Hàm ReLU(z) = max(0, z) giữ nguyên số dương và đổi số âm thành 0. ReLU rất rẻ để tính và là lựa chọn phổ biến trong các mạng sâu. [Hàm kích hoạt, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Activation_function)

![Đồ thị ba hàm kích hoạt trên đoạn z từ −3 đến 3. Hàm bậc thang nhảy từ 0 lên 1 tại z = 0. Sigmoid tăng trơn qua 0,5 tại z = 0. ReLU bằng 0 khi z âm rồi tăng thẳng.](hinh/t12-ham-kich-hoat.svg)

## Bài XOR và mạng hai lớp

XOR cho 1 khi đúng một trong hai đầu vào bằng 1: (0, 1) và (1, 0) ra 1, còn (0, 0) và (1, 1) ra 0. Một nơ-ron bậc thang chia mặt phẳng bằng một đường thẳng w₁x₁ + w₂x₂ + b = 0. Không đường thẳng nào tách được hai điểm (0, 1), (1, 0) khỏi hai điểm (0, 0), (1, 1), vì đoạn nối mỗi cặp cắt nhau ở chính giữa hình vuông. Năm 1969, Minsky và Papert dùng giới hạn này để chỉ ra điểm yếu của perceptron một lớp.

Thêm một lớp ẩn thì giải được. Nơ-ron h₁ là cổng OR, với trọng số 1, 1 và độ lệch −0,5. Nơ-ron h₂ là cổng AND như trên. Nơ-ron ra tính h₁ − h₂ − 0,5 rồi cho qua hàm bậc thang. Với (0, 0): h₁ = 0, h₂ = 0, z = −0,5, ra 0. Với (0, 1): h₁ = 1, h₂ = 0, z = 0,5, ra 1. Với (1, 1): h₁ = 1, h₂ = 1, z = −0,5, ra 0. Lớp ẩn đổi bài toán sang một hệ tọa độ mới (h₁, h₂), nơi một đường thẳng đủ để tách. Mạng sâu lặp lại ý này qua nhiều lớp.

### Bài T12-E1 · Cổng OR

Kiểm bảng chân trị của nơ-ron h₁ với trọng số 1, 1 và độ lệch −0,5 cho cả bốn đầu vào.

<details>
<summary>Lời giải T12-E1</summary>

(0, 0): z = −0,5, ra 0. (0, 1) và (1, 0): z = 0,5, ra 1. (1, 1): z = 1,5, ra 1. Đúng là cổng OR: ra 1 khi có ít nhất một đầu vào bằng 1.

</details>

### Bài T12-E2 · Nơ-ron sigmoid và ReLU

Một nơ-ron có x = (2; 1), w = (0,5; −1) và b = 0,5. Tính z, rồi tính đầu ra nếu dùng sigmoid và nếu dùng ReLU.

<details>
<summary>Lời giải T12-E2</summary>

z = 0,5 × 2 + (−1) × 1 + 0,5 = 0,5. Sigmoid cho σ(0,5) = 1 / (1 + e^(−0,5)) ≈ 1 / 1,607 ≈ 0,622. ReLU cho max(0; 0,5) = 0,5. Nếu đổi b thành −1 thì z = −1, sigmoid cho khoảng 0,269 còn ReLU cho 0.

</details>

### Bài T12-E3 · Kiểm mạng XOR

Tính đầu ra của mạng hai lớp ở trên với đầu vào (1, 0). Vì sao ta không chỉ cần một nơ-ron với hàm sigmoid thay cho hàm bậc thang?

<details>
<summary>Lời giải T12-E3</summary>

h₁ = OR(1, 0) = 1, h₂ = AND(1, 0) = 0, z = 1 − 0 − 0,5 = 0,5, ra 1. Đúng với XOR. Sigmoid chỉ làm mềm chỗ nhảy, còn ranh giới σ(z) = 0,5 vẫn là đường thẳng z = 0. Vì vậy một nơ-ron sigmoid vẫn không tách được XOR. Cần thêm lớp ẩn, tức là thêm một phép đổi tọa độ.

</details>
