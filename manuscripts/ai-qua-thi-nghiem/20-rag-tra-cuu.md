Mô hình chỉ biết những gì có trong dữ liệu huấn luyện, và không biết chính sách riêng của một cửa hàng hay văn bản mới tuần trước. Cách phổ biến để bù là RAG, tạo sinh có tăng cường truy xuất: trước khi trả lời, hệ thống tìm các đoạn tài liệu liên quan rồi đưa chúng vào prompt. Bài này dùng độ tương đồng cosine ở T08 để truy xuất bằng tay, rồi đo chất lượng truy xuất. Số liệu trong bài là giả lập. [Bài báo RAG của Lewis và cộng sự](https://arxiv.org/abs/2005.11401)

## Truy xuất bằng vectơ nhúng

Tài liệu được chia thành các đoạn, mỗi đoạn vài trăm token. Mỗi đoạn được đổi thành một vectơ nhúng và lưu lại. Khi có câu hỏi, hệ thống nhúng câu hỏi, tính cosine với mọi đoạn, lấy k đoạn cao nhất, rồi gửi cho mô hình cùng chỉ dẫn “chỉ trả lời dựa trên các đoạn sau và ghi rõ đoạn nào”. [RAG, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Retrieval-augmented_generation)

Câu hỏi “Mua hàng rồi được đổi trả trong bao lâu?” có vectơ tự đặt q = (0,9; 0,1; 0,3). Bốn đoạn có vectơ: A “Chính sách đổi trả chung: 30 ngày” (0,8; 0,2; 0,4), B “Phí vận chuyển” (0,2; 0,9; 0,1), C “Đổi hàng lỗi: 7 ngày, miễn phí” (0,7; 0,1; 0,6) và D “Giờ mở cửa” (0,1; 0,3; 0,9). |q| ≈ 0,954. q · A = 0,72 + 0,02 + 0,12 = 0,86 và |A| ≈ 0,917, nên cos ≈ 0,984. Tương tự, cos với C ≈ 0,927, với D ≈ 0,429, với B ≈ 0,339. Với k = 2, hệ thống lấy A và C. Hai đoạn nói hai thời hạn khác nhau, nên mô hình phải đọc kỹ xem câu hỏi thuộc trường hợp nào, và nên hỏi lại nếu chưa rõ.

```mermaid
%% alt: Luồng RAG. Tài liệu được chia đoạn và nhúng thành vectơ để lưu. Câu hỏi cũng được nhúng, hệ thống tính cosine với mọi đoạn và lấy k đoạn cao nhất. Các đoạn đó được ghép vào prompt, rồi mô hình viết câu trả lời có ghi nguồn.
flowchart TD
  T[Tài liệu] --> C[Chia đoạn<br>và nhúng] --> V[(Kho vectơ)]
  Q[Câu hỏi] --> E[Nhúng<br>câu hỏi] --> K[Lấy k đoạn<br>cosine cao nhất]
  V --> K
  K ==> P[Ghép vào prompt] --> A([Câu trả lời<br>có ghi nguồn])
```

## Đo bộ truy xuất

Câu trả lời không thể tốt hơn tài liệu được truy xuất. Để đo, lập một bộ câu hỏi thử mà ta biết đoạn đúng. Recall@k là tỷ lệ câu hỏi có đoạn đúng nằm trong k đoạn lấy về. Trên 20 câu hỏi thử giả lập, đoạn đúng đứng đầu ở 11 câu, nằm trong top 2 ở 14 câu, top 3 ở 16, top 4 ở 17 và top 5 ở 18. Recall@1 = 55%, recall@3 = 80%, recall@5 = 90%.

![Đường recall@k tăng từ 55% ở k = 1 lên 70%, 80%, 85% và 90% ở k = 5, dốc dần thoải hơn.](hinh/t20-recall-at-k.svg)

Lấy nhiều đoạn hơn thì dễ trúng hơn, nhưng prompt dài hơn, tốn hơn, và mô hình có thể bỏ sót thông tin nằm giữa một ngữ cảnh dài. Ngoài cosine, nhiều hệ thống kết hợp tìm theo từ khóa và một mô hình xếp hạng lại. Dù vậy, RAG không sửa được tài liệu sai hay cũ.

### Bài T20-E1 · Cosine với đoạn C

Tính cos(q, C) và cho biết vì sao C xếp sau A.

<details>
<summary>Lời giải T20-E1</summary>

q · C = 0,63 + 0,01 + 0,18 = 0,82. |C| = √(0,49 + 0,01 + 0,36) ≈ 0,927. cos ≈ 0,82 / (0,954 × 0,927) ≈ 0,927. Thành phần thứ ba của C lớn hơn, nên C lệch hướng khỏi q nhiều hơn A. Trong vectơ thật, điều đó có thể ứng với việc C nói về “hàng lỗi”, một ý mà câu hỏi không nhắc.

</details>

### Bài T20-E2 · Top 3 hay top 5

Mỗi đoạn dài 300 token. Hệ thống nhận 10.000 câu hỏi mỗi ngày. Giá đầu vào giả định là 3 đô la cho một triệu token. Tính chi phí riêng của các đoạn truy xuất với k = 3 và k = 5. Đổi lại, recall tăng bao nhiêu?

<details>
<summary>Lời giải T20-E2</summary>

k = 5: 1.500 token mỗi câu, 15 triệu token mỗi ngày, 45 đô la. k = 3: 900 token mỗi câu, 9 triệu token, 27 đô la. Thêm 18 đô la mỗi ngày đổi lấy recall tăng từ 80% lên 90%, tức thêm khoảng 1.000 câu mỗi ngày có tài liệu đúng trong prompt. Có đáng hay không tùy vào giá của một câu trả lời sai.

</details>

### Bài T20-E3 · Trích đúng, vẫn sai

Bot trả lời “Bạn được đổi trả trong 15 ngày” và trích đúng một đoạn tài liệu. Nhưng chính sách đã đổi thành 30 ngày từ tháng trước. Lỗi nằm ở đâu, và sửa thế nào?

<details>
<summary>Lời giải T20-E3</summary>

Bộ truy xuất và mô hình đều làm đúng việc. Lỗi nằm ở kho tài liệu: bản cũ vẫn còn, có thể còn nằm cạnh bản mới. Cách sửa là xóa hoặc đánh dấu hết hiệu lực các bản cũ, gắn ngày hiệu lực cho từng đoạn, và đưa ngày đó vào câu trả lời. Đánh giá RAG phải kiểm cả kho tài liệu, không chỉ kiểm mô hình.

</details>
