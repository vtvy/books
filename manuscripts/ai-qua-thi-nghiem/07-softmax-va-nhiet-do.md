Bên trong, mô hình ngôn ngữ không cho xác suất ngay. Nó cho mỗi token có thể đứng tiếp theo một điểm số thô, gọi là logit. Hàm softmax đổi các điểm ấy thành xác suất cộng lại bằng 1. Tham số nhiệt độ quyết định phân phối nhọn hay bẹt, tức mô hình trả lời đều đặn hay đa dạng. Bài này tính softmax bằng tay ở ba nhiệt độ. [Hàm softmax, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Softmax_function)

## Từ điểm số đến xác suất

Sau câu “Trưa nay em ăn”, giả sử mô hình cho ba ứng viên với logit: “cơm” 2,0; “cá” 1,0; “phở” 0,0. Softmax với nhiệt độ T là P(i) = e^(zᵢ / T) / Σ e^(zⱼ / T). Với T = 1: e² ≈ 7,389, e¹ ≈ 2,718, e⁰ = 1. Tổng là 11,107. Xác suất là 7,389 / 11,107 ≈ 0,665 cho “cơm”, 0,245 cho “cá” và 0,090 cho “phở”.

Hàm mũ làm hai việc. Mọi xác suất đều dương, kể cả ứng viên có logit âm. Và chênh lệch logit thành tỷ số xác suất: hơn nhau 1 đơn vị logit thì xác suất gấp e ≈ 2,72 lần ở T = 1. Cộng cùng một số vào mọi logit không đổi kết quả, vì số ấy triệt tiêu ở tử và mẫu.

## Nhiệt độ

Chia logit cho T trước khi lấy mũ. Với T = 0,5, các logit thành 4; 2; 0, và xác suất là 0,867; 0,117; 0,016. Phân phối nhọn hơn, “cơm” gần như luôn được chọn. Với T = 2, các logit thành 1; 0,5; 0, và xác suất là 0,506; 0,307; 0,186. Phân phối bẹt hơn, câu trả lời đa dạng hơn. Khi T tiến về 0, mô hình luôn chọn ứng viên có logit cao nhất, gọi là giải mã tham lam.

Nhiệt độ cao không làm mô hình “sáng tạo” theo nghĩa hiểu thêm điều gì. Nó chỉ cho các ứng viên ít khả năng hơn thêm cơ hội được bốc. Với việc cần đúng một đáp án, như trích số liệu, nhiệt độ thấp an toàn hơn. Với việc cần nhiều phương án, như đặt tên sản phẩm, nhiệt độ cao giúp có nhiều lựa chọn để người duyệt.

### Bài T07-E1 · Bốc 100 lần

Ở T = 1, nếu bốc ngẫu nhiên 100 lần, trung bình mỗi ứng viên được chọn bao nhiêu lần? Còn ở T = 0,5?

<details>
<summary>Lời giải T07-E1</summary>

T = 1: khoảng 66–67 lần “cơm”, 24–25 lần “cá”, 9 lần “phở”. T = 0,5: khoảng 87 lần “cơm”, 12 lần “cá”, 1–2 lần “phở”. Đây là số trung bình. Một lần bốc 100 cụ thể sẽ lệch quanh các số này.

</details>

### Bài T07-E2 · Cộng hằng số

Cộng 10 vào cả ba logit: 12; 11; 10. Tính lại xác suất ở T = 1.

<details>
<summary>Lời giải T07-E2</summary>

Mỗi số mũ nhân thêm e¹⁰, cả tử và mẫu, nên xác suất giữ nguyên: 0,665; 0,245; 0,090. Chỉ chênh lệch giữa các logit mới quan trọng. Khi tính bằng máy, người ta trừ logit lớn nhất trước khi lấy mũ để tránh số quá lớn, và kết quả không đổi.

</details>

### Bài T07-E3 · Hai logit bằng nhau

Nếu “cơm” và “cá” cùng có logit 2,0, còn “phở” 0,0, thì ở T rất nhỏ mô hình chọn gì? Ở T = 1?

<details>
<summary>Lời giải T07-E3</summary>

Ở T rất nhỏ, “phở” gần như không bao giờ được chọn, còn “cơm” và “cá” mỗi từ khoảng một nửa số lần. Giải mã tham lam thuần túy phải có quy tắc phá hòa. Ở T = 1: tổng là 7,389 + 7,389 + 1 = 15,778, nên “cơm” và “cá” mỗi từ khoảng 0,468, “phở” 0,063.

</details>
