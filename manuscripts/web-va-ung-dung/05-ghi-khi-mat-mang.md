Sau chương này, bạn có thể lần theo một lần sửa từ lúc người dùng bấm Lưu đến lúc máy chủ xác nhận, kể cả khi trình duyệt đóng giữa chừng. Hồ sơ thực hành gồm một ghi chú, hàng đợi gửi và nhật ký trạng thái.

## W05.01 · Tách bản đang đọc, bản đang sửa và yêu cầu gửi

Trong [bản một thiết bị](02-trang-thai.md), mảng ghi chú và `localStorage` đủ để hiển thị lại dữ liệu sau khi tải trang. Khi có máy chủ, phải nhớ thêm việc nào đã gửi, máy chủ xác nhận tới phiên bản nào và giao diện đang hiển thị bản sửa nào. Chỉ lưu cờ “chưa đồng bộ” trên ghi chú dễ làm mất ranh giới giữa hai lần sửa liên tiếp.

Sổ Tay dùng ba bản ghi:

- **Bản máy chủ gần nhất đã biết**, chứa ID, nội dung và phiên bản. Nó làm mốc khi so ba chiều.
- **Bản sửa đang hiển thị**, phục vụ phản hồi tức thời. Hai lần bấm Lưu có thể đưa bản trên màn hình đi xa hơn bản đã được máy chủ xác nhận.
- **Yêu cầu lưu bền**, chứa mã thao tác, ID ghi chú, nội dung gửi, phiên bản gốc và trạng thái. Giữ yêu cầu đang gửi bất biến để một lần thử lại có đúng dữ liệu trước đó.

Một mức triển khai đầu tiên để giản lược là mỗi ghi chú có tối đa một yêu cầu đang gửi, cùng một bản sửa mới hơn nếu người dùng tiếp tục nhập. Các ghi chú khác nhau có thể gửi độc lập. Sau khi nhận phản hồi, ghi phiên bản máy chủ mới và tạo yêu cầu tiếp theo từ bản sửa còn chờ.

## W05.02 · Chuyển trạng thái qua một giao dịch cục bộ

IndexedDB cung cấp giao dịch trên nhiều object store cùng cơ sở dữ liệu. Dùng một giao dịch `readwrite` cho store `notes` và `outbox`. Ghi bản sửa lẫn yêu cầu. Khi sự kiện hoàn tất của giao dịch tới, giao diện có thể báo “Đã lưu trên thiết bị”. Một yêu cầu ghi riêng lẻ thành công vẫn có thể đi cùng một giao dịch bị hủy sau đó. Mở giao dịch khác khi nhận phản hồi mạng. Giữ kết nối HTTP bên ngoài giao dịch IndexedDB. [MDN về IDBTransaction](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction)

| Sự kiện | Thay đổi bền trên thiết bị | Thông báo |
|---|---|---|
| Người dùng lưu khi mất mạng | Ghi bản sửa và yêu cầu trong một giao dịch | Đã lưu trên thiết bị |
| Gửi và đứt kết nối trước phản hồi | Giữ nguyên mã thao tác và nội dung | Đang chờ đồng bộ |
| Nhận 200 kèm phiên bản mới | Cập nhật bản máy chủ, xác nhận đúng yêu cầu | Đã đồng bộ nếu hết thao tác chờ |
| Nhận 412 | Giữ bản sửa, lưu bản máy chủ mới theo quy trình tải lại | Cần kiểm xung đột |
| Hết phiên đăng nhập | Giữ dữ liệu theo tài khoản và tạm dừng gửi | Đăng nhập lại để đồng bộ |

Khi ứng dụng mở lại, tải hàng đợi trước khi quyết định thông báo. Thông báo “đã đồng bộ” dựa vào trạng thái bền. Dữ liệu trong trình duyệt vẫn phụ thuộc vào thiết bị và chính sách lưu trữ. Với công việc quan trọng, cung cấp xuất dữ liệu và nêu rõ thời điểm vẫn cần sao lưu.

