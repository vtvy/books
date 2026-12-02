**Đầu ra.** Thiết kế một giao dịch đặt chỗ chịu được hai lượt đến cùng lúc, đứt mạng khi trả kết quả và gửi lại. Hồ sơ dùng [tình huống thư viện Mộc](../lo-trinh.html#tinh-huong-chung). Bài mô phỏng một khung có đúng một chỗ trống và chỉ xét giao dịch giữ chỗ, trước khâu hoàn thành dịch vụ.

## W11.01 · Viết điều phải đúng sau mỗi lần commit

Số chỗ còn lại không âm. Mỗi đặt chỗ xác nhận chiếm đúng một chỗ. Số chỗ khả dụng cộng số lượt giữ chỗ còn hiệu lực bằng sức chứa nếu chưa thay cấu hình hoặc nhập điều chỉnh riêng. Một mã thao tác trong phạm vi tài khoản chỉ ứng với một đầu vào. Khi khách thử lại do mất phản hồi, họ nhận kết quả gắn với thao tác đã thực hiện.

Hai yêu cầu có thể cùng đọc “còn 1” trước khi một bên ghi. Giữ việc kiểm và trừ chỗ trong cùng lệnh có điều kiện. Dùng tham số ràng buộc từ ứng dụng và kiểm số hàng cập nhật. Sau khi xác định có chỗ, lưu đặt chỗ và sổ thao tác trong cùng giao dịch. Cấm đường xử lý tạo email trước commit, vì lỗi giữa chừng có thể gửi xác nhận cho một giao dịch chưa tồn tại.

~~~sql
UPDATE slot
SET remaining = remaining - 1
WHERE slot_id = :slot_id AND remaining > 0;
~~~

Giả sử khung đã tồn tại và phiên đã được máy chủ xác thực. Trong bài, cập nhật 0 hàng nghĩa là khung đã đầy tại lần kiểm trong giao dịch. Ở cấp API, phân biệt khung không tồn tại, ngoài quyền và đã đầy theo hợp đồng. Khi tác vụ viết không thể bắt đầu ngay, điều phối thử lại có giới hạn và phân biệt lỗi bận với kết quả hết chỗ. [SQLite, giao dịch và cách bắt đầu ghi](https://www.sqlite.org/lang_transaction.html)

## W11.02 · Chạy thứ tự và tính kết quả

P1 của An đến trước, tạo chỗ B17 và commit, nhưng phản hồi bị rơi. Sau đó P2 của Bình đến. Trình phục vụ nhìn thấy số còn 0, trả hết chỗ. Cuối cùng An gửi P1 lần nữa. Hệ thống kiểm cùng người gửi, cùng đối tượng và cùng dấu vết đầu vào, đọc kết quả B17 từ sổ thao tác trước khi xét sức chứa mới. Như vậy quyết định giữ chỗ xảy ra một lần. Để lưu hóa đơn hoặc thư xác nhận bất đồng bộ, ứng dụng có thể ghi việc phải gửi vào cùng giao dịch rồi cho worker thực hiện. Việc gửi có mã riêng để xử lý lặp theo cơ chế của bên nhận.

## W11.03 · Kiểm ở cấp dữ liệu trước khi đọc dashboard

Một chương trình kiểm kết quả đọc bản ghi đặt chỗ, tổng chỗ khả dụng và sổ thao tác sau khi hai kết nối làm việc xong. Log cần tình trạng thành công hay từ chối cùng mã thao tác. Dùng ID giả khi thử. Bảng marketing có thể thấy dòng nhận lặp do đường truyền, nên không suy ngược số đặt chỗ từ số dòng nhật ký. Xem [M11](../marketing-thuc-hanh/11-doc-lai-thu-nghiem-dat-cho.html) về đơn vị đo, [K11](../ke-toan-thuc-hanh/11-dat-cho-va-nhan-truoc.html) về tiền, và [L11](../doc-phap-luat-viet-nam/11-ho-so-su-co-dat-cho.html) về giới hạn lưu chứng cứ.

### Chạy mô phỏng với hai kết nối

[Tải lab Python W11](lab/w11-dat-cho.py) rồi chạy `python w11-dat-cho.py` hoặc `python3 w11-dat-cho.py`. Mã chỉ cần thư viện chuẩn và tạo tệp cơ sở dữ liệu trong thư mục tạm. Hai luồng đến cùng hàng rào trước khi bắt đầu ghi. Người thắng có thể khác nhau giữa các lần chạy. File lưu kết quả xác nhận lẫn hết chỗ để một mã lặp đọc lại cùng kết quả. Nếu muốn thử như một yêu cầu mới sau khi có chỗ trống, dùng mã mới. Trong sản phẩm thật, tài khoản phải đến từ phiên đã xác thực, còn mô phỏng nhận tên giả làm đầu vào.

### Bài W11-E1 · Hai người đến cùng lúc

Khung còn một chỗ. Cả hai yêu cầu hợp lệ, mỗi người một mã, đều được thử đến cùng. Sau khi các giao dịch kết thúc, xem những kết quả nào được phép.

<details>
<summary>Lời giải W11-E1</summary>

Một đặt chỗ được xác nhận, số còn 0 và người còn lại nhận hết chỗ sau khi kiểm lại được trạng thái đã commit. An hoặc Bình có thể đến trước theo thứ tự thực. Nếu một thao tác tạm lỗi bận, ứng dụng có thể thử lại với cùng mã trước khi phát kết quả cuối. Số xác nhận không vượt một.

</details>

### Bài W11-E2 · Rơi sau commit

P1 đã commit B17, nhưng màn hình của An chưa biết. Khi gửi lại P1, nhân viên đề xuất trả hết chỗ. Sửa luồng.

<details>
<summary>Lời giải W11-E2</summary>

Dùng phạm vi tài khoản và kiểm dấu vết đầu vào để tìm kết quả đã lưu cho P1 trước khi xét lượt mới. Trả lại B17 cho P1 y nguyên. Nếu nội dung đã đổi, báo lỗi hợp đồng, yêu cầu mã mới. Một ca kiểm mô phỏng đứt kết nối sau commit phải thấy đúng một bản ghi và một lần trừ sức chứa.

</details>

### Bài W11-E3 · Dừng giữa trừ chỗ và ghi đơn

Tạo ngoại lệ sau UPDATE nhưng trước khi tạo bản ghi B17. Nếu giao dịch chưa commit, số chỗ sau lần lỗi là bao nhiêu?

<details>
<summary>Lời giải W11-E3</summary>

Còn một. Rollback đưa UPDATE về lúc trước. Nhật ký gửi sau commit không có tác vụ cho B17. Kiểm trạng thái bằng một kết nối mới, rồi gửi lại P1 để xác nhận có thể dùng chỗ đó một lần.

</details>
