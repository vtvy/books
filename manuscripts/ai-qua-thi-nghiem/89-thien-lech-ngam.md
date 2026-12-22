T31 cho thấy mạng nơ-ron nhiều tham số hơn dữ liệu vẫn tổng quát tốt, dù chúng có thể học thuộc cả nhãn ngẫu nhiên. Khi có vô số bộ trọng số khớp hoàn toàn dữ liệu huấn luyện, chính thuật toán huấn luyện quyết định ta nhận được bộ nào. Thiên hướng ấy, không do ai viết vào hàm mất mát, gọi là thiên lệch ngầm. Chương này tính nó bằng tay trong hai trường hợp đã được chứng minh, rồi xem vì sao với mạng sâu nó vẫn là câu hỏi mở. [Bài báo The Implicit Bias of Gradient Descent on Separable Data](https://arxiv.org/abs/1710.10345)

## Lời giải có chuẩn nhỏ nhất

Xét hồi quy tuyến tính khi số ẩn nhiều hơn số phương trình, chẳng hạn một phương trình x₁ + 2x₂ = 4. Mọi điểm trên đường thẳng ấy đều khớp dữ liệu, sai số bằng 0. Gradient descent trên hàm mất mát ½(x₁ + 2x₂ − 4)² có gradient bằng (x₁ + 2x₂ − 4) × (1; 2), luôn song song với (1; 2). Bắt đầu từ gốc tọa độ, mọi bước đều đi theo hướng ấy, nên điểm cuối có dạng c × (1; 2), và từ c + 4c = 4 ta được c = 0,8, tức điểm (0,8; 1,6). Đây chính là điểm gần gốc nhất trên đường thẳng, lời giải có chuẩn nhỏ nhất. Không ai thêm điều chuẩn hóa nào; gradient descent tự chọn nó. Nhưng lựa chọn phụ thuộc điểm xuất phát: bắt đầu từ (3; 0), nó dừng ở (3,2; 0,4). Đó là một lý do khởi tạo nhỏ, như ở T69, quan trọng đến thế.

![Gradient descent trên phương trình x₁ + 2x₂ = 4: bắt đầu từ gốc tọa độ, nó tới (0,8; 1,6), lời giải có chuẩn nhỏ nhất khoảng 1,79; bắt đầu từ (3; 0), nó tới (3,2; 0,4), chuẩn khoảng 3,22.](hinh/t89-thien-lech-ngam.svg)

## Lề lớn nhất, và giới hạn của chuẩn

Với phân loại, Soudry và cộng sự năm 2017 chứng minh: hồi quy logistic không điều chuẩn trên dữ liệu tách được bằng đường thẳng, huấn luyện bằng gradient descent, có hướng của trọng số hội tụ về lời giải lề lớn nhất, đúng là máy vector hỗ trợ lề cứng. Sự hội tụ ấy rất chậm, chỉ theo logarit của số bước. Điều này giúp giải thích vì sao huấn luyện tiếp sau khi lỗi trên tập huấn luyện đã bằng 0 vẫn có ích, kể cả khi mất mát trên tập kiểm định tăng. Với mạng sâu hơn, câu chuyện khó hơn. Năm 2017, Gunasekar và cộng sự phỏng đoán rằng với phân rã ma trận, gradient descent tìm lời giải có chuẩn hạt nhân nhỏ nhất. Năm 2020, Razin và Cohen chứng minh có những bài toán tự nhiên mà thiên lệch ngầm đẩy mọi chuẩn ra vô cùng, nên nó không giải thích được bằng chuẩn, và đề xuất hiểu nó như xu hướng tìm hạng thấp. Mô tả đầy đủ thiên lệch ngầm của mạng sâu, và nó giải thích tổng quát hóa ở T31 tới đâu, vẫn là câu hỏi mở. [Bài báo của Razin và Cohen](https://arxiv.org/abs/2005.06398)

```mermaid
%% alt: Thiên lệch ngầm của gradient descent. Khi có vô số lời giải khớp dữ liệu, thuật toán tự chọn một. Với hồi quy tuyến tính bắt đầu từ gốc, nó chọn lời giải có chuẩn nhỏ nhất. Với phân loại logistic trên dữ liệu tách được, hướng trọng số tiến chậm về lời giải lề lớn nhất. Với phân rã ma trận, không chuẩn nào giải thích được, và xu hướng tìm hạng thấp là một cách hiểu; với mạng sâu, câu hỏi vẫn mở.
flowchart TD
  M[Vô số lời giải khớp dữ liệu] --> L[Hồi quy tuyến tính từ gốc:<br>chuẩn nhỏ nhất]
  M --> C[Logistic, dữ liệu tách được:<br>lề lớn nhất, hội tụ theo logarit]
  M --> F[Phân rã ma trận:<br>không chuẩn nào giải thích được]
  F ==> R[Hiểu như xu hướng tìm hạng thấp]
  R ==> O[Mạng sâu: thiên lệch ngầm vẫn là câu hỏi mở]
```

### Bài T89-E1 · Chuẩn nhỏ nhất

Với phương trình x₁ + 2x₂ = 4, chứng tỏ gradient descent bắt đầu từ (0; 0) chỉ đi theo hướng (1; 2), rồi tìm điểm dừng. Tính chuẩn của nó và so với chuẩn của một lời giải khác là (4; 0).

<details>
<summary>Lời giải T89-E1</summary>

Gradient là (x₁ + 2x₂ − 4) × (1; 2). Từ (0; 0), mỗi bước cộng thêm một bội số của (1; 2), nên điểm luôn có dạng c × (1; 2). Khớp phương trình: c + 2 × 2c = 5c = 4, c = 0,8, điểm (0,8; 1,6). Chuẩn: √(0,64 + 2,56) = √3,2 ≈ 1,79. Lời giải (4; 0) có chuẩn 4, lớn hơn. Mọi điểm khác trên đường thẳng đều xa gốc hơn (0,8; 1,6).

</details>

### Bài T89-E2 · Phụ thuộc điểm xuất phát

Bắt đầu từ (3; 0), gradient descent vẫn chỉ cộng thêm bội số của (1; 2). Tìm điểm dừng và chuẩn của nó. Từ đó, vì sao khởi tạo trọng số nhỏ có thể giúp mô hình tổng quát tốt hơn?

<details>
<summary>Lời giải T89-E2</summary>

Điểm có dạng (3; 0) + c × (1; 2) = (3 + c; 2c). Khớp: 3 + c + 4c = 4, c = 0,2, điểm (3,2; 0,4). Chuẩn √(10,24 + 0,16) = √10,4 ≈ 3,22. Gradient descent đến điểm gần điểm xuất phát nhất trên đường thẳng lời giải, không phải điểm gần gốc nhất. Khởi tạo gần 0 thì lời giải cũng có chuẩn nhỏ, gần với lời giải đơn giản nhất; khởi tạo lớn mang theo cả những thành phần ngẫu nhiên không liên quan đến dữ liệu.

</details>

### Bài T89-E3 · Hội tụ theo logarit

Trên dữ liệu tách được, khoảng cách giữa hướng trọng số và hướng lề lớn nhất giảm khoảng như 1/ln t sau t bước. Tính 1/ln t với t = 10³, 10⁶ và 10¹². Muốn khoảng cách giảm một nửa thì số bước phải tăng thế nào?

<details>
<summary>Lời giải T89-E3</summary>

ln 10³ ≈ 6,91, nên 1/ln t ≈ 0,145. ln 10⁶ ≈ 13,8, nên ≈ 0,072. ln 10¹² ≈ 27,6, nên ≈ 0,036. Muốn khoảng cách giảm một nửa, ln t phải gấp đôi, tức t phải bình phương: từ một nghìn lên một triệu bước, từ một triệu lên một nghìn tỉ bước. Vì thế trong thực tế mô hình không bao giờ tới hẳn lề lớn nhất, chỉ đi dần về phía nó, và việc dừng ở đâu cũng là một lựa chọn.

</details>