## W05.03 · Lần theo hai lần sửa cùng một ghi chú

Bản đã biết là phiên bản 7, tiêu đề “Hạt giống”. Mai đổi tiêu đề thành “Hạt giống tháng tư”, tạo O1 dựa trên bản 7. Khi O1 đang gửi, Mai ghi thêm “Mua hai túi”. Giao diện giữ nội dung mới. Máy chủ trả O1 thành công và ghi phiên bản 8. Thiết bị ghi bản xác nhận 8, xây O2 từ bản sửa mới với mốc 8. O1 rời hàng đợi. O2 đi sau, nên nội dung và tiêu đề cuối vẫn khớp với màn hình.

Nếu máy chủ trả phản hồi O1 lần thứ hai, ứng dụng đối chiếu mã O1 với yêu cầu đang chờ. Chỉ cập nhật khi phản hồi gắn với thao tác còn hiệu lực và phiên bản nhận được phù hợp; xử lý lặp nên để trạng thái giữ nguyên. Để hiểu vì sao máy chủ trả được kết quả cũ sau mất mạng, đọc [W06](06-thao-tac-lap.md).

### Bài W05-E1 · Tắt máy đúng lúc

Đặt giả thuyết máy bị tắt sau khi ghi thành công một dòng vào `notes` nhưng trước khi tạo `outbox`. So sánh hai giao dịch tuần tự và một giao dịch chung. Khi mở lại, kết quả nào được phép?

<details>
<summary>Lời giải W05-E1</summary>

Với hai giao dịch tuần tự, có cửa sổ trong đó ghi chú được lưu mà hàng đợi vắng mặt. Dùng một giao dịch chung để hai thay đổi cùng hoàn tất hoặc cùng bị hủy. Sau khi mở lại, kiểm trường hợp còn bản cũ với hàng đợi cũ, hoặc có đủ bản mới và yêu cầu gửi. Thử bằng cách chủ động hủy giao dịch sau khi đặt lệnh ghi đầu tiên, rồi tải lại cả hai store.

</details>

### Bài W05-E2 · Phản hồi đến khi còn bản sửa

Máy chủ xác nhận O1 là phiên bản 8. Giao diện đang hiện bản sửa mới tạo sau O1. Hãy mô tả ba cập nhật và một điều người đọc cần thấy trên màn hình.

<details>
<summary>Lời giải W05-E2</summary>

Giữ màn hình ở bản sửa mới, ghi snapshot xác nhận 8, rồi tạo O2 từ bản hiện hành dựa trên 8 và kết thúc O1 trong cùng giao dịch cục bộ. Màn hình giữ thông báo còn chờ. Một ca kiểm thử hữu ích trì hoãn phản hồi O1, nhập thay đổi tiếp theo rồi cho O1 về. Kết quả cần giữ được cả hai lần thay đổi.

</details>

### Bài W05-E3 · Hết phiên đăng nhập sau khi đi tàu

A sửa riêng ba ghi chú khi mất mạng. Sau đó B đăng nhập vào cùng trình duyệt. Thiết kế một khóa lưu và chính sách gửi cho tình huống này.

<details>
<summary>Lời giải W05-E3</summary>

Đặt phạm vi dữ liệu cục bộ theo ID tài khoản và không gian làm việc, ví dụ khóa kép gồm ID phạm vi và ID ghi chú. Worker gửi đối chiếu phạm vi của phiên hiện tại trước khi lấy mục khỏi hàng đợi. B nhận kho riêng. A đăng nhập lại thì hàng đợi của A mới được khôi phục theo chính sách đã chọn. Thử đổi tài khoản giữa lúc mạng chập chờn, quan sát các yêu cầu đi ra và bảo đảm nội dung A vắng mặt trong phiên B.

</details>
