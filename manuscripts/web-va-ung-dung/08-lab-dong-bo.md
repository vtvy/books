**Đầu ra.** Viết một bảng dấu vết đủ để một người khác lặp ca lỗi. Bắt đầu từ thiết kế trong [W05](05-ghi-khi-mat-mang.md), [W06](06-thao-tac-lap.md) và [W07](07-phuc-hoi-phat-hanh.md). [MDN, IndexedDB API](https://developer.mozilla.org/en-US/docs/Web/API/IndexedDB_API)

## W08.01 · Dữ liệu ban đầu và hợp đồng

Ghi chú n1 của A ở bản 4, tiêu đề “Giấy”, thân “Mua 1 ram”. Hai thiết bị X/Y đã đọc bản 4. X gửi X1 thay tiêu đề thành “Vật tư”, máy chủ commit rồi mất phản hồi. Y gửi Y1 thay thân thành “Mua 2 ram” từ bản 4. X gửi lại X1. Sau đó cả hai thiết bị hoạt động bình thường. Giả sử sổ thao tác chỉ lưu thao tác đã commit, khóa gồm chủ sở hữu và mã, kết quả giữ phiên bản lúc commit. Bảng cần có các cột theo thứ tự: yêu cầu, bản trước, có commit hay không, phiên bản trả về hoặc trạng thái, bản hiện hành, yêu cầu còn chờ.

### Chạy ca mô phỏng

[Tải mã lab Python](lab/w08-dong-bo.py). Từ thư mục chứa tệp, chạy `python w08-dong-bo.py` hoặc `python3 w08-dong-bo.py` tùy môi trường. Mã dùng SQLite trong bộ nhớ, chỉ cần thư viện chuẩn. Dữ liệu lab dùng các cụm tiếng Anh tương ứng để đầu ra dễ đọc giữa Windows và macOS.

Thử đọc và dự đoán chuỗi kết quả trước khi chạy. Sau đó tìm dòng `raise SimulatedDisconnect`, chuyển điểm ngắt vào bên trong giao dịch ngay trước khi ghi sổ, rồi dự đoán tình trạng của cả hai bảng sau khi ngoại lệ làm giao dịch được hoàn tác. File lab tập trung vào logic giao dịch phía máy chủ. ID chủ sở hữu là dữ liệu mô phỏng đã qua xác thực. Trong ứng dụng thật nó đến từ phiên do máy chủ kiểm.

### Bài W08-E1 · Lập bảng cho từng bước

Tính kết quả X1, Y1, X1 gửi lại. Sau đó cho Y so ba chiều và gửi Y2. Chỉ ra trạng thái cuối và số dòng lưu.

<details>
<summary>Lời giải W08-E1</summary>

X1 commit bản 5, sổ có X1, thiết bị vẫn còn yêu cầu chờ do mất phản hồi. Y1 gặp bản nền 4 đã cũ và nhận 412, máy chủ ở 5. X gửi lại X1 y nguyên và nhận kết quả bản 5 đã lưu; ghi chú không đổi. Y tải bản 5, giữ tiêu đề mới và thay thân theo bản cục bộ. Y2 dựa bản 5, commit bản 6 có tiêu đề “Vật tư”, thân “Mua 2 ram”. Sổ có hai dòng X1/Y2; Y1 không tạo dòng thành công. Nếu X đọc bản 5 trong lúc Y2 đã commit, nó vẫn có thể báo X1 đã đồng bộ và cần tải bản mới để hiển thị trạng thái chung.

</details>

## W08.02 · Diễn tập lỗi ở ranh giới

Tạo ba điểm ngắt: trước commit, sau commit trước phản hồi, và khi giao diện đã nhận phản hồi nhưng chưa cập nhật hàng đợi. Chạy mỗi điểm với đúng cùng đầu vào và mã thao tác trong lần gửi lại. Chụp bộ đếm phiên bản, số dòng sổ và snapshot thiết bị. Để test xác định, điều khiển điểm ngắt trong môi trường mô phỏng thay vì cố bấm nhanh.

### Bài W08-E2 · Trả kết quả cũ khi máy chủ đã tiến tiếp

X gửi lại X1 sau khi Y2 đã đưa máy chủ lên bản 6. Giả sử X đã thấy snapshot 6 từ một lượt đọc khác trước khi phản hồi X1 đến. Trạng thái nào X cần giữ?

<details>
<summary>Lời giải W08-E2</summary>

X đánh dấu X1 hoàn tất nhưng giữ snapshot 6. Phản hồi thao tác nói về bản 5 lúc X1 commit, còn bản đọc 6 cho biết snapshot mới hơn. Phép kiểm cần đảm bảo số phiên bản đã biết không đi lùi và nội dung bản 6 vẫn hiện sau lần tải lại.

</details>

### Bài W08-E3 · Kiểm đường phục hồi API cũ

Giả sử Y đang dùng bản ứng dụng cũ chỉ gửi trường `title` và đã xếp hàng trước khâu di trú sang `display_title`. Viết một ca đọc và một ca ghi cho giai đoạn chuyển nguồn đọc.

<details>
<summary>Lời giải W08-E3</summary>

Ca đọc: tải bằng ứng dụng cũ ở bản có cột mới và xác nhận phản hồi API vẫn có `title` đúng theo hợp đồng cũ. Ca ghi: dùng yêu cầu đã lưu từ trước, xác nhận máy chủ hiểu trường cũ, ghi hai cột nhất quán và giữ mã thao tác qua thử lại. Kiểm đọc bằng cả phiên bản ứng dụng. Dừng chuyển nếu chưa thể gửi lại hàng đợi của phiên bản còn hỗ trợ.

</details>
