# B08 — Cơ sở dữ liệu quan hệ và SQL

> Sau chương này, bạn có thể thiết kế lược đồ giữ được bất biến nghiệp vụ, truy vết một số liệu bị nhân bản, giải thích lựa chọn của bộ lập kế hoạch truy vấn và dự đoán kết quả khi có hai giao dịch cùng chạy.

## Bài toán mở đầu

Cửa hàng muốn báo cáo số tiền đã thu theo đơn, kể cả đơn chưa thanh toán. Đơn O1 có hai dòng hàng và hai khoản thu là 60 và 40. Đơn O2 có một dòng hàng và chưa có khoản thu. Báo cáo phải có hai dòng, với số đã thu lần lượt là 100 và 0. Một truy vấn nối thẳng cả ba bảng có thể trả O1 bằng 200. Một điều kiện lọc sai vị trí có thể làm O2 biến mất. Một tình huống khác xảy ra khi hai nhân viên cùng xin rời ca. Mỗi người kiểm tra thấy ca còn người khác trực, rồi cả hai đều bỏ ca. Lược đồ, truy vấn và lịch thực thi giải ba vấn đề khác nhau.

## Từ tệp lên dữ liệu có ràng buộc

Khi chỉ một người ghi dữ liệu, mỗi đơn có thể là một hàng trong bảng tính. Tên khách, địa chỉ và mặt hàng được lặp ở mọi dòng. Đến lúc sửa địa chỉ, một số hàng được cập nhật và một số hàng giữ giá trị cũ. Khi hai tác vụ ghi đồng thời, cách ghi đè cả tệp còn có thể đánh mất thay đổi. Cơ sở dữ liệu quan hệ tách các sự kiện và thực thể, mô tả mối quan hệ bằng khóa, dùng ràng buộc để từ chối trạng thái bất hợp lệ và dùng giao dịch để quản lý phần nhìn thấy cũng như các cập nhật chạy đồng thời. Đổi lại, thiết kế quan hệ phải xác định rõ dữ liệu nào cần giữ lịch sử, tiến trình thay đổi lược đồ và chi phí truy vấn.

## B08.01 — Mô hình quan hệ và truy vấn

### B08.01.01 — ERD, khóa, constraint, normalization và dữ liệu thời gian

Hãy xác định *grain*, tức thứ một hàng đại diện, trước khi vẽ ERD. Một hàng `orders` đại diện một đơn. Một hàng `order_line` đại diện một dòng có số thứ tự trong đơn. Một hàng `payments` đại diện một khoản thanh toán. Từng bảng cần một định danh. Nếu `line_no` chỉ duy nhất trong đơn thì khóa tự nhiên của dòng là cặp `(order_id, line_no)`. Có thể thêm khóa thay thế cho API, đồng thời giữ ràng buộc duy nhất trên cặp nghiệp vụ.

Khóa ngoại từ dòng hàng sang đơn ngăn bản ghi mồ côi. `CHECK (quantity > 0)` từ chối lượng không dương; nếu số lượng bắt buộc, cần thêm `NOT NULL` vì điều kiện `CHECK` không loại giá trị chưa xác định theo logic ba trị. Chuẩn hóa giúp một sự kiện chỉ có một nơi thay đổi. Chẳng hạn, tên hiện tại thuộc hồ sơ khách, trong khi địa chỉ giao lúc cam kết là một snapshot của đơn và có lý do nghiệp vụ để tồn tại riêng.

