## Mô hình dữ liệu và ranh giới trách nhiệm

Khi cần đồng bộ nhiều thiết bị, máy chủ giữ bản ghi chính và mỗi thiết bị gửi yêu cầu cập nhật. Bắt đầu bằng hai câu hỏi: ai sở hữu ghi chú và khi hai thiết bị sửa cùng lúc thì bản nào được lưu? Dưới đây là lược đồ SQLite cho bài tập. `owner_id` lấy từ phiên đã xác thực trên máy chủ. `version` phục vụ phát hiện ghi đè.

~~~sql
CREATE TABLE note (
  id TEXT PRIMARY KEY NOT NULL,
  owner_id TEXT NOT NULL,
  title TEXT NOT NULL CHECK(length(trim(title)) BETWEEN 1 AND 80),
  body TEXT NOT NULL CHECK(length(body) <= 1000),
  version INTEGER NOT NULL DEFAULT 1 CHECK(version >= 1)
);
CREATE INDEX note_by_owner ON note(owner_id, id);
~~~

Một lượt sửa có thể dùng truy vấn tham số dưới đây. Lấy `version` từ phiên bản bản ghi mà giao diện đã đọc. Máy chủ kiểm tra hàng bị ảnh hưởng. Với máy khách dùng `If-Match`, trả `412` khi phiên bản đã đổi và gửi hướng dẫn tải lại hoặc hợp nhất. Với bản ghi ngoài phạm vi của tài khoản, dùng cách trả lời nhất quán với bản ghi vắng mặt.

~~~sql
UPDATE note
SET title = :title, body = :body, version = version + 1
WHERE id = :id AND owner_id = :owner_id AND version = :version;
~~~

### Hợp đồng HTTP tối thiểu

- `GET /notes` trả các ghi chú của tài khoản và mã 200. Khi danh sách dài, thêm giới hạn và con trỏ ổn định.
- `POST /notes` tạo ghi chú, trả 201 và địa chỉ của bản ghi vừa tạo. Nếu trình duyệt có thể gửi lại khi mạng gián đoạn, giữ một khóa theo lần tạo và ràng buộc duy nhất theo tài khoản.
- `PATCH /notes/{id}` sửa trường đã gửi và kiểm phiên bản. Giữ dữ liệu người dùng đang nhập ở giao diện khi có xung đột.
- `DELETE /notes/{id}` xóa hoặc đánh dấu xóa theo chính sách lưu trữ. Ghi rõ hành vi khi yêu cầu lặp lại.

### Bài tập SQL

Tạo bản ghi `n1` cho người A với phiên bản 1. Mô phỏng hai thiết bị đọc phiên bản 1. Thiết bị thứ nhất sửa thành “Hạt giống” và truy vấn thay đổi một hàng. Thiết bị thứ hai dùng cùng phiên bản, truy vấn thay đổi 0 hàng. Đọc lại phiên bản 2 và thử thông tin của người B, truy vấn vẫn thay đổi 0 hàng. Dùng biến liên kết ở thư viện truy cập dữ liệu để giữ câu lệnh và giá trị tách biệt.

[SQLite CREATE TABLE](https://www.sqlite.org/lang_createtable.html) · [RFC 9110 về HTTP](https://www.rfc-editor.org/rfc/rfc9110.html)
