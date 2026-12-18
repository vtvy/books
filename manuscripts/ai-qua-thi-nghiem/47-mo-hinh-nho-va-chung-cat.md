Báo cáo AI Index 2025 của Stanford ghi nhận rằng AI đang rẻ đi rất nhanh. Chi phí chạy một hệ thống đạt mức GPT-3.5 giảm hơn 280 lần từ tháng 11 năm 2022 tới tháng 10 năm 2024, phần lớn nhờ các mô hình nhỏ ngày càng giỏi. Bài này tính tay tốc độ giảm đó, rồi xem chưng cất kiến thức, một cách phổ biến để dạy mô hình nhỏ bắt chước mô hình lớn. [AI Index 2025, Stanford HAI](https://hai.stanford.edu/ai-index/2025-ai-index-report)

## Rẻ đi bao nhiêu mỗi năm

Từ tháng 11 năm 2022 tới tháng 10 năm 2024 là 23 tháng. Giảm 280 lần trong 23 tháng tương đương giảm 280^(12/23) ≈ 19 lần mỗi năm. Một việc tốn 20 đô la cho một triệu token sẽ còn khoảng 7 xu. Theo cùng báo cáo, giá phần cứng giảm khoảng 30% mỗi năm và hiệu quả năng lượng tăng khoảng 40% mỗi năm. Hai con số này nhỏ hơn nhiều so với 19 lần, nên phần lớn mức giảm đến từ mô hình và phần mềm: mô hình nhỏ hơn mà vẫn giỏi, lượng tử hóa ở T25, giải mã suy đoán và cách phục vụ hiệu quả hơn. Báo cáo cũng ghi nhận khoảng cách giữa mô hình mở trọng số và mô hình đóng trên một số bộ đánh giá thu hẹp từ 8% xuống 1,7% chỉ trong một năm.

## Chưng cất kiến thức

Hinton và cộng sự năm 2015 đề xuất dạy một mô hình nhỏ, gọi là mô hình trò, bằng đầu ra của một mô hình lớn, gọi là mô hình thầy. Thay vì chỉ học nhãn đúng, mô hình trò học cả phân phối xác suất của thầy. Để phân phối đó mang nhiều thông tin hơn, người ta chia logit cho một nhiệt độ T > 1 trước softmax, như ở T07. Với logit 4, 2 và 1 cho mèo, hổ và ô tô, ở T = 1 xác suất là 0,844; 0,114 và 0,042. Ở T = 4, chúng thành 0,481; 0,292 và 0,227. Phân phối mềm hơn cho thấy điều mà nhãn “mèo” không nói: ảnh này giống hổ hơn giống ô tô. Các tác giả gọi phần thông tin đó là “kiến thức tối”. [Bài báo Distilling the Knowledge in a Neural Network](https://arxiv.org/abs/1503.02531)

![Biểu đồ cột cho ba lớp mèo, hổ, ô tô. Ở T = 1, mèo 0,844, hổ 0,114, ô tô 0,042. Ở T = 4, mèo 0,481, hổ 0,292, ô tô 0,227.](hinh/t47-chung-cat.svg)

Ngày nay, nhiều mô hình nhỏ được huấn luyện một phần từ đầu ra của mô hình lớn hơn, kể cả chuỗi suy nghĩ của mô hình suy luận ở T27. Giới hạn là mô hình trò khó vượt thầy ở những gì thầy không biết, và theo T40, học quá nhiều từ đầu ra của mô hình có thể làm mất phần đuôi của dữ liệu.

### Bài T47-E1 · Tốc độ giảm giá

Tính hệ số giảm mỗi năm nếu chi phí giảm 280 lần trong 23 tháng. Nếu xu hướng giữ nguyên thêm 2 năm, một việc đang tốn 1 đô la sẽ còn bao nhiêu?

<details>
<summary>Lời giải T47-E1</summary>

280^(12/23) = e^(ln 280 × 12 / 23) ≈ e^(5,635 × 0,522) ≈ e^2,94 ≈ 19 lần mỗi năm. Hai năm nữa: 1 / 19² ≈ 1 / 360, khoảng 0,3 xu. Đây là ngoại suy. Như ở T35, xu hướng cấp số nhân có thể chậm lại bất cứ lúc nào.

</details>

### Bài T47-E2 · Nhiệt độ 2

Tính xác suất của mèo, hổ và ô tô với logit 4, 2 và 1 ở nhiệt độ T = 2. Xếp ba phân phối T = 1, 2, 4 theo độ “mềm”.

<details>
<summary>Lời giải T47-E2</summary>

Chia logit cho 2: 2; 1; 0,5. e² ≈ 7,39, e¹ ≈ 2,72, e^0,5 ≈ 1,65, tổng 11,76. Xác suất: 0,629; 0,231 và 0,140. Xác suất lớn nhất giảm dần theo nhiệt độ: 0,844 ở T = 1, 0,629 ở T = 2, 0,481 ở T = 4. Nhiệt độ càng cao, phân phối càng mềm, và các lớp phụ càng hiện rõ.

</details>

### Bài T47-E3 · Loss của mô hình trò

Mô hình trò đang cho mèo, hổ, ô tô các xác suất 0,6; 0,3 và 0,1. Tính cross-entropy với nhãn cứng “mèo”, và với phân phối mềm của thầy ở T = 4. Vì sao hai con số khác nhau?

<details>
<summary>Lời giải T47-E3</summary>

Nhãn cứng: −ln 0,6 ≈ 0,51. Phân phối mềm: −(0,481 × ln 0,6 + 0,292 × ln 0,3 + 0,227 × ln 0,1) ≈ 0,246 + 0,352 + 0,523 ≈ 1,12. Với nhãn cứng, mô hình trò chỉ bị chấm ở lớp mèo. Với phân phối mềm, nó còn bị chấm vì cho ô tô quá ít xác suất so với thầy. Loss mềm mang thêm thông tin về quan hệ giữa các lớp.

</details>
