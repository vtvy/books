**Đầu ra.** Tự viết hai truy vấn để mở trang đầu và trang kế tiếp. Dùng dữ liệu thay đổi giữa hai lượt để kiểm xem người dùng có đọc trùng, bỏ lỡ hoặc nhìn thấy ghi chú ngoài phạm vi hay không.

## W09.01 · Đặt thứ tự trước khi chia trang

Mở danh sách Sổ Tay có 50.000 ghi chú. Nếu chỉ viết `LIMIT 20`, chương trình chưa nói 20 hàng nào đứng trước. Nếu dùng `ORDER BY created_key DESC` mà nhiều ghi chú có cùng giá trị, thứ tự bên trong nhóm trùng mốc vẫn thiếu quy tắc. Chọn một khóa ổn định và duy nhất: `(created_key, id)`. Trong bài, `created_key` là số nguyên được gán bởi máy chủ khi tạo và không đổi khi sửa. ID là khóa duy nhất trong phạm vi một người. Cả hai cột đều bắt buộc có giá trị.

Giả sử dữ liệu đã sắp giảm dần `(107,"d"), (107,"c"), (106,"z"), (105,"a")`. Trang đầu hai hàng kết thúc ở `(107,"c")`. Trang sau phải chọn hàng **nhỏ hơn cả cặp theo thứ tự từ điển**, nghĩa là các mốc nhỏ hơn 107, hoặc cùng mốc 107 mà ID thấp hơn c. Giữ toán tử, chiều sắp xếp và quy tắc so sánh chữ nhất quán. [SQLite về so sánh hàng và truy vấn cửa sổ cuộn](https://www.sqlite.org/rowvalue.html)

## W09.02 · Cài đặt con trỏ theo khóa

Trong SQLite, tạo chỉ mục với cột giới hạn chủ sở hữu trước, rồi hai cột dùng sắp thứ tự. Trang đầu bỏ điều kiện cặp; trang sau thêm điều kiện và tiếp tục giới hạn 21 để xác định còn một hàng sau 20. Chỉ dùng 20 hàng trả cho trình duyệt. Tạo con trỏ từ **hàng thứ 20 đã trả**, còn hàng 21 sẽ được xét ở lượt kế tiếp.

~~~sql
CREATE INDEX note_by_owner_and_created ON note(owner_id, created_key DESC, id DESC);

SELECT id, created_key, title
FROM note
WHERE owner_id = :owner_id
  AND (created_key, id) < (:last_key, :last_id)
ORDER BY created_key DESC, id DESC
LIMIT :limit_plus_one;
~~~

Nếu có ít hơn hoặc đúng 20 hàng ở truy vấn 21, gửi dấu hiệu hết trang. Với dịch vụ lọc qua nhiều lớp hoặc quét phân vùng, có thể trả ít hơn yêu cầu và vẫn còn con trỏ. Viết rõ hợp đồng: máy khách đi tiếp dựa vào con trỏ. Ràng buộc con trỏ với bộ lọc và thứ tự, đặt thời hạn và kiểm chữ ký hoặc lưu trạng thái phía máy chủ theo thiết kế. Một chuỗi ký chỉ chống sửa nội dung; nếu dữ liệu nhạy cảm, chọn định danh tham chiếu hoặc cơ chế thích hợp để giữ kín. Dù con trỏ hợp lệ, xác thực và phân quyền lại theo phiên hiện tại ở mỗi lượt. [Google AIP-158, nguyên tắc về page token](https://google.aip.dev/158)

## W09.03 · Chọn ý nghĩa của việc xem tiếp

Nếu có hàng mới chèn ở phía trên con trỏ, hàng đó không nằm ở trang tiếp. Với danh sách trực tiếp, giao diện có thể báo “Có ghi chú mới” rồi tải lại từ đầu. Nếu một hàng cũ bị xóa, trang sau đơn giản không còn hàng đó. Nếu dùng thuộc tính có thể đổi như `updated_at` để sắp, một hàng có thể di chuyển qua ranh giới và tạo bỏ sót hoặc lặp. Quyết định xem sản phẩm bám thứ tự tạo, cho phép làm mới hoặc cần một ảnh chụp nhất quán.

Giới hạn theo mốc tạo lớn nhất trang đầu có thể loại các hàng tạo sau mốc. Nó vẫn chưa giữ được trạng thái cũ của hàng đã sửa hoặc xóa. Với một lần xuất dữ liệu yêu cầu ảnh chụp thật sự, cần cơ chế snapshot phù hợp với kho dữ liệu, chẳng hạn đọc dữ liệu có phiên bản theo mốc nhất quán. Chọn thời hạn snapshot để cân bằng trải nghiệm và dung lượng.

### Bài W09-E1 · Chèn giữa hai lần tải

Lúc đầu thứ tự là D, C, B, A. Trang đầu lấy D/C. Trước khi tải trang hai có X mới đứng trước D. So `OFFSET 2` và con trỏ sau C.

<details>
<summary>Lời giải W09-E1</summary>

Danh sách trở thành X/D/C/B/A. Bỏ hai hàng đầu sẽ đọc lại C, sau đó B. Con trỏ sau C trả B/A và X chỉ xuất hiện khi làm mới. Đây là một tính chất của thứ tự đang thay đổi, ngay cả khi dữ liệu luôn được sắp đúng.

</details>

### Bài W09-E2 · Trùng đúng giá trị tạo

Với dữ liệu `(107,"d"), (107,"c"), (107,"b"), (106,"a")`, trang đầu lấy d/c. Hãy chỉ ra lỗi nếu trang sau chỉ lấy `created_key < 107`.

<details>
<summary>Lời giải W09-E2</summary>

Hàng b cùng 107 bị bỏ sót. Điều kiện cặp `(created_key, id) < (107,"c")` giữ b rồi a. Viết ca kiểm có ít nhất ba hàng trùng mốc và số hàng trùng cắt ngang ranh giới trang.

</details>

### Bài W09-E3 · Đổi bộ lọc khi tải

Trang đầu dùng bộ lọc “tất cả”. Người dùng đổi sang “có thẻ công việc” nhưng giao diện gửi lại con trỏ cũ. Chốt cách xử lý phía trình duyệt và máy chủ.

<details>
<summary>Lời giải W09-E3</summary>

Trình duyệt bỏ danh sách và con trỏ cũ, tải trang đầu theo bộ lọc mới. Máy chủ kiểm đồng nhất bộ lọc đã gắn với con trỏ và trả lỗi hợp đồng nếu khác. Nếu phản hồi bộ lọc cũ về sau, giao diện dùng mã yêu cầu hoặc phiên truy vấn để bỏ phản hồi không còn áp dụng. Trong mọi lượt, máy chủ giới hạn theo quyền tài khoản hiện tại.

</details>
