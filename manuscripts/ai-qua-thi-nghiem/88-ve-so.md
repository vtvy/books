T24 và T25 làm mô hình rẻ hơn bằng chuyên gia và lượng tử hóa. Một cách khác là tỉa: bỏ bớt trọng số. Sau khi huấn luyện, có thể bỏ hơn 90% trọng số mà không mất độ chính xác, nhưng nếu huấn luyện mạng thưa ấy từ đầu thì thường học kém hơn. Năm 2018, Frankle và Carbin đưa ra một lời giải thích bất ngờ: trong mạng lớn có sẵn những mạng con trúng giải. Chương này tính bằng tay cách tìm chúng, rồi xem ý ấy đi tới đâu với mô hình ngôn ngữ. [Bài báo The Lottery Ticket Hypothesis](https://arxiv.org/abs/1803.03635)

## Tìm vé thắng

Giả thuyết vé số nói: một mạng dày đặc, khởi tạo ngẫu nhiên, chứa những mạng con mà nếu huấn luyện riêng sẽ đạt độ chính xác ngang mạng gốc trong số bước tương tự. Cách tìm: khởi tạo mạng, huấn luyện, bỏ p% trọng số có độ lớn nhỏ nhất, rồi đặt các trọng số còn lại về đúng giá trị khởi tạo ban đầu. Lặp lại nhiều vòng thì tìm được vé nhỏ hơn so với tỉa một lần. Trên mạng Lenet với MNIST, tỉa 20% mỗi vòng: mạng con còn 51,3% trọng số học nhanh hơn và đạt độ chính xác cao hơn mạng gốc; mạng con 21,1% học nhanh nhất; nhỏ hơn nữa thì học chậm lại, và ở 3,6% thì lùi về mức của mạng gốc. Nhìn chung, vé thắng chỉ bằng 10% đến 20% kích thước các mạng kết nối đầy đủ và mạng tích chập họ thử trên MNIST và CIFAR-10. Điều quan trọng là khởi tạo: nếu giữ đúng cấu trúc mạng con nhưng khởi tạo lại ngẫu nhiên, nó không còn theo kịp mạng gốc.

![Tỉ lệ trọng số còn lại khi mỗi vòng tỉa 20%: 51,3% sau 3 vòng, 21,1% sau 7 vòng, 3,6% sau 15 vòng; mạng con 21,1% học nhanh nhất, còn mạng con 3,6% lùi về mức của mạng gốc.](hinh/t88-ve-so.svg)

## Ở quy mô lớn

Với mạng lớn hơn, cách trên không còn đủ. Năm 2019, Frankle và cộng sự thấy rằng với ResNet-50 và Inception-v3 trên ImageNet, phải đặt trọng số về giá trị ở một bước sớm trong quá trình huấn luyện thay vì lúc khởi tạo, và mạng con chỉ đạt đủ độ chính xác khi kết quả huấn luyện đã ổn định trước nhiễu của SGD. Với mô hình ngôn ngữ, SparseGPT năm 2023 tỉa một lần, không cần huấn luyện lại: OPT-175B và BLOOM-176B bỏ được ít nhất 50% trọng số mà gần như không mất độ chính xác, và đạt 60% thưa mà độ bối rối tăng không đáng kể, tức hơn 100 tỉ trọng số có thể bỏ qua khi chạy; mỗi lần tỉa mất dưới 4,5 giờ. Nhưng thưa không theo khuôn khó tăng tốc trên phần cứng thông thường, nên trong thực tế người ta hay dùng khuôn 2:4, giữ 2 trong mỗi 4 trọng số. Vì sao những mạng con như thế tồn tại, và có tìm được chúng rẻ trước khi huấn luyện không, vẫn là câu hỏi mở. [Bài báo SparseGPT](https://arxiv.org/abs/2301.00774)

```mermaid
%% alt: Giả thuyết vé số. Huấn luyện mạng dày, tỉa trọng số nhỏ, đặt phần còn lại về giá trị khởi tạo, lặp nhiều vòng thì tìm được mạng con thắng cuộc chỉ bằng 10% đến 20% kích thước; khởi tạo lại ngẫu nhiên thì mất. Ở quy mô lớn phải đặt về một bước sớm của huấn luyện, và mô hình ngôn ngữ có thể tỉa một lần 50% đến 60% trọng số. Vì sao vé thắng tồn tại vẫn còn mở.
flowchart TD
  D[Mạng dày khởi tạo ngẫu nhiên] --> T[Huấn luyện, tỉa 20% trọng số nhỏ nhất]
  T --> R[Đặt phần còn lại về giá trị khởi tạo]
  R --> T
  R ==> W[Vé thắng: 10% đến 20% kích thước,<br>khởi tạo lại ngẫu nhiên thì mất]
  W --> L[Quy mô lớn: đặt về một bước sớm;<br>SparseGPT tỉa một lần 50% đến 60%]
  L ==> O[Vì sao vé thắng tồn tại vẫn còn mở]
```

### Bài T88-E1 · Tỉa nhiều vòng

Mỗi vòng bỏ 20% số trọng số còn lại. Tính tỉ lệ còn lại sau 3, 7 và 15 vòng, rồi đối chiếu với 51,3%, 21,1% và 3,6% của bài báo. Cần ít nhất bao nhiêu vòng để còn dưới 10%?

<details>
<summary>Lời giải T88-E1</summary>

Sau n vòng còn 0,8ⁿ. 0,8³ = 0,512, tức 51,2%; 0,8⁷ ≈ 0,210, tức 21,0%; 0,8¹⁵ ≈ 0,035, tức 3,5%. Các con số trong bài báo lệch một chút vì lớp ra, chỉ có khoảng 1.000 trên 266.000 trọng số của Lenet, được tỉa với tốc độ bằng một nửa phần còn lại. 0,8¹⁰ ≈ 0,107 còn trên 10%, 0,8¹¹ ≈ 0,086 dưới 10%, nên cần 11 vòng.

</details>

### Bài T88-E2 · Cái giá của việc tìm vé

Mỗi vòng tỉa lặp phải huấn luyện mạng đến hết. Để đến mạng con 21,1% sau 7 vòng, tổng chi phí huấn luyện gấp bao nhiêu lần một lần huấn luyện? Mạng con ấy rẻ hơn mạng gốc khoảng bao nhiêu lần khi chạy, nếu chi phí tỉ lệ với số trọng số? Vì sao đây chưa phải cách tiết kiệm khi huấn luyện?

<details>
<summary>Lời giải T88-E2</summary>

7 vòng nghĩa là 7 lần huấn luyện, cộng một lần huấn luyện cuối cho vé thắng, khoảng 8 lần chi phí. Khi chạy, mạng con chỉ còn 21,1% trọng số, rẻ hơn khoảng 1 / 0,211 ≈ 4,7 lần nếu phần cứng tận dụng được sự thưa. Nhưng để tìm vé phải huấn luyện mạng lớn nhiều lần, nên giả thuyết này giải thích được điều gì xảy ra chứ chưa cho cách huấn luyện rẻ hơn; tìm vé thắng trước khi huấn luyện vẫn là câu hỏi mở.

</details>

### Bài T88-E3 · Tỉa một mô hình 175 tỉ tham số

Một mô hình 175 tỉ tham số được tỉa đến 60% thưa. Có bao nhiêu trọng số bị bỏ, bao nhiêu còn lại? Nếu mỗi trọng số lưu bằng 2 byte và bỏ qua chi phí ghi vị trí, mô hình nhẹ đi từ bao nhiêu xuống bao nhiêu? Với khuôn 2:4, tỉ lệ thưa là bao nhiêu?

<details>
<summary>Lời giải T88-E3</summary>

Bị bỏ: 175 × 0,6 = 105 tỉ, đúng là hơn 100 tỉ như bài báo nói. Còn lại 70 tỉ. Dung lượng từ 175 × 2 = 350 GB xuống 70 × 2 = 140 GB. Thực tế phải lưu thêm vị trí của các trọng số còn lại, nên tiết kiệm ít hơn. Khuôn 2:4 giữ 2 trong 4 trọng số, tức thưa 50%, thấp hơn 60% nhưng đều đặn nên phần cứng tăng tốc được.

</details>
