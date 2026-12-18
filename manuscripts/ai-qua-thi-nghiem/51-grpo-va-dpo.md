T18 nói mô hình được tối ưu để có điểm thưởng cao mà không trôi quá xa mô hình ban đầu, và T27 nói mô hình suy luận được thưởng khi qua bộ kiểm. Bài này tính tay cách mô hình thật sự được cập nhật, qua hai thuật toán phổ biến hiện nay: GRPO, dùng để huấn luyện mô hình suy luận DeepSeek-R1, và DPO, một cách học từ cặp ưu tiên mà không cần mô hình điểm thưởng riêng. [Bài báo DeepSeekMath, nơi giới thiệu GRPO](https://arxiv.org/abs/2402.03300)

## GRPO: so với cả nhóm

Ý tưởng của học tăng cường là tăng xác suất các câu trả lời tốt hơn mức thường gặp, và giảm xác suất các câu tệ hơn. Để biết thế nào là “hơn mức thường gặp”, thuật toán PPO dùng thêm một mô hình thứ hai, thường lớn ngang mô hình chính, để dự đoán điểm thưởng trung bình. GRPO bỏ mô hình đó. Với mỗi câu hỏi, nó sinh một nhóm G câu trả lời, chấm từng câu, rồi so mỗi câu với cả nhóm: lợi thế A = (r − trung bình) / độ lệch chuẩn. Câu có A dương được tăng xác suất, câu có A âm bị giảm. Một số hạng phạt KL, với hệ số β, giữ mô hình không trôi quá xa mô hình tham chiếu.

Trong bài báo DeepSeekMath, mỗi câu hỏi có G = 64 câu trả lời và β = 0,04. Giai đoạn học tăng cường nâng điểm GSM8K từ 82,9% lên 88,2% và MATH từ 46,8% lên 51,7%. Bỏ mô hình thứ hai giúp tiết kiệm nhiều bộ nhớ khi huấn luyện.

```mermaid
%% alt: Một vòng GRPO. Lấy một câu hỏi, mô hình sinh một nhóm câu trả lời. Bộ kiểm chấm từng câu. Mỗi câu được so với trung bình và độ lệch chuẩn của nhóm để tính lợi thế. Mô hình được cập nhật để tăng xác suất câu có lợi thế dương và giảm câu có lợi thế âm, có phạt KL để không trôi xa mô hình tham chiếu. Sau đó lấy câu hỏi tiếp theo.
flowchart TD
  Q[Một câu hỏi] --> G[Sinh G câu trả lời]
  G --> R[Bộ kiểm chấm<br>mỗi câu 0 hoặc 1]
  R --> A[Lợi thế A =<br>r − trung bình, chia độ lệch chuẩn]
  A ==> U[Cập nhật mô hình<br>tăng câu A dương, giảm câu A âm<br>phạt KL so với mô hình tham chiếu]
  U -.->|câu hỏi tiếp theo| Q
```

## DPO: học thẳng từ cặp ưu tiên

RLHF ở T18 có hai bước: huấn luyện mô hình điểm thưởng từ các cặp câu trả lời người chấm ưu tiên, rồi dùng học tăng cường để tối ưu theo điểm đó. Rafailov và cộng sự năm 2023 chỉ ra rằng có thể gộp hai bước thành một bài toán phân loại đơn giản, gọi là DPO. Với cặp câu được ưu tiên y_w và câu bị chê y_l, đặt Δ(y) = ln π(y) − ln π_ref(y), tức mô hình hiện tại tăng xác suất của y bao nhiêu so với mô hình tham chiếu. Loss là −ln σ(β × (Δ(y_w) − Δ(y_l))). Đây chính là mô hình Bradley–Terry ở T18, nhưng điểm thưởng được thay bằng β × Δ. DPO không cần mô hình điểm thưởng riêng và không cần sinh câu trả lời trong lúc huấn luyện. [Bài báo Direct Preference Optimization](https://arxiv.org/abs/2305.18290)

### Bài T51-E1 · Lợi thế trong nhóm 4

Nhóm 4 câu trả lời được chấm 1, 0, 0, 1. Tính trung bình, độ lệch chuẩn và lợi thế của mỗi câu. Nếu điểm là 1, 1, 1, 0 thì sao?

<details>
<summary>Lời giải T51-E1</summary>

Nhóm thứ nhất: trung bình 0,5, độ lệch chuẩn 0,5, lợi thế +1, −1, −1, +1. Nhóm thứ hai: trung bình 0,75, độ lệch chuẩn √(0,75 × 0,25) ≈ 0,433. Ba câu đúng có lợi thế 0,25 / 0,433 ≈ +0,58, câu sai có lợi thế −0,75 / 0,433 ≈ −1,73. Khi phần lớn nhóm đúng, câu sai hiếm hoi bị phạt mạnh. Khi phần lớn nhóm sai, câu đúng hiếm hoi được thưởng mạnh.

</details>

### Bài T51-E2 · Khi cả nhóm giống nhau

Với G = 64, tính lợi thế khi có 16 câu đúng. Điều gì xảy ra khi cả 64 câu đều đúng, hoặc đều sai?

<details>
<summary>Lời giải T51-E2</summary>

Trung bình 0,25, độ lệch chuẩn √(0,25 × 0,75) ≈ 0,433. Câu đúng: 0,75 / 0,433 ≈ +1,73. Câu sai: −0,25 / 0,433 ≈ −0,58. Khi cả nhóm đều đúng hoặc đều sai, mọi câu bằng trung bình, lợi thế bằng 0, và câu hỏi đó không dạy mô hình điều gì. Vì vậy câu hỏi quá dễ hay quá khó đều lãng phí tính toán. Câu hỏi có ích nhất là câu mô hình làm đúng khoảng một nửa số lần.

</details>

### Bài T51-E3 · Loss của DPO

Với β = 0,1, tính loss DPO khi Δ(y_w) − Δ(y_l) bằng 0, bằng 2 và bằng 10. Giải thích vì sao loss lúc bắt đầu huấn luyện luôn bằng ln 2.

<details>
<summary>Lời giải T51-E3</summary>

Hiệu 0: −ln σ(0) = −ln 0,5 ≈ 0,693. Hiệu 2: −ln σ(0,2) ≈ −ln 0,550 ≈ 0,598. Hiệu 10: −ln σ(1) ≈ −ln 0,731 ≈ 0,313. Lúc bắt đầu, mô hình hiện tại chính là mô hình tham chiếu, nên mọi Δ bằng 0 và loss bằng ln 2. Loss giảm khi mô hình tăng xác suất câu được ưu tiên nhiều hơn câu bị chê, so với mô hình tham chiếu.

</details>
