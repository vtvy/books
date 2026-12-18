Bài tổng hợp này lập báo cáo quý cho một chiến dịch quảng cáo lớp học buổi tối, dùng lại cách đếm người dùng duy nhất ở M19, giới hạn tần suất ở M20 và báo cáo thử nghiệm ở M22. Mọi số liệu là giả lập. Báo cáo dành cho trưởng nhóm, người cần quyết định có tiếp tục chiến dịch và đổi giới hạn tần suất hay không. [Khoảng tin cậy cho tỷ lệ, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)

## Dữ liệu quý

Bảng tháng ghi số người tiếp cận là 3.000, 2.800 và 3.200. Danh sách mã ẩn danh cả quý cho 6.100 người duy nhất. Tổng số lượt hiển thị là 30.000, mỗi lượt tốn 200 đồng. Phân bố theo người: 2.000 người xem đúng 1 lần, 1.500 người xem đúng 2 lần, 2.600 người xem từ 3 lần trở lên. Chương M20 đã đề xuất giới hạn 2 lần, nhưng chiến dịch chưa áp dụng.

Để đo tác động, 10.000 người trong nhóm mục tiêu được chia ngẫu nhiên. 5.000 người thuộc nhóm có thể thấy quảng cáo, 5.000 người thuộc nhóm đối chứng không thấy. Tỷ lệ đăng ký là 4,2% ở nhóm có quảng cáo và 3,6% ở nhóm đối chứng.

## Sản phẩm cần nộp

Nộp một báo cáo năm câu theo chương M22, kèm ba bảng phụ: tiếp cận, tần suất, tác động. Mỗi bảng ghi đơn vị đếm trong tên cột.

### Bài M23-E1 · Tiếp cận

Dòng tổng “tiếp cận quý = 9.000” sai ở đâu? Tần suất trung bình là bao nhiêu?

<details>
<summary>Lời giải M23-E1</summary>

9.000 là tổng số người tiếp cận theo tháng, đếm trùng người xuất hiện ở nhiều tháng. Tiếp cận quý là 6.100 người duy nhất. Tần suất trung bình là 30.000 / 6.100 ≈ 4,9 lượt mỗi người.

</details>

### Bài M23-E2 · Lượt vượt giới hạn

Nếu áp dụng giới hạn 2 lần, bao nhiêu lượt hiển thị và bao nhiêu tiền đã chi cho các lượt vượt giới hạn?

<details>
<summary>Lời giải M23-E2</summary>

Dưới giới hạn 2 lần, số lượt có thể giữ là 2.000 × 1 + 1.500 × 2 + 2.600 × 2 = 10.200. Phần vượt là 30.000 − 10.200 = 19.800 lượt, tốn 3.960.000 đồng. Đây là chi phí, không phải phần lỗ chắc chắn. Mức lợi ích của các lượt ấy dựa vào ước lượng giá trị biên ở M20.

</details>

### Bài M23-E3 · Tác động

Tính chênh lệch và khoảng tin cậy 95% gần đúng, rồi viết câu kết luận.

<details>
<summary>Lời giải M23-E3</summary>

Chênh lệch là 0,6 điểm phần trăm. Sai số chuẩn khoảng 0,39 điểm, khoảng 95% từ khoảng −0,16 đến +1,36 điểm. Kết luận: “Nhóm có quảng cáo đăng ký nhiều hơn 0,6 điểm phần trăm, nhưng mức tăng thực có thể từ hơi âm đến khoảng 1,4 điểm, tức chưa loại trừ khả năng quảng cáo không có tác dụng. Đề xuất áp dụng giới hạn 2 lần để giảm khoảng 4 triệu đồng chi cho lượt vượt giới hạn, rồi đo lại trong quý sau.”

</details>
