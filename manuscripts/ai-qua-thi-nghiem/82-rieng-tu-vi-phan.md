T41 lọc thông tin cá nhân và bỏ văn bản trùng trước khi huấn luyện, còn T79 cho thấy mô hình nhớ được một phần dữ liệu của nó. Nhưng lọc không bao giờ sạch hết. Riêng tư vi phân cho một lời hứa toán học: kết quả gần như không đổi dù có hay không có dữ liệu của bất kỳ ai. Chương này tính lời hứa ấy bằng tay, rồi xem cái giá khi áp nó cho cả một mô hình ngôn ngữ. Bản tổng kết năm 2026 của Google Research nêu thế hệ học liên kết mới với bảo đảm ẩn danh kiểm chứng được, dùng cho bàn phím Gboard. [Bài báo Deep Learning with Differential Privacy](https://arxiv.org/abs/1607.00133)

## Lời hứa và nhiễu

Một cơ chế ngẫu nhiên M đạt riêng tư vi phân (ε, δ) nếu với mọi cặp tập dữ liệu D và D′ khác nhau đúng một mẫu, và mọi tập kết quả S, P(M(D) ∈ S) ≤ e^ε × P(M(D′) ∈ S) + δ. ε càng nhỏ thì hai thế giới, có bạn và không có bạn, càng khó phân biệt; δ là xác suất nhỏ mà lời hứa được phép hỏng. Ví dụ đơn giản nhất là đếm: thêm hay bớt một người làm số đếm đổi tối đa 1. Cộng vào số đếm một nhiễu Laplace có thang 1/ε thì đạt ε, với δ = 0. Để huấn luyện mạng nơ-ron, Abadi và cộng sự năm 2016 đề xuất DP-SGD: ở mỗi bước, cắt gradient của từng mẫu về một chuẩn tối đa C, cộng nhiễu Gauss, rồi dùng một bộ kế toán để cộng dồn mất mát riêng tư qua mọi bước. Trên MNIST, họ đạt độ chính xác kiểm tra 90%, 95% và 97% với ε bằng 0,5, 2 và 8, δ = 10⁻⁵; trên CIFAR-10, 73% với ε = 8.

![Hai phân phối Laplace với ε = 1, một quanh số đếm 100 của tập D, một quanh 101 của tập D′ có thêm một người. Hai đường gần trùng nhau, và tại mọi điểm tỉ số của chúng nằm giữa 1/e và e.](hinh/t82-rieng-tu-vi-phan.svg)

## Mô hình ngôn ngữ riêng tư

VaultGemma, công bố tháng 10 năm 2025, là mô hình 1 tỉ tham số huấn luyện từ đầu bằng DP-SGD, trên cùng hỗn hợp dữ liệu với Gemma 2. Bảo đảm của nó là ε ≤ 2,0 và δ ≤ 1,1 × 10⁻¹⁰, với đơn vị riêng tư là một chuỗi 1.024 token; huấn luyện qua 100.000 bước, cỡ lô kỳ vọng 517.989 chuỗi, hệ số nhiễu khoảng 0,61. Nhóm tác giả thử trích xuất khoảng 1 triệu mẫu huấn luyện bằng tiền tố 50 token: mọi bản Gemma không riêng tư đều có ghi nhớ phát hiện được, còn VaultGemma thì không phát hiện được ghi nhớ nào. Cái giá là chất lượng: điểm ARC-C của VaultGemma là 26,45, so với 38,31 của Gemma 3 1B, và nhìn chung ngang mô hình không riêng tư cỡ tương tự của khoảng năm năm trước, như GPT-2 1,5B. Thu hẹp khoảng cách chất lượng ấy, và bảo vệ một người khi dữ liệu của họ rải trên nhiều chuỗi, vẫn là câu hỏi mở. [Bài báo VaultGemma](https://arxiv.org/abs/2510.15001)

```mermaid
%% alt: Huấn luyện riêng tư vi phân. Mỗi bước, gradient của từng mẫu bị cắt về một chuẩn tối đa, rồi cộng nhiễu Gauss, và bộ kế toán cộng dồn mất mát riêng tư thành một cặp ε, δ. Kết quả là ghi nhớ không phát hiện được, nhưng chất lượng giảm, như VaultGemma ngang mô hình không riêng tư của khoảng năm năm trước.
flowchart TD
  G[Gradient của từng mẫu] --> C[Cắt về chuẩn tối đa C]
  C --> N[Cộng nhiễu Gauss]
  N --> A[Bộ kế toán cộng dồn qua mọi bước:<br>ε, δ]
  A ==> R[Không phát hiện được ghi nhớ]
  A --> Q[Cái giá: chất lượng ngang mô hình<br>không riêng tư khoảng năm năm trước]
```

### Bài T82-E1 · Nhiễu Laplace

Số đếm thật của tập D là 100, của tập D′ có thêm một người là 101. Với ε = 1, nhiễu Laplace có thang b = 1, mật độ (1/2b) × e^(−|x − μ|/b). Tính tỉ số mật độ của D so với D′ tại x = 100 và tại x = 103. Độ lệch chuẩn của nhiễu Laplace là √2 × b; tính nó với ε = 1 và với ε = 0,1.

<details>
<summary>Lời giải T82-E1</summary>

Tỉ số là e^(−|x − 100| + |x − 101|). Tại x = 100: e^(0 + 1) = e ≈ 2,72. Tại x = 103: e^(−3 + 2) = e^(−1) ≈ 0,37. Vì |x − 101| − |x − 100| luôn nằm giữa −1 và 1, tỉ số luôn nằm giữa 1/e và e, đúng lời hứa ε = 1. Độ lệch chuẩn với ε = 1 là √2 ≈ 1,41, nhỏ so với 100. Với ε = 0,1, thang b = 10 và độ lệch chuẩn ≈ 14,1: riêng tư mạnh hơn gấp mười lần nghĩa là nhiễu lớn hơn gấp mười lần.

</details>

### Bài T82-E2 · Cộng dồn mất mát riêng tư

Theo phép cộng dồn đơn giản, chạy k cơ chế, mỗi cơ chế đạt ε, thì cả quá trình đạt k × ε. Trả lời 10 truy vấn, mỗi truy vấn ε = 0,2, thì tổng ε là bao nhiêu? Ở MNIST, đi từ ε = 2 lên ε = 8, hệ số e^ε trong lời hứa tăng bao nhiêu lần, và tỉ lệ lỗi giảm từ bao nhiêu xuống bao nhiêu?

<details>
<summary>Lời giải T82-E2</summary>

10 × 0,2 = 2. Hệ số e^8 / e^2 = e^6 ≈ 403 lần: lời hứa yếu đi rất nhiều. Tỉ lệ lỗi chỉ giảm từ 5% xuống 3%. Đó là đánh đổi chính của riêng tư vi phân. Cộng dồn đơn giản rất bi quan; huấn luyện qua hàng chục nghìn bước mà ε vẫn nhỏ là nhờ bộ kế toán chặt hơn và nhờ mỗi bước chỉ lấy mẫu một phần nhỏ dữ liệu.

</details>

### Bài T82-E3 · Một người, nhiều chuỗi

VaultGemma bảo đảm ε ≤ 2 cho mỗi chuỗi. Theo tính chất riêng tư theo nhóm, nếu dữ liệu của một người nằm trong 5 chuỗi, ε cho người đó lên đến khoảng 5 × 2 = 10. Tính e^2 và e^10. ARC-C của VaultGemma đạt bao nhiêu phần trăm điểm của Gemma 3 1B?

<details>
<summary>Lời giải T82-E3</summary>

e^2 ≈ 7,39, còn e^10 ≈ 22.026: với người có dữ liệu trong 5 chuỗi, lời hứa yếu đi rất nhiều, và δ cũng tăng theo. Vì thế đơn vị riêng tư là chuỗi, tài liệu hay người dùng là một lựa chọn quan trọng. ARC-C: 26,45 / 38,31 ≈ 69%, tức mất khoảng 11,9 điểm. Riêng tư thật sự có giá, và cái giá ấy đo được.

</details>
