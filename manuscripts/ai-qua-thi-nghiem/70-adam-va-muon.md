T02 và T67 dùng gradient descent với một tốc độ học chung cho mọi tham số. Nhưng gần như mọi mô hình ngôn ngữ lớn được huấn luyện bằng Adam hoặc biến thể AdamW, mỗi tham số có tốc độ học riêng. Trên transformer, SGD, tức gradient descent ngẫu nhiên thường, kém Adam rõ rệt, và lý do vẫn chưa rõ. Từ năm 2025, một bộ tối ưu mới là Muon bắt đầu vượt AdamW ở quy mô lớn. Bài này tính tay một bước của Adam và đọc lời giải thích hiện có. [Bài báo Adam: A Method for Stochastic Optimization](https://arxiv.org/abs/1412.6980)

## Một bước của Adam

Kingma và Ba năm 2014 đề xuất Adam. Với gradient g ở bước t, Adam giữ hai trung bình trượt cho từng tham số: m = β₁ m + (1 − β₁) g, trung bình của gradient, và v = β₂ v + (1 − β₂) g², trung bình của bình phương gradient. Vì m và v bắt đầu từ 0, chúng được hiệu chỉnh: m̂ = m / (1 − β₁^t) và v̂ = v / (1 − β₂^t). Bước cập nhật là θ ← θ − α m̂ / (√v̂ + ε). Giá trị mặc định là α = 0,001, β₁ = 0,9, β₂ = 0,999 và ε = 10⁻⁸. Phép chia cho √v̂ làm mỗi tham số có cỡ bước riêng: tham số có gradient lớn đi bước nhỏ lại, tham số có gradient nhỏ đi bước lớn lên.

```mermaid
%% alt: Một bước của Adam. Từ gradient, Adam cập nhật trung bình của gradient và trung bình của bình phương gradient, hiệu chỉnh cả hai vì chúng bắt đầu từ 0, rồi chia trung bình gradient cho căn của trung bình bình phương. Kết quả là mỗi tham số có cỡ bước riêng.
flowchart TD
  G[Gradient g của từng tham số] --> M[m: trung bình trượt của g]
  G --> V[v: trung bình trượt của g bình phương]
  M --> H[Hiệu chỉnh vì bắt đầu từ 0:<br>m̂ và v̂]
  V --> H
  H ==> S[Bước = α nhân m̂ chia căn v̂]
  S ==> R[Mỗi tham số có cỡ bước riêng]
```

## Vì sao transformer cần Adam

Zhang và cộng sự năm 2024 đưa ra một lời giải thích qua ma trận Hessian ở T67. Trong transformer, độ cong khác nhau rất nhiều giữa các khối tham số, như các lớp attention, các lớp MLP và lớp nhúng. Họ gọi đó là tính không đồng nhất giữa các khối. SGD chỉ có một tốc độ học, nên tốc độ học ấy phải đủ nhỏ cho khối dốc nhất, và các khối phẳng gần như không nhúc nhích. Trên các bài không có tính không đồng nhất này, SGD làm ngang Adam. Đây mới là phân tích ban đầu, chưa phải một định lý đầy đủ. [Bài báo Why Transformers Need Adam: A Hessian Perspective](https://arxiv.org/abs/2402.16788)

![Ba đường khoảng cách tới đáy trên thang log qua 100 bước. Với một tốc độ học chung 0,019, khối phẳng có độ cong 1 chỉ giảm còn khoảng 0,15, khối dốc có độ cong 100 giảm nhanh. Với tốc độ học riêng cho từng khối, cả hai khối giảm rất nhanh.](hinh/t70-hai-khoi.svg)

Muon, do Jordan và cộng sự đề xuất năm 2024, đi xa hơn: nó coi mỗi ma trận trọng số là một khối và cập nhật bằng gradient có quán tính đã được trực giao hóa, tính gần đúng bằng phép lặp Newton–Schulz. Liu và cộng sự năm 2025 thêm suy giảm trọng số và chỉnh cỡ bước cho từng tham số để dùng được ở quy mô lớn. Theo các thí nghiệm luật co giãn của họ, Muon đạt chất lượng ngang AdamW với khoảng 52% lượng tính toán huấn luyện. Họ huấn luyện Moonlight, một mô hình hỗn hợp chuyên gia với 3 tỷ tham số hoạt động trên tổng 16 tỷ, bằng 5,7 nghìn tỷ token. Vì sao Muon tốt hơn, và tốt hơn tới đâu, vẫn là câu hỏi mở. [Bài báo Muon is Scalable for LLM Training](https://arxiv.org/abs/2502.16982)

### Bài T70-E1 · Bước đầu tiên của Adam

Ở bước t = 1, với m và v bắt đầu từ 0, tính m, v, m̂ và v̂ theo g. Bỏ qua ε, bước cập nhật là bao nhiêu? So bước của Adam và của SGD với tốc độ học 0,001 khi g = 0,01 và khi g = 100.

<details>
<summary>Lời giải T70-E1</summary>

m = 0,1 g và v = 0,001 g². m̂ = 0,1 g / 0,1 = g và v̂ = 0,001 g² / 0,001 = g². Bước là α × g / |g| = 0,001 nhân với dấu của g. Adam đi 0,001 cho cả hai gradient. SGD đi 0,001 × 0,01 = 0,00001 và 0,001 × 100 = 0,1, chênh nhau mười nghìn lần. Không có bước hiệu chỉnh, m̂ chỉ bằng một phần mười g ở bước đầu, nên bước khởi đầu sẽ quá nhỏ.

</details>

### Bài T70-E2 · Hai khối, một tốc độ học

Hai khối tham số có độ cong 1 và 100. Theo T67, tốc độ học chung phải nhỏ hơn bao nhiêu? Với η = 0,019, tính hệ số mỗi bước và khoảng cách còn lại sau 100 bước cho từng khối. Nếu mỗi khối dùng tốc độ học 0,5/a, sau 10 bước còn bao nhiêu?

<details>
<summary>Lời giải T70-E2</summary>

Ngưỡng là 2/100 = 0,02. Với η = 0,019: khối phẳng có hệ số 1 − 0,019 = 0,981, sau 100 bước còn 0,981^100 ≈ 0,15. Khối dốc có hệ số 1 − 1,9 = −0,9, sau 100 bước còn 0,9^100 ≈ 0,00003. Với tốc độ học riêng 0,5/a, cả hai khối có hệ số 0,5, sau 10 bước còn 0,5^10 ≈ 0,001. Khối dốc quyết định tốc độ học chung, và khối phẳng phải chịu chậm. Tốc độ học riêng cho từng tham số, như Adam làm, gỡ được nút thắt này.

</details>

### Bài T70-E3 · Muon tiết kiệm bao nhiêu

Muon cần khoảng 52% lượng tính toán của AdamW. Hiệu quả gấp bao nhiêu lần? Dùng quy tắc 6ND ở T17 với N là số tham số hoạt động, ước lượng lượng tính toán huấn luyện Moonlight. Tỷ lệ tham số hoạt động là bao nhiêu? Liên hệ với T24.

<details>
<summary>Lời giải T70-E3</summary>

1 / 0,52 ≈ 1,9 lần, khớp với con số khoảng 2 lần của nhóm tác giả. 6 × 3 × 10⁹ × 5,7 × 10¹² ≈ 1,0 × 10²³ phép tính. Với AdamW, cùng chất lượng cần khoảng 1,0 × 10²³ / 0,52 ≈ 2,0 × 10²³. Tỷ lệ tham số hoạt động 3 / 16 ≈ 19%: như ở T24, mỗi token chỉ đi qua một phần các chuyên gia, nên tính toán theo số tham số hoạt động chứ không theo tổng.

</details>
