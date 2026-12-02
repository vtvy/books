**Đầu ra.** Viết đặc tả đủ để hai người tính cùng một tỷ lệ từ nhật ký. Bản đồ Đọc dùng chỉ số “người được gán thử nghiệm đã mở ít nhất một bài trong vòng 30 phút”.

## M10.01 · Từ câu hỏi đến hợp đồng dữ liệu

Phân biệt việc bấm nút, điều hướng thành công và nội dung hiển thị được. Nếu câu hỏi là “có mở được bài không?”, chọn sự kiện phát khi nội dung bài đã sẵn sàng theo tiêu chí ứng dụng, thay vì ngay lúc bấm. Một đặc tả ghi tên, điều kiện phát, thời điểm, hệ thống sở hữu, thuộc tính bắt buộc, phiên bản và quy tắc chống trùng. Ví dụ `article_opened` lưu `event_id`, `article_id`, thời gian xảy ra, phiên bản và mã người dùng theo phạm vi đo được phép. Mã ghi chú, nội dung bài riêng, email và số điện thoại không cần cho chỉ số này.

Kiểm căn cứ và phạm vi ghi nhận trước khi kết nối dữ liệu. Danh mục chuyển đổi cần ghi nguồn, hạn lưu và người được truy cập. Với nền tảng có sự kiện chuẩn, cân nhắc dùng hợp đồng khuyến nghị khi khớp ý nghĩa, rồi kiểm phiên bản và môi trường trước khi xem báo cáo. [Google Analytics, sự kiện và tham số](https://support.google.com/analytics/answer/9267735) · [Google Analytics, DebugView](https://support.google.com/analytics/answer/7201382)

## M10.02 · Đếm theo một mốc và một đơn vị

Bảng thử gồm bốn người đều đủ điều kiện và có dữ liệu theo giả định. Mỗi người chỉ thuộc một nhóm gán chính thức. Dùng giờ xảy ra đã thống nhất, rồi lấy mỗi người tối đa một lần. Ở bài này, cửa sổ từ lúc gán đến hết phút 30, gồm hai đầu.

| Người | Giờ gán | Nhật ký hành vi | Kết quả |
|---|---|---|---|
| U1 | 08:00 | Mở 08:02, sự kiện gửi lại cùng ID | Đạt, đếm một |
| U2 | 09:00 | Mở 08:59, không có mở sau gán | Ngoài cửa sổ |
| U3 | 10:00 | Bấm 10:01, lỗi tải trang | Chưa mở |
| U4 | 23:55 | Mở 00:05 ngày kế tiếp | Đạt, cách 10 phút |

Tỷ lệ 2/4 = 50%. Nếu phân cửa sổ theo ngày lịch, U4 có thể bị bỏ. Nếu thay sự kiện thành lượt bấm, U3 có thể được đếm sai. Nếu một lần mở hợp lệ cũng gửi hai ID khác nhau do hai đoạn mã cùng chạy, khử trùng lặp theo `event_id` chỉ loại được lượt gửi lại chung ID. Kiểm song song tỷ lệ cấp người và tỷ lệ lỗi phát sự kiện cấp hành động.

## M10.03 · Kiểm số liệu bằng những ca có kết quả biết trước

Tạo người thử giả. Bấm một lần, tải lỗi một lần, tắt kết nối rồi gửi lại, mở cùng bài hai lần, đổi ngày và kiểm thiết bị khác. So tín hiệu trình duyệt, log tiếp nhận và bảng báo cáo sau độ trễ ghi nhận. Đọc thứ tự với ba trường khi phù hợp: thời gian xảy ra, thời gian nhận và thời gian xử lý. Có trường hợp log đến muộn nhưng vẫn nằm trong cửa sổ hành vi. Luôn xác định thời điểm đóng sổ báo cáo để biết lúc nào được cập nhật.

Nếu nhánh B trội do tỷ lệ gửi log khác, kiểm [tỷ lệ mẫu](06-tac-dong-tang-them.md) và đối chiếu nguồn độc lập trước. Mẫu số thí nghiệm cần giữ nhóm người được gán theo định nghĩa đã chọn. Với nhóm không thể quan sát theo căn cứ hoặc công cụ đo, ghi phạm vi và phân tích thiếu dữ liệu trước khi đưa ra kết luận.

### Bài M10-E1 · Phân biệt giờ nhận và giờ mở

U5 được gán 12:00. Ứng dụng mở bài lúc 12:20, thiết bị gửi lại lúc 12:45. Theo định nghĩa trên, có đếm không?

<details>
<summary>Lời giải M10-E1</summary>

Nếu giờ xảy ra đáng tin và hệ thống tiếp nhận trong giới hạn dữ liệu đến muộn đã định, đếm vì 12:20 là trong cửa sổ. Giữ 12:45 để theo dõi độ trễ, đồng thời ghi quy tắc hiệu chỉnh đồng hồ thiết bị. Nếu chưa xác minh được 12:20, đánh dấu dữ liệu cần kiểm.

</details>

### Bài M10-E2 · ID giống và ID khác

Một người mở bài hai lần thật. Sự kiện lần đầu bị gửi lại cùng ID. Tính số mở và số người mở.

<details>
<summary>Lời giải M10-E2</summary>

Có ba dòng thô. Sau khi loại dòng gửi lại theo ID, còn hai lượt mở. Chỉ số người mở đếm một người nếu có ít nhất một lượt trong cửa sổ. Báo cáo phải đặt đúng tên đơn vị để tránh đọc 2 là hai người.

</details>

### Bài M10-E3 · Kiểm trước khi so phiên bản

Sau khi đổi bộ ghi, số mở nhánh B tăng 6% còn lượt tải trang thành công ở nguồn độc lập giữ nguyên. Viết hai bước đối chiếu.

<details>
<summary>Lời giải M10-E3</summary>

Tách theo phiên bản rồi chạy một thao tác với tài khoản thử để xem một lần hiển thị sinh mấy sự kiện và chúng có chung ID hay không. Tiếp đó nối mẫu với log tải thành công theo thời gian, người thử và mã bài đủ dùng, kiểm chênh theo nhánh. Chỉ đọc tác động sau khi giải thích phần chênh do thay công cụ.

</details>
