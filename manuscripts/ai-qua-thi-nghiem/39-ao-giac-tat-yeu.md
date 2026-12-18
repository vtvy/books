T19 đo ảo giác và độ hiệu chuẩn. Bài này hỏi câu khó hơn: có thể loại bỏ hoàn toàn ảo giác không? Hai bài báo của Kalai và cộng sự trả lời bằng thống kê. Thứ nhất, một mô hình ngôn ngữ được hiệu chuẩn tốt phải bịa với một tỷ lệ tối thiểu ở một loại sự thật nhất định. Thứ hai, cách chấm điểm phổ biến hiện nay thưởng cho việc đoán bừa. [Bài báo Calibrated Language Models Must Hallucinate](https://arxiv.org/abs/2311.14648)

## Một giới hạn thống kê

Có những sự thật “tùy ý”, không suy ra được từ quy luật nào, như ngày sinh của một người bình thường. Năm 2023, Kalai và Vempala chứng minh rằng với loại sự thật này, một mô hình được huấn luyện trước và được hiệu chuẩn sẽ sinh ra ảo giác với xác suất gần bằng ước lượng Good-Turing. Đó là số sự thật chỉ xuất hiện đúng một lần trong dữ liệu, chia cho tổng số lần nhắc tới sự thật loại đó. Kết luận này đúng cả khi dữ liệu huấn luyện không có lỗi nào.

Ví dụ, dữ liệu có 10.000 lần nhắc tới ngày sinh, trong đó 2.000 người chỉ được nhắc đúng một lần. Ước lượng Good-Turing là 2.000 / 10.000 = 20%. Một mô hình hiệu chuẩn tốt sẽ bịa khoảng 20% khi viết về ngày sinh kiểu này. Lý do trực giác: nếu nhiều người chỉ xuất hiện một lần, hẳn còn rất nhiều người chưa xuất hiện lần nào, và mô hình hiệu chuẩn phải dành xác suất cho họ. Ngược lại, không có lý do thống kê nào buộc mô hình bịa những sự thật xuất hiện nhiều lần. Muốn giảm ảo giác ở loại sự thật hiếm, cần huấn luyện thêm sau giai đoạn huấn luyện trước, chẳng hạn dạy mô hình nói “không biết”.

## Cách chấm điểm thưởng cho đoán bừa

Năm 2025, Kalai, Nachum, Vempala và Zhang chỉ ra một nguyên nhân khác. Hầu hết bài kiểm tra chấm đúng hoặc sai, và câu “không biết” được 0 điểm. Nếu mô hình đoán với xác suất đúng p, điểm kỳ vọng là p, luôn lớn hơn 0. Vậy cách tối ưu theo bảng xếp hạng là luôn đoán. Các tác giả đề xuất nêu rõ ngưỡng t trong đề: đúng được 1 điểm, sai bị trừ t / (1 − t) điểm, “không biết” được 0 điểm. Điểm kỳ vọng khi trả lời là p − (1 − p) × t / (1 − t), lớn hơn 0 khi và chỉ khi p > t. [Bài báo Why Language Models Hallucinate](https://arxiv.org/abs/2509.04664)

![Hai đường điểm kỳ vọng theo độ tự tin p. Với chấm đúng sai, đường đi từ 0 lên 1 và luôn trên mức “không biết” bằng 0. Với phạt 3 điểm, t = 0,75, đường đi từ −3 lên 1 và cắt mức 0 ở p = 0,75.](hinh/t39-cham-diem.svg)

```mermaid
%% alt: Quyết định trả lời khi có ngưỡng t. Mô hình nhận câu hỏi và ước lượng xác suất p rằng câu trả lời của nó đúng. Nếu p lớn hơn t, nó trả lời. Nếu không, nó nói không biết và được 0 điểm thay vì có thể bị trừ t chia 1 trừ t điểm.
flowchart TD
  Q[Câu hỏi] --> P[Ước lượng p,<br>xác suất đúng] --> D{p > t?}
  D -->|có| A([Trả lời])
  D -.->|không| N([Nói “không biết”, 0 điểm])
```

### Bài T39-E1 · Ước lượng Good-Turing

Dữ liệu có 50.000 lần nhắc tới ngày sinh, trong đó 6.000 người chỉ được nhắc một lần. Ước lượng tỷ lệ ảo giác tối thiểu. Nếu thêm dữ liệu thành 100.000 lần nhắc và số người chỉ được nhắc một lần giảm còn 4.000 thì sao?

<details>
<summary>Lời giải T39-E1</summary>

6.000 / 50.000 = 12%. Sau khi thêm dữ liệu: 4.000 / 100.000 = 4%. Thêm dữ liệu giảm giới hạn này khi nó biến những sự thật hiếm thành sự thật được nhắc nhiều lần. Nhưng với sự thật thật sự hiếm, như ngày sinh của người ít ai biết, giới hạn vẫn còn.

</details>

### Bài T39-E2 · Trả lời hay nói không biết

Mô hình tin câu trả lời đúng với xác suất 0,6. Tính điểm kỳ vọng khi trả lời với: chấm đúng sai, chấm có phạt t = 0,5 và chấm có phạt t = 0,75. Mỗi trường hợp nên trả lời hay nói “không biết”?

<details>
<summary>Lời giải T39-E2</summary>

Đúng sai: 0,6, nên trả lời. t = 0,5, phạt 1 điểm: 0,6 − 0,4 = 0,2, vẫn nên trả lời. t = 0,75, phạt 3 điểm: 0,6 − 0,4 × 3 = −0,6, nên nói “không biết”. Với ngưỡng t nêu rõ, mô hình hiệu chuẩn tốt chỉ cần so p với t.

</details>

### Bài T39-E3 · Hai mô hình trên bảng xếp hạng

Mô hình A trả lời mọi câu, đúng 70%, sai 30%. Mô hình B trả lời 60% số câu với độ đúng 95%, tức đúng 57% và sai 3%, còn lại nói “không biết”. Tính điểm của hai mô hình với chấm đúng sai và với chấm có phạt t = 0,75.

<details>
<summary>Lời giải T39-E3</summary>

Đúng sai: A được 70%, B được 57%, nên A đứng đầu. Có phạt 3 điểm: A được 0,70 − 0,30 × 3 = −0,20. B được 0,57 − 0,03 × 3 = 0,48. B đứng đầu. Cách chấm quyết định mô hình nào được coi là tốt hơn, và cách chấm đúng sai đẩy các nhóm phát triển về phía mô hình đoán bừa.

</details>
