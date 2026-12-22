T47 thu nhỏ mô hình bằng chưng cất, T73 nói tinh chỉnh làm mô hình quên điều cũ. Nhưng phần lớn việc tinh chỉnh mô hình ngôn ngữ ngày nay không đụng đến toàn bộ tham số: nó dùng LoRA, giữ nguyên mô hình gốc và chỉ học một bản cập nhật nhỏ. Chương này tính bằng tay LoRA tiết kiệm bao nhiêu, rồi xem nó học được ít hơn tinh chỉnh toàn bộ ở đâu, và vì sao với học tăng cường thì gần như không thiếu gì. [Bài báo LoRA](https://arxiv.org/abs/2106.09685)

## Cập nhật hạng thấp

Một ma trận trọng số W₀ kích thước d × k được giữ nguyên. LoRA học cập nhật ΔW = B × A, với B có kích thước d × r và A có kích thước r × k, hạng r nhỏ hơn d và k rất nhiều. Số tham số cần học là r × (d + k) thay vì d × k. B được khởi tạo bằng 0, nên lúc đầu mô hình giống hệt mô hình gốc. Học xong có thể cộng B × A vào W₀, nên khi chạy không chậm thêm chút nào. Hu và cộng sự năm 2021 áp LoRA cho GPT-3 175B: bộ nhớ GPU khi huấn luyện giảm từ 1,2 TB xuống 350 GB, vì không phải lưu trạng thái của bộ tối ưu Adam cho tham số đã đóng băng. Với r = 4 và chỉ áp cho hai ma trận truy vấn và giá trị, mỗi bản tinh chỉnh chỉ còn 35 MB thay vì 350 GB, nhỏ hơn khoảng 10.000 lần, và huấn luyện nhanh hơn 25%. Một máy giữ một mô hình gốc có thể đổi qua lại rất nhiều bản tinh chỉnh cho từng việc.

![Số tham số cần huấn luyện cho một ma trận 12.288 × 12.288 của GPT-3: tinh chỉnh toàn bộ cần khoảng 151 triệu, LoRA hạng r cần r × 24.576, chẳng hạn 98.304 với r = 4.](hinh/t86-lora.svg)

## LoRA học được bao nhiêu

Năm 2024, Biderman và cộng sự so LoRA với tinh chỉnh toàn bộ trên lập trình và toán. Với cấu hình hạng thấp thông thường, LoRA kém hơn rõ, nhưng giữ được năng lực của mô hình gốc ở các việc khác tốt hơn, tức quên ít hơn; tinh chỉnh toàn bộ học những cập nhật có hạng cao hơn cấu hình LoRA thông thường từ 10 đến 100 lần. Tháng 9 năm 2025, Thinking Machines chỉ ra cách dùng LoRA cho tốt: áp cho mọi lớp, nhất là lớp MLP, chứ không chỉ lớp chú ý, và dùng tốc độ học cao hơn khoảng 10 lần so với tinh chỉnh toàn bộ. Với học tăng cường, LoRA ngang hẳn tinh chỉnh toàn bộ, kể cả khi hạng chỉ bằng 1. Lý do nằm ở lượng thông tin: mỗi lượt học có giám sát cho thông tin theo từng token, còn mỗi lượt học tăng cường chỉ cho khoảng một bit qua lợi thế. Hạng cần thiết cho từng loại dữ liệu là bao nhiêu, như một câu hỏi về dung lượng ở T79, vẫn còn mở. [Bài viết LoRA Without Regret](https://thinkingmachines.ai/blog/lora/)

```mermaid
%% alt: LoRA. Ma trận gốc được giữ nguyên, chỉ học bản cập nhật B nhân A với hạng r nhỏ, nên số tham số giảm từ d nhân k xuống r nhân d cộng k. Với học có giám sát nhiều dữ liệu, LoRA học ít hơn nhưng quên ít hơn. Với học tăng cường, mỗi lượt chỉ cho khoảng một bit, nên LoRA hạng 1 đã ngang tinh chỉnh toàn bộ.
flowchart TD
  W[Ma trận gốc W₀ giữ nguyên] --> L[Học ΔW = B × A, hạng r]
  L ==> P[Tham số: r × d cộng k thay vì d × k]
  P --> S[Học có giám sát nhiều dữ liệu:<br>học ít hơn, quên ít hơn]
  P ==> R[Học tăng cường: khoảng một bit mỗi lượt,<br>hạng 1 đã ngang tinh chỉnh toàn bộ]
```

### Bài T86-E1 · Một ma trận

Một ma trận của GPT-3 có kích thước 12.288 × 12.288. Tinh chỉnh toàn bộ cần học bao nhiêu số? LoRA với r = 4 cần bao nhiêu? Ít hơn bao nhiêu lần? Với r = 64 thì sao?

<details>
<summary>Lời giải T86-E1</summary>

Toàn bộ: 12.288 × 12.288 = 150.994.944, khoảng 151 triệu. LoRA r = 4: 4 × (12.288 + 12.288) = 98.304, ít hơn 150.994.944 / 98.304 = 1.536 lần. LoRA r = 64: 64 × 24.576 = 1.572.864, ít hơn 96 lần. Số tham số của LoRA tăng tuyến tính theo r, còn của ma trận đầy đủ thì cố định, nên với r nhỏ tiết kiệm rất lớn.

</details>

### Bài T86-E2 · Cả mô hình GPT-3

GPT-3 có 96 lớp. LoRA với r = 4 được áp cho hai ma trận, truy vấn và giá trị, ở mỗi lớp. Tính tổng số tham số của LoRA. Mô hình có 175 tỉ tham số; ít hơn bao nhiêu lần? Nếu mỗi tham số lưu bằng 2 byte, bản tinh chỉnh nặng bao nhiêu?

<details>
<summary>Lời giải T86-E2</summary>

96 × 2 × 98.304 = 18.874.368, khoảng 18,9 triệu tham số. 175.000.000.000 / 18.874.368 ≈ 9.270 lần, khớp với con số khoảng 10.000 lần của bài báo. Với 2 byte mỗi tham số: 18.874.368 × 2 ≈ 37,7 triệu byte, khoảng 36 MiB, gần với 35 MB mà bài báo báo cáo. Bản tinh chỉnh nhỏ đến mức có thể giữ hàng trăm bản cạnh một mô hình gốc.

</details>

### Bài T86-E3 · Một bit mỗi lượt

Trong thí nghiệm học tăng cường trên MATH, Thinking Machines dùng khoảng 10.000 bài, mỗi bài lấy 32 lời giải. Nếu mỗi lời giải chỉ cho 1 bit, đúng hay sai, thì tổng cộng có bao nhiêu bit? LoRA hạng 1 trên Llama-3.1-8B có khoảng 3 triệu tham số. Dùng con số 3,6 bit mỗi tham số ở T79 để ước lượng dung lượng của nó. Dung lượng ấy lớn hơn lượng thông tin bao nhiêu lần?

<details>
<summary>Lời giải T86-E3</summary>

10.000 × 32 = 320.000 bit. Dung lượng: 3.000.000 × 3,6 = 10.800.000 bit, lớn hơn khoảng 10.800.000 / 320.000 ≈ 34 lần. Học tăng cường cho quá ít thông tin để lấp đầy ngay cả LoRA hạng 1, nên hạng cao không giúp gì thêm. Học có giám sát thì khác: mỗi lời giải mẫu dài hàng nghìn token cho thông tin ở từng token, nên cần hạng cao hơn.

</details>