Với quy tắc có hiệu lực, dùng khoảng `[from, to)` để hai phiên bản liền nhau có thể cùng dùng một mốc biên. Phân biệt lúc dữ kiện có hiệu lực với lúc hệ thống ghi nhận. Khi sửa hồi tố, có thể phải lưu cả hai trục nếu báo cáo cần trả lời “hệ thống đã biết gì hôm đó?”. [PostgreSQL — Constraints](https://www.postgresql.org/docs/19/ddl-constraints.html) · [PostgreSQL — Range Types](https://www.postgresql.org/docs/19/rangetypes.html)

### B08.01.02 — JOIN, NULL, GROUP BY, window và CTE

Truy vấn nối cả dòng hàng lẫn khoản thu qua khóa đơn tạo bốn cặp cho O1. Mỗi khoản thu xuất hiện hai lần. Nếu lọc `WHERE p.status = 'captured'` sau một `LEFT JOIN`, hàng O2 nhận `NULL` ở phía thanh toán và bị loại vì điều kiện không trả `TRUE`. Giải pháp là tổng hợp theo đúng grain trước khi nối.

```sql
WITH captured AS (
    SELECT order_id, sum(amount_minor) AS paid_minor
    FROM payments
    WHERE status = 'captured'
    GROUP BY order_id
)
SELECT o.id, COALESCE(c.paid_minor, 0) AS paid_minor
FROM orders AS o
LEFT JOIN captured AS c ON c.order_id = o.id
ORDER BY o.id;
```

Báo cáo giả định một loại tiền trong phạm vi mỗi đơn. Khi tiền tệ khác nhau, đừng cộng các đơn vị nhỏ vào cùng một tổng. `GROUP BY` thu gọn nhiều hàng thành một hàng theo khóa nhóm. Window function tính giá trị trên tập hàng liên quan nhưng giữ số hàng đầu vào. Dùng `row_number() OVER (PARTITION BY order_id ORDER BY observed_at DESC, id DESC)` nếu cần chọn một bản ghi mới nhất với tie-breaker xác định. CTE đặt tên một bước suy luận. Hiệu năng còn phụ thuộc quy tắc lập kế hoạch và việc bộ máy có thể hợp nhất CTE vào truy vấn chính. [PostgreSQL — Queries](https://www.postgresql.org/docs/19/queries.html) · [PostgreSQL — Window Functions](https://www.postgresql.org/docs/19/tutorial-window.html)

### B08.01.03 — Index, selectivity, query plan và thống kê

Giả sử nhân viên thường truy vấn các đơn mới của một khách. Index B-tree theo `(customer_id, created_at)` hỗ trợ tìm các mục trong miền có cùng khách rồi theo trật tự thời gian. Nếu miền trả về phần lớn bảng, bộ máy có thể chọn quét tuần tự do đọc nhiều hàng qua index và heap tốn hơn. Vì vậy hãy kiểm tra phân bố dữ liệu và nhu cầu sort trước khi thêm index. Mỗi index còn tăng chi phí ghi và dung lượng.

`EXPLAIN` cho thấy kế hoạch ước lượng. `EXPLAIN (ANALYZE, BUFFERS)` chạy câu lệnh để lấy số đo, vì vậy ví dụ thực hành chỉ dùng trên câu `SELECT` và dữ liệu lab. So estimated rows với actual rows ở nút bắt đầu lệch, đọc số vòng lặp và buffer rồi kiểm tra thống kê cũ, phân bố lệch hoặc các cột tương quan. Hai lần chạy có thể chênh nhau do cache. Kết luận cần ghi dữ liệu, index, điều kiện lọc và cách đo. [PostgreSQL — Indexes](https://www.postgresql.org/docs/19/indexes.html) · [PostgreSQL — Using EXPLAIN](https://www.postgresql.org/docs/19/using-explain.html)

## B08.02 — Transaction, vận hành và migration

### B08.02.01 — ACID, isolation, MVCC, lock và deadlock

Atomicity giúp một nhóm cập nhật cùng được công nhận hoặc cùng bị bỏ. Consistency là việc kết hợp ràng buộc và logic ứng dụng để duy trì bất biến. Isolation quy định giao dịch cùng chạy nhìn thấy và ảnh hưởng nhau ra sao. Durability phụ thuộc cam kết lưu bền của hệ thống và cấu hình đã chọn.

Giả sử ca S có Ana và Bình trực. Giao dịch T1 đọc thấy Bình còn trực và tắt cờ của Ana. T2 đọc thấy Ana còn trực và tắt cờ của Bình. Hai giao dịch sửa hai hàng khác nhau nên ở PostgreSQL `REPEATABLE READ` của tình huống này, cả hai có thể commit. Đây là write skew. MVCC cho mỗi giao dịch thấy một snapshot thích hợp, trong khi bất biến “mỗi ca còn một người” trải qua nhiều hàng. Dùng `SERIALIZABLE` cho tất cả thao tác tham gia bất biến và xử lý lỗi serialization bằng cách thử lại **toàn bộ giao dịch**. Một thiết kế khác là khóa hàng cha của ca bằng cùng một quy ước, kiểm tra lại dưới khóa và cập nhật. Khóa nhiều tài nguyên theo thứ tự nhất quán giúp giảm deadlock. Dự liệu lỗi abort và giữ side effect ngoài DB khỏi bị thực hiện trùng khi retry. [PostgreSQL — Transaction Isolation](https://www.postgresql.org/docs/19/transaction-iso.html) · [PostgreSQL — Explicit Locking](https://www.postgresql.org/docs/19/explicit-locking.html)

### B08.02.02 — WAL, replica, failover và point-in-time recovery

Write-ahead log (WAL) ghi thông tin cần thiết để phục hồi thay đổi trước khi các trang dữ liệu tương ứng cần được ghi bền. Replica dùng luồng WAL để theo kịp primary, với độ trễ phụ thuộc cấu hình và tải. Một lệnh xóa hợp lệ có thể được phát lại trên replica, nên vẫn cần bản sao lưu và quy trình khôi phục độc lập. Khi primary mất, failover chọn nơi tiếp tục ghi. Nếu hệ cũ quay lại và vẫn nhận ghi, hai nhánh có thể phân kỳ, nên cần ngăn primary cũ tiếp tục ghi trước khi chuyển quyền.

Để phục hồi đến một thời điểm, cần base backup phù hợp và chuỗi WAL liên tục đến mốc đích. Chạy restore cô lập, dừng trước transaction sai hoặc tại mốc kiểm chứng phù hợp, kiểm tra bản ghi và các invariant rồi mới quyết định lấy lại dữ liệu. RPO mô tả lượng dữ liệu có thể mất và RTO mô tả thời gian khôi phục chấp nhận được. Diễn tập cần đo hai giá trị này trước khi khẳng định hệ thống đáp ứng. [PostgreSQL — Continuous Archiving and PITR](https://www.postgresql.org/docs/19/continuous-archiving.html) · [PostgreSQL — High Availability](https://www.postgresql.org/docs/19/high-availability.html)

### B08.02.03 — ORM, N+1, migration tương thích và backfill

Nếu ORM lấy N đơn bằng một query rồi lazy-load từng danh sách dòng khi render, số query có thể tăng thành N+1. Có thể cải thiện bằng truy vấn projection, batch fetch hoặc lấy quan hệ cùng query. Khi phân trang đơn, join fetch quan hệ một-nhiều cần chú ý số hàng bị nhân và cách ORM áp giới hạn. Đo bằng số truy vấn, số hàng và dữ liệu trả ra, rồi chọn theo màn hình.

Đổi cột khi hai phiên bản ứng dụng cùng chạy đòi hỏi đường chuyển tương thích. Khi chuyển từ một cột địa chỉ cũ sang mô hình mới, đầu tiên mở rộng lược đồ và triển khai một đường ghi quy định rõ nguồn nào có thẩm quyền. Tiếp theo backfill các hàng cũ bằng từng lô có thể chạy lại, đối chiếu và quan sát độ lệch. Sau đó chuyển bộ đọc, theo dõi số lỗi và độ lệch. Thu hẹp lược đồ khi đã qua thời hạn rollback và đã xác nhận bản cũ không còn cần dữ liệu. [Hibernate ORM — Fetching](https://docs.hibernate.org/orm/current/userguide/html_single/) · [PostgreSQL — ALTER TABLE](https://www.postgresql.org/docs/19/sql-altertable.html)

## Kết quả chạy với hai phiên PostgreSQL

Trên PostgreSQL 16.16, bảng thử có hai người đang trực. Cả hai phiên mở giao dịch, cùng đọc số người đang trực là 2, rồi mỗi phiên tắt cờ của một người khác nhau. Ở mức `REPEATABLE READ`, cả hai lần commit thành công và số người còn trực là 0. Lặp lại từ dữ liệu ban đầu ở mức `SERIALIZABLE`, PostgreSQL từ chối lần commit thứ hai trong lịch chạy này vì phụ thuộc đọc–ghi giữa các giao dịch. Truy vấn cuối thấy còn 1 người trực. Khi chạy lại toàn bộ giao dịch bị hủy, lần đọc mới thấy chỉ còn 1 người. Điều kiện `số người đang trực > 1` giờ sai, nên người cuối cùng tiếp tục trực. Khi viết handler, nhận diện lỗi serialization theo mã `40001` vì lỗi có thể xuất hiện cả lúc chạy câu lệnh. [PostgreSQL 16 — Serialization Failure Handling](https://www.postgresql.org/docs/16/mvcc-serialization-failure-handling.html)

Truy vấn báo cáo đầu chương cũng đã chạy trên hệ này. O1 có hai khoản đã thu 60 và 40. O2 chỉ có một khoản 90 đang chờ. Kết quả lần lượt là 100 và 0. Trên bộ dữ liệu nhỏ này, `EXPLAIN (ANALYZE, BUFFERS)` ghi nhận một Merge Left Join trả hai hàng. Bộ dữ liệu khác có thể dẫn đến kế hoạch khác.

## Tính tổng trước và sau khi nối bảng

Hai dòng hàng L1, L2 và hai khoản thu P1 = 60, P2 = 40 cùng thuộc O1. Nối cả hai tập qua mỗi mã đơn sinh bốn cặp (L1,P1), (L1,P2), (L2,P1), (L2,P2). Tổng tiền sau nối là 200. Gom riêng payments thành một dòng O1 = 100 trước khi nối với danh sách đơn giữ đúng grain. Dùng SUM(DISTINCT amount) sẽ gây lỗi khác nếu khách thực sự thanh toán hai lần cùng số tiền.

## Bài thực hành và tiêu chí kiểm chứng

1. Tạo hai đơn O1, O2 như trên, rồi chạy lần lượt truy vấn sai và truy vấn theo grain. Kết quả kỳ vọng của truy vấn đúng là O1 = 100, O2 = 0. Ghi query và kết quả.
2. Trong hai phiên `psql`, dựng lịch T1/T2. Đọc cả ca trước khi hai phiên cập nhật. So trạng thái cuối giữa `REPEATABLE READ` và `SERIALIZABLE`. Ở lượt sau, ghi lỗi SQLSTATE và kết quả retry theo hành vi thực tế.
3. Thêm index cho truy vấn các đơn gần nhất theo khách, thu plan cho khách ít đơn và khách nhiều đơn. Viết một câu giải thích nút có số hàng ước lượng lệch rõ nhất.

**Đợt rà kỹ thuật:** Chạy fixture và lịch hai phiên trên PostgreSQL 19, xuất plan với dữ liệu có phân bố lệch, rồi bổ sung biên bản restore ở môi trường lab. Ví dụ chương này dùng đơn vị tiền nhỏ và dữ liệu tổng hợp.

**Đề cương gốc:** [B08 — Cơ sở dữ liệu quan hệ và SQL](../outline/b08-relational-data.md).
