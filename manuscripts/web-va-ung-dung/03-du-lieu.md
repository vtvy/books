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

### Bài W03-E1 · Năm lệnh sửa

Bản ghi `n1` của người A đang ở phiên bản 1. Chạy lần lượt câu `UPDATE` của chương với: (1) A, phiên bản 1; (2) A, phiên bản 1; (3) A, phiên bản 2; (4) B, phiên bản 3; (5) A, phiên bản 3, tiêu đề chỉ có dấu cách. Mỗi lần có bao nhiêu hàng đổi, và phiên bản cuối là bao nhiêu?

<details>
<summary>Lời giải W03-E1</summary>

(1) một hàng, phiên bản thành 2. (2) không hàng nào: phiên bản 1 đã cũ. (3) một hàng, thành 3. (4) không hàng nào: B không sở hữu `n1`.

(5) khác hẳn: SQLite báo lỗi ràng buộc `CHECK`, vì `length(trim(title))` bằng 0. Phiên bản cuối là 3.

Không hàng nào đổi và báo lỗi là hai tình huống khác nhau. Máy chủ cần đọc cả hai: một bên là xung đột hoặc không tìm thấy, bên kia là dữ liệu không hợp lệ.

</details>

### Bài W03-E2 · Bỏ điều kiện phiên bản

Hai thiết bị cùng đọc ghi chú “Tưới cây”, thân bài rỗng. Thiết bị một đổi tiêu đề thành “Hạt giống”. Thiết bị hai giữ tiêu đề cũ và ghi thân bài “Mua đất”. Mỗi lần lưu gửi cả hai trường. Nếu bỏ `AND version = :version`, bản cuối là gì? Có điều kiện thì sao?

<details>
<summary>Lời giải W03-E2</summary>

Không có điều kiện: thiết bị hai ghi đè cả hai trường. Bản cuối là “Tưới cây” với thân bài “Mua đất”. Tiêu đề “Hạt giống” mất, và cả hai thiết bị đều đã báo lưu thành công.

Có điều kiện: lệnh thứ hai đổi 0 hàng. Máy chủ trả `412`, thiết bị hai tải phiên bản 2 rồi hợp nhất. Ở đây hai người sửa hai trường khác nhau, nên có thể giữ “Hạt giống” và “Mua đất”. Nếu cùng sửa một trường, phải để người dùng chọn.

</details>

### Bài W03-E3 · Chọn câu trả lời HTTP

Theo hợp đồng trong chương, máy chủ nên trả gì khi: (a) `PATCH` gửi `If-Match` với phiên bản cũ; (b) người B `GET /notes/n1` của người A; (c) trình duyệt gửi lại `POST /notes` với cùng khóa tạo, vì chưa nhận được phản hồi lần đầu; (d) tiêu đề dài 90 ký tự?

<details>
<summary>Lời giải W03-E3</summary>

(a) `412`, kèm hướng dẫn tải lại hoặc hợp nhất.

(b) Trả giống như bản ghi không tồn tại, thường là `404`. Nếu trả `403`, B biết rằng `n1` có thật.

(c) Không tạo bản thứ hai. Trả lại kết quả của lần tạo đầu, cùng địa chỉ bản ghi.

(d) Một mã lỗi phía máy khách như `400` hoặc `422`, nêu rõ trường và giới hạn 80 ký tự. Chương không chốt mã nào; điều cần là cả API dùng thống nhất một mã. Đừng để lỗi `CHECK` thoát ra thành `500`.

</details>
