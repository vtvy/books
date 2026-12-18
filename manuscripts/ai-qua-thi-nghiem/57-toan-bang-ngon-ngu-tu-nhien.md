T53 dừng ở IMO 2024, khi hệ thống cần người dịch đề sang Lean và mất tới ba ngày cho một bài. Một năm sau, kết quả thay đổi rõ rệt. Ở IMO 2025, một phiên bản nâng cao của Gemini Deep Think đạt mức huy chương vàng khi làm bài hoàn toàn bằng ngôn ngữ tự nhiên, trong thời gian thi. Bài này so hai năm và tính tay câu hỏi mới nảy sinh: ai chấm các chứng minh viết bằng lời. [Bài viết của Google DeepMind về Gemini Deep Think ở IMO 2025](https://deepmind.google/blog/advanced-version-of-gemini-with-deep-think-officially-achieves-gold-medal-standard-at-the-international-mathematical-olympiad/)

## Từ Lean sang ngôn ngữ tự nhiên

Năm 2025, mô hình đọc thẳng đề chính thức, viết chứng minh bằng lời, và làm xong trong giới hạn 4,5 giờ của mỗi buổi thi. Nó giải trọn vẹn 5 trên 6 bài, được 35 trên 42 điểm. Bài làm được các giám khảo của IMO chấm chính thức. Khoảng 8% thí sinh đạt huy chương vàng mỗi năm. So với năm 2024: không còn bước dịch sang Lean, thời gian từ vài ngày xuống vài giờ, và điểm từ 28 lên 35. AI Index 2026 ghi lại cùng lúc hai điều: AI giành huy chương vàng IMO, nhưng vẫn chưa đọc giờ trên đồng hồ một cách đáng tin. [AI Index 2026, Stanford HAI](https://hai.stanford.edu/ai-index/2026-ai-index-report)

## Ai chấm chứng minh

Bỏ Lean nghĩa là bỏ bộ kiểm chắc chắn ở T53. Chứng minh bằng lời phải do người chấm, mà người chấm giỏi thì ít. Luong và cộng sự năm 2025 xây bộ IMO-Bench để đo và chấm tự động: IMO-AnswerBench có 400 bài có đáp số ngắn, IMO-ProofBench chấm chứng minh theo hướng dẫn chi tiết, và IMO-GradingBench có 1.000 lượt chấm của người. Mô hình đạt 80,0% trên AnswerBench và 65,7% trên phần nâng cao của ProofBench, hơn mô hình tốt nhất không phải Gemini 42,4 điểm ở phần này. Theo AI Index 2026, điểm của bộ chấm tự động khớp với điểm của chuyên gia với hệ số tương quan Pearson 0,96 ở phần cơ bản và 0,93 ở phần nâng cao. Các tác giả vẫn khuyên người kiểm lại khi kết quả quan trọng. [Bài báo Towards Robust Mathematical Reasoning](https://arxiv.org/abs/2511.01846)

```mermaid
%% alt: Hai cách kiểm một chứng minh. Đường hình thức: dịch đề sang Lean, mô hình viết chứng minh Lean, trình kiểm Lean cho kết quả chắc chắn. Đường ngôn ngữ tự nhiên: mô hình đọc thẳng đề, viết chứng minh bằng lời, bộ chấm tự động cho điểm gần với chuyên gia, và người kiểm lại khi kết quả quan trọng.
flowchart TD
  P[Đề bài chính thức] --> F[Dịch sang Lean]
  F --> L[Chứng minh Lean]
  L ==> K[Trình kiểm Lean:<br>đúng hoặc bị từ chối]
  P --> N[Chứng minh bằng lời]
  N --> A[Bộ chấm tự động:<br>tương quan 0,93 đến 0,96 với chuyên gia]
  A -.->|kết quả quan trọng| H[Người kiểm lại]
```

### Bài T57-E1 · Hai năm, hai con số

Tính tỷ lệ điểm năm 2024 và năm 2025. Mỗi bài tối đa 7 điểm: mỗi năm hệ thống giải trọn bao nhiêu bài? Nếu năm 2024 mất tới 72 giờ cho một bài, giới hạn 4,5 giờ năm 2025 ngắn hơn bao nhiêu lần?

<details>
<summary>Lời giải T57-E1</summary>

2024: 28 / 42 ≈ 66,7%, tức 4 bài trọn vẹn. 2025: 35 / 42 ≈ 83,3%, tức 5 bài trọn vẹn. 72 / 4,5 = 16 lần. Năm 2025 hệ thống còn tự đọc đề, nên so sánh với thí sinh công bằng hơn nhiều so với điều đã bàn ở T53-E2.

</details>

### Bài T57-E2 · Tương quan 0,96 nghĩa là gì

Bình phương hệ số tương quan cho biết bao nhiêu phần biến động của điểm chuyên gia được bộ chấm tự động giải thích. Tính cho r = 0,96 và r = 0,93. Tương quan cao có đảm bảo bộ chấm đúng với từng bài không?

<details>
<summary>Lời giải T57-E2</summary>

0,96² ≈ 0,92 và 0,93² ≈ 0,86. Bộ chấm giải thích khoảng 92% và 86% biến động của điểm chuyên gia. Tương quan cao chỉ nói hai bộ điểm đi cùng nhau trên tổng thể. Nó không đảm bảo từng bài được chấm đúng: một bộ chấm có thể đúng trung bình mà vẫn chấm sai một số bài, nhất là bài có lỗi tinh vi. Đó là lý do người vẫn kiểm lại khi kết quả quan trọng.

</details>

### Bài T57-E3 · Lọt lưới ở quy mô lớn

Một mô hình viết 1.000 chứng minh, trong đó 30% có lỗi. Bộ chấm tự động chấp nhận nhầm 2% số chứng minh có lỗi. Có bao nhiêu chứng minh sai được chấp nhận? So với trình kiểm Lean thì sao?

<details>
<summary>Lời giải T57-E3</summary>

Số chứng minh có lỗi: 0,3 × 1.000 = 300. Số bị chấp nhận nhầm: 0,02 × 300 = 6. Với trình kiểm Lean, con số này bằng 0, miễn là mệnh đề Lean được dịch đúng. Đây là đánh đổi giữa hai đường: ngôn ngữ tự nhiên nhanh và không cần dịch, nhưng bộ kiểm không chắc chắn. Nếu dùng chứng minh được chấp nhận để huấn luyện tiếp, như ở T53, 6 chứng minh sai đó có thể dạy mô hình những lỗi tinh vi.

</details>
