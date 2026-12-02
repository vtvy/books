# F08 — Thuật toán nâng cao và cấu trúc dữ liệu theo workload

## Bài toán mở đầu

Tập log lớn hơn RAM. Nhóm cần tính tổng theo khoảng, tìm chuỗi và kiểm xem khóa có xuất hiện mà không lưu toàn bộ. Ta sẽ so lời giải chính xác, gần đúng và theo chi phí block.

## Từ cách cũ đến cách hiện đại

Cấu trúc trong RAM giả định truy cập đủ rẻ. Với nhiều version, dữ liệu ngoài bộ nhớ hoặc stream, chi phí I/O và loại sai số quan trọng. Chọn cơ chế bằng workload đã biết và baseline.

## F08.01 — Cây, chuỗi và cấu trúc chuyên dụng

Xác định loại cập nhật, phạm vi query, yêu cầu version và mô hình truy cập.

### F08.01.01 — Fenwick tree, segment tree và range query

Fenwick tree hỗ trợ tổng prefix và point update trong nhiều bài cộng, dùng bố cục mảng và thao tác theo bit. Segment tree giữ aggregate trên các đoạn, tiện cho phép kết hợp rộng hơn và range update khi có cơ chế lazy phù hợp. Đo thời gian và bộ nhớ dưới hai kiểu workload. Chốt interval gồm hay không gồm điểm cuối.

[MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

### F08.01.02 — String matching, suffix array và rolling hash

Tìm chuỗi mẫu đơn có nhiều thuật toán tuyến tính theo mô hình. Suffix array sắp các hậu tố để truy nhiều mẫu sau xây. Rolling hash tính dấu vết cửa sổ nhanh nhưng có thể đụng hash, cần đối chiếu nội dung hoặc nói rõ xác suất sai. So chi phí xây, số truy vấn và bộ nhớ đối với corpus cụ thể, gồm Unicode và normalization.

[MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

### F08.01.03 — Persistent structure, external memory và cache-oblivious

Persistent structure giữ được version, thường nhờ chia sẻ phần không đổi và sao đường thay đổi. External-memory algorithm tối ưu truy cập block. Cache-oblivious bố trí hoặc chia việc để tận dụng nhiều cấp mà không cần kích thước block làm tham số trong mô hình. Đếm số block đọc, lượng version còn giữ và ảnh hưởng xóa lịch sử.

[MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

## F08.02 — Luồng dữ liệu, sketch và thuật toán quy mô lớn

Đo sai số theo loại câu hỏi, kích thước, phân bố và bộ nhớ.

### F08.02.01 — Bloom filter, Count-Min Sketch và HyperLogLog

Bloom filter trả membership gần đúng, có false positive ở cấu hình chuẩn và không false negative nếu chỉ insert và dùng đúng. Count-Min Sketch ước lượng tần suất với thiên lệch theo điều kiện mô hình append và hash. HyperLogLog ước lượng số phân biệt, không trả membership. Chọn theo query, tham số bộ nhớ và kiểm sai số trên luồng lệch.

[Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

### F08.02.02 — Reservoir sampling, locality-sensitive hashing và gần đúng

Reservoir sampling giữ mẫu kích thước k của luồng không biết trước độ dài, với quy tắc để mỗi phần tử có cơ hội phù hợp. Locality-sensitive hashing tăng khả năng điểm gần rơi vào cùng bucket theo thước đo. Báo recall, chi phí xây, bộ nhớ và so exact baseline trên tập vừa đủ. Khi dữ liệu thay, đánh giá lại và gắn seed cho run.

[Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

## Ước lượng tần suất khi hai khóa trùng ô

Trong Count-Min Sketch dùng bộ đếm không âm và chỉ tăng, khóa A xuất hiện ba lần. Do va chạm với các khóa khác, hai hàng ở vị trí của A lần lượt chứa 5 và 3. Lấy giá trị nhỏ nhất cho ước lượng 3. Nếu cả hai hàng cùng bị cộng thêm hai lượt từ khóa khác, ước lượng thành 5. Trường hợp thứ hai giải thích vì sao ứng dụng cần giới hạn sai số khi xếp hạng.

## Bài thực hành và tiêu chí kiểm chứng

Đo hai cấu trúc range trên input cố định. Dựng stream có phân bố lệch, tính distinct chính xác và gần đúng, kiểm tỷ lệ false positive. Lưu seed và sai số.

**Đợt rà kỹ thuật:** Đối chiếu bảo đảm theo biến thể và chạy bộ test ca biên. Ghi rõ mô hình input và truy cập.

**Đề cương gốc:** [F08 — Thuật toán nâng cao và cấu trúc dữ liệu theo workload](../outline/f08-advanced-algorithms.md).
