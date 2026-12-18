Huấn luyện xong, mô hình còn phải phục vụ hàng triệu người, và chi phí chạy mô hình thường lớn hơn chi phí huấn luyện. Bài này xem hai kỹ thuật làm mô hình rẻ và nhanh hơn khi trả lời. Lượng tử hóa lưu trọng số bằng ít bit hơn. Giải mã suy đoán cho một mô hình nhỏ đoán trước vài token để mô hình lớn kiểm một lần. [Bài báo LLM.int8()](https://arxiv.org/abs/2208.07339)

## Lượng tử hóa

Mỗi trọng số thường lưu bằng 16 bit, tức 2 byte. Một mô hình 70 tỷ tham số cần 140 GB. Lưu bằng số nguyên 8 bit cần 70 GB, bằng 4 bit cần 35 GB. Cách đơn giản nhất là lượng tử hóa đối xứng: chọn hệ số s = max|w| / 7, rồi lưu mỗi trọng số thành số nguyên q = làm tròn(w / s), từ −7 đến 7. Khi dùng, khôi phục w ≈ q × s.

Bốn trọng số 0,42; −1,30; 0,07; 0,95 có max|w| = 1,30, nên s ≈ 0,186. Số nguyên lưu lại là 2; −7; 0; 5. Khôi phục được 0,371; −1,30; 0; 0,929. Sai số lớn nhất là 0,07, ở trọng số 0,07 bị làm tròn thành 0. Dettmers và cộng sự năm 2022 chỉ ra một khó khăn ở các mô hình lớn: một số giá trị ngoại lai rất lớn làm hệ số s phình ra, kéo các số nhỏ về 0. Họ tách riêng phần ngoại lai và giữ nó ở độ chính xác cao hơn.

Lượng tử hóa không chỉ tiết kiệm bộ nhớ. Khi sinh từng token, mô hình phải đọc toàn bộ trọng số từ bộ nhớ, nên tốc độ thường bị giới hạn bởi băng thông bộ nhớ chứ không bởi phép tính. Với băng thông giả định 3 TB/s, đọc 140 GB mất khoảng 47 ms, tức tối đa khoảng 21 token mỗi giây cho một người dùng. Ở 4 bit, đọc 35 GB mất khoảng 12 ms, tối đa khoảng 86 token mỗi giây.

## Giải mã suy đoán

Mô hình lớn sinh từng token một, nhưng có thể kiểm nhiều token song song trong một lượt. Giải mã suy đoán tận dụng điều đó. Một mô hình nháp nhỏ đoán γ token tiếp theo. Mô hình lớn chạy một lượt để kiểm cả γ token, giữ các token đúng từ đầu chuỗi cho tới token sai đầu tiên, rồi tự sinh thêm một token. Phép lấy mẫu được thiết kế để kết quả có đúng phân phối như khi mô hình lớn tự sinh. Leviathan và cộng sự báo cáo tăng tốc 2 đến 3 lần trên mô hình T5-XXL. [Bài báo giải mã suy đoán](https://arxiv.org/abs/2211.17192)

Nếu mỗi token nháp được chấp nhận với xác suất α, độc lập với nhau, thì số token kỳ vọng mỗi lần mô hình lớn chạy là (1 − α^(γ+1)) / (1 − α). Với α = 0,8 và γ = 4, con số này là (1 − 0,8⁵) / 0,2 ≈ 3,36. Mỗi lượt chạy mô hình lớn cho trung bình hơn ba token thay vì một.

![Ba đường số token kỳ vọng mỗi lần kiểm theo tỷ lệ chấp nhận α từ 0 đến 0,95, với γ = 2, 4 và 8. Tại α = 0,8 và γ = 4, giá trị là 3,36.](hinh/t25-giai-ma-suy-doan.svg)

### Bài T25-E1 · Giá trị ngoại lai

Thêm trọng số 6,0 vào bốn trọng số trong bài. Lượng tử hóa lại năm trọng số về số nguyên từ −7 đến 7. Điều gì xảy ra với các trọng số nhỏ?

<details>
<summary>Lời giải T25-E1</summary>

s = 6,0 / 7 ≈ 0,857. Các số nguyên là 0; −2; 0; 1; 7. Khôi phục được 0; −1,714; 0; 0,857; 6,0. Trọng số 0,42 mất hẳn, −1,30 thành −1,71, còn 0,95 thành 0,86. Một giá trị ngoại lai làm hỏng độ chính xác của cả nhóm. Vì vậy người ta lượng tử hóa theo từng nhóm nhỏ trọng số và xử lý riêng phần ngoại lai.

</details>

### Bài T25-E2 · Vừa một bộ tăng tốc

Một bộ tăng tốc có 80 GB bộ nhớ. Một mô hình 70 tỷ tham số có vừa không ở 16 bit, 8 bit và 4 bit? Giả sử cần chừa 20% bộ nhớ cho KV cache và phần khác.

<details>
<summary>Lời giải T25-E2</summary>

Bộ nhớ dùng được cho trọng số là 80 × 0,8 = 64 GB. 16 bit cần 140 GB, không vừa. 8 bit cần 70 GB, vẫn không vừa. 4 bit cần 35 GB, vừa và còn dư. Đó là lý do bản 4 bit của các mô hình mở rất phổ biến, dù chất lượng có thể giảm một chút. Phải đo lại chất lượng trên bài kiểm tra của mình, như ở T10.

</details>

### Bài T25-E3 · Chọn γ

Với α = 0,6, tính số token kỳ vọng mỗi lượt khi γ = 2, 4 và 8. Vì sao tăng γ không phải lúc nào cũng có lợi?

<details>
<summary>Lời giải T25-E3</summary>

γ = 2: (1 − 0,6³) / 0,4 ≈ 1,96. γ = 4: (1 − 0,6⁵) / 0,4 ≈ 2,31. γ = 8: (1 − 0,6⁹) / 0,4 ≈ 2,48. Từ 4 lên 8 chỉ thêm khoảng 0,17 token, vì token nháp ở xa rất hiếm khi còn được chấp nhận. Trong khi đó, mô hình nháp phải chạy thêm 4 lần và mô hình lớn phải kiểm thêm 4 token. Khi α thấp, γ nhỏ thường tốt hơn.

</details>
