**Đầu ra.** Dựng dòng thời gian từ gateway, dịch vụ và worker. Từ đó xác định yêu cầu nào hết hạn, đặt chỗ nào đã ghi và bằng chứng nào còn thiếu. Bài tiếp nối [W11](11-dat-cho-dung-cho.md).

## W12.01 · Dùng đúng mã để hỏi đúng câu

Mã lần thử HTTP trả lời “yêu cầu mạng nào?”. Mã thao tác nghiệp vụ trả lời “khách đang yêu cầu ghi việc gì?”. Mã đặt chỗ trả lời “bản ghi nào đã hình thành?”. Một thao tác (P1) có thể đi qua hai lần thử có trace khác nhau và vẫn tạo đúng một B17. Trace gồm các span mô tả từng phần xử lý. ID trace và span giúp ghép log phù hợp trong cùng đường đi. Nếu worker xử lý sau qua hàng đợi, mang mã công việc và liên hệ nhân quả phù hợp. Với hai trace độc lập, có thể ghép bằng mã đã thiết kế hoặc liên kết span, thay vì sửa chung ID. [OpenTelemetry, mô hình trace](https://opentelemetry.io/docs/specs/otel/trace/data-model/) · [OpenTelemetry, mô hình log](https://opentelemetry.io/docs/specs/otel/logs/data-model/)

Giữ riêng thời điểm sự kiện và thời điểm hệ thống ghi nhận. Trong bài, các mốc đã được căn chỉnh về cùng một đồng hồ. Ở hệ thống phân tán, so lệch đồng hồ và dùng duration đo tại cùng tiến trình hoặc quan hệ cha–con trước khi đặt các mốc sát nhau. Dùng ID giả trong bài. Khi triển khai, chọn độ chi tiết và thời hạn giữ, không đưa nội dung yêu cầu, token hoặc dữ liệu người dùng vào log nếu không cần cho chẩn đoán.

## W12.02 · Đi theo đường commit và đường phản hồi

| Mốc từ 10:00:00 | Nguồn | Trace / thao tác | Quan sát |
|---|---|---|---|
| 0 ms | Gateway | T1 / P1 | Nhận yêu cầu, hạn phản hồi 300 ms |
| 20 ms | Dịch vụ | T1 / P1 | Bắt đầu giao dịch |
| 140 ms | Cơ sở dữ liệu | T1 / P1 | Commit B17 và việc gửi xác nhận |
| 300 ms | Gateway | T1 / P1 | Hết thời gian chờ kết quả, trả 504 |
| 500 ms | Gateway | T2 / P1 | Người dùng thử lại với cùng mã |
| 550 ms | Dịch vụ | T2 / P1 | Đọc B17 từ kết quả đã lưu, trả 200 |
| 900 ms | Worker | Tác vụ J17 cho B17 | Xác nhận gửi email lần đầu |

504 cho biết gateway không nhận phản hồi kịp trong hệ thống mô phỏng; dòng commit cho biết tác động đã được ghi. Mốc 900 ms thuộc tác vụ nền và không giải thích trực tiếp vì sao phản hồi T1 không tới sau commit. Cần kiểm khoảng từ 140 tới 300, nguồn có thể gồm log gửi phản hồi, thời gian xử lý tiếp hoặc lỗi đường truyền. Sau đó xem điều kiện [retry cùng mã](06-thao-tac-lap.md).

## W12.03 · Tách chỉ số mạng và chỉ số nghiệp vụ

Bảng theo mạng đếm hai yêu cầu, một 504 và một 200. Bảng đặt chỗ theo thao tác đếm một đặt thành công. Dùng tỷ lệ timeout theo yêu cầu để phát hiện trải nghiệm kém; dùng tỷ lệ trạng thái cuối theo thao tác để đánh giá nghiệp vụ. Ghi rõ nếu trạng thái cuối chưa biết do thiếu log hoặc sổ nghiệp vụ. Giữ một ma trận thời gian: trước commit, sau commit trước phản hồi, gửi lại, xử lý nền. Ở mỗi ca xác định đầu ra nhìn từ ba phía gồm khách, sổ nghiệp vụ và tác vụ đã phát.

### Bài W12-E1 · Khoảng thời gian không có bằng chứng

Cần kiểm khoảng nào để chẩn đoán T1? Có thể kết luận worker chậm gây 504 từ bảng không?

<details>
<summary>Lời giải W12-E1</summary>

Kiểm đường sau commit khoảng 140–300 ms, và xem mốc ghi phản hồi, thời gian xử lý tại ứng dụng, kết nối hoặc cấu hình gateway. Worker gửi email ở 900 ms qua đường nền. Chưa có bằng chứng rằng nó nằm trên đường phản hồi T1, nên giữ câu đó dưới dạng giả thuyết nếu cấu hình về sau cho thấy có phụ thuộc.

</details>

### Bài W12-E2 · Một dòng biến mất

Giả sử mất dòng commit và T2 cũng trả 504. Có được kết luận không đặt chỗ không?

<details>
<summary>Lời giải W12-E2</summary>

Chưa đủ. Hai lần hết hạn là quan sát đường mạng. Kiểm sổ đặt chỗ và sổ thao tác bằng quyền phù hợp, tìm P1 và trạng thái đã ghi. Nếu hệ thống chưa xác nhận được, báo đang kiểm thay vì tạo yêu cầu mới khác mã. Bài kiểm còn cần xác định lý do thiếu log và nguồn nào đủ tin cậy để kết luận.

</details>

### Bài W12-E3 · Tính tỷ lệ theo hai lớp

Trong 500 thao tác, có 540 yêu cầu mạng và 45 timeout. Sau đối chiếu, 475 thao tác có bản ghi thành công, 20 thất bại và 5 chưa rõ. Tính hai chỉ số và giải thích 5 bản chưa rõ.

<details>
<summary>Lời giải W12-E3</summary>

Tỷ lệ timeout theo mạng là 45/540 ≈ 8,33%. Tỷ lệ thành công xác nhận trên toàn bộ thao tác là 475/500 = 95%. Báo thêm 1% chưa rõ. Trong số các thao tác đã biết, 475/495 ≈ 95,96%, trả lời câu hỏi khác. Giữ 5 bản chưa rõ trong báo cáo, mở phiếu đối chiếu và cập nhật khi có bằng chứng.

</details>
