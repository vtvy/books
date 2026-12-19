Hai mô hình được huấn luyện riêng, với kiến trúc khác nhau, dữ liệu khác nhau, thậm chí một mô hình nhìn ảnh còn một mô hình đọc chữ. Chúng có học ra cùng một cách biểu diễn thế giới không? Huh và cộng sự năm 2024 cho rằng có, và càng lớn thì càng giống nhau. Họ gọi điểm hội tụ đó là biểu diễn Platon, theo ý niệm của Platon về một thực tại lý tưởng. Theo nghĩa nào điều này đúng vẫn là một câu hỏi lý thuyết còn mở. [Bài báo The Platonic Representation Hypothesis](https://arxiv.org/abs/2405.07987)

## Đo hai biểu diễn giống nhau đến đâu

Hai mô hình không dùng chung hệ tọa độ, nên không thể so vectơ của chúng trực tiếp. Nhưng có thể so xem với mỗi điểm dữ liệu, những điểm nào nằm gần nó. Nhóm tác giả dùng thước đo láng giềng chung: với mỗi điểm, lấy k điểm gần nhất theo độ tương đồng cosine ở T08 trong mô hình A và trong mô hình B, đếm số điểm có mặt ở cả hai tập, rồi chia cho k. Lấy trung bình trên mọi điểm được một số từ 0 tới 1. Với các mô hình thị giác, họ dùng k = 10 trên 1.000 ảnh của bộ Places-365, so 78 mô hình. Những mô hình giải được nhiều bài trong bộ đánh giá VTAB thì giống nhau hơn.

![Hai khung, mô hình A và mô hình B, mỗi khung đặt sáu từ: mèo, chó, hổ, xe, tàu, máy bay. Vị trí khác nhau, nhưng ở cả hai khung, ba con vật nằm một góc và ba phương tiện nằm một góc khác.](hinh/t72-bieu-dien-chung.svg)

## Ảnh và chữ cũng gặp nhau

Với cặp ảnh và chú thích trong bộ WIT, nhóm tác giả lấy 1.024 mẫu, đưa ảnh vào mô hình thị giác và chú thích vào mô hình ngôn ngữ, rồi đo láng giềng chung với k = 10. Hai mô hình chưa từng thấy dữ liệu của nhau, khác với CLIP ở T28 được huấn luyện để ghép ảnh với chữ. Vậy mà mô hình ngôn ngữ càng giỏi, đo bằng 1 trừ số bit trên mỗi byte văn bản, thì càng giống mô hình thị giác, theo một đường gần thẳng. Nhóm tác giả cũng nêu giới hạn: còn nhiều điều chưa giải thích được, và những mô hình chuyên cho một việc hẹp có thể không hội tụ.

```mermaid
%% alt: Giả thuyết biểu diễn Platon. Cùng một thế giới sinh ra ảnh và chữ. Mô hình thị giác học từ ảnh, mô hình ngôn ngữ học từ chữ. Khi cả hai lớn hơn và giỏi hơn, khoảng cách giữa các điểm dữ liệu trong hai mô hình càng giống nhau, hướng tới một biểu diễn chung.
flowchart TD
  W[Cùng một thế giới] --> I[Ảnh]
  W --> T[Chữ]
  I --> V[Mô hình thị giác]
  T --> L[Mô hình ngôn ngữ]
  V ==> P[Lớn hơn, giỏi hơn:<br>khoảng cách giữa các điểm càng giống nhau]
  L ==> P
```

### Bài T72-E1 · Láng giềng gần nhất

Tọa độ hai mô hình. Mô hình A: mèo (1; 1), chó (1,6; 1,3), hổ (1,3; 2,2), xe (4; 1), tàu (4,6; 1,6), máy bay (5; 3). Mô hình B: mèo (1,5; 4), chó (1; 4,6), hổ (2,2; 4,3), xe (4,2; 1,2), tàu (4; 2), máy bay (5,2; 1,6). Dùng khoảng cách thẳng, tìm láng giềng gần nhất của mỗi từ trong từng mô hình. Tính điểm láng giềng chung với k = 1.

<details>
<summary>Lời giải T72-E1</summary>

Mô hình A: mèo → chó, chó → mèo, hổ → chó, xe → tàu, tàu → xe, máy bay → tàu. Mô hình B: mèo → hổ, chó → mèo, hổ → mèo, xe → tàu, tàu → xe, máy bay → xe. Trùng ở chó, xe và tàu: 3 trên 6 từ. Điểm là 3 / 6 = 0,5. Ví dụ: trong A, mèo cách chó √(0,36 + 0,09) ≈ 0,67 và cách hổ √(0,09 + 1,44) ≈ 1,24, nên láng giềng gần nhất là chó.

</details>

### Bài T72-E2 · Đổi k

Tính lại điểm láng giềng chung với k = 2 cho cùng hai mô hình. Vì sao điểm thay đổi? Với 1.000 điểm và k = 10, nếu hai mô hình xếp láng giềng ngẫu nhiên, điểm kỳ vọng khoảng bao nhiêu?

<details>
<summary>Lời giải T72-E2</summary>

Với k = 2, mỗi con vật có hai láng giềng là hai con vật còn lại, và mỗi phương tiện có hai láng giềng là hai phương tiện còn lại, ở cả hai mô hình. Điểm là 6 / 6 = 1. Hai mô hình đồng ý về nhóm nhưng không đồng ý về thứ tự trong nhóm, nên k nhỏ nhìn chi tiết hơn còn k lớn nhìn cấu trúc lớn hơn. Ngẫu nhiên: mỗi láng giềng của A có xác suất khoảng k / (n − 1) = 10 / 999 ≈ 1% nằm trong tập của B, nên điểm kỳ vọng khoảng 0,01. Mọi điểm cao hơn rõ rệt mức này đều cho thấy hai mô hình giống nhau thật.

</details>

### Bài T72-E3 · So bao nhiêu cặp

Với 78 mô hình thị giác, có bao nhiêu cặp mô hình để so? Vì sao việc mô hình ngôn ngữ và mô hình thị giác giống nhau lại đáng ngạc nhiên hơn việc CLIP ghép được ảnh với chữ ở T28? Liên hệ với T33.

<details>
<summary>Lời giải T72-E3</summary>

78 × 77 / 2 = 3.003 cặp. CLIP được huấn luyện chính để đặt ảnh và chú thích của nó gần nhau, nên việc chúng gần nhau là mục tiêu. Mô hình ngôn ngữ và mô hình thị giác ở đây được huấn luyện riêng, không thấy dữ liệu của nhau, nên nếu chúng vẫn đo khoảng cách giống nhau thì có lẽ cả hai đang học cùng một cấu trúc của thế giới. Nếu điều đó đúng, các đặc trưng mà T33 tìm thấy trong một mô hình có thể cũng có mặt ở mô hình khác. Giống nhau theo nghĩa nào và đến mức nào vẫn chưa ai trả lời trọn.

</details>
