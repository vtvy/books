Sau chương này, bạn có thể chia một thay đổi dữ liệu thành các bước tương thích và viết một bài diễn tập phục hồi có điều kiện dừng. Ví dụ là Sổ Tay chuyển một trường `title` sang `display_title`. [Martin Fowler, Parallel Change](https://martinfowler.com/bliki/ParallelChange.html)

## W07.01 · Xác định các phiên bản cùng tồn tại

Một tab có thể còn mở mã hôm qua. Một yêu cầu từ hàng đợi có thể mang định dạng cũ. Máy chủ phiên bản mới có thể chạy cùng phiên bản cũ trong lúc triển khai. Vẽ ma trận giữa mã cũ và mới, dữ liệu cũ và mới, trình duyệt cũ và mới. Sau mỗi bước, hỏi tác vụ đọc ghi nào cần còn chạy.

Ví dụ dùng cơ sở dữ liệu có thể thêm trường mới dưới dạng nullable trong giai đoạn đầu. Khi hai trường cùng tồn tại, chốt một nguồn dữ liệu chuẩn ở mỗi giai đoạn. Khi sao song song, đưa hai cập nhật vào cùng giao dịch và đo hàng có hai giá trị lệch.

| Giai đoạn | Đọc | Ghi | Điều kiện qua bước |
|---|---|---|---|
| Mở rộng lược đồ | `title` | Mã cũ ghi `title` | Mọi bản mã cũ vẫn đọc, ghi được |
| Đưa mã tương thích lên | `title` | Phiên bản mới ghi cả hai cột | Mọi tiến trình ghi cũ đã rời |
| Điền dữ liệu | `title` | Ghi song song | Hết giá trị trống, đối chiếu hai trường |
| Chuyển nguồn đọc | `display_title` | Ghi song song | Bản mới đọc đúng và còn đường quay lại |
| Thu gọn | `display_title` | Cột mới | Mã cũ và hợp đồng API cũ đã hết hỗ trợ theo chính sách |

Không lấy số tiến trình cũ bằng 0 từ một tín hiệu đơn lẻ. Kiểm phiên bản yêu cầu, tiến trình nền, thao tác tồn và thời hạn hỗ trợ. Giữ đường tương thích API khi đổi tên nội bộ để thiết bị cũ tiếp tục gửi đúng dữ liệu. Một lần quay lại phiên bản ghi cột cũ trong giai đoạn ghi song song làm cột mới lại có thể lệch; phải soát lại trước khi chuyển đọc.

## W07.02 · Chia ngân sách phục hồi

Mục tiêu phục hồi có hai trục. **RPO** diễn tả mức mất dữ liệu theo thời gian mà kế hoạch chấp nhận. **RTO** là mục tiêu thời gian khôi phục khả năng dùng. Ví dụ trong bài diễn tập, nhóm đặt RPO 15 phút và RTO 45 phút. Bản sao được tạo lúc 10:00, phát hiện lỗi lúc 10:12, khôi phục vào môi trường tách biệt xong lúc 10:38. Nếu dữ liệu tốt cuối cùng trong bản sao thật sự ở mốc 10:00, cửa sổ mất tiềm năng là 12 phút. Khoảng tới 10:38 là 26 phút tính từ 10:12. Cộng tiếp phần thời gian kiểm và chuyển lại lưu lượng trước khi kết luận đạt RTO.

Có bản sao chưa chứng minh được khôi phục. Kiểm số hàng và mẫu ID, đối chiếu chủ sở hữu, thử mở ghi chú có dấu, thử cập nhật sau khôi phục và so trạng thái sổ thao tác. Cô lập gửi thông báo và các tác động bên ngoài trong môi trường thử. Báo phiên bản ứng dụng, phiên bản schema và thời điểm bản sao bằng nhật ký để lặp lần sau.

## W07.03 · Đọc bằng chứng sau triển khai

Theo dõi tỷ lệ lỗi lưu, số yêu cầu gửi lại, thời gian đồng bộ, tỷ lệ 412 theo phiên bản máy khách và số hàng lệch giữa hai cột. Mỗi chỉ số có nguồn, cửa sổ và ngưỡng thử. Không ghi nội dung riêng tư của ghi chú vào log. Dùng ID thao tác, phiên bản, trạng thái và khoảng thời gian để lần theo một yêu cầu.

Ở giai đoạn thử, đặt ngưỡng ví dụ trên dữ liệu mô phỏng: tạm dừng mở rộng nếu hơn 5 trong 500 yêu cầu lưu thất bại ngoài nhóm xung đột dự kiến, hoặc có bất kỳ hàng lệch nào trong mẫu đối chiếu sau chuyển đọc. Ghi ai quyết định, quyết định lúc nào và thao tác nào có thể quay lại. Tách sửa lỗi ứng dụng với sửa dữ liệu để không hiểu việc redeploy là tự động đưa dữ liệu về trạng thái cũ.

### Bài W07-E1 · Tab cũ vẫn gửi dữ liệu

Sau khi cột mới đã có dữ liệu, một worker cũ còn ghi `title` mỗi đêm. Chọn giai đoạn cần dừng và tín hiệu cần xem.

<details>
<summary>Lời giải W07-E1</summary>

Giữ đọc từ cột cũ. Nâng cấp worker sang hợp đồng ghi kép hoặc thay bằng tiến trình tương thích, kiểm nhật ký phiên bản và tác vụ theo lịch. Sau đó chạy điền lại theo dữ liệu chuẩn và đối chiếu số hàng lệch. Khi không còn tác nhân ghi đơn, có thể thử chuyển nguồn đọc theo nhóm nhỏ.

</details>

### Bài W07-E2 · Hai mục tiêu phục hồi

Lỗi bắt đầu lúc 09:58. Bản sao sạch gần nhất đến 09:45. Từ lúc phát hiện tới lúc khôi phục ghi chú hết 30 phút, kiểm dữ liệu mất 12 phút và bật lại dịch vụ mất 7 phút. Đánh giá theo RPO 15 phút và RTO 45 phút.

<details>
<summary>Lời giải W07-E2</summary>

RPO đạt theo giả định dữ liệu sạch kết thúc 09:45, vì khoảng cách đến lỗi là 13 phút. RTO tính đủ 30 + 12 + 7 = 49 phút nên vượt 4 phút theo điểm bắt đầu đo đã nêu. Bước kế tiếp là đo thời gian từng kiểm tra và xác định phần có thể tự động hóa mà vẫn bao phủ kiểm tra quyền, dữ liệu và khả năng lưu.

</details>

### Bài W07-E3 · Có tạm dừng không?

Dùng hai ngưỡng ở W07.03. Đợt một: 500 yêu cầu lưu, 14 lỗi, trong đó 8 lỗi `412` do xung đột dự kiến. Đợt hai, sau chuyển đọc: 1.200 yêu cầu, 11 lỗi ngoài nhóm xung đột, và một hàng lệch trong mẫu đối chiếu. Mỗi đợt nên làm gì?

<details>
<summary>Lời giải W07-E3</summary>

Đợt một: 14 − 8 = 6 lỗi ngoài dự kiến, hơn 5 trong 500. Tạm dừng.

Đợt hai: 5 trong 500 là 1%, tương ứng 12 lỗi trong 1.200. Có 11 lỗi, khoảng 0,92%, nên ngưỡng lỗi chưa bị vượt. Nhưng ngưỡng thứ hai cho phép 0 hàng lệch, nên vẫn tạm dừng.

Trước khi cho chạy tiếp, tìm phiên bản nào đã ghi hàng lệch ấy. Triển khai lại mã không sửa được dữ liệu đã lệch. Cũng nên ghi rõ ngay từ đầu rằng ngưỡng tính theo tỷ lệ, để không ai hiểu là “quá 5 lỗi” cho mọi cỡ đợt.

</details>
