**Đầu ra.** Chạy một truy vấn trên dữ liệu mô phỏng, đối chiếu kết quả trước và sau chỉ mục, rồi giải thích chi phí nào đã đổi. Bài dùng SQLite và màn hình danh sách của [W09](09-phan-trang-va-con-tro.md).

## W16.01 · Ghi rõ đường đọc

Danh sách của chi nhánh A cần khung trong một khoảng thời gian, sắp theo lúc bắt đầu và mã khung. Biên đầu có lấy, biên cuối không lấy theo [W13](13-mui-gio-va-ranh-gioi.md). Giờ trong cơ sở dữ liệu là thời điểm đã chuẩn hóa thành số nguyên. Mã chi nhánh trong truy vấn lấy từ phạm vi máy chủ đã xác minh.

~~~sql
CREATE TABLE slot (
    slot_id TEXT PRIMARY KEY NOT NULL,
    branch_id TEXT NOT NULL,
    starts_at INTEGER NOT NULL,
    capacity INTEGER NOT NULL
);

SELECT slot_id, starts_at
FROM slot
WHERE branch_id = :branch
  AND starts_at >= :start
  AND starts_at < :end
ORDER BY starts_at, slot_id
LIMIT :page_size;
~~~

Với dữ liệu lớn hơn, chỉ chiếu trường cần cho danh sách. Nếu trang cần mở chi tiết, tách quyết định quyền và nội dung trả về của luồng chi tiết. Việc giảm số cột giúp một chỉ mục có thể bao phủ đường đọc, nhưng cần đo cả truy vấn thật và thao tác ghi.

## W16.02 · So kế hoạch với mẫu có cùng kết quả

Dùng `EXPLAIN QUERY PLAN` trước câu SELECT. Ban đầu, với bảng mô phỏng chưa có chỉ mục phù hợp, SQLite có thể ghi `SCAN slot` và bước sắp xếp trong cây tạm cho ORDER BY. Sau đó tạo chỉ mục:

~~~sql
CREATE INDEX slot_branch_start_id
    ON slot (branch_id, starts_at, slot_id);
~~~

Cột đầu đi theo điều kiện bằng chi nhánh. Trong một chi nhánh, thứ tự hai cột sau khớp khoảng giờ và cách sắp của truy vấn. Với hai cột được trả trong bài, kế hoạch có thể dùng chỉ mục bao phủ và không cần mở hàng bảng. Cách mô tả và lựa chọn kế hoạch có thể đổi theo phiên bản, thống kê và dữ liệu. Đọc ý nghĩa, đừng viết ứng dụng phụ thuộc vào chuỗi mô tả cố định. [SQLite về EXPLAIN QUERY PLAN](https://www.sqlite.org/eqp.html) · [SQLite về chỉ mục nhiều cột](https://www.sqlite.org/queryplanner.html)

## W16.03 · Đo thay vì chỉ thấy chữ SEARCH

Giữ cùng bộ dữ liệu và các đầu vào đầu trang, cuối khoảng và chi nhánh ít/nhiều khung. So danh sách ID, thời gian và mức sử dụng ghi. Chạy nhiều lần vì lần đầu có thể đọc ổ đĩa, lần sau dùng cache. Kiểm thêm dung lượng chỉ mục và thời gian nhập dữ liệu. Một bảng nhỏ có thể quét nhanh hơn trong thực tế. Chỉ giữ chỉ mục nếu giúp đường đọc cần thiết với chi phí vận hành chấp nhận được.

### Bài W16-E1 · Bỏ qua cột phụ

Trong cùng chi nhánh, hai khung đều ở thời điểm 150. Màn hình sắp chỉ theo thời điểm. Điểm nào cần sửa để kết quả có thứ tự ổn định?

<details>
<summary>Lời giải W16-E1</summary>

Thêm khóa phân xử `slot_id` vào ORDER BY. Khi dùng con trỏ, mang cặp `(starts_at, slot_id)` để đi tiếp. Kiểm hai khung trùng giờ nằm qua biên trang và không bị bỏ hoặc lặp.

</details>

### Bài W16-E2 · Thêm cột cần hiển thị

Trang cần thêm `capacity`, chưa có trong chỉ mục. Có cần bỏ chỉ mục vì mất bao phủ không?

<details>
<summary>Lời giải W16-E2</summary>

SQLite vẫn có thể dùng chỉ mục để tìm/sắp, rồi mở bảng lấy `capacity`. Xem kế hoạch và đo. Có thể thử thêm cột vào cuối chỉ mục nếu đường đọc lớn và lợi ích đáng kể; thêm cột tốn dung lượng và công ghi. Giữ ràng buộc quyền và kết quả giống nhau ở hai phiên bản.

</details>

### Bài W16-E3 · Kiểm biên cuối và phạm vi

Khung A ở 100, 150 và 200; một khung B ở 150. Đọc A trong `[100, 200)`. Kết quả có bao nhiêu hàng?

<details>
<summary>Lời giải W16-E3</summary>

Hai hàng A ở 100 và 150. A ở 200 bị loại bởi biên cuối, B bị loại do khác phạm vi. Chạy cùng bộ kiểm trước và sau chỉ mục. Một truy vấn nhanh hơn nhưng thêm hàng B hoặc lấy 200 vẫn sai nghiệp vụ.

</details>
