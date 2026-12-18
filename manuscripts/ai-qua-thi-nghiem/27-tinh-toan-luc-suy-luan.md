Từ năm 2024, các “mô hình suy luận” như dòng o1 của OpenAI, DeepSeek-R1 hay Claude ở chế độ suy nghĩ mở rộng viết ra một chuỗi lập luận dài trước khi trả lời. Ý chung là dùng thêm tính toán lúc trả lời, chứ không chỉ lúc huấn luyện. Bài này tính hai cách dùng thêm tính toán: lấy nhiều mẫu rồi bỏ phiếu, và lấy nhiều mẫu rồi kiểm bằng một bộ kiểm tra tự động. Sau đó bài xem cách học tăng cường dạy mô hình lập luận. [Bài báo chain-of-thought](https://arxiv.org/abs/2201.11903)

## Lập luận từng bước và bỏ phiếu

Wei và cộng sự năm 2022 cho thấy chỉ cần đưa vài ví dụ có lời giải từng bước, các mô hình đủ lớn làm toán lời văn tốt hơn hẳn. Wang và cộng sự cùng năm đề xuất tự nhất quán: lấy nhiều chuỗi lập luận khác nhau cho cùng một câu hỏi, rồi chọn đáp án xuất hiện nhiều nhất. [Bài báo tự nhất quán](https://arxiv.org/abs/2203.11171)

Giả sử mỗi mẫu đúng với xác suất p, độc lập với nhau, và chỉ có một đáp án sai cạnh tranh. Với 5 mẫu, đa số đúng khi có ít nhất 3 mẫu đúng. Với p = 0,6, xác suất này là C(5,3) × 0,6³ × 0,4² + C(5,4) × 0,6⁴ × 0,4 + 0,6⁵ ≈ 0,683. Với 15 mẫu, nó lên khoảng 0,787. Nhưng nếu p = 0,4, bỏ phiếu làm kết quả tệ đi: 5 mẫu chỉ còn 0,317. Bỏ phiếu khuếch đại xu hướng sẵn có, đúng thì đúng hơn, sai thì sai hơn.

![Ba đường độ đúng của bỏ phiếu đa số theo số mẫu từ 1 đến 31. Với p = 0,6, đường tăng từ 60% lên 68% ở 5 mẫu và 79% ở 15 mẫu. Với p = 0,5, đường nằm ngang ở 50%. Với p = 0,4, đường giảm xuống 32% rồi 21%.](hinh/t27-bo-phieu.svg)

## Bộ kiểm tra và học tăng cường

Với bài có thể kiểm tự động, như mã có bộ kiểm thử hay toán có đáp số, ta không cần bỏ phiếu. Chỉ cần một mẫu qua được bộ kiểm. Nếu mỗi mẫu đúng với xác suất p, xác suất ít nhất một trong k mẫu đúng là 1 − (1 − p)ᵏ. Chen và cộng sự năm 2021 gọi chỉ số này là pass@k khi đánh giá mô hình viết mã. Với p = 0,2 và k = 10, pass@10 ≈ 0,89. [Bài báo Codex](https://arxiv.org/abs/2107.03374)

Bộ kiểm còn dùng được để huấn luyện. Mô hình thử giải nhiều bài, được thưởng khi đáp án qua bộ kiểm, và học tăng cường đẩy mô hình về những chuỗi lập luận dẫn tới đáp án đúng. Nhóm DeepSeek báo cáo năm 2025 rằng chỉ với học tăng cường kiểu này, không cần người viết mẫu lập luận, mô hình tự xuất hiện những hành vi như tự kiểm lại và đổi hướng khi bế tắc. [Bài báo DeepSeek-R1](https://arxiv.org/abs/2501.12948) Cách này mạnh nhất ở toán và lập trình, nơi đúng sai kiểm được. Ở những việc không có bộ kiểm rõ ràng, như viết hay tư vấn, nó khó áp dụng hơn. Chuỗi lập luận dài cũng tốn token: 8.000 token suy nghĩ ở giá giả định 15 đô la cho một triệu token đầu ra là 0,12 đô la cho một câu hỏi.

```mermaid
%% alt: Vòng học tăng cường với bộ kiểm. Với mỗi đề bài, mô hình sinh nhiều lời giải. Bộ kiểm chấm từng lời giải: đúng được thưởng 1, sai được 0. Phần thưởng dùng để cập nhật trọng số, rồi mô hình đã cập nhật giải đề ở vòng sau.
flowchart TD
  A[Đề bài] --> B[Mô hình sinh<br>8 lời giải] --> C{Qua bộ kiểm?}
  C -->|đúng| D([Thưởng 1])
  C -.->|sai| E([Thưởng 0])
  D ==> F[Cập nhật trọng số]
  E --> F
  F -->|vòng sau| B
```

### Bài T27-E1 · Bỏ phiếu ba mẫu

Với p = 0,7 và 3 mẫu, tính xác suất đa số đúng. So với một mẫu.

<details>
<summary>Lời giải T27-E1</summary>

Đa số đúng khi có ít nhất 2 mẫu đúng: 3 × 0,7² × 0,3 + 0,7³ = 0,441 + 0,343 = 0,784. Một mẫu đúng 0,70, ba mẫu bỏ phiếu đúng 0,784. Đổi lại phải trả gấp ba số token.

</details>

### Bài T27-E2 · Ước lượng pass@k từ dữ liệu

Chen và cộng sự ước lượng pass@k từ n mẫu, trong đó c mẫu đúng, bằng 1 − C(n − c, k) / C(n, k). Với n = 20, c = 3, tính pass@5. So với công thức 1 − (1 − p)⁵ khi p = 3/20.

<details>
<summary>Lời giải T27-E2</summary>

C(17, 5) = 6.188 và C(20, 5) = 15.504, nên pass@5 ≈ 1 − 0,399 = 0,601. Công thức độc lập cho 1 − 0,85⁵ ≈ 0,556. Cách ước lượng của Chen tính xác suất chọn 5 trong 20 mẫu đã có mà ít nhất một mẫu đúng. Nó là ước lượng không thiên lệch. Còn cách thay p ước lượng vào 1 − (1 − p)ᵏ thì bị thiên lệch về phía thấp, và ở đây cũng cho số thấp hơn.

</details>

### Bài T27-E3 · Khi nào nên trả thêm cho suy nghĩ

Một câu hỏi trả lời thẳng tốn 500 token đầu ra và đúng 60%. Bật chế độ suy nghĩ tốn thêm 8.000 token và đúng 85%. Giá giả định 15 đô la cho một triệu token đầu ra. Mỗi câu trả lời sai gây thiệt hại 2 đô la. Nên bật chế độ suy nghĩ không?

<details>
<summary>Lời giải T27-E3</summary>

Trả lời thẳng: chi phí token 0,0075 đô la, thiệt hại kỳ vọng 0,40 × 2 = 0,80 đô la, tổng khoảng 0,81. Có suy nghĩ: chi phí token 8.500 × 15 / 10⁶ ≈ 0,128 đô la, thiệt hại kỳ vọng 0,15 × 2 = 0,30, tổng khoảng 0,43. Nên bật. Nếu câu sai chỉ gây thiệt hại 0,2 đô la, phép tính đảo ngược: 0,0875 so với 0,158, và trả lời thẳng rẻ hơn.

</details>
