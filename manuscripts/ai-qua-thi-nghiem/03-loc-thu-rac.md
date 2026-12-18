Một bộ lọc thư rác là mô hình phân loại: mỗi thư được gắn nhãn “rác” hoặc “không rác”. Câu “mô hình đúng 94%” nghe tốt nhưng chưa nói đủ. Bài này lập ma trận nhầm lẫn, tính độ chính xác, độ chuẩn (precision) và độ phủ (recall), rồi xem đổi ngưỡng làm các chỉ số ấy đổi theo hướng ngược nhau. [Precision và recall, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Precision_and_recall)

## Ma trận nhầm lẫn

Kiểm bộ lọc trên 1.000 thư đã được người gắn nhãn, trong đó 200 thư là rác. Bộ lọc gắn cờ 180 thư, trong số đó 160 thư đúng là rác. Bốn ô của ma trận nhầm lẫn là: dương tính thật TP = 160 (rác bị chặn), dương tính giả FP = 20 (thư thường bị chặn nhầm), âm tính giả FN = 40 (rác lọt vào hộp thư) và âm tính thật TN = 780.

Độ chính xác là (TP + TN) / tổng = 940 / 1.000 = 94%. Độ chuẩn là TP / (TP + FP) = 160 / 180 ≈ 88,9%: trong các thư bị chặn, bao nhiêu thật là rác. Độ phủ là TP / (TP + FN) = 160 / 200 = 80%: trong các thư rác, bộ lọc bắt được bao nhiêu. Điểm F1 = 2 × P × R / (P + R) ≈ 0,842 gộp hai chỉ số làm một khi cần.

## Ngưỡng và cái giá của từng loại lỗi

Bộ lọc thật thường cho mỗi thư một điểm từ 0 đến 1, rồi chặn khi điểm vượt ngưỡng. Nâng ngưỡng thì chặn ít hơn. Một ngưỡng chặt hơn chỉ gắn cờ 120 thư, trong đó 115 thư là rác. Độ chuẩn lên 115 / 120 ≈ 95,8%, nhưng độ phủ xuống 115 / 200 = 57,5%. Độ chính xác còn (115 + 795) / 1.000 = 91%.

Chọn ngưỡng là chọn chấp nhận lỗi nào. Với thư rác, chặn nhầm một thư công việc thường tệ hơn để lọt một thư quảng cáo, nên người ta ưu tiên độ chuẩn. Với xét nghiệm sàng lọc bệnh, bỏ sót người bệnh thường tệ hơn, nên ưu tiên độ phủ. Một chỉ số đơn lẻ không thay được câu hỏi: lỗi nào đắt hơn, và đắt với ai.

### Bài T03-E1 · Tính bốn chỉ số

Một bộ lọc khác chạy trên cùng 1.000 thư, gắn cờ 250 thư, trong đó 190 thư là rác. Lập ma trận nhầm lẫn, tính độ chính xác, độ chuẩn và độ phủ.

<details>
<summary>Lời giải T03-E1</summary>

TP = 190, FP = 60, FN = 10, TN = 740. Độ chính xác (190 + 740) / 1.000 = 93%. Độ chuẩn 190 / 250 = 76%. Độ phủ 190 / 200 = 95%. Bộ lọc này bắt gần hết rác nhưng chặn nhầm 60 thư thường, gấp ba bộ lọc đầu.

</details>

### Bài T03-E2 · Mô hình không làm gì

Một “bộ lọc” không chặn thư nào. Tính độ chính xác và độ phủ của nó. Bài học là gì?

<details>
<summary>Lời giải T03-E2</summary>

TP = 0, FP = 0, FN = 200, TN = 800. Độ chính xác 80%, độ phủ 0%. Độ chính xác cao một phần chỉ vì phần lớn thư không phải rác. Khi hai lớp lệch nhau, luôn báo kèm độ chuẩn và độ phủ, và so với mô hình không làm gì.

</details>

### Bài T03-E3 · Chọn ngưỡng cho bệnh viện

Một mô hình đọc phim X-quang để báo nghi viêm phổi cho bác sĩ xem lại. Nên ưu tiên độ chuẩn hay độ phủ? Nêu cái giá của lựa chọn đó.

<details>
<summary>Lời giải T03-E3</summary>

Ưu tiên độ phủ, vì bỏ sót người bệnh có thể nguy hiểm, còn báo nhầm chỉ làm bác sĩ xem thêm một phim. Cái giá là nhiều báo động giả. Nếu quá nhiều, bác sĩ có thể mệt và bỏ qua cả báo động thật. Vì vậy vẫn cần đo độ chuẩn và giới hạn số ca phải xem lại mỗi ngày.

</details>
