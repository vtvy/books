Một độc giả mở danh sách bản thảo mới nhất. Trang đầu hiện mã 54 và 53. Trong lúc đọc, một bản thảo mang mã 55 xuất hiện ở đầu. Nếu yêu cầu tiếp theo chỉ ghi “bỏ hai dòng”, trang hai bắt đầu bằng 53. Bạn đọc lại một dòng dù cả hai câu truy vấn đều thực hiện đúng chỉ dẫn.

## Chọn mốc mà hai lần đọc cùng hiểu

Giả sử mỗi bản thảo có thời điểm đăng cố định, khác NULL và mã số duy nhất. Sắp giảm dần theo cả hai cột. Khi nhiều bản được đăng cùng giây, mã lớn hơn đứng trước. Sau mỗi trang, lưu nguyên cặp giá trị của dòng cuối. Cặp này vẫn có nghĩa khi số dòng đứng trước nó thay đổi. PostgreSQL yêu cầu thứ tự đủ xác định để lấy một lát cắt dự đoán được. [Tài liệu LIMIT và OFFSET](https://www.postgresql.org/docs/current/queries-limit.html)

```sql
SELECT id, published_at, title
FROM manuscript
WHERE (published_at, id) < ($1, $2)
ORDER BY published_at DESC, id DESC
LIMIT 2
```

Trang đầu bỏ điều kiện WHERE. Trang kế tiếp dùng thời gian và mã cuối trang trước làm hai tham số. Phép so cặp lấy mọi dòng có thời gian cũ hơn, cộng các dòng có cùng thời gian nhưng mã nhỏ hơn. Ví dụ với 54, 53 và 52 cùng đăng lúc 09:00, con trỏ (09:00, 53) vẫn bắt được 52. Chỉ lưu 09:00 sẽ làm mất dòng này. Giữ độ chính xác của thời điểm khi chuyển qua URL rồi đọc lại.

## Khi nào cần ảnh chụp cố định?

Mỗi trang đọc trạng thái ở lúc truy vấn. Một bản ghi chèn muộn nhưng mang thời gian cũ có thể xuất hiện ở trang sau. Để lập biên bản toàn bộ danh sách tại một thời điểm, có thể lưu danh sách mã và phiên bản nội dung tại lúc xuất. Với luồng tin, có thể chấp nhận cập nhật, giữ nguyên thứ tự đọc và cho độc giả tải mới từ đầu. Khi đổi bộ lọc, bắt đầu lại từ trang đầu vì mốc cũ thuộc tập kết quả khác.

### Bài W18-E1 · Xóa dòng đầu

Sau trang [54, 53], dòng 54 bị xóa. Danh sách còn 53, 52, 51 cùng giờ. Hai cách đọc trả gì?

<details>
<summary>Lời giải W18-E1</summary>

Bỏ hai dòng sẽ bắt đầu ở 51 và bỏ sót 52. Con trỏ chứa 53 trả 52 rồi 51. Kiểm bằng cách ghép hai trang và dò từng mã còn chưa đọc.

</details>

### Bài W18-E2 · Sửa thời điểm

Dòng 52 chưa đọc được chuyển lên một phút sau mốc 53. Người đọc kéo tiếp có thấy 52?

<details>
<summary>Lời giải W18-E2</summary>

52 đã đứng trước con trỏ nên điều kiện lấy dòng cũ hơn loại nó. Dùng khóa sắp xếp bất biến nếu cần giữ vị trí trong lượt đọc. Muốn phản ánh chỉnh sửa thì hiển thị ở lần tải mới.

</details>

### Bài W18-E3 · Biết còn trang hay không

Kích thước trang là hai. Nhận đúng hai dòng có đủ để bật nút Tiếp?

<details>
<summary>Lời giải W18-E3</summary>

Có thể đây chính là hai dòng cuối. Truy vấn tối đa ba dòng. Nếu có dòng thứ ba, trả hai dòng đầu và đặt con trỏ ở dòng thứ hai. Đặt ở dòng thứ ba sẽ bỏ qua nó trong lần đọc kế.

</details>
