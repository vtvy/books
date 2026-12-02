**Đầu ra.** Viết định nghĩa một lượt đặt chỗ tốt, tính ngân sách lỗi và giải thích vì sao trạng thái đường mạng có thể khác trạng thái nghiệp vụ. Bài nối với [W12 về truy vết timeout](12-truy-vet-khi-timeout.md).

## W17.01 · Đặt mục tiêu trên trải nghiệm cần giữ

Thư viện muốn người dùng nhận được câu trả lời đúng và kịp thời. Trong bài, một **yêu cầu mạng đủ điều kiện** là lượt đặt hợp lệ gửi vào endpoint còn được hỗ trợ. Kết quả tốt là nhận xác nhận hoặc nhận từ chối hợp lệ vì hết chỗ trong hai giây, với nội dung đúng. Một phản hồi 200 nhưng không đưa trạng thái đúng bị tính xấu. Hết chỗ có xác minh được tính tốt vì hệ thống đã phản hồi đúng. Dữ liệu cho thử nội bộ hoặc yêu cầu sai định dạng được loại bằng quy tắc đã định.

Một chỉ số khác có thể đo **thao tác đặt** sau tất cả lần gửi lại, thay vì từng yêu cầu mạng. Cả hai đều có ích. Tỷ lệ theo mạng phản ánh chờ đợi; sổ nghiệp vụ cho biết đặt chỗ có ghi và giữ đúng số lượng không. Ghi đơn vị, nguồn dữ liệu, ngưỡng, cửa sổ và cách xử lý chưa có phản hồi cuối. [Google SRE, định nghĩa SLI và SLO theo sự kiện](https://sre.google/workbook/implementing-slos/)

## W17.02 · Đọc ngân sách lỗi trong cửa sổ xác định

Mục tiêu 99,5% trên 28 ngày, tức tỷ lệ xấu cho phép 0,5% theo định nghĩa. Bảng đang có 20.000 yêu cầu đủ điều kiện và 70 xấu. Chỉ số tốt là `(20.000 − 70)/20.000 = 99,65%`. Tại số đã quan sát, 0,5% của 20.000 là 100 sự kiện. Đã dùng 70, còn 30 theo mẫu số này. Nếu có thêm dữ liệu, số lỗi cho phép thay đổi theo tổng đủ điều kiện mới. Nếu là cửa sổ cuốn chiếu, cả sự kiện ra khỏi cửa sổ cũng đổi tử số và mẫu số.

Trong một giờ khác thuộc cửa sổ, có 800 yêu cầu và 24 xấu. Tỷ lệ xấu tại giờ là 3%, tương đương sáu lần mức cho phép 0,5%. Đọc tốc độ dùng ngân sách trong khoảng ngắn cạnh cửa sổ dài. Không cộng riêng số giờ này vào 20.000 nếu các dòng đã có trong tổng. [Google SRE về dùng tốc độ tiêu ngân sách cho cảnh báo](https://sre.google/workbook/alerting-on-slos/)

## W17.03 · Nối số đo với một quyết định có điều kiện

Chính sách ví dụ: nếu cửa sổ dài mất mục tiêu và lỗi đang tăng, ưu tiên sửa và giới hạn tiếp đợt triển khai đang tạo rủi ro. Vẫn dành đường cho bản sửa phục hồi và quyết định có thẩm quyền. Rà nguyên nhân bằng log, báo cáo khách và sổ thao tác. Một lần đo thấp do công cụ thiếu dữ liệu trước hết cần kiểm mẫu, nhưng đừng tự loại hợp lệ các thời điểm xấu để làm đẹp kết quả. [Google SRE, ví dụ chính sách ngân sách lỗi](https://sre.google/workbook/error-budget-policy/)

### Bài W17-E1 · Tính lại sau một lô dữ liệu mới

Giả sử thêm 4.000 yêu cầu với 20 xấu vào cùng cửa sổ, chưa có sự kiện trôi ra. Tính chỉ số và ngân sách còn lại theo mẫu số mới.

<details>
<summary>Lời giải W17-E1</summary>

Tổng 24.000, xấu 90, tốt 23.910, nên chỉ số là 99,625%. Ngân sách theo mẫu số mới là 120; còn 30. Số lỗi tăng 20 nhưng số tối đa cho phép theo tổng mới cũng tăng 20. Ghi rõ cửa sổ chưa mất sự kiện cũ trong phép tính.

</details>

### Bài W17-E2 · Từ chối đúng vì hết chỗ

Trong một lô có phản hồi hết chỗ chính xác trong một giây và một phản hồi 200 báo chỗ đã giữ nhưng sổ không có. Xếp hai yêu cầu.

<details>
<summary>Lời giải W17-E2</summary>

Hết chỗ đúng và kịp thời là yêu cầu tốt theo định nghĩa. Phản hồi 200 sai sổ là yêu cầu xấu. Chỉ đếm đáp ứng kỹ thuật có thể bỏ qua lỗi nghiệp vụ. Dùng mã thao tác và dữ liệu được phép đối chiếu để kiểm đúng nội dung.

</details>

### Bài W17-E3 · Số liệu đang thiếu khi có sự cố

Một phần gateway không gửi log trong 15 phút. Có nên tính toàn bộ phút này là tốt vì không thấy lỗi?

<details>
<summary>Lời giải W17-E3</summary>

Đánh dấu khoảng thiếu dữ liệu. Kiểm nguồn khác, như đo chủ động, log đầu vào và sổ nghiệp vụ. Báo kết quả có phạm vi đã quan sát và cả khoảng chưa rõ; không tự gán tốt hoặc xấu từ sự vắng dòng. Tìm cách sửa theo dõi trước lần ra quyết định tiếp theo.

</details>
