T17 đo được rằng mất mát giảm theo hàm lũy thừa của số tham số và lượng dữ liệu, trên nhiều bậc độ lớn. Nhưng vì sao lại là hàm lũy thừa, và số mũ đến từ đâu? Đây là một câu hỏi lý thuyết còn mở. Bài này đọc hai lời giải thích chính và tính tay hệ quả của chúng. [Bài báo The Quantization Model of Neural Scaling](https://arxiv.org/abs/2303.13506)

## Mô hình lượng tử

Michaud và cộng sự năm 2023 giả định rằng kiến thức mô hình cần được chia thành những mẩu rời rạc, gọi là lượng tử. Mỗi lượng tử là một kỹ năng nhỏ, như nhận ra một cấu trúc ngữ pháp hay nhớ một dữ kiện. Lượng tử thứ k được dùng với tần suất pₖ ∝ k^−(α+1), một phân bố Zipf: vài lượng tử được dùng rất thường xuyên, còn rất nhiều lượng tử hiếm khi được dùng. Mô hình học lượng tử thường gặp trước. Khi đã học n lượng tử đầu, phần mất mát còn dư đến từ những lượng tử chưa học, và tổng tần suất của chúng tỷ lệ với n^−α. Nếu số lượng tử học được tỷ lệ với số tham số, số mũ theo tham số là α_N = α, và số mũ theo dữ liệu là α_D = α / (α + 1). Trên bộ mô hình Pythia, nhóm tác giả đo được α_N ≈ 0,083, gần với 0,076 mà Kaplan và cộng sự đo năm 2020.

Mô hình này còn nối luật co giãn với khả năng đột sinh ở T32. Với từng lượng tử, mất mát trên những câu cần đến nó giảm đột ngột khi nó được học. Đường cong trơn của T17 là trung bình của rất nhiều bước nhảy nhỏ như vậy.

```mermaid
%% alt: Mô hình lượng tử của luật co giãn. Kiến thức chia thành lượng tử rời rạc, dùng với tần suất theo luật Zipf. Mô hình học lượng tử thường gặp trước. Với mỗi lượng tử, mất mát giảm đột ngột khi nó được học. Trung bình trên rất nhiều lượng tử cho một đường cong trơn theo hàm lũy thừa.
flowchart TD
  Q[Kiến thức chia thành lượng tử rời rạc] --> Z[Tần suất dùng theo luật Zipf:<br>pₖ tỷ lệ với k mũ −α−1]
  Z --> L[Mô hình học lượng tử thường gặp trước]
  L --> J[Mỗi lượng tử: mất mát giảm đột ngột<br>trên những câu cần đến nó]
  J ==> S[Trung bình trên rất nhiều lượng tử:<br>đường trơn, mất mát dư tỷ lệ với n mũ −α]
```

## Đa tạp dữ liệu

Sharma và Kaplan năm 2020 đưa ra một lời giải thích khác. Dữ liệu thật, dù có rất nhiều chiều, thường nằm gần một đa tạp có số chiều nội tại d nhỏ hơn nhiều. Nếu mạng nơ-ron về cơ bản làm hồi quy trên đa tạp đó, số mũ co giãn là α ≈ 4/d. Nhóm tác giả kiểm lý thuyết này bằng cách chọn trước d trong các mạng “thầy” ngẫu nhiên, rồi đo cả d lẫn α, và thử thêm trên bộ phân loại ảnh và mô hình ngôn ngữ kiểu GPT. [Bài báo A Neural Scaling Law from the Dimension of the Data Manifold](https://arxiv.org/abs/2004.10802)

![Đường số mũ α = 4/d theo số chiều nội tại d từ 0 tới 100. Điểm d = 8 ứng với α = 0,5. Điểm α = 0,076 ứng với d khoảng 53.](hinh/t66-so-mu-co-gian.svg)

Hai lời giải thích dự đoán cùng một dạng hàm lũy thừa nhưng vì những lý do khác nhau. Chưa lý thuyết nào tính được số mũ của mô hình ngôn ngữ từ những nguyên lý đầu tiên, nên các số mũ vẫn phải đo, như ở T17.

### Bài T66-E1 · Từ số mũ tham số sang số mũ dữ liệu

Theo mô hình lượng tử, α_D = α_N / (α_N + 1). Tính α_D khi α_N = 0,083 và khi α_N = 0,076. Số mũ nào lớn hơn? Điều đó có nghĩa gì khi chọn giữa thêm tham số và thêm dữ liệu?

<details>
<summary>Lời giải T66-E1</summary>

0,083 / 1,083 ≈ 0,077 và 0,076 / 1,076 ≈ 0,071. α_D luôn nhỏ hơn α_N vì chia cho số lớn hơn 1. Theo mô hình này, mỗi lần nhân đôi dữ liệu giảm mất mát dư ít hơn một chút so với nhân đôi số tham số. Kết luận chỉ đúng trong khuôn khổ mô hình; chọn tỷ lệ thật giữa tham số và dữ liệu vẫn dựa trên thí nghiệm như Chinchilla ở T17.

</details>

### Bài T66-E2 · Giảm một nửa phần mất mát dư

Phần mất mát dư tỷ lệ với n^−α. Muốn nó giảm một nửa, n phải tăng bao nhiêu lần? Tính với α = 0,076 và α = 0,083. Nếu α = 0,5 thì sao? Liên hệ với T34.

<details>
<summary>Lời giải T66-E2</summary>

Cần n^−α = 1/2, tức n tăng 2^(1/α) lần. α = 0,076: 2^13,2 ≈ 9.100 lần. α = 0,083: 2^12,0 ≈ 4.200 lần. α = 0,5: 2² = 4 lần. Với số mũ nhỏ như của mô hình ngôn ngữ, mỗi lần giảm một nửa mất mát dư cần tăng quy mô hàng nghìn lần. Đó là lý do T34 hỏi dữ liệu, tính toán và năng lượng còn đủ cho bao lâu.

</details>

### Bài T66-E3 · Số chiều nội tại

Theo Sharma và Kaplan, α ≈ 4/d. Suy ra d từ α = 0,076 và α = 0,083. Một ảnh 28 × 28 điểm ảnh có bao nhiêu chiều? Vì sao số chiều nội tại của ảnh chữ số viết tay lại nhỏ hơn nhiều?

<details>
<summary>Lời giải T66-E3</summary>

d ≈ 4 / 0,076 ≈ 53 và 4 / 0,083 ≈ 48. Ảnh 28 × 28 có 784 chiều, mỗi điểm ảnh một chiều. Nhưng ảnh chữ số thật chỉ thay đổi theo vài cách: nét dày hay mảnh, nghiêng bao nhiêu, to hay nhỏ. Hầu hết các tổ hợp 784 giá trị chỉ là nhiễu, không phải chữ số. Vì vậy dữ liệu thật nằm gần một đa tạp ít chiều hơn nhiều. Lưu ý: d ≈ 53 là phép suy ngược trong khuôn khổ lý thuyết này, không phải số đo trực tiếp.

</details>
