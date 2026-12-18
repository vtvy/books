T27 và T46 cho thấy bộ kiểm làm mô hình suy luận mạnh hơn nhiều. Với toán học, bộ kiểm mạnh nhất là chứng minh hình thức: chứng minh viết trong một ngôn ngữ như Lean, và một chương trình kiểm từng bước một cách chắc chắn. Năm 2024, hai hệ thống của Google DeepMind là AlphaProof và AlphaGeometry 2 đạt mức huy chương bạc ở Olympic Toán học Quốc tế. Bài này tính tay kết quả đó và vì sao bộ kiểm hình thức quan trọng. [Bài viết của Google DeepMind về AlphaProof và AlphaGeometry 2](https://deepmind.google/discover/blog/ai-achieves-silver-medal-standard-solving-international-mathematical-olympiad-problems/)

## Kết quả ở IMO 2024

Các bài thi được người dịch thủ công sang Lean trước. AlphaProof giải hai bài đại số và một bài số học, trong đó có bài khó nhất của kỳ thi, bài chỉ có năm thí sinh giải được. AlphaGeometry 2 giải bài hình học trong 19 giây sau khi nhận bản hình thức hóa. Tổng cộng bốn trên sáu bài, mỗi bài đạt điểm tối đa, được 28 trên 42 điểm. Ngưỡng huy chương vàng năm đó là 29 điểm, và 58 trên 609 thí sinh đạt mức này. Thí sinh làm bài trong hai buổi, mỗi buổi 4,5 giờ. Hệ thống giải một bài trong vài phút, nhưng mất tới ba ngày cho các bài khác.

AlphaProof học bằng cách tự chứng minh hoặc bác bỏ hàng triệu mệnh đề trong nhiều tuần trước kỳ thi. Mỗi chứng minh được Lean xác nhận lại được dùng để huấn luyện tiếp mô hình. Đây là vòng học tăng cường với bộ kiểm ở T27, nhưng bộ kiểm không bao giờ chấp nhận một chứng minh sai.

```mermaid
%% alt: Vòng học của AlphaProof. Một bài toán viết bằng lời được dịch sang mệnh đề Lean. Mô hình đề xuất các bước chứng minh. Trình kiểm Lean kiểm từng bước. Nếu chứng minh hoàn chỉnh và đúng, nó được dùng để huấn luyện lại mô hình. Nếu sai, mô hình tìm hướng khác.
flowchart TD
  P[Bài toán bằng lời] --> F[Dịch sang mệnh đề Lean]
  F --> M[Mô hình đề xuất<br>các bước chứng minh]
  M --> L{Trình kiểm Lean}
  L ==>|đúng hoàn toàn| T[Huấn luyện lại mô hình]
  L -.->|sai| M
  T --> N([Bài tiếp theo])
```

## Bộ kiểm chắc chắn và chỗ còn hở

Một chứng minh viết bằng lời có thể có lỗi nhỏ mà người chấm bỏ sót, như ảo giác ở T19 và T39. Chứng minh Lean thì hoặc đúng, hoặc bị từ chối. Đây là điều mà các bài lập kế hoạch ở T49 thiếu: mô hình ngôn ngữ đề xuất, còn một chương trình kiểm chắc chắn. Chỗ còn hở chuyển sang bước dịch. Nếu mệnh đề Lean được dịch sai so với đề bài, chứng minh đúng hoàn toàn nhưng chứng minh một điều khác. Ở IMO 2024, bước dịch này vẫn do con người làm.

### Bài T53-E1 · Đọc bảng điểm

Mỗi bài IMO tối đa 7 điểm. Vì sao 28 điểm nghĩa là bốn bài được giải trọn vẹn? Bao nhiêu phần trăm thí sinh đạt huy chương vàng năm 2024? Hệ thống thiếu bao nhiêu điểm để đạt vàng?

<details>
<summary>Lời giải T53-E1</summary>

4 × 7 = 28, và bài viết nói mỗi bài giải được đều đạt điểm tối đa, hai bài còn lại 0 điểm. Tỷ lệ huy chương vàng: 58 / 609 ≈ 9,5%. Hệ thống thiếu 29 − 28 = 1 điểm. Tuy vậy, nó không làm trong cùng điều kiện với thí sinh, xem bài tiếp theo.

</details>

### Bài T53-E2 · So sánh công bằng

Thí sinh có 2 × 4,5 giờ cho cả sáu bài. Hệ thống mất tới ba ngày cho một số bài, và đề được người dịch sang Lean trước. Ba ngày gấp bao nhiêu lần thời gian thi? Kể hai điểm khiến so sánh với thí sinh chưa hoàn toàn công bằng.

<details>
<summary>Lời giải T53-E2</summary>

Ba ngày là 72 giờ, gấp 72 / 9 = 8 lần toàn bộ thời gian thi. Hai điểm: hệ thống được dùng nhiều thời gian hơn hẳn, và không phải tự đọc đề bằng lời vì con người đã hình thức hóa đề. Như ở T35 và T37, cần đọc kỹ điều kiện đánh giá trước khi so sánh với người.

</details>

### Bài T53-E3 · Vì sao cần bộ kiểm hình thức

Một chứng minh bằng lời gồm 50 bước, mỗi bước đúng với xác suất 99%, độc lập. Tính xác suất cả chứng minh đúng. Với bộ kiểm Lean, xác suất chấp nhận một chứng minh sai bằng bao nhiêu? Rủi ro còn lại nằm ở đâu?

<details>
<summary>Lời giải T53-E3</summary>

0,99⁵⁰ ≈ 0,605, tức khoảng 40% chứng minh dài có ít nhất một bước sai. Với Lean, một chứng minh có bước sai bị từ chối, nên xác suất chấp nhận chứng minh sai coi như bằng 0, trừ khi chính trình kiểm có lỗi. Rủi ro còn lại là mệnh đề Lean không khớp với đề bài. Vì vậy việc dịch đề sang ngôn ngữ hình thức là một bài toán khó của riêng nó.

</details>
