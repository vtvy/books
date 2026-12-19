Con người học thêm một kỹ năng mới mà thường không quên kỹ năng cũ. Mạng nơ-ron thì khác: tinh chỉnh trên một việc mới có thể làm nó mất dần những gì đã biết. Hiện tượng này gọi là quên thảm khốc, và nó là trở ngại chính cho học liên tục, tức cho mô hình học thêm suốt quá trình dùng thay vì huấn luyện lại từ đầu. Bài này tính tay hai cách nhìn vào nó: giữ những trọng số quan trọng, và giữ đầu ra không lệch xa. [Bài báo Overcoming catastrophic forgetting in neural networks](https://arxiv.org/abs/1612.00796)

## Giữ những trọng số quan trọng

Mọi việc mà mạng biết đều nằm trong cùng một bộ trọng số. Gradient của việc mới kéo trọng số về phía có lợi cho việc mới, kể cả những trọng số mà việc cũ đang cần. Kirkpatrick và cộng sự năm 2017 đề xuất làm chậm việc học ở những trọng số quan trọng cho việc cũ, gọi là EWC. Mất mát khi học việc B được cộng thêm một khoản phạt: L = L_B + Σ (λ/2) Fᵢ (θᵢ − θ*ᵢ)², trong đó θ* là trọng số sau khi học xong việc A, và Fᵢ đo trọng số thứ i quan trọng với việc A tới đâu. Trọng số quan trọng gần như bị giữ nguyên, trọng số không quan trọng được tự do học việc mới. Họ cho mạng học nối tiếp nhiều bài phân loại chữ số và nhiều trò chơi Atari mà vẫn giữ được kỹ năng cũ.

## Đầu ra lệch bao xa thì quên bấy nhiêu

Shenfeld và cộng sự năm 2025 so hai cách tinh chỉnh cùng đạt mức tốt như nhau ở việc mới: tinh chỉnh có giám sát, gọi là SFT, theo đáp án cho sẵn, và học tăng cường trên chính câu trả lời của mô hình như ở T51. Học tăng cường giữ kiến thức cũ tốt hơn hẳn. Họ thấy độ quên được dự đoán bởi độ lệch KL giữa mô hình sau tinh chỉnh và mô hình gốc, đo trên việc mới. Trên bộ thử ParityMNIST, đường cong bậc hai theo KL giải thích được 96% độ biến thiên của độ quên, trong khi thay đổi trọng số chỉ giải thích 34%. Trên mô hình ngôn ngữ, con số là 71%. Lý do: học tăng cường chỉ củng cố những câu trả lời mà mô hình tự sinh ra, nên trong mọi cách giải việc mới, nó chọn cách gần mô hình gốc nhất. SFT thì kéo mô hình về đúng đáp án cho sẵn, có thể ở rất xa. Họ gọi nguyên lý này là Dao cạo của học tăng cường. [Bài báo RL's Razor: Why Online Reinforcement Learning Forgets Less](https://arxiv.org/abs/2509.04259)

![Biểu đồ cột mức dự đoán độ quên R² của sáu đại lượng trên ParityMNIST: KL thuận 0,96, KL nghịch 0,93, TV 0,80, thay đổi trọng số có trọng Fisher 0,58, thay đổi kích hoạt 0,55, thay đổi trọng số L1 0,34.](hinh/t73-du-doan-do-quen.svg)

```mermaid
%% alt: Hai cách học một việc mới. SFT kéo mô hình về đáp án cho sẵn, có thể ở xa mô hình gốc, nên độ lệch KL lớn và quên nhiều. Học tăng cường củng cố câu trả lời đúng mà mô hình tự sinh ra, nên chọn lời giải gần mô hình gốc, độ lệch KL nhỏ và quên ít.
flowchart TD
  N[Học một việc mới] --> S[SFT: kéo về đáp án cho sẵn]
  N --> R[Học tăng cường: củng cố câu trả lời đúng<br>mà mô hình tự sinh ra]
  S --> SK[Có thể ở xa mô hình gốc:<br>độ lệch KL lớn]
  SK --> SF[Quên nhiều]
  R ==> RK[Lời giải gần mô hình gốc nhất:<br>độ lệch KL nhỏ]
  RK ==> RF[Quên ít]
```

Hai cách nhìn này chưa đủ để giải bài toán. Học liên tục ở quy mô mô hình ngôn ngữ lớn, nơi mô hình học thêm mãi mà không quên, vẫn là bài toán mở.

### Bài T73-E1 · Hai cách tinh chỉnh, hai độ lệch

Với một câu hỏi của việc mới, mô hình gốc chọn ba câu trả lời A, B, C với xác suất (0,4; 0,1; 0,5). A và B đều đúng. Sau SFT theo đáp án B: (0,05; 0,9; 0,05). Sau học tăng cường: (0,76; 0,19; 0,05). Kiểm tra cả hai đều trả lời đúng 95% số lần. Tính KL(q‖p) = Σ qᵢ ln(qᵢ / pᵢ) cho mỗi cách. Cách nào được dự đoán là quên nhiều hơn?

<details>
<summary>Lời giải T73-E1</summary>

SFT: 0,05 + 0,9 = 0,95. Học tăng cường: 0,76 + 0,19 = 0,95. SFT: 0,05 ln(0,05/0,4) + 0,9 ln(0,9/0,1) + 0,05 ln(0,05/0,5) ≈ −0,104 + 1,978 − 0,115 ≈ 1,76. Học tăng cường: 0,76 ln(0,76/0,4) + 0,19 ln(0,19/0,1) + 0,05 ln(0,05/0,5) ≈ 0,488 + 0,122 − 0,115 ≈ 0,49. SFT lệch xa hơn khoảng 3,6 lần, nên được dự đoán là quên nhiều hơn. Học tăng cường giữ tỷ lệ A và B gần như mô hình gốc, chỉ dồn xác suất từ C sang.

</details>

### Bài T73-E2 · Khoản phạt của EWC

Hai trọng số, sau việc A ở θ* = (1; 1), với độ quan trọng F = (10; 0,1). Việc B chỉ muốn cả hai về 0, với mất mát θ₁²/2 + θ₂²/2. Với λ = 1, mỗi trọng số cực tiểu θ²/2 + (F/2)(θ − 1)², cho θ = F / (1 + F). Tính hai trọng số sau khi học việc B. Không có khoản phạt thì sao?

<details>
<summary>Lời giải T73-E2</summary>

θ₁ = 10 / 11 ≈ 0,91: trọng số quan trọng gần như không đổi. θ₂ = 0,1 / 1,1 ≈ 0,09: trọng số ít quan trọng gần như về hẳn 0 theo việc B. Không có khoản phạt, cả hai về 0, và việc A mất hết những gì trọng số thứ nhất mang. EWC chia sẻ trọng số theo độ quan trọng: việc mới dùng những chỗ mà việc cũ ít cần.

</details>

### Bài T73-E3 · Đại lượng nào dự đoán tốt

R² của KL là 0,96, của thay đổi trọng số L1 là 0,34. Mỗi đại lượng để lại bao nhiêu phần trăm độ biến thiên không giải thích được? Vì sao trọng số đổi nhiều chưa chắc làm quên nhiều? Mức giống nhau về biểu diễn so với mô hình gốc là 0,94 với học tăng cường và 0,56 với SFT, đo bằng một thước đo họ hàng với thước đo láng giềng chung ở T72. Điều đó nói gì?

<details>
<summary>Lời giải T73-E3</summary>

KL để lại 4%, thay đổi trọng số L1 để lại 66%. Nhiều thay đổi trọng số không làm đổi đầu ra, ví dụ chúng triệt tiêu nhau hoặc nằm ở hướng mạng ít dùng, như ở T69 mạng rộng có thể đổi trọng số mà gần như không đổi hành vi. Cái quyết định độ quên là hành vi, tức đầu ra, chứ không phải số đo trên trọng số. Mức giống 0,94 so với 0,56 cho thấy học tăng cường thêm năng lực mới mà giữ gần nguyên cách mô hình gốc biểu diễn dữ liệu, còn SFT làm biểu diễn trôi đi nhiều.

</details>
