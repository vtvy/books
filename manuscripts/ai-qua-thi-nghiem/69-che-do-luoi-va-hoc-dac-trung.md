T31 hỏi vì sao mạng nơ-ron lớn vẫn khái quát được. Một hướng lý thuyết là xét mạng rộng vô hạn, nơi toán học trở nên dễ hơn nhiều. Hướng này cho ra những định lý đẹp, nhưng cũng cho thấy chính giới hạn của nó: mạng rộng vô hạn theo cách đó không học được đặc trưng, trong khi mạng thật thì có. [Bài báo Neural Tangent Kernel](https://arxiv.org/abs/1806.07572)

## Nhân tiếp tuyến thần kinh

Jacot và cộng sự năm 2018 chứng minh rằng khi độ rộng tiến tới vô hạn, quá trình huấn luyện bằng gradient descent được mô tả bằng một hàm nhân cố định, gọi là nhân tiếp tuyến thần kinh, tiếng Anh là Neural Tangent Kernel hay NTK. Lee và cộng sự năm 2019 diễn đạt cùng ý theo cách dễ hình dung hơn: mạng rất rộng tiến hóa như một mô hình tuyến tính, lấy từ khai triển Taylor bậc một quanh trọng số ban đầu, f(w) ≈ f(w₀) + ∇f(w₀) · (w − w₀). Lý do là trọng số gần như không đổi trong lúc huấn luyện. Họ đo được mức thay đổi tương đối của trọng số đầu vào và đầu ra giảm theo 1/√n, còn của trọng số các lớp giữa giảm theo 1/n, với n là độ rộng. Khi mạng là tuyến tính theo trọng số, bài toán trở thành lồi và giải được bằng các công cụ quen thuộc. [Bài báo Wide Neural Networks of Any Depth Evolve as Linear Models](https://arxiv.org/abs/1902.06720)

![Hai đường mức thay đổi tương đối của trọng số theo độ rộng n từ 10 tới 100.000 trên thang log. Trọng số đầu vào và đầu ra giảm theo 1/√n. Trọng số lớp giữa giảm theo 1/n, nhanh hơn.](hinh/t69-che-do-luoi.svg)

## Mạng thật học đặc trưng

Chizat và cộng sự năm 2019 gọi đây là huấn luyện lười và cho thấy nó đến từ một lựa chọn về cách co giãn trọng số, không phải từ bản chất mạng nơ-ron. Khi ép các mạng tích chập sâu dùng trong thị giác máy tính vào chế độ lười, chúng làm kém hơn hẳn. Vậy chế độ lười khó là lý do mạng nơ-ron thành công. [Bài báo On Lazy Training in Differentiable Programming](https://arxiv.org/abs/1812.07956) Yang và Hu năm 2020 chứng minh rằng cả cách tham số hóa chuẩn lẫn cách tham số hóa NTK đều không có giới hạn rộng vô hạn nào học được đặc trưng, trong khi học đặc trưng chính là điều làm nên tiền huấn luyện ở T17. Họ đề xuất một cách tham số hóa khác, gọi là μP, giữ được việc học đặc trưng khi mạng rộng ra. [Bài báo Feature Learning in Infinite-Width Neural Networks](https://arxiv.org/abs/2011.14522)

μP có một hệ quả thực tế. Vì hành vi của mạng ổn định khi độ rộng thay đổi, các siêu tham số tốt nhất như tốc độ học cũng giữ nguyên. Năm 2022, Yang và cộng sự chỉnh siêu tham số trên một mô hình 40 triệu tham số rồi chuyển sang mô hình GPT-3 6,7 tỷ tham số, vượt kết quả đã công bố, với chi phí chỉnh chỉ bằng 7% chi phí tiền huấn luyện. Dù vậy, một lý thuyết đầy đủ cho việc học đặc trưng ở mạng có độ rộng hữu hạn vẫn chưa có. [Bài báo Tensor Programs V](https://arxiv.org/abs/2203.03466)

```mermaid
%% alt: Hai cách cho mạng rộng ra. Với tham số hóa chuẩn hoặc NTK, trọng số gần như đứng yên, mạng hoạt động như mô hình tuyến tính và không học đặc trưng. Với tham số hóa μP, đặc trưng vẫn thay đổi khi mạng rộng ra, mạng học được đặc trưng và siêu tham số chuyển được từ mô hình nhỏ sang mô hình lớn.
flowchart TD
  W[Cho mạng rộng ra] --> N[Tham số hóa chuẩn hoặc NTK]
  W --> U[Tham số hóa μP]
  N --> L[Trọng số gần như đứng yên:<br>mạng như mô hình tuyến tính]
  L --> X[Không học đặc trưng]
  U ==> F[Đặc trưng vẫn thay đổi khi rộng ra]
  F ==> T[Siêu tham số chuyển được<br>từ mô hình nhỏ sang lớn]
```

### Bài T69-E1 · Khai triển bậc một

Lấy f(w) = w² và w₀ = 3. Viết khai triển bậc một f(w) ≈ f(w₀) + f′(w₀)(w − w₀). Tính giá trị đúng và giá trị xấp xỉ tại w = 3,1 và w = 4. Điều đó giải thích gì về chế độ lười?

<details>
<summary>Lời giải T69-E1</summary>

f(3) = 9, f′(3) = 6, nên f(w) ≈ 9 + 6(w − 3). Tại w = 3,1: đúng 9,61, xấp xỉ 9,6, sai 0,01. Tại w = 4: đúng 16, xấp xỉ 15, sai 1. Khi trọng số chỉ nhích một chút, xấp xỉ tuyến tính gần như hoàn hảo. Mạng rất rộng ở chế độ lười chính là trường hợp trọng số chỉ nhích một chút, nên nó hoạt động như một mô hình tuyến tính.

</details>

### Bài T69-E2 · Rộng hơn trăm lần

Mạng rộng từ n = 100 lên n = 10.000. Tính 1/√n và 1/n ở hai độ rộng. Mức thay đổi tương đối của trọng số đầu vào và của trọng số lớp giữa giảm bao nhiêu lần?

<details>
<summary>Lời giải T69-E2</summary>

1/√100 = 0,1 và 1/√10.000 = 0,01: giảm 10 lần. 1/100 = 0,01 và 1/10.000 = 0,0001: giảm 100 lần. Rộng hơn trăm lần, trọng số lớp giữa gần như đứng yên. Mỗi nơ-ron chỉ đổi một chút, nên đặc trưng mà các lớp giữa tạo ra gần như giữ nguyên như lúc khởi tạo.

</details>

### Bài T69-E3 · Chỉnh siêu tham số rẻ

Mô hình đích lớn gấp bao nhiêu lần mô hình dùng để chỉnh, 6,7 tỷ so với 40 triệu tham số? Nếu thay vào đó thử 20 bộ siêu tham số trực tiếp trên mô hình lớn, mỗi lần tốn một lần tiền huấn luyện, chi phí gấp bao nhiêu lần cách μTransfer? Liên hệ với T17.

<details>
<summary>Lời giải T69-E3</summary>

6.700 / 40 ≈ 168 lần. Thử trực tiếp: 20 lần chi phí tiền huấn luyện. μTransfer: 0,07 lần. Tỷ số 20 / 0,07 ≈ 286. Như luật co giãn ở T17, ý tưởng chung là đo trên mô hình nhỏ rồi dự đoán cho mô hình lớn. μP cho một lý do lý thuyết để làm điều đó với siêu tham số, nhưng chỉ khi mạng được tham số hóa đúng cách.

</details>
