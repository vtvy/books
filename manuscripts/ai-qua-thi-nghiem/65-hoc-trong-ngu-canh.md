Ở T32, GPT-3 học được từ vài ví dụ đặt trong prompt mà không đổi trọng số nào. Đó là học trong ngữ cảnh. Vì sao một mạng đã cố định trọng số lại “học” được? Các nhà nghiên cứu đã tìm ra hai lời giải thích có thể kiểm bằng tay: một cặp đầu attention chuyên chép mẫu lặp, và một lớp attention làm đúng một bước gradient descent. Câu hỏi mô hình lớn thật sự dùng cách nào, hay pha trộn ra sao, vẫn còn mở. [Bài báo Transformers learn in-context by gradient descent](https://arxiv.org/abs/2212.07677)

## Đầu cảm ứng

Olsson và cộng sự năm 2022 mô tả đầu cảm ứng, tiếng Anh là induction head: một đầu attention hoàn tất mẫu [A][B] … [A] → [B]. Nó cần hai đầu phối hợp. Đầu token trước, ở lớp sớm, ghi vào mỗi vị trí token nào đứng ngay trước nó. Đầu cảm ứng, ở lớp sau, tìm những vị trí có token đứng trước giống token hiện tại, rồi chép token ở vị trí đó. Thấy “Harry” lần thứ hai, nó tìm lại lần đầu và đoán “Potter”. Nhóm tác giả đo học trong ngữ cảnh bằng mức mất mát ở token thứ 500 thấp hơn ở token thứ 50 bao nhiêu. Trong lúc huấn luyện, mức này không tăng dần mà nhảy vọt trong một khoảng hẹp, từ khoảng 2,5 tới 5 tỷ token: trước đó dưới 0,15 nats, sau đó khoảng 0,4 nats, và giữ nguyên ở nhiều cỡ mô hình. Đầu cảm ứng xuất hiện đúng lúc đó. Với mô hình nhỏ chỉ có attention, bằng chứng là nhân quả. Với mô hình lớn có thêm lớp MLP, bằng chứng mới chỉ là tương quan. [Bài báo In-context Learning and Induction Heads](https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/index.html)

```mermaid
%% alt: Cách đầu cảm ứng đoán token tiếp theo. Văn bản có Harry Potter, rồi lại có Harry. Đầu token trước ghi rằng Potter đứng sau Harry. Đầu cảm ứng tìm lần trước có Harry và chép token đứng sau nó. Kết quả: đoán Potter.
flowchart TD
  T[Văn bản: Harry Potter đi học.<br>Hôm sau Harry ...] --> P[Đầu token trước:<br>ở vị trí Potter, ghi token trước là Harry]
  P --> I[Đầu cảm ứng ở token Harry cuối:<br>tìm vị trí có token trước là Harry]
  I ==> C[Chép token ở vị trí đó]
  C ==> O[Đoán: Potter]
```

## Một lớp attention, một bước gradient descent

Garg và cộng sự năm 2022 huấn luyện transformer từ đầu trên các prompt gồm cặp (x; y) của một hàm tuyến tính ngẫu nhiên. Mô hình học được hàm mới chỉ từ các ví dụ trong prompt, tốt gần bằng phương pháp bình phương tối thiểu. [Bài báo What Can Transformers Learn In-Context?](https://arxiv.org/abs/2208.01066) Von Oswald và cộng sự giải thích vì sao. Xét hồi quy tuyến tính y ≈ w x như ở T01, với N ví dụ và mất mát L(w) = (1/2N) Σ (w xᵢ − yᵢ)². Bắt đầu từ w = 0, một bước gradient descent như ở T02 cho w₁ = (η/N) Σ yᵢ xᵢ. Dự đoán cho đầu vào mới x_q là ŷ = (η/N) Σ yᵢ (xᵢ x_q). Đọc lại công thức này theo T15: query là x_q, key là xᵢ, value là yᵢ, điểm attention là xᵢ x_q, không qua softmax. Vậy một lớp attention tuyến tính có thể làm đúng một bước gradient descent, và nhiều lớp làm nhiều bước. Khi huấn luyện transformer chỉ có attention trên bài hồi quy, trọng số tìm được khớp với cấu trúc này. Mô hình đang tự chạy một thuật toán học bên trong lượt tính xuôi.

![Đường dự đoán tại x = 4 theo số lớp attention, từ 0 tới 8 lớp: 3,73 sau một lớp, 5,72 sau hai lớp, 6,79 sau ba lớp, tiến dần tới đáp án đúng 8.](hinh/t65-hoc-trong-ngu-canh.svg)

Cả hai lời giải thích đều được chứng minh chặt trên mô hình nhỏ và bài toán đơn giản. Mô hình ngôn ngữ thật dùng softmax, có lớp MLP và xử lý ngôn ngữ chứ không phải hồi quy. Lý thuyết hiện nay chưa nói được chúng dùng cơ chế nào cho từng loại bài, giống như giới hạn của việc diễn giải ở T33.

### Bài T65-E1 · Hai cách tính, một kết quả

Ba ví dụ trong prompt: (1; 2), (2; 4), (3; 6). Tốc độ học η = 0,1, bắt đầu từ w = 0. Tính w₁ sau một bước gradient descent và dự đoán tại x_q = 4. Rồi tính lại theo cách attention: điểm xᵢ x_q của từng ví dụ, tổng có trọng số của các value, nhân với η/N.

<details>
<summary>Lời giải T65-E1</summary>

Σ yᵢ xᵢ = 2 + 8 + 18 = 28. w₁ = 0,1 × 28 / 3 ≈ 0,933. Dự đoán 0,933 × 4 ≈ 3,73. Theo cách attention: điểm là 1 × 4 = 4, 2 × 4 = 8, 3 × 4 = 12. Tổng có trọng số 2 × 4 + 4 × 8 + 6 × 12 = 112. Nhân với 0,1 / 3 được ≈ 3,73. Hai cách cho cùng một số, vì đó là cùng một phép tính viết theo hai kiểu.

</details>

### Bài T65-E2 · Thêm lớp, thêm bước

Lớp thứ hai làm bước tiếp theo: w₂ = w₁ + (η/N) Σ (yᵢ − w₁ xᵢ) xᵢ. Tính w₂ và dự đoán tại x = 4. Biết w_t = 2 × (1 − 0,533^t), cần ít nhất bao nhiêu lớp để dự đoán cách đáp án 8 không quá 1%? Nếu chọn η = 3/14 thì sao?

<details>
<summary>Lời giải T65-E2</summary>

Σ xᵢ² = 14, nên w₂ = 0,933 + (0,1 / 3) × (28 − 14 × 0,933) ≈ 0,933 + 0,498 = 1,431. Dự đoán ≈ 5,72. Cần 0,533^t < 0,01, tức t > ln 0,01 / ln 0,533 ≈ 4,61 / 0,629 ≈ 7,3, nên 8 lớp: dự đoán ≈ 7,95, lệch khoảng 0,65%. Với η = 3/14: w₁ = (3/14) × 28 / 3 = 2, đúng ngay sau một bước. Von Oswald và cộng sự thấy transformer học được cách chỉnh bước như vậy, nên làm tốt hơn gradient descent thường.

</details>

### Bài T65-E3 · Đọc con số nats

Mất mát tính bằng nats, tức logarit tự nhiên. Chênh 0,4 nats nghĩa là xác suất mô hình gán cho token đúng ở vị trí 500 lớn hơn ở vị trí 50 khoảng e^0,4 lần. Tính e^0,4 và e^0,15. Vì sao bằng chứng nhân quả trên mô hình nhỏ chưa đủ để kết luận cho mô hình lớn?

<details>
<summary>Lời giải T65-E3</summary>

e^0,4 ≈ 1,49 và e^0,15 ≈ 1,16. Sau bước nhảy, mô hình đoán token cuối đoạn văn tốt hơn token đầu khoảng 1,49 lần, so với 1,16 lần trước đó, tính theo trung bình nhân. Ở mô hình nhỏ, tắt đầu cảm ứng làm học trong ngữ cảnh giảm mạnh, đó là bằng chứng nhân quả. Ở mô hình lớn, nhóm tác giả mới chỉ thấy hai thứ xuất hiện cùng lúc. Như ở T09, cùng xuất hiện chưa chứng minh được cái này gây ra cái kia.

</details>
