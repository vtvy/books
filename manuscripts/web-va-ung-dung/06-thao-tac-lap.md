Sau chương này, bạn có thể thiết kế hai hàng rào độc lập cho việc sửa ghi chú: mã thao tác chặn tác động lặp của một yêu cầu và phiên bản chặn ghi đè một sửa đổi mới hơn. Ví dụ tiếp tục từ [W05](05-ghi-khi-mat-mang.md).

## W06.01 · Hai câu hỏi trong mỗi yêu cầu

Một máy khách gửi PATCH khi bản trên màn hình được tạo từ phiên bản 7. Máy chủ ghi thành công phiên bản 8, nhưng mạng ngắt trước khi phản hồi. Máy khách gửi lại. Nếu chỉ chạy điều kiện phiên bản, yêu cầu lặp nhận 412 dù kết quả của lần trước đã tồn tại. Nếu chỉ dùng khóa thao tác, hai máy khách khác nhau mỗi bên dùng khóa riêng vẫn có thể đè thay đổi của nhau. Giữ cả mã thao tác lẫn phiên bản.

HTTP `If-Match` dùng so sánh ETag mạnh và áp dụng điều kiện trước hành động tương ứng. Với ứng dụng này, ví dụ dùng `If-Match: "n1-v7"` trên một biểu diễn JSON xác định. Phản hồi hiện trạng HTTP 412 giúp thiết bị biết phiên bản nền đã đổi. Khi máy chủ có bằng chứng chắc chắn một yêu cầu lặp chính là thao tác đã thành công, hợp đồng ứng dụng có thể trả kết quả thành công đã ghi. Tách hợp đồng này khỏi cách gửi lại một yêu cầu mới. [RFC 9110 §13.1.1](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.1)

## W06.02 · Thiết kế sổ thao tác trong cùng cơ sở dữ liệu

Tạo khóa duy nhất `(owner_id, operation_id)`. Sổ giữ tóm tắt đầu vào gồm hành động, đích, phiên bản nền và hàm băm nội dung đã chuẩn hóa, cùng kết quả cần trả lại. Ví dụ dùng cột `result_version` để đọc tối thiểu. Nếu API cam kết trả nguyên trạng phản hồi sau thao tác thì lưu biểu diễn phản hồi cần thiết. Dùng hạn lưu đủ dài theo thời gian ứng dụng cho phép gửi lại, và xử lý rõ trường hợp bản sao đã hết hạn.

~~~sql
CREATE TABLE note_operation (
  owner_id TEXT NOT NULL,
  operation_id TEXT NOT NULL,
  input_hash TEXT NOT NULL,
  result_version INTEGER NOT NULL CHECK(result_version >= 1),
  PRIMARY KEY (owner_id, operation_id)
);
~~~

Luồng cho SQLite trong ví dụ:

1. Xác thực người gửi và kiểm quyền trên đích theo trạng thái hiện tại.
2. Bắt đầu giao dịch ghi. Tìm mục cùng phạm vi và mã thao tác. Nếu có và băm trùng, trả kết quả lưu. Nếu băm lệch, trả lỗi hợp đồng, ví dụ 409.
3. Nếu chưa có, thử cập nhật ghi chú theo ràng buộc cả chủ sở hữu và phiên bản. Khi độ mới không khớp, kết thúc giao dịch theo luồng xung đột.
4. Ghi kết quả vào sổ rồi commit. Phản hồi thành công sau commit.

SQLite cho phép một giao dịch ghi tại một thời điểm. Một bài lab có thể dùng `BEGIN IMMEDIATE` và xử lý bận với giới hạn thử lại. Chạy mạng hoặc gọi dịch vụ khác sau khi giữ dữ liệu cần thiết. Nếu một tác động ngoài cơ sở dữ liệu cũng cần chạy, lưu việc cần làm trong cùng giao dịch và cho tiến trình nền chuyển giao theo mã riêng. Bên nhận cần có cơ chế nhận lặp phù hợp. [SQLite về giao dịch](https://www.sqlite.org/lang_transaction.html)

## W06.03 · Hợp nhất ba chiều ở mức trường

Điện thoại và máy tính cùng đọc bản 7. Trên điện thoại người dùng đổi tiêu đề. Trên máy tính người dùng sửa thân bài. Khi máy tính nhận 412, so từng trường giữa **bản nền 7**, **bản trên máy chủ 8** và **bản sửa cục bộ**. Trường chỉ đổi ở một phía lấy giá trị phía đó. Nếu hai phía đổi thành cùng giá trị, giữ giá trị chung. Nếu cả hai đổi khác nhau, mở lựa chọn rõ ràng cho người đọc. Thao tác hợp nhất gửi phiên bản nền mới và mã thao tác mới.

Xóa cần chính sách riêng. Nếu máy chủ đã xóa khi máy khách đang sửa, giữ bản nháp đủ để người dùng sao chép hoặc tạo ghi chú mới theo ý mình. Nhận diện xóa bằng bản đánh dấu hoặc cơ chế đồng bộ có phạm vi, thời hạn và quy tắc rõ ràng.

### Bài W06-E1 · Một khóa, hai nội dung

K1 đã đưa ghi chú n1 lên phiên bản 8. Ba yêu cầu tiếp theo lần lượt là K1 y nguyên, K1 đổi thân bài, và K2 dựa trên bản 7. Xác định kết quả và phiên bản cuối.

<details>
<summary>Lời giải W06-E1</summary>

K1 y nguyên trả kết quả đã ghi cho phiên bản 8 nếu quyền hiện tại và hạn lưu còn phù hợp. K1 đổi nội dung thất bại vì một mã thao tác chỉ tương ứng với một đầu vào. K2 là yêu cầu mới, gặp tiền điều kiện phiên bản cũ nên nhận 412. Phiên bản cuối vẫn là 8. Kiểm bằng đếm số hàng nhật ký và kiểm số lần cập nhật ghi chú.

</details>

### Bài W06-E2 · Hai phía cùng đổi thân bài

Bản 7 ghi “Mua giấy”. Bản máy chủ 8 ghi “Mua giấy A4”. Bản cục bộ từ 7 ghi “Mua giấy A5” và có tiêu đề mới. Điền kết quả hợp nhất.

<details>
<summary>Lời giải W06-E2</summary>

Tiêu đề chỉ đổi cục bộ thì có thể giữ tự động. Thân bài có hai thay đổi khác nhau nên trình ra cả hai và giữ bản nháp. Sau khi người dùng chọn hoặc gõ bản hợp nhất, gửi mã mới với phiên bản nền 8. Nếu phiên bản 9 xuất hiện trước lúc gửi, lặp quy trình với nền phù hợp.

</details>

### Bài W06-E3 · Máy chủ dừng giữa hai lệnh

Giả sử ghi chú được cập nhật thành phiên bản 8, tiến trình chết ngay trước khi ghi sổ thao tác. So đích cần đạt nếu dùng một giao dịch chung và nếu dùng hai giao dịch độc lập.

<details>
<summary>Lời giải W06-E3</summary>

Nếu cả hai lệnh thuộc một giao dịch chưa commit, cập nhật bị hoàn tác và yêu cầu có thể chạy lại một lần. Nếu hai lệnh độc lập, ghi chú có thể đã là 8 nhưng sổ vắng. Khi gửi lại, cơ chế không còn bằng chứng chắc chắn thao tác đó đã thành công và có thể trả nhầm xung đột. Đặt thử điểm dừng trước commit rồi kiểm cả hai bảng, sau đó thử lại ở ngay sau commit trước phản hồi.

</details>
