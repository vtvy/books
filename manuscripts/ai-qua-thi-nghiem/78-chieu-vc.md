T31 hỏi vì sao mạng nơ-ron khổng lồ vẫn tổng quát được, nhưng chưa nói lý thuyết học cổ điển trả lời câu hỏi “khi nào học được” ra sao. Bài này tính tay khái niệm trung tâm của lý thuyết ấy, chiều VC, rồi đi tới một kết quả năm 2026 giải xong một câu hỏi mở từ cuối thập niên 1990 cho hàm có giá trị thực. Kết quả này là một trong các bài xuất sắc nhất NeurIPS 2026. [Thông báo giải bài báo xuất sắc nhất NeurIPS 2026](https://blog.neurips.cc/2026/12/08/neurips-2026-best-paper-awards/)

## Đếm số cách gán nhãn

Một họ mô hình phân loại tách được, hay “phá vỡ”, một tập n điểm nếu với mọi cách gán nhãn 0 và 1 cho n điểm ấy, đều có một mô hình trong họ gán đúng như vậy. Có tất cả 2^n cách gán nhãn. Chiều VC, đặt theo tên Vapnik và Chervonenkis, là số điểm lớn nhất mà họ tách được. Họ ngưỡng trên trục số, gán 1 cho mọi x ≥ t, có chiều VC bằng 1. Họ đoạn thẳng, gán 1 cho các điểm nằm trong một đoạn, có chiều VC bằng 2. Bổ đề Sauer nói nếu chiều VC bằng d, thì trên n điểm, họ chỉ thực hiện được nhiều nhất C(n, 0) + C(n, 1) + … + C(n, d) cách gán nhãn, tức cỡ n^d, tăng đa thức thay vì 2^n. Từ đó có định lý cơ bản của học PAC cho bài toán hai nhãn: chiều VC hữu hạn tương đương với việc sai số trên tập huấn luyện hội tụ đều về sai số thật, và tương đương với việc học được. Bỏ qua hằng số và thừa số log, khoảng cách giữa hai sai số ấy cỡ căn bậc hai của d chia n.

![Đồ thị thang log theo n từ 1 đến 12: 2^n cách gán nhãn so với n(n + 1)/2 + 1 cách mà họ đoạn thẳng thực hiện được. Hai đường bằng nhau tới n = 2 rồi tách xa; với n = 10 là 1.024 so với 56.](hinh/t78-chieu-vc.svg)

## Hàm có giá trị thực và thang γ

Hồi quy hay dự đoán xác suất cho ra số thực, nên đếm cách gán nhãn 0 và 1 là không đủ. Thay vào đó, người ta đòi tách với một khoảng đệm γ: với mỗi điểm có một mức tham chiếu, và với mọi cách chọn “trên” hay “dưới”, có một hàm trong họ vượt mức ấy ít nhất γ hoặc thấp hơn ít nhất γ. Số điểm lớn nhất tách được như vậy là chiều fat-shattering ở thang γ. Từ năm 1999, người ta biết các khái niệm này gắn với nhau nhưng chưa biết chính xác ở thang nào. Aiyer và cộng sự năm 2026 chứng minh, với họ hàm bị chặn: hội tụ đều ở thang γ, học được ở thang γ/2, và chiều fat-shattering hữu hạn ở mọi thang lớn hơn γ là ba điều tương đương. Kết quả này bác bỏ một giả thuyết rằng khoảng cách gấp đôi giữa các thang là không tránh được. Nhưng với mạng nơ-ron, chiều VC lớn ít nhất cỡ số tham số, nên khi số tham số vượt số ví dụ như ở T31, các cận cổ điển không còn nói được gì. Vì sao mạng sâu vẫn tổng quát được vẫn là câu hỏi mở. [Bài báo Scale-Sensitive Shattering](https://arxiv.org/abs/2605.13684)

```mermaid
%% alt: Lý thuyết học cổ điển. Với bài toán hai nhãn, chiều VC hữu hạn tương đương hội tụ đều và tương đương học được. Với hàm giá trị thực, chiều fat-shattering ở thang γ đóng vai trò ấy, và kết quả năm 2026 chỉ ra chính xác các thang. Nhưng với mạng sâu, chiều VC lớn cỡ số tham số, nên các cận không giải thích được vì sao mạng tổng quát tốt.
flowchart TD
  B[Bài toán hai nhãn] --> V[Chiều VC hữu hạn]
  V ==> U[Hội tụ đều và học được]
  R[Hàm giá trị thực] --> F[Chiều fat-shattering ở thang γ]
  F ==> U2[Năm 2026: thang γ, γ/2 và trên γ tương đương]
  U --> D[Mạng sâu: chiều VC cỡ số tham số,<br>cận không còn nói được gì]
```

### Bài T78-E1 · Tách được bao nhiêu điểm

Chứng tỏ họ ngưỡng tách được 1 điểm nhưng không tách được 2 điểm. Chứng tỏ họ đoạn thẳng tách được 2 điểm nhưng không tách được 3 điểm.

<details>
<summary>Lời giải T78-E1</summary>

Ngưỡng: với một điểm x, chọn t ≤ x để được nhãn 1, t > x để được nhãn 0. Với hai điểm x₁ < x₂, cách gán (1, 0) là không thể, vì nếu x₁ ≥ t thì x₂ > x₁ ≥ t cũng nhận nhãn 1. Vậy chiều VC bằng 1. Đoạn thẳng: với x₁ < x₂, bốn cách (0, 0), (1, 0), (0, 1), (1, 1) đều làm được bằng một đoạn rỗng, một đoạn chỉ chứa x₁, chỉ chứa x₂, hoặc chứa cả hai. Với ba điểm x₁ < x₂ < x₃, cách gán (1, 0, 1) là không thể, vì đoạn nào chứa x₁ và x₃ cũng chứa x₂. Vậy chiều VC bằng 2.

</details>

### Bài T78-E2 · Bổ đề Sauer

Với họ đoạn thẳng, d = 2. Tính C(n, 0) + C(n, 1) + C(n, 2) với n = 3, 10 và 100, rồi so với 2^n. Kiểm tra rằng tổng này bằng n(n + 1)/2 + 1.

<details>
<summary>Lời giải T78-E2</summary>

Tổng bằng 1 + n + n(n − 1)/2 = n(n + 1)/2 + 1. Với n = 3: 7 so với 8; thiếu đúng cách (1, 0, 1). Với n = 10: 56 so với 1.024. Với n = 100: 5.051 so với 2^100 ≈ 1,27 × 10^30. Vì số cách tăng đa thức, chỉ một phần rất nhỏ các cách gán nhãn có thể khớp ngẫu nhiên với dữ liệu, nên khớp tốt trên tập huấn luyện mới có ý nghĩa.

</details>

### Bài T78-E3 · Khi cận không còn nói được gì

Dùng ước lượng thô: khoảng cách giữa sai số huấn luyện và sai số thật cỡ √(d/n). Tính với d = 1.000 và n = 100.000. Tính với d = 1 triệu và n = 50.000. Vì sao kết quả thứ hai không nói được gì? Nối với T31.

<details>
<summary>Lời giải T78-E3</summary>

√(1.000/100.000) = √0,01 = 0,1: sai số thật cao hơn sai số huấn luyện nhiều nhất khoảng 10 điểm phần trăm, một lời hứa có ích. √(1.000.000/50.000) = √20 ≈ 4,5: lớn hơn 1, trong khi sai số chỉ nằm từ 0 đến 1, nên cận đúng nhưng vô dụng. T31 cho thấy mạng có nhiều tham số hơn số ví dụ vẫn tổng quát tốt trên dữ liệu thật, dù cùng mạng ấy học thuộc được cả nhãn ngẫu nhiên. Vì cận chỉ dựa vào họ mô hình chứ không vào dữ liệu hay cách huấn luyện, nó không phân biệt được hai trường hợp, nên lời giải thích phải tìm ở nơi khác.

</details>
