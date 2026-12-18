Người phụ trách tích hợp email sắp rời dự án vào ngày 15. Khóa API của dịch vụ gửi email đang nằm trong ba thành phần: máy chủ web, tác vụ gửi thông báo và công cụ báo cáo. Nhóm cần đổi khóa trước ngày ấy mà không làm gián đoạn việc gửi thư. Đổi khóa an toàn cần một khoảng chồng lấn: khóa mới được dùng trước, khóa cũ chỉ bị thu hồi khi có bằng chứng không còn ai dùng. [OWASP, quản lý bí mật](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

## Lập danh mục trước khi đổi

Mỗi bí mật có một dòng trong danh mục: tên, nơi lưu, các thành phần dùng, người chịu trách nhiệm, quyền và ngày hết hạn. Người chịu trách nhiệm phải là một nhóm hoặc vai trò, không phải một cá nhân sắp nghỉ. Nếu nhà cung cấp cho phép, tạo khóa mới với quyền hẹp nhất đủ dùng, chẳng hạn chỉ gửi thư mà không quản lý tài khoản.

Thứ tự gồm năm bước. Tạo khóa mới K2. Cập nhật K2 vào kho bí mật. Triển khai lại từng thành phần để đọc K2. Theo dõi nhật ký của nhà cung cấp cho đến khi K1 không còn được dùng trong một khoảng quan sát đã thống nhất. Thu hồi K1. Nếu nhà cung cấp ghi nhật ký theo khóa, truy vấn có thể như sau:

```sql
SELECT key_id, client_ip, user_agent, count(*) AS uses, max(used_at) AS last_used
FROM provider_key_usage
WHERE key_id = 'K1' AND used_at >= now() - interval '24 hours'
GROUP BY key_id, client_ip, user_agent
ORDER BY last_used DESC
```

## Thời gian chồng lấn

Giả sử máy chủ web được triển khai lại lúc 09:00 ngày 12, tác vụ thông báo lúc 14:00 và công cụ báo cáo chỉ chạy một lần mỗi đêm lúc 02:00. Công cụ báo cáo chưa đọc K2 cho đến lần chạy 02:00 ngày 13. Khoảng quan sát 24 giờ bắt đầu sau lần chạy ấy và kết thúc lúc 02:00 ngày 14, sớm hơn ngày người phụ trách nghỉ. Nhóm vẫn còn một ngày dự phòng nếu phát hiện thêm nơi dùng K1.

### Bài W21-E1 · Thu hồi sớm

Một bạn thu hồi K1 lúc 15:00 ngày 12 vì máy chủ web và tác vụ thông báo đã dùng K2. Chuyện gì xảy ra?

<details>
<summary>Lời giải W21-E1</summary>

Lần chạy 02:00 ngày 13 của công cụ báo cáo vẫn dùng K1 và bị từ chối. Lỗi chỉ lộ ra vào ban đêm. Danh mục phải ghi lịch chạy của mọi thành phần, và khoảng quan sát phải bao trùm ít nhất một chu kỳ của thành phần chạy thưa nhất.

</details>

### Bài W21-E2 · Người dùng thứ tư

Sau 02:00 ngày 13, nhật ký vẫn có 6 lần dùng K1 mỗi giờ từ một địa chỉ IP không có trong danh mục. Làm gì tiếp?

<details>
<summary>Lời giải W21-E2</summary>

Chưa thu hồi K1. Tìm nguồn của địa chỉ IP và user agent: một môi trường thử, một máy cá nhân hay một bên lạ. Nếu đó là kẻ lạ dùng khóa bị lộ, thu hồi ngay và chấp nhận gián đoạn có kiểm soát. Nếu là thành phần nội bộ bị bỏ sót, bổ sung vào danh mục và chuyển nó sang K2.

</details>

### Bài W21-E3 · Token cá nhân trong CI

Pipeline CI đẩy bản phát hành bằng token cá nhân của người sắp nghỉ. Đổi thế nào?

<details>
<summary>Lời giải W21-E3</summary>

Tạo một danh tính máy hoặc tài khoản dịch vụ thuộc nhóm, chỉ cấp quyền cần cho việc phát hành. Cập nhật CI, chạy thử một lần phát hành, rồi thu hồi token cá nhân. Nếu khóa tài khoản người nghỉ trước khi đổi, pipeline sẽ dừng ở lần phát hành kế tiếp.

</details>
