T35 và T58 hỏi phép thử đo được gì khi mô hình có thể đã thấy đề. ARC-AGI đi theo hướng khác: mỗi bài là một quy luật mới, học từ vài ví dụ, chỉ cần những hiểu biết nền mà trẻ nhỏ cũng có. Chollet đưa ra phép thử này năm 2019 để đo trí tuệ linh hoạt, tức khả năng thích nghi với cái chưa từng gặp. Đây là một trong những phép thử khó nhất với AI hiện nay, và chương này tính bằng tay cách nó chấm điểm. [Báo cáo kỹ thuật ARC Prize 2025](https://arxiv.org/abs/2601.10904)

## ARC-AGI-2: học quy luật từ vài ví dụ

Mỗi bài cho vài cặp lưới đầu vào và đầu ra, lưới tối đa 30 × 30 ô với 10 màu, và người giải phải tìm ra quy luật biến đổi để áp cho lưới mới. Mỗi bài là duy nhất nên không thể học thuộc. ARC-AGI-2, ra năm 2025, giữ cách ra đề ấy nhưng khó hơn: mọi bài đều được ít nhất hai người bình thường, không phải chuyên gia, giải được, tính gộp thì 66% số lượt làm từng cặp kiểm tra là đúng, và mỗi bài mất trung bình 2,7 phút. Cuộc thi ARC Prize 2025 có 1.455 đội với 15.154 bài nộp; điểm cao nhất là 24% trên tập riêng, với chi phí 0,20 đô la mỗi bài. Chủ đề nổi bật của năm là vòng tinh chỉnh: cho hệ thống thử, nhận phản hồi rồi sửa, lặp nhiều lần cho từng bài. Một vòng như thế đưa Gemini 3 Pro từ 31% với 0,81 đô la mỗi bài lên 54% với 31 đô la mỗi bài. Báo cáo đánh giá khoảng cách về độ chính xác giờ chủ yếu là chuyện kỹ thuật, còn khoảng cách về hiệu quả vẫn cần ý tưởng khoa học mới. [Bài báo ARC-AGI-2](https://arxiv.org/abs/2505.11831)

![Độ chính xác trên ARC-AGI-2 theo chi phí mỗi bài: giải Kaggle cao nhất 24% với 0,20 đô la, Gemini 3 Pro 31% với 0,81 đô la, thêm vòng tinh chỉnh 54% với 31 đô la; người thử làm đúng 66% số lượt.](hinh/t85-arc-agi.svg)

## ARC-AGI-3: trò chơi chưa ai chỉ luật

ARC-AGI-3, công bố tháng 3 năm 2026, chuyển sang các trò chơi tương tác theo lượt: không có hướng dẫn, người chơi phải tự khám phá, đoán mục tiêu, dựng mô hình về cách môi trường vận hành, rồi lập kế hoạch. Người giải được 100% số môi trường, còn các hệ thống AI hàng đầu lúc đó đạt dưới 1%. Điểm không chỉ tính qua màn hay không mà tính hiệu quả: với mỗi màn, lấy số hành động của người chia cho số hành động của AI, rồi bình phương, để phạt nặng lời giải lãng phí. Nhóm tác giả cũng thấy kết quả phân cực: ở một môi trường, Opus 4.6 đạt 0% khi tự chơi nhưng 97,1% với một bộ khung viết tay riêng cho nó, còn ở môi trường khác vẫn 0% dù có khung. Trong năm 2026, một số nhóm báo cáo hệ thống tự dựng mô hình thế giới dưới dạng chương trình đạt điểm tối đa trên 25 trò chơi công khai, nhưng tập riêng khó hơn và cố ý khác tập công khai. Một hệ thống thích nghi với cái mới hiệu quả như người, không cần ai viết khung riêng, vẫn là câu hỏi mở. [Bài báo ARC-AGI-3](https://arxiv.org/abs/2603.24621)

```mermaid
%% alt: Chuỗi phép thử ARC-AGI. ARC-AGI-1 và 2 cho vài cặp lưới để tìm quy luật; năm 2025, điểm cao nhất trong cuộc thi là 24%, và vòng tinh chỉnh nâng điểm nhưng tăng chi phí. ARC-AGI-3 năm 2026 là trò chơi tương tác không hướng dẫn, chấm theo hiệu quả hành động so với người, bình phương; người giải được hết, AI ban đầu dưới 1%.
flowchart TD
  A[ARC-AGI-1 và 2:<br>tìm quy luật từ vài cặp lưới] --> P[ARC Prize 2025: cao nhất 24%,<br>0,20 đô la mỗi bài]
  P --> R[Vòng tinh chỉnh: 31% lên 54%,<br>chi phí gấp khoảng 38 lần]
  A ==> T[ARC-AGI-3: trò chơi không hướng dẫn]
  T --> S[Chấm theo hiệu quả so với người, bình phương]
  S ==> O[Người 100%, AI ban đầu dưới 1%:<br>thích nghi hiệu quả vẫn còn mở]
```

### Bài T85-E1 · Chấm điểm bằng hiệu quả

Ở một màn của ARC-AGI-3, người cần 10 hành động. Tính điểm của màn ấy, bằng (số hành động của người / số hành động của AI) bình phương, nếu AI cần 10, 20 và 100 hành động. Nếu chấm tuyến tính, không bình phương, thì AI cần 20 hành động được bao nhiêu?

<details>
<summary>Lời giải T85-E1</summary>

10 hành động: (10/10)² = 1, tức 100%. 20 hành động: (10/20)² = 0,25, tức 25%. 100 hành động: (10/100)² = 0,01, tức 1%. Chấm tuyến tính, 20 hành động được 10/20 = 50%. Bình phương làm điểm giảm nhanh khi AI lãng phí: gấp đôi số hành động của người chỉ còn một phần tư điểm. Phép thử muốn đo không chỉ giải được hay không mà còn giải hiệu quả như người hay không.

</details>

### Bài T85-E2 · Cái giá của vòng tinh chỉnh

Gemini 3 Pro đạt 31% với 0,81 đô la mỗi bài; thêm vòng tinh chỉnh, 54% với 31 đô la mỗi bài. Chi phí tăng bao nhiêu lần, điểm tăng bao nhiêu? Với 120 bài, tổng chi phí mỗi cách là bao nhiêu, và mỗi bài giải đúng thêm tốn bao nhiêu?

<details>
<summary>Lời giải T85-E2</summary>

31 / 0,81 ≈ 38 lần, điểm tăng 54 − 31 = 23 điểm. Với 120 bài: 120 × 0,81 ≈ 97 đô la so với 120 × 31 = 3.720 đô la. Số bài đúng: 120 × 0,31 ≈ 37 so với 120 × 0,54 ≈ 65, thêm khoảng 27,6 bài. Mỗi bài đúng thêm tốn khoảng (3.720 − 97) / 27,6 ≈ 131 đô la. Giống T46: nghĩ lâu hơn có tác dụng, nhưng mỗi điểm thêm đắt dần.

</details>

### Bài T85-E3 · Độ dài của suy nghĩ

Với cùng một bài ARC-AGI-1, Gemini 3 Pro dùng 96 token suy luận, còn Gemini 3 Deep Think dùng 138.000 token. Tỉ lệ là bao nhiêu lần? Một người giải bài ARC-AGI-2 trung bình mất 2,7 phút. Vì sao báo cáo nói khoảng cách về hiệu quả mới là phần khó?

<details>
<summary>Lời giải T85-E3</summary>

138.000 / 96 ≈ 1.438 lần. Chế độ suy nghĩ sâu dùng nhiều token hơn hẳn ngay cả khi bài không cần. Người giải một bài mới trong vài phút, với rất ít thử sai. Máy có thể đuổi kịp độ chính xác bằng cách thử nhiều hơn, tốn nhiều tiền hơn, đó là chuyện kỹ thuật. Nhưng học một quy luật mới từ vài ví dụ với ít công sức như người là điều chưa ai biết cách làm, nên cần ý tưởng mới.

</details>
