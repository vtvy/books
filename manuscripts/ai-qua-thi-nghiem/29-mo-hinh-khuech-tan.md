Các công cụ tạo ảnh từ chữ và nhiều công cụ tạo video dựa trên mô hình khuếch tán. Ý tưởng nghe ngược đời: dạy mô hình gỡ nhiễu, rồi bắt đầu từ nhiễu thuần và gỡ dần cho tới khi thành ảnh. Bài này tính tay quá trình thêm nhiễu của DDPM, cách mô hình khôi phục ảnh khi đoán đúng nhiễu, và cách chữ điều khiển ảnh. [Bài báo DDPM](https://arxiv.org/abs/2006.11239)

## Thêm nhiễu theo lịch

Mỗi điểm ảnh được đưa về khoảng −1 đến 1. Quá trình thuận thêm một chút nhiễu Gauss ở mỗi bước, với phương sai β_t tăng tuyến tính từ 0,0001 lên 0,02 qua T = 1.000 bước, như trong bài báo DDPM của Ho và cộng sự năm 2020. Gọi ᾱ_t là tích các (1 − β_s) từ bước 1 tới bước t. Có thể nhảy thẳng tới bước t: x_t = √ᾱ_t × x₀ + √(1 − ᾱ_t) × ε, với ε là nhiễu chuẩn.

Tính theo lịch trên, ᾱ ≈ 0,897 ở bước 100, khoảng 0,5 ở bước 259, khoảng 0,079 ở bước 500 và chỉ còn 0,00004 ở bước 1.000. Ở bước cuối, ảnh gần như là nhiễu thuần. Ở bước 259, phần tín hiệu và phần nhiễu bằng nhau, mỗi phần nhân với √0,5 ≈ 0,707.

![Hai đường theo bước t từ 0 đến 1.000. Tín hiệu √ᾱ giảm từ 1 về gần 0. Nhiễu √(1 − ᾱ) tăng từ 0 lên gần 1. Hai đường cắt nhau ở t ≈ 259.](hinh/t29-khuech-tan.svg)

## Gỡ nhiễu và điều khiển bằng chữ

Mô hình được huấn luyện để nhìn x_t và bước t, rồi đoán nhiễu ε đã thêm vào. Loss là bình phương sai khác giữa nhiễu thật và nhiễu đoán. Nếu đoán đúng nhiễu, có thể suy ngược ra ảnh gốc: x₀ = (x_t − √(1 − ᾱ_t) × ε) / √ᾱ_t. Khi tạo ảnh, mô hình đi ngược từ nhiễu thuần, mỗi bước bớt một phần nhiễu. DDPM gốc cần 1.000 bước, nên chậm. Các phương pháp sau giảm xuống vài chục bước hoặc ít hơn.

Để chữ điều khiển ảnh, mô hình nhận thêm vectơ của câu mô tả, thường từ một bộ mã hóa chữ giống CLIP ở T28. Kỹ thuật hướng dẫn không cần bộ phân loại chạy mô hình hai lần, một lần có câu mô tả và một lần không, rồi đẩy kết quả xa khỏi bản không có câu mô tả: ε̂ = ε_không + w × (ε_có − ε_không), với w > 1. w lớn thì ảnh bám câu mô tả hơn nhưng kém đa dạng và có thể kém tự nhiên. [Bài báo hướng dẫn không cần bộ phân loại](https://arxiv.org/abs/2207.12598)

```mermaid
%% alt: Tạo ảnh bằng mô hình khuếch tán. Câu mô tả đi qua bộ mã hóa chữ thành vectơ. Bắt đầu từ nhiễu thuần ở bước 1.000, mô hình đoán nhiễu hai lần, có và không có câu mô tả, kết hợp bằng hệ số hướng dẫn w, bớt một phần nhiễu, rồi lặp lại cho tới bước 0 thì được ảnh.
flowchart TD
  P[Câu mô tả] --> E[Bộ mã hóa chữ]
  N([Nhiễu thuần, bước 1.000]) --> G[Đoán nhiễu có và<br>không có câu mô tả]
  E --> G
  G --> W[Kết hợp với hệ số w]
  W ==> R[Bớt một phần nhiễu]
  R -->|chưa tới bước 0| G
  R --> I([Ảnh, bước 0])
```

### Bài T29-E1 · Một điểm ảnh ở bước 259

Một điểm ảnh có x₀ = 0,8. Ở bước có ᾱ = 0,5, nhiễu rút ra là ε = −1,2. Tính x_t. Nếu mô hình đoán đúng ε, khôi phục x₀.

<details>
<summary>Lời giải T29-E1</summary>

x_t = 0,707 × 0,8 + 0,707 × (−1,2) ≈ 0,566 − 0,849 = −0,283. Khôi phục: (−0,283 − 0,707 × (−1,2)) / 0,707 = (−0,283 + 0,849) / 0,707 ≈ 0,8. Phép suy ngược chính xác khi đoán đúng nhiễu. Cái khó là đoán nhiễu khi chỉ thấy x_t.

</details>

### Bài T29-E2 · Đoán sai nhiễu

Ở cùng bước, mô hình đoán ε̂ = −1,0 thay vì −1,2. x₀ khôi phục bằng bao nhiêu? Ở bước 900, với ᾱ ≈ 0,0003, sai số đoán nhiễu như vậy gây hậu quả gì?

<details>
<summary>Lời giải T29-E2</summary>

x₀ ≈ (−0,283 + 0,707) / 0,707 ≈ 0,6, lệch 0,2. Sai số trong x₀ bằng sai số nhiễu nhân với √(1 − ᾱ) / √ᾱ. Ở ᾱ = 0,5 hệ số này là 1. Ở ᾱ = 0,0003 hệ số này khoảng 58, nên sai 0,2 ở nhiễu thành sai khoảng 11,5 ở x₀. Vì vậy ở các bước rất nhiễu, mô hình không đoán ngay ảnh gốc mà chỉ gỡ một chút mỗi bước.

</details>

### Bài T29-E3 · Hướng dẫn mạnh

Ở một điểm, ε_không = 0,2 và ε_có = 0,5. Tính ε̂ với w = 1, 3 và 7. Giải thích vì sao w quá lớn có hại.

<details>
<summary>Lời giải T29-E3</summary>

w = 1: 0,2 + 0,3 = 0,5, đúng bằng bản có câu mô tả. w = 3: 0,2 + 0,9 = 1,1. w = 7: 0,2 + 2,1 = 2,3. Hướng dẫn phóng đại khác biệt do câu mô tả tạo ra. w vừa phải làm ảnh bám câu hơn. w quá lớn đẩy giá trị ra ngoài vùng mô hình từng thấy khi huấn luyện, nên ảnh bị gắt màu, thiếu chi tiết hoặc lặp một kiểu.

</details>
