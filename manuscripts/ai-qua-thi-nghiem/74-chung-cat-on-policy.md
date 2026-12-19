Theo một bản tổng kết nghiên cứu AI từ tháng 10/2025 đến tháng 10/2026, số bài arXiv về chưng cất on-policy tăng 1.284% so với năm trước, nhanh nhất trong các chủ đề họ đếm. Ở T47, mô hình học sinh học trên câu trả lời của mô hình thầy. Ở T51, học sinh tự viết câu trả lời rồi nhận một điểm cho cả câu. Chưng cất on-policy ghép hai ý đó: học sinh tự viết, còn thầy chấm từng token. Bài này tính tay vì sao cách ghép này vừa rẻ vừa hiệu quả, và vì sao người ta vẫn chưa chắc nó học được gì từ thầy. [Bài On-Policy Distillation của Thinking Machines](https://thinkingmachines.ai/blog/on-policy-distillation/)

## Thầy chấm từng token học sinh viết

Chưng cất ở T47 là off-policy: học sinh học trên những câu do thầy viết, nên khi tự viết, nó gặp những trạng thái chưa từng thấy lúc học, và lỗi chồng lên lỗi. Học tăng cường ở T51 là on-policy, học trên chính câu của học sinh, nhưng tín hiệu thưa: một điểm cho hàng nghìn token. Chưng cất on-policy để học sinh tự viết, rồi cho thầy tính xác suất của từng token học sinh đã viết. Mỗi token được thưởng bằng log xác suất của thầy trừ log xác suất của học sinh. Trung bình của đại lượng ngược dấu chính là KL nghịch KL(học sinh‖thầy), cùng loại độ lệch đã gặp ở T73. Theo báo cáo kỹ thuật Qwen3, sau bước chưng cất off-policy đạt 55,0% trên AIME'24, thêm học tăng cường lên 67,6% với 17.920 giờ GPU, còn thêm chưng cất on-policy lên 74,4% với chỉ 1.800 giờ GPU. Thinking Machines làm lại với thầy Qwen3-32B và học sinh Qwen3-8B-Base. Từ mức 60% sau 400 nghìn đề chưng cất off-policy, chưng cất on-policy đưa học sinh lên 70%, và họ ước tính rẻ hơn từ 9 đến 30 lần so với chỉ chưng cất off-policy để đạt cùng mức.

![Biểu đồ cột ba cách hậu huấn luyện Qwen3 8B. Off-policy: AIME'24 55,0%, GPQA-Diamond 55,6%. Thêm học tăng cường: 67,6% và 61,3%, tốn 17.920 giờ GPU. Thêm on-policy: 74,4% và 63,3%, tốn 1.800 giờ GPU.](hinh/t74-chung-cat-on-policy.svg)

## Thầy có thật sự dạy không

Các nghiên cứu năm 2026 bắt đầu hỏi lợi ích đến từ đâu. Một bài tháng 4 thấy chưng cất on-policy chỉ thành công khi học sinh và thầy có lối nghĩ tương thích, và thầy có năng lực mới mà học sinh chưa thấy lúc huấn luyện. Khi thành công, học sinh khớp dần với thầy trên một tập nhỏ những token xác suất cao, chiếm 97% đến 99% khối xác suất. Một bài tháng 8 đi xa hơn: tín hiệu của thầy có nhiều nhiễu, nhiễu tăng theo cỡ thầy, nhưng học sinh hầu như không bị ảnh hưởng. Việc học dồn vào những token có xác suất thấp, và thay mọi điểm của thầy bằng một mức phạt cố định cũng cho kết quả tương đương. Nghĩa là phần lớn lợi ích có thể đến từ việc học sinh tự dẹp các token đuôi, điều không cần thầy. Với Qwen3-1.7B, cách không dùng thầy của họ tăng 35,41 điểm trên AIME24. Chưng cất on-policy học được gì từ thầy, và có mở rộng được cho những bài rất dài không, vẫn là câu hỏi mở. [Bài Does On-Policy Distillation Really Distill?](https://arxiv.org/abs/2608.31046)

```mermaid
%% alt: Ba cách hậu huấn luyện. Off-policy học trên câu trả lời của thầy, nên khi tự viết học sinh gặp trạng thái lạ. Học tăng cường cho học sinh tự viết nhưng chỉ có một điểm cho cả câu, tín hiệu thưa. Chưng cất on-policy cho học sinh tự viết và thầy chấm từng token, tín hiệu dày và đúng ở những trạng thái học sinh thật sự gặp.
flowchart TD
  P[Một đề bài] --> O[Off-policy:<br>học trên câu trả lời của thầy]
  P --> L[Học tăng cường: học sinh tự viết,<br>một điểm cho cả câu]
  P --> D[On-policy: học sinh tự viết,<br>thầy chấm từng token]
  O --> O2[Tự viết thì gặp trạng thái lạ]
  L --> L2[Tín hiệu thưa, cần nhiều lần thử]
  D ==> D2[Tín hiệu dày,<br>đúng chỗ học sinh thật sự đi qua]
```

### Bài T74-E1 · Phần thưởng của từng token

Ở một vị trí, học sinh chọn ba token A, B, C với xác suất (0,5; 0,3; 0,2), còn thầy cho (0,7; 0,25; 0,05). Phần thưởng của mỗi token là ln(thầy) − ln(học sinh). Tính phần thưởng của từng token và KL nghịch Σ học sinh × ln(học sinh / thầy). Token nào bị đẩy xuống mạnh nhất?

<details>
<summary>Lời giải T74-E1</summary>

A: ln(0,7/0,5) ≈ +0,336. B: ln(0,25/0,3) ≈ −0,182. C: ln(0,05/0,2) ≈ −1,386. KL nghịch = 0,5 × (−0,336) + 0,3 × 0,182 + 0,2 × 1,386 ≈ −0,168 + 0,055 + 0,277 ≈ 0,164. C bị đẩy xuống mạnh nhất, vì học sinh cho nó xác suất gấp 4 lần thầy. A được kéo lên. Mỗi token học sinh viết đều nhận một tín hiệu riêng, khác với một điểm cho cả câu như ở T51.

</details>

### Bài T74-E2 · Rẻ hơn bao nhiêu

Học tăng cường tốn 17.920 giờ GPU để đạt 67,6% trên AIME'24, chưng cất on-policy tốn 1.800 giờ để đạt 74,4%. Chi phí chênh nhau bao nhiêu lần? Điểm chênh bao nhiêu? Nếu một giờ GPU giá 2 đô la, mỗi cách tốn bao nhiêu? Vì sao chưng cất on-policy rẻ đến vậy?

<details>
<summary>Lời giải T74-E2</summary>

17.920 / 1.800 ≈ 10 lần. Điểm cao hơn 74,4 − 67,6 = 6,8 điểm. Chi phí: 17.920 × 2 = 35.840 đô la so với 1.800 × 2 = 3.600 đô la. Lý do: mỗi token nhận tín hiệu riêng nên cần ít lần thử hơn nhiều so với một điểm cho cả câu. Thầy chỉ cần một lượt tính xác suất trên câu học sinh đã viết, không phải tự sinh câu. Phép so này lấy từ một báo cáo, với điểm xuất phát tương tự nhưng không hoàn toàn giống nhau.

</details>

### Bài T74-E3 · Không cần thầy

Cách không dùng thầy tăng 35,41 điểm trên AIME24 cho Qwen3-1.7B, tương ứng mức tăng tương đối 263%. Tính điểm trước và sau. Vì sao dẹp các token xác suất thấp có thể giúp nhiều đến vậy? Nối với T52 và T07.

<details>
<summary>Lời giải T74-E3</summary>

Điểm trước ≈ 35,41 / 2,63 ≈ 13,5. Điểm sau ≈ 13,5 + 35,41 ≈ 48,9. Một lời giải dài hàng nghìn token chỉ cần vài token đuôi lạc hướng là sai. Dẹp các token đuôi làm phân phối của học sinh sắc hơn, giống hạ nhiệt độ ở T07, và giống cách học tăng cường mài sắc những gì mô hình đã biết ở T52. Nếu phần lớn lợi ích đến từ đó, thì thầy quan trọng ít hơn người ta tưởng, và cần thí nghiệm có đối chứng để biết học sinh thật sự học được gì mới.

</details>
