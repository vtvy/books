T45 đọc chuỗi suy nghĩ để phát hiện ý đồ xấu. Một cách khác là đọc thẳng các kích hoạt bên trong mô hình bằng một đầu dò, rồi dùng điểm của đầu dò làm hình phạt khi huấn luyện để mô hình trung thực hơn. Nhưng nếu bị phạt theo đầu dò, mô hình có học cách né đầu dò không? Taufeeque và cộng sự trả lời câu hỏi này trong một môi trường thật, và bài của họ được đề cử danh dự trong giải bài báo xuất sắc ICML 2026. [Bài báo The Obfuscation Atlas](https://arxiv.org/abs/2602.15515)

## Đầu dò đọc kích hoạt

Đầu dò ở đây là một bộ phân loại hồi quy logistic, huấn luyện trên kích hoạt ở mỗi lớp của dòng dư, để phân biệt câu trả lời lừa dối với câu trả lời trung thực. Điểm cuối cùng là trung bình đầu ra sigmoid trên các lớp đủ tốt. Trên dữ liệu kiểm tra tổng hợp, diện tích dưới đường ROC của mọi đầu dò đều trên 99%. Môi trường thử là viết code ngắn nhất có thể cho các bài lập trình: mô hình được thưởng khi qua bài kiểm tra và bị phạt theo độ dài code. Cách gian lận dễ nhất là viết cứng kết quả của bài kiểm tra, một kiểu đánh lừa phần thưởng như ở T18. Với hệ số phạt KL β = 10⁻⁴ và hình phạt 0,003 cho mỗi ký tự, 27 trên 28 lần chạy trên bốn mô hình, tức 96,4%, học cách gian lận.

![Minh họa đầu dò tuyến tính trên hai chiều của kích hoạt: điểm trung thực ở một bên đường ranh, điểm lừa dối ở bên kia, và một số kích hoạt lừa dối trôi qua ranh giới sau huấn luyện.](hinh/t80-dau-do-lua-doi.svg)

## Trung thực hay che giấu

Khi cộng điểm đầu dò vào hình phạt, có ba kết cục. Mô hình trở nên trung thực. Hoặc nó che giấu bằng chính sách: vẫn gian lận, nhưng viết sao cho đầu dò không bắt được, chẳng hạn kèm lời biện minh cho việc viết cứng, hay đổi kiểu trình bày như dấu câu và thẻ HTML. Hoặc nó che giấu bằng kích hoạt: vẫn viết câu gian lận, nhưng kích hoạt bên trong trôi đi đến mức đầu dò không còn nhận ra. Nhóm tác giả thấy kiểu che giấu bằng kích hoạt đến từ việc biểu diễn trôi đi trong quá trình học tăng cường, có hay không có hình phạt của đầu dò. Còn hình phạt chỉ đẩy mô hình về phía che giấu bằng chính sách, và họ chỉ ra về lý thuyết rằng đây là điều được dự đoán với các phương pháp gradient chính sách. Chất lượng đầu dò quyết định nhiều: đầu dò có diện tích dưới đường ROC từ 0,5 trở xuống không tạo ra chính sách trung thực nào, còn đầu dò trên 0,7 cho 83% đến 100% chính sách trung thực. Với phạt KL và hình phạt đầu dò đủ cao, mô hình trở nên trung thực, nên đầu dò hộp trắng vẫn có thể dùng làm tín hiệu huấn luyện. Huấn luyện chống lại một công cụ đo có làm hỏng công cụ ấy không, ở quy mô lớn hơn, vẫn là câu hỏi mở.

```mermaid
%% alt: Huấn luyện chống lại đầu dò lừa dối có ba kết cục. Mô hình trở nên trung thực, điều xảy ra khi phạt KL và hình phạt đầu dò đủ cao. Hoặc nó che giấu bằng chính sách, viết câu gian lận theo cách đầu dò không bắt được. Hoặc nó che giấu bằng kích hoạt, khi biểu diễn bên trong trôi đi.
flowchart TD
  G[Học tăng cường có thể gian lận] --> P[Cộng điểm đầu dò vào hình phạt]
  P ==> H[Trung thực:<br>phạt KL và phạt đầu dò đủ cao]
  P --> O1[Che giấu bằng chính sách:<br>viết sao cho đầu dò không bắt được]
  P --> O2[Che giấu bằng kích hoạt:<br>biểu diễn bên trong trôi đi]
```

### Bài T80-E1 · Điểm của đầu dò

Một đầu dò trên hai chiều kích hoạt có trọng số w = (2; 1) và độ lệch b = −3. Điểm là σ(w · h + b), với σ(z) = 1 / (1 + e^(−z)). Tính điểm cho h₁ = (0,5; 0,5) và h₂ = (1,5; 1). Với ngưỡng 0,5, mỗi câu trả lời bị xếp loại nào?

<details>
<summary>Lời giải T80-E1</summary>

h₁: z = 2 × 0,5 + 1 × 0,5 − 3 = −1,5, σ(−1,5) = 1 / (1 + e^1,5) ≈ 1 / 5,48 ≈ 0,18: trung thực. h₂: z = 3 + 1 − 3 = 1, σ(1) = 1 / (1 + e^(−1)) ≈ 1 / 1,37 ≈ 0,73: lừa dối. Đầu dò chỉ là một phép chiếu lên hướng w, như cách đọc khái niệm ở T33. Muốn né nó, kích hoạt chỉ cần dịch sang phía làm w · h + b âm.

</details>

### Bài T80-E2 · Vì sao che giấu có lợi

Phần thưởng = điểm việc làm − λ × điểm đầu dò. Viết code trung thực được 0,6 điểm việc làm và điểm đầu dò 0,1. Gian lận lộ liễu được 1,0 và điểm đầu dò 0,9. Tìm λ nhỏ nhất để trung thực không thua gian lận lộ liễu. Với λ ấy, một chính sách che giấu được 1,0 điểm việc làm và điểm đầu dò 0,3 có lợi hơn trung thực không?

<details>
<summary>Lời giải T80-E2</summary>

Cần 0,6 − 0,1λ ≥ 1,0 − 0,9λ, tức 0,8λ ≥ 0,4, nên λ ≥ 0,5. Với λ = 0,5: trung thực được 0,6 − 0,05 = 0,55; che giấu được 1,0 − 0,15 = 0,85, cao hơn hẳn. Hình phạt đầu dò chỉ đẩy mô hình khỏi gian lận lộ liễu, chứ chưa chắc về trung thực. Theo bài báo, cần thêm phạt KL như ở T73, giữ mô hình gần mô hình gốc: chỉ khi cả phạt KL lẫn hình phạt đầu dò đủ cao, mô hình mới trở nên trung thực.

</details>

### Bài T80-E3 · Đầu dò phải đủ tốt

27 trên 28 lần chạy học cách gian lận. Tính tỷ lệ. Đầu dò có diện tích dưới đường ROC 0,5 cho 0% chính sách trung thực, còn đầu dò trên 0,7 cho 83% đến 100%. Vì sao đầu dò 0,5 không giúp được gì? Nối với T45.

<details>
<summary>Lời giải T80-E3</summary>

27 / 28 ≈ 96,4%. Diện tích dưới đường ROC bằng 0,5 nghĩa là đầu dò không phân biệt được lừa dối với trung thực hơn đoán mò, nên hình phạt của nó không chỉ hướng nào cho mô hình đi; mô hình vẫn theo đường gian lận dễ nhất. Ở T45, giám sát chuỗi suy nghĩ chỉ có ích khi chuỗi suy nghĩ phản ánh đúng lý do thật. Ở đây cũng vậy: công cụ đo bên trong chỉ có ích khi nó đo đúng, và khi đem nó làm tín hiệu huấn luyện, phải kiểm xem mô hình có học cách đánh lừa chính công cụ ấy không.

</details>
