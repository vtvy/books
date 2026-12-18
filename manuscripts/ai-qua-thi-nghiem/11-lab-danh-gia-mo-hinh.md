Bài tổng hợp này đánh giá từ đầu đến cuối một mô hình phát hiện hóa đơn lỗi trước khi đưa vào dùng. Bài dùng lại ma trận nhầm lẫn ở T03, tập kiểm tra ở T04, tỷ lệ cơ sở ở T05, so sánh theo nhóm ở T09 và cỡ mẫu ở T10. Câu hỏi cuối không phải “mô hình có tốt không”, mà “dùng mô hình với ngưỡng nào thì tốn ít nhất, và nó sai với ai”. [Ma trận nhầm lẫn, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Confusion_matrix)

## Hồ sơ đánh giá

Bộ phận kế toán của một chuỗi hai chi nhánh nhận khoảng 2.000 hóa đơn mỗi tháng. Khoảng 5% có lỗi như sai mã số thuế, sai đơn giá hay cộng sai. Một mô hình chấm điểm từng hóa đơn, và kế toán viên kiểm lại các hóa đơn bị gắn cờ. Kiểm một hóa đơn tốn khoảng 20.000 đồng công lao động. Một lỗi lọt qua tốn trung bình 500.000 đồng để xử lý sau.

Tập kiểm tra là 2.000 hóa đơn của một tháng mà mô hình chưa thấy khi huấn luyện, đã được kiểm toàn bộ bằng tay. Có 100 hóa đơn lỗi, 60 ở chi nhánh A và 40 ở chi nhánh B. Ở ngưỡng mặc định, mô hình gắn cờ 150 hóa đơn, bắt được 80 hóa đơn lỗi: 54 ở chi nhánh A và 26 ở chi nhánh B. Ở một ngưỡng thấp hơn, mô hình gắn cờ 300 hóa đơn và bắt được 92 hóa đơn lỗi.

## Ba câu hỏi phải trả lời

Thứ nhất, các chỉ số trên tập kiểm tra là bao nhiêu, và so với tỷ lệ cơ sở 5% thì sao. Thứ hai, với chi phí đã cho, ngưỡng nào tốn ít nhất, và so với hai cách không dùng mô hình là kiểm hết hoặc không kiểm gì. Thứ ba, mô hình có bắt lỗi đều ở hai chi nhánh không, và số liệu có đủ để kết luận không. Trả lời từng câu bằng số, rồi viết một khuyến nghị ba câu.

### Bài T11-E1 · Chỉ số ở ngưỡng mặc định

Lập ma trận nhầm lẫn và tính độ chính xác, độ chuẩn, độ phủ ở ngưỡng mặc định. So độ chuẩn với tỷ lệ cơ sở.

<details>
<summary>Lời giải T11-E1</summary>

TP = 80, FP = 150 − 80 = 70, FN = 100 − 80 = 20, TN = 2.000 − 80 − 70 − 20 = 1.830. Độ chính xác (80 + 1.830) / 2.000 = 95,5%, thấp hơn mức 95% của “mô hình” không gắn cờ gì chỉ 0,5 điểm, nên con số này gần như không nói gì. Độ chuẩn 80 / 150 ≈ 53,3%, độ phủ 80 / 100 = 80%. Kiểm ngẫu nhiên thì chỉ 5% hóa đơn được kiểm là lỗi. Mô hình nâng tỷ lệ đó lên hơn 10 lần.

</details>

### Bài T11-E2 · Chọn ngưỡng theo chi phí

Tính tổng chi phí mỗi tháng cho bốn cách: kiểm hết, không kiểm gì, ngưỡng mặc định và ngưỡng thấp. Chọn cách nào?

<details>
<summary>Lời giải T11-E2</summary>

Kiểm hết: 2.000 × 20.000 = 40 triệu đồng, không lọt lỗi nào. Không kiểm: 100 × 500.000 = 50 triệu đồng. Ngưỡng mặc định: 150 × 20.000 + 20 × 500.000 = 3 + 10 = 13 triệu đồng. Ngưỡng thấp: 300 × 20.000 + 8 × 500.000 = 6 + 4 = 10 triệu đồng. Ngưỡng thấp rẻ nhất dù độ chuẩn chỉ 92 / 300 ≈ 30,7%, vì mỗi lỗi lọt đắt gấp 25 lần một lần kiểm. Ngưỡng tốt nhất phụ thuộc vào chi phí, không phụ thuộc vào một chỉ số đẹp.

</details>

### Bài T11-E3 · Hai chi nhánh

Ở ngưỡng mặc định, tính độ phủ ở từng chi nhánh. Khoảng cách có đáng lo không, và nên làm gì?

<details>
<summary>Lời giải T11-E3</summary>

Chi nhánh A: 54 / 60 = 90%. Chi nhánh B: 26 / 40 = 65%. Lỗi ở chi nhánh B lọt nhiều gấp khoảng 3,5 lần (35% so với 10%). Với chỉ 40 lỗi, khoảng tin cậy của 65% rộng, khoảng ±15 điểm, nhưng ngay cả cận trên khoảng 80% vẫn dưới 90%. Nên tìm nguyên nhân, ví dụ chi nhánh B dùng mẫu hóa đơn khác hay ít xuất hiện trong dữ liệu huấn luyện. Cần báo cáo chỉ số theo từng chi nhánh, và thu thêm dữ liệu kiểm của chi nhánh B trước khi kết luận.

</details>
