T34 cho thấy kho văn bản do người viết sắp được dùng hết, và dữ liệu tổng hợp do mô hình tạo ra là một lối thoát. Nhưng khi ngày càng nhiều văn bản trên mạng do AI viết, mô hình sau sẽ học từ đầu ra của mô hình trước. Shumailov và cộng sự năm 2023 gọi hậu quả là sụp đổ mô hình: qua nhiều thế hệ, phần đuôi của phân phối gốc biến mất. Bài này tính tay vì sao điều đó xảy ra, và vì sao giữ lại dữ liệu thật giúp tránh nó. [Bài báo The Curse of Recursion](https://arxiv.org/abs/2305.17493)

## Đuôi phân phối biến mất

Một từ hiếm có xác suất 1 / 10.000. Nếu mô hình sinh 5.000 token để làm dữ liệu cho thế hệ sau, xác suất từ đó không xuất hiện lần nào là (1 − 1/10.000)^5.000 ≈ e^−0,5 ≈ 0,61. Khi không xuất hiện, mô hình sau gán cho nó xác suất gần 0, và nó không quay lại được nữa. Những thứ hiếm, như phương ngữ, ý kiến thiểu số hay trường hợp đặc biệt, mất trước.

Ngay cả với phân phối chuẩn, lỗi vẫn tích lại. Mỗi thế hệ ước lượng trung bình và phương sai từ n mẫu, rồi sinh n mẫu mới. Phương sai ước lượng theo cách thông thường có kỳ vọng bằng (n − 1) / n lần phương sai thật, nên sau g thế hệ kỳ vọng là ((n − 1) / n)^g. Với n = 20, sau 10 thế hệ còn khoảng 0,60, sau 50 thế hệ còn khoảng 0,077. Sai số ngẫu nhiên còn làm phân phối co nhanh hơn: trong mô phỏng ở hình dưới, độ lệch chuẩn trung vị chỉ còn 0,07 sau 50 thế hệ.

![Mô phỏng 400 lần chạy. Khi thay dữ liệu, độ lệch chuẩn trung vị giảm từ khoảng 0,96 xuống 0,57 ở thế hệ 10, 0,07 ở thế hệ 50 và gần 0 ở thế hệ 100. Khi tích lũy dữ liệu, nó giữ quanh 0,91.](hinh/t40-sup-do-mo-hinh.svg)

## Tích lũy thay vì thay thế

Các thí nghiệm ban đầu giả định dữ liệu mới thay hẳn dữ liệu cũ. Gerstgrasser và cộng sự năm 2024 chỉ ra rằng nếu giữ dữ liệu thật ban đầu và cộng dồn dữ liệu tổng hợp của từng thế hệ, sụp đổ không xảy ra, với nhiều kích thước mô hình và kiến trúc. Mô phỏng ở hình trên cho kết quả tương tự: khi tích lũy, độ lệch chuẩn giữ gần mức ban đầu. [Bài báo Is Model Collapse Inevitable?](https://arxiv.org/abs/2404.01413)

Bài học thực hành là dữ liệu thật do người tạo ra ngày càng quý. Các nhóm huấn luyện cần giữ lại bản sao dữ liệu cũ, ghi rõ nguồn gốc của dữ liệu mới, và có cách nhận biết văn bản do AI tạo ra, như watermark ở T41. Dữ liệu tổng hợp vẫn hữu ích khi được kiểm, chẳng hạn lời giải toán qua được bộ kiểm ở T27.

```mermaid
%% alt: Hai cách dùng dữ liệu tổng hợp. Mô hình học từ dữ liệu rồi sinh dữ liệu tổng hợp. Nếu dữ liệu tổng hợp thay hẳn dữ liệu cũ, phân phối co dần và đuôi biến mất. Nếu nó được cộng dồn với dữ liệu thật, phân phối được giữ gần như ban đầu.
flowchart TD
  R[(Dữ liệu thật)] --> M[Mô hình thế hệ g] --> S[Dữ liệu tổng hợp] --> D{Thay hay<br>cộng dồn?}
  D -->|thay| X([Phân phối co,<br>đuôi biến mất])
  D ==>|cộng dồn| K([Phân phối<br>được giữ])
  K -.->|thế hệ g + 1| M
```

### Bài T40-E1 · Cỡ mẫu và tốc độ co

Tính hệ số phương sai kỳ vọng ((n − 1) / n)^g với n = 20 và n = 100, sau 50 thế hệ. Cỡ mẫu lớn hơn có ngăn được sụp đổ không?

<details>
<summary>Lời giải T40-E1</summary>

n = 20: 0,95⁵⁰ ≈ 0,077. n = 100: 0,99⁵⁰ ≈ 0,605. Cỡ mẫu lớn làm chậm sự co lại nhưng không ngăn được. Với g đủ lớn, ((n − 1) / n)^g vẫn tiến về 0. Muốn ngăn, phải thay đổi cách dùng dữ liệu, như giữ dữ liệu thật.

</details>

### Bài T40-E2 · Từ hiếm

Một từ có xác suất 1 / 10.000. Tính xác suất từ đó vắng mặt trong một thế hệ dữ liệu gồm 5.000 token và gồm 50.000 token. Kết luận gì?

<details>
<summary>Lời giải T40-E2</summary>

5.000 token: e^−0,5 ≈ 0,61. 50.000 token: e^−5 ≈ 0,0067. Sinh nhiều dữ liệu hơn giữ được từ hiếm lâu hơn. Nhưng mô hình còn có xu hướng ưu tiên những token có xác suất cao, nhất là khi lấy mẫu với nhiệt độ thấp ở T07, nên từ hiếm vẫn dễ bị đánh rơi.

</details>

### Bài T40-E3 · Chính sách dữ liệu

Một nhóm muốn huấn luyện mô hình năm 2027 từ dữ liệu thu trên mạng, trong đó có một phần đáng kể do AI viết. Nêu ba việc nên làm, dựa vào bài.

<details>
<summary>Lời giải T40-E3</summary>

Một: giữ nguyên các bộ dữ liệu do người viết đã thu trước đây và luôn trộn chúng vào, thay vì thay bằng dữ liệu mới. Hai: ghi nguồn gốc và ngày thu của từng tài liệu, dùng bộ phát hiện hoặc watermark để đánh dấu văn bản có khả năng do AI viết. Ba: chỉ dùng dữ liệu tổng hợp đã qua kiểm tra, và đo riêng hiệu năng trên các trường hợp hiếm để phát hiện sớm phần đuôi bị mất.

</details>
