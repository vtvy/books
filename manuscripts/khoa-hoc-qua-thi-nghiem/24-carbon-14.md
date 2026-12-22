Một mẩu than trong bếp lửa cổ có thể cho biết cái cây đã chết từ bao giờ. Cây sống hấp thụ cacbon từ không khí, trong đó có một lượng rất nhỏ cacbon-14, một đồng vị phóng xạ. Khi cây chết, nó ngừng nhận thêm, còn cacbon-14 đã có thì phân rã dần. Bài này tính tuổi từ lượng còn lại, tính độ bất định và xem vì sao phương pháp có giới hạn. [Định tuổi bằng cacbon phóng xạ, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Radiocarbon_dating)

## Chu kỳ bán rã và công thức tuổi

Chu kỳ bán rã của cacbon-14 là khoảng 5.730 năm. Sau 5.730 năm còn 50%, sau 11.460 năm còn 25%, sau 17.190 năm còn 12,5%. Nếu còn lại phần f, tuổi là t = 5.730 × log₂(1/f), hay t ≈ 8.267 × ln(1/f). Số 8.267 năm là thời gian sống trung bình của một nguyên tử cacbon-14, bằng 5.730 / ln 2.

Có một chi tiết dễ gây nhầm. Các phòng thí nghiệm vẫn công bố “tuổi cacbon phóng xạ quy ước” tính bằng chu kỳ bán rã cũ là 5.568 năm, ứng với hệ số 8.033, để số liệu mới so được với các bài báo cũ. Sau đó họ dùng một đường chuẩn để đổi sang năm lịch. Đường chuẩn sửa luôn cho việc nồng độ cacbon-14 trong không khí thay đổi qua các thời kỳ. Vì vậy tuổi quy ước chưa phải là số năm lịch.

## Mô phỏng bằng đồng xu, và giới hạn của phương pháp

Có thể thấy quy luật này bằng 100 đồng xu. Tung tất cả, bỏ ra những đồng ngửa, đếm số còn lại, rồi lặp lại. Mỗi lượt tung giống một chu kỳ bán rã: trung bình còn khoảng 50, 25, 12 hoặc 13 đồng. Không ai biết đồng nào sẽ bị bỏ, nhưng số còn lại của cả nhóm thì đoán được khá tốt. Khi chỉ còn vài đồng, kết quả dao động mạnh so với dự đoán.

Mẫu rất cổ cũng gặp khó như vậy. Sau 50.000 năm chỉ còn khoảng 0,24% lượng ban đầu, và một chút cacbon mới lẫn vào cũng làm kết quả lệch nhiều. Đó là lý do phương pháp thường chỉ đáng tin đến khoảng 50.000 năm. Nó cũng chỉ dùng cho vật từng sống, như gỗ, than, xương, hạt. Phương pháp cho biết lúc sinh vật chết, không phải lúc con người dùng nó.

### Bài S24-E1 · Còn một phần tư

Một mẩu than còn 25% cacbon-14. Tính tuổi với chu kỳ 5.730 năm và tuổi quy ước với hệ số 8.033. Hai kết quả lệch nhau bao nhiêu phần trăm?

<details>
<summary>Lời giải S24-E1</summary>

Với chu kỳ 5.730 năm: 25% là hai chu kỳ, t = 11.460 năm. Tuổi quy ước: 8.033 × ln 4 ≈ 11.140 năm. Lệch khoảng 320 năm, tức gần 3%, đúng bằng độ lệch giữa hai chu kỳ bán rã 5.730 và 5.568. Khi đọc một con số tuổi, cần xem đó là tuổi quy ước hay đã hiệu chỉnh sang năm lịch.

</details>

### Bài S24-E2 · Sai số của phép đo

Một mẫu gỗ còn 70% ± 1% cacbon-14. Tính tuổi quy ước và khoảng sai số bằng cách thử hai đầu 69% và 71%.

<details>
<summary>Lời giải S24-E2</summary>

Với 70%: 8.033 × ln(1/0,70) ≈ 2.865 năm. Với 71%: khoảng 2.750 năm. Với 69%: khoảng 2.980 năm. Kết quả nên ghi là 2.870 ± 120 năm. Sai số 1 điểm phần trăm ở phép đo thành hơn một trăm năm ở tuổi, nên viết “2.865 năm” không kèm sai số là chính xác giả.

</details>

### Bài S24-E3 · Một phần trăm cacbon mới

Một mẫu thật ra 40.000 năm tuổi, nhưng 1% cacbon trong mẫu là cacbon hiện đại lẫn vào. Tính lượng cacbon-14 đo được và tuổi suy ra với chu kỳ 5.730 năm.

<details>
<summary>Lời giải S24-E3</summary>

Mẫu sạch còn 2^(−40.000/5.730) ≈ 0,79%. Khi 1% cacbon là hiện đại, lượng đo được là 0,99 × 0,79% + 1% ≈ 1,78%. Tuổi suy ra là 5.730 × log₂(1/0,0178) ≈ 33.300 năm, trẻ hơn thực tế gần 7.000 năm. Với mẫu cổ, cacbon mới lẫn vào còn nhiều hơn cả cacbon-14 gốc. Vì thế phòng thí nghiệm phải làm sạch mẫu rất kỹ, và người lấy mẫu không nên cầm bằng tay trần.

</details>
