T54 nói về việc làm mô hình quên dữ liệu đã học. Nhưng trước hết, một mô hình nhớ được bao nhiêu? Morris và cộng sự đo con số này bằng cách cho mô hình học thuộc dữ liệu hoàn toàn ngẫu nhiên, nơi không có quy luật nào để tổng quát hóa. Bài được đề cử danh dự trong giải bài báo xuất sắc ICML 2026. Bài này tính tay dung lượng ấy và điều xảy ra khi dữ liệu vượt quá nó. [Bài báo How much do language models memorize?](https://arxiv.org/abs/2505.24832)

## 3,6 bit mỗi tham số

Nhóm tác giả tách thông tin mà mô hình chứa về một tập dữ liệu làm hai phần: ghi nhớ ngoài ý muốn, về chính những mẫu cụ thể, và tổng quát hóa, về quy luật sinh ra dữ liệu. Với dữ liệu ngẫu nhiên đều, không có quy luật, nên mọi thứ mô hình học được đều là ghi nhớ. Mỗi chuỗi gồm 64 token lấy ngẫu nhiên từ bộ từ vựng 2.048 token, nên chứa 64 × log₂ 2.048 = 64 × 11 = 704 bit. Họ huấn luyện các mô hình kiểu GPT từ 100 nghìn đến 20 triệu tham số trên số chuỗi tăng dần. Số bit ghi nhớ tăng theo dữ liệu rồi chững lại ở một mức tỷ lệ với số tham số, khoảng 3,5 đến 3,6 bit mỗi tham số. Huấn luyện ở độ chính xác bfloat16 cho 3,51 bit; tăng gấp đôi số bit lên float32 chỉ nâng lên 3,83 bit. Vì gradient descent không chắc tìm được nghiệm tốt nhất, đây là cận dưới của dung lượng.

![Minh họa số bit ghi nhớ theo số chuỗi ngẫu nhiên cho ba mô hình 1, 4 và 8 triệu tham số: tăng cùng một đường rồi chững lại ở 3,6, 14,4 và 28,8 triệu bit.](hinh/t79-dung-luong-nho.svg)

## Khi dữ liệu vượt dung lượng

Với văn bản thật, mô hình vừa nhớ vừa tổng quát hóa. Nhóm tác giả thấy mô hình ghi nhớ cho tới khi đầy dung lượng; sau đó hiện tượng grokking của T31 bắt đầu, ghi nhớ ngoài ý muốn giảm dần và mô hình chuyển sang tổng quát hóa. Hiện tượng giảm kép của T31 xảy ra đúng lúc kích thước dữ liệu bắt đầu vượt dung lượng mô hình. Họ cũng rút ra quy luật co giãn cho bài toán đoán xem một mẫu có nằm trong dữ liệu huấn luyện không: dữ liệu càng lớn so với dung lượng, việc đoán ấy càng khó, và tiến về mức đoán mò khi dữ liệu tăng mãi. Theo quy luật ấy, phần lớn mô hình ngôn ngữ hiện nay học trên quá nhiều dữ liệu để đoán đáng tin cho một mẫu trung bình. Nhưng không phải mẫu nào cũng như nhau: những tài liệu chứa nhiều từ hiếm thường bị nhớ nhiều nhất.

```mermaid
%% alt: Dung lượng ghi nhớ. Với dữ liệu ngẫu nhiên, mô hình chỉ có thể ghi nhớ, và chững lại ở khoảng 3,6 bit mỗi tham số. Với văn bản thật, mô hình ghi nhớ tới khi đầy dung lượng; khi dữ liệu vượt dung lượng, giảm kép xảy ra, ghi nhớ ngoài ý muốn giảm và mô hình chuyển sang tổng quát hóa.
flowchart TD
  D[Dữ liệu huấn luyện] --> R[Chuỗi ngẫu nhiên:<br>chỉ có thể ghi nhớ]
  D --> T[Văn bản thật:<br>vừa nhớ vừa tổng quát hóa]
  R ==> C[Chững lại ở khoảng 3,6 bit mỗi tham số]
  T --> F[Ghi nhớ tới khi đầy dung lượng]
  F ==> G[Dữ liệu vượt dung lượng:<br>giảm kép, chuyển sang tổng quát hóa]
```

### Bài T79-E1 · Nhớ được bao nhiêu chuỗi

Một mô hình 8 triệu tham số nhớ 3,6 bit mỗi tham số. Dung lượng là bao nhiêu bit? Mỗi chuỗi ngẫu nhiên chứa 704 bit. Mô hình nhớ trọn được khoảng bao nhiêu chuỗi? Với mô hình 1 triệu tham số thì sao?

<details>
<summary>Lời giải T79-E1</summary>

8.000.000 × 3,6 = 28.800.000 bit, tức 28,8 triệu bit, khoảng 3,6 megabyte. Số chuỗi: 28.800.000 / 704 ≈ 40.900 chuỗi. Với 1 triệu tham số: 3,6 triệu bit, khoảng 3.600.000 / 704 ≈ 5.100 chuỗi. Dung lượng tỷ lệ thuận với số tham số, nên gấp 8 lần tham số thì nhớ gấp 8 lần.

</details>

### Bài T79-E2 · Độ chính xác của số

Một tham số lưu ở bfloat16 chiếm 16 bit, ở float32 chiếm 32 bit. Mỗi trường hợp, mô hình dùng được bao nhiêu phần trăm số bit lưu trữ để ghi nhớ? Gấp đôi số bit làm dung lượng tăng bao nhiêu phần trăm?

<details>
<summary>Lời giải T79-E2</summary>

bfloat16: 3,51 / 16 ≈ 22%. float32: 3,83 / 32 ≈ 12%. Gấp đôi số bit chỉ tăng dung lượng (3,83 − 3,51) / 3,51 ≈ 9%. Phần lớn số bit của mỗi tham số không mang thông tin có thể ghi nhớ, điều hợp với việc lượng tử hóa ở T25 giảm được số bit mà mô hình mất ít.

</details>

### Bài T79-E3 · Một mô hình lớn

Một mô hình 8 tỷ tham số học trên 15 nghìn tỷ token. Giả sử mỗi token văn bản mang trung bình khoảng 1 bit thông tin không đoán trước được. Dung lượng ghi nhớ của mô hình là bao nhiêu bit? Lượng thông tin trong dữ liệu lớn gấp bao nhiêu lần? Điều đó nói gì về việc đoán một mẫu có nằm trong dữ liệu huấn luyện không?

<details>
<summary>Lời giải T79-E3</summary>

Dung lượng: 8 × 10^9 × 3,6 ≈ 2,9 × 10^10 bit. Dữ liệu: 15 × 10^12 × 1 = 1,5 × 10^13 bit, lớn gấp khoảng 520 lần. Mô hình không thể nhớ hết, nên phải tổng quát hóa, và theo quy luật co giãn của bài báo, khó đoán đáng tin xem một mẫu trung bình có nằm trong dữ liệu huấn luyện không. Con số 1 bit mỗi token chỉ là giả định để tính; nhưng kết luận không đổi trừ khi giả định sai hàng trăm lần. Mẫu chứa nhiều từ hiếm thì khác: chúng thường bị nhớ nhiều hơn hẳn mức trung bình.

</details>
