Theo T38, độ sâu tuần tự của transformer bằng số lớp cộng với số token mà nó tự viết ra, nên chuỗi suy nghĩ giúp mô hình giải được bài cần nhiều bước. Theo T45, chuỗi suy nghĩ còn là một cửa sổ để người giám sát đọc xem mô hình đang nghĩ gì. Nhưng có hai cách khác để có thêm độ sâu mà không cần viết chữ: cho mô hình suy nghĩ bằng trạng thái ẩn, hoặc cho một khối lớp chạy lặp lại nhiều lần. Bài này đọc số liệu của cả hai, và vì sao chúng đặt ra câu hỏi mới cho việc giám sát. [Bài báo Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769)

## Suy nghĩ liên tục

Hao và cộng sự năm 2024 đề xuất Coconut. Thay vì biến trạng thái ẩn cuối cùng thành một token rồi đưa token đó vào bước sau, Coconut đưa thẳng trạng thái ẩn ấy vào làm đầu vào cho bước tiếp theo. Mỗi trạng thái như vậy gọi là một suy nghĩ liên tục. Mô hình được dạy dần: qua từng giai đoạn, một bước suy luận bằng chữ được thay bằng c suy nghĩ liên tục, với c = 2 trên bộ toán GSM8k. Trên GPT-2, Coconut đạt 34,1% trên GSM8k, thấp hơn chuỗi suy nghĩ bằng chữ, 42,9%, nhưng cao hơn hẳn không suy nghĩ, 16,5%. Trên ProsQA, bộ bài suy luận cần tìm đường qua nhiều khả năng, Coconut đạt 97,0%, vượt xa chuỗi suy nghĩ bằng chữ, 77,5%, mà chỉ sinh khoảng 14,2 token thay vì 49,4. Bỏ bước dạy dần, Coconut chỉ còn 14,4% trên GSM8k.

![Biểu đồ cột độ chính xác theo ba cách. GSM8k: chuỗi suy nghĩ 42,9%, Coconut 34,1%, không suy nghĩ 16,5%. ProntoQA: 98,8%, 99,8% và 93,8%. ProsQA: 77,5%, 97,0% và 76,7%. Dưới mỗi nhóm là số token trung bình sinh ra.](hinh/t71-suy-luan-an.svg)

## Lặp lại cùng một khối lớp

Saunshi và cộng sự năm 2025 đưa ra một nhận định mạnh hơn: nhiều bài suy luận cần độ sâu lớn chứ không nhất thiết cần nhiều tham số. Trên các bài tổng hợp như phép cộng, suy luận nhiều bước nhảy và bài toán, một transformer k lớp chạy lặp L lần gần bằng một transformer kL lớp không lặp, và tốt hơn hẳn transformer k lớp. Lý thuyết của họ giải thích rằng nhiều bài như vậy giải được bằng thuật toán lặp, nên mô hình lặp có gần đủ độ sâu cần thiết. [Bài báo Reasoning with Latent Thoughts: On the Power of Looped Transformers](https://arxiv.org/abs/2502.17416)

```mermaid
%% alt: Ba cách để mô hình có thêm bước suy nghĩ. Chuỗi suy nghĩ bằng chữ biến trạng thái ẩn thành token rồi đưa vào bước sau, người đọc được. Suy nghĩ liên tục đưa thẳng trạng thái ẩn vào bước sau, người không đọc được. Mô hình lặp cho cùng một khối lớp chạy nhiều lần, cũng không có gì để đọc.
flowchart TD
  H[Trạng thái ẩn sau các lớp] --> T[Chuỗi suy nghĩ: viết thành token]
  H --> C[Suy nghĩ liên tục:<br>đưa thẳng trạng thái ẩn vào bước sau]
  H --> L[Mô hình lặp:<br>cho cùng khối lớp chạy thêm lần nữa]
  T ==> R[Người giám sát đọc được]
  C --> N[Không có chữ để đọc]
  L --> N
```

Cả hai cách đều làm mất cửa sổ ở T45: nếu mô hình suy nghĩ bằng trạng thái ẩn, không còn chữ nào để người giám sát đọc. Mô hình suy luận ẩn có thể mạnh tới đâu, và giám sát chúng thế nào, vẫn là câu hỏi mở.

### Bài T71-E1 · Đổi độ chính xác lấy token

So Coconut với chuỗi suy nghĩ bằng chữ trên GSM8k và ProsQA. Mỗi bên giảm bao nhiêu phần trăm số token, và độ chính xác tăng hay giảm bao nhiêu điểm phần trăm?

<details>
<summary>Lời giải T71-E1</summary>

GSM8k: số token từ 25,0 xuống 8,2, giảm khoảng 67%. Độ chính xác từ 42,9% xuống 34,1%, mất 8,8 điểm. ProsQA: từ 49,4 xuống 14,2 token, giảm khoảng 71%. Độ chính xác từ 77,5% lên 97,0%, tăng 19,5 điểm. Nhóm tác giả cho rằng suy nghĩ liên tục có thể giữ nhiều hướng đi cùng lúc, nên hợp với bài cần tìm đường như ProsQA hơn là bài tính toán tuần tự như GSM8k.

</details>

### Bài T71-E2 · Độ sâu không cần tham số

Một khối 2 lớp chạy lặp 6 lần so với một mô hình 12 lớp không lặp. Độ sâu tuần tự mỗi bên là bao nhiêu? Mô hình lặp có bao nhiêu phần tham số so với mô hình 12 lớp? Lượng tính toán mỗi token thì sao? Liên hệ với T38.

<details>
<summary>Lời giải T71-E2</summary>

Cả hai đều có độ sâu 2 × 6 = 12 lớp. Mô hình lặp chỉ có 2/12 = 1/6 số tham số lớp, vì cùng một khối được dùng lại. Lượng tính toán mỗi token gần như bằng nhau, vì vẫn phải chạy 12 lượt lớp. Theo T38, cái giới hạn suy luận nhiều bước là độ sâu tuần tự, và mô hình lặp có được độ sâu đó mà không cần thêm tham số.

</details>

### Bài T71-E3 · Dạy dần quan trọng thế nào

Trên GSM8k, Coconut có dạy dần đạt 34,1%, không dạy dần đạt 14,4%, và không suy nghĩ đạt 16,5%. Bước dạy dần đóng góp bao nhiêu điểm? Vì sao không dạy dần còn kém cả không suy nghĩ? Vì sao suy luận ẩn làm khó việc giám sát ở T45?

<details>
<summary>Lời giải T71-E3</summary>

34,1 − 14,4 = 19,7 điểm. Không dạy dần, mô hình phải tự học cách dùng trạng thái ẩn mà không có chuỗi chữ nào làm mẫu, và nó làm còn kém hơn cả khi trả lời thẳng. Dạy dần cho mô hình thấy từng bước bằng chữ trước khi thay chúng bằng suy nghĩ liên tục. Về giám sát: ở T45, người ta đọc chuỗi suy nghĩ để phát hiện ý định xấu. Khi suy nghĩ nằm trong trạng thái ẩn, cách duy nhất còn lại là nhìn vào bên trong mô hình như T33, một việc khó hơn nhiều.

</details>
