T50 phá khóa mô hình ngôn ngữ bằng câu chữ. Với mô hình nhìn ảnh, còn dễ hơn: một lớp nhiễu nhỏ đến mức mắt người không thấy cũng đủ làm mô hình trả lời sai với độ tin rất cao. Szegedy và cộng sự phát hiện hiện tượng này năm 2013; Goodfellow và cộng sự giải thích nó năm 2014 bằng một lập luận đơn giản đến bất ngờ. Chương này tính lập luận ấy bằng tay, rồi xem vì sao hơn mười năm sau, vấn đề vẫn chưa được giải. [Bài báo Explaining and Harnessing Adversarial Examples](https://arxiv.org/abs/1412.6572)

## Vì sao nhiễu nhỏ là đủ

Xét một mô hình tuyến tính với điểm số w · x. Thêm vào đầu vào một nhiễu η có mỗi thành phần không quá ε, điểm số đổi thêm w · η. Chọn η = ε × sign(w), tức mỗi chiều đẩy đúng về phía làm điểm số tăng, thì điểm số đổi ε × ‖w‖₁, khoảng ε × m × n nếu trọng số có độ lớn trung bình m và đầu vào có n chiều. Mỗi chiều chỉ đổi một chút, nhưng n chiều cộng lại thành lớn. Goodfellow và cộng sự lập luận rằng mạng nơ-ron hỏng vì chúng quá tuyến tính, không phải vì quá phi tuyến. Từ đó ra phương pháp dấu gradient nhanh, FGSM: x + ε × sign(∇ₓJ), với J là hàm mất mát. Với ε = 0,007, một ảnh gấu trúc mà GoogLeNet nhận đúng với độ tin 57,7% bị nhận thành vượn với độ tin 99,3%. Trên MNIST với ε = 0,25, một bộ phân loại softmax nông sai 99,9% với độ tin trung bình 79,3%, và một mạng maxout sai 89,4% với độ tin trung bình 97,6%.

![Minh họa: với mô hình tuyến tính, nhiễu ε = 0,007 làm điểm số đổi khoảng 0,55 với ảnh MNIST 784 chiều, nhưng khoảng 105 với ảnh 150.528 chiều, vượt xa biên 5 đủ để đổi lớp.](hinh/t83-vi-du-doi-khang.svg)

## Huấn luyện đối kháng và giới hạn của nó

Cách phòng thủ chính là huấn luyện đối kháng: ở mỗi bước, tạo ví dụ đối kháng cho mẫu hiện tại rồi huấn luyện trên chính nó. Phép thử chuẩn là CIFAR-10 với nhiễu mỗi điểm ảnh không quá 8/255, đo bằng bộ tấn công AutoAttack. Năm 2024, Bartoldson và cộng sự lập quy luật co giãn đầu tiên cho huấn luyện đối kháng và đạt kỷ lục 73,71% độ chính xác dưới tấn công, trong khi độ chính xác trên ảnh sạch là 93,68%. Nhưng quy luật co giãn của họ dự báo độ bền tăng chậm rồi chững lại quanh 90%, nên mở rộng quy mô không đưa đến độ bền hoàn hảo. Họ cho người thử trên chính các ảnh đã lừa được mô hình, và ước tính độ chính xác của người cũng chững lại gần 90%: một phần ảnh đối kháng giới hạn theo ℓ∞ thực ra đã không còn mang nhãn ban đầu. Vì sao mô hình học sâu dễ bị tấn công đến thế, và đo độ bền thế nào cho đúng, vẫn là câu hỏi mở. [Bài báo Adversarial Robustness Limits](https://arxiv.org/abs/2404.09349)

```mermaid
%% alt: Ví dụ đối kháng. Với mô hình gần tuyến tính, nhiễu nhỏ ở mỗi chiều cộng lại thành thay đổi lớn ở điểm số, nên dấu gradient nhanh làm mô hình sai với độ tin cao. Huấn luyện đối kháng cải thiện độ bền, nhưng trên CIFAR-10 độ bền dự báo chững lại quanh 90%, và người cũng chững lại gần đó vì một phần ảnh tấn công đã đổi nhãn thật.
flowchart TD
  X[Ảnh đúng] --> F[Thêm ε × dấu gradient]
  F ==> W[Điểm số đổi ε × ‖w‖₁:<br>sai với độ tin cao]
  W --> A[Huấn luyện đối kháng]
  A --> R[CIFAR-10: 73,71% dưới tấn công,<br>93,68% trên ảnh sạch]
  R ==> P[Dự báo chững lại quanh 90%,<br>người cũng gần 90%]
```

### Bài T83-E1 · Cộng lại theo số chiều

Một mô hình tuyến tính có trọng số với độ lớn trung bình 0,1. Biên giữa hai lớp là 5 đơn vị điểm số. Với nhiễu FGSM, điểm số đổi khoảng ε × 0,1 × n. Tính độ đổi với ảnh MNIST n = 784 khi ε = 0,25, và với ảnh 224 × 224 × 3 khi ε = 0,007. Trường hợp nào đổi được lớp?

<details>
<summary>Lời giải T83-E1</summary>

MNIST: 0,25 × 0,1 × 784 = 19,6, gần gấp bốn lần biên 5, nên đổi được lớp. Ảnh 224 × 224 × 3 có n = 150.528 chiều: 0,007 × 0,1 × 150.528 ≈ 105, gấp khoảng 21 lần biên. Nhiễu ε = 0,007 nhỏ hơn bước nhỏ nhất của ảnh 8 bit, 1/255 ≈ 0,0039, chưa đến hai lần, nên mắt người không thấy, nhưng vì có hơn 150 nghìn chiều nên điểm số đổi rất lớn. Đó là lý do ảnh càng lớn càng dễ bị tấn công.

</details>

### Bài T83-E2 · FGSM bằng tay

Mô hình logistic có w = (3; −2), b = 0, đầu vào x = (0,5; 0,4). Tính z = w · x và xác suất σ(z). Kẻ tấn công muốn hạ z, nên dùng η = −ε × sign(w). Với ε = 0,2, tính z mới và σ mới. ε nhỏ nhất để đổi lớp, tức để z xuống dưới 0, là bao nhiêu?

<details>
<summary>Lời giải T83-E2</summary>

z = 3 × 0,5 − 2 × 0,4 = 0,7, σ(0,7) ≈ 0,668: lớp 1. η = −0,2 × (1; −1) = (−0,2; 0,2), nên x mới = (0,3; 0,6) và z mới = 0,9 − 1,2 = −0,3, σ(−0,3) ≈ 0,426: lớp 0. Mỗi đơn vị ε làm z giảm ‖w‖₁ = 3 + 2 = 5, nên ε nhỏ nhất là 0,7 / 5 = 0,14. Ở đây chỉ có 2 chiều nên cần ε khá lớn; với hàng trăm nghìn chiều, ε cần thiết nhỏ đi tương ứng.

</details>

### Bài T83-E3 · Khoảng cách còn lại

Trên CIFAR-10, kỷ lục độ chính xác dưới tấn công là 73,71% so với 93,68% trên ảnh sạch. Khoảng cách là bao nhiêu điểm? Quy luật co giãn dự báo độ bền chững lại quanh 90%. Nhiễu 8/255 bằng bao nhiêu phần trăm thang độ sáng? Vì sao người cũng chỉ đạt gần 90% trên các ảnh đã lừa được mô hình?

<details>
<summary>Lời giải T83-E3</summary>

93,68 − 73,71 = 19,97, khoảng 20 điểm. 8/255 ≈ 0,031, tức khoảng 3,1% thang độ sáng, hay ±8 mức trên 256 mức của ảnh 8 bit. Với ảnh CIFAR-10 chỉ 32 × 32 điểm ảnh, nhiễu cỡ ấy đôi khi đủ để làm ảnh thật sự giống một lớp khác, nên người cũng nhận sai. Vậy giới hạn 90% một phần nằm ở chính cách đo: phép thử ℓ∞ với 8/255 có lúc đòi mô hình giữ một nhãn mà ảnh đã không còn mang.

</details>
