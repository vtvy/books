**Đầu ra.** Dựng một bảng sự kiện và kiểm độ tin cậy của từng bằng chứng, đi tiếp từ [chương hợp đồng](02-hop-dong.md). Ví dụ giả định một nhóm dùng email để đặt số hóa bộ bản đồ.

## L06.01 · Tách văn bản, bản gốc và giá trị chứng cứ

Khi đọc Luật Giao dịch điện tử, các điều 8–11 đặt những câu hỏi khác nhau. Điều 8 liên quan hình thức điện tử. Điều 9 xem khả năng đáp ứng yêu cầu văn bản khi thông tin truy cập và dùng để tham chiếu. Điều 10 đặt điều kiện để có giá trị như bản gốc, trong đó cần đọc cả tính toàn vẹn và khả năng truy cập dạng hoàn chỉnh. Điều 11 hướng tới giá trị dùng làm chứng cứ, xét độ tin cậy khi tạo, gửi, nhận, lưu, cách giữ tính toàn vẹn và cách xác định các bên liên quan. Với một giao dịch cụ thể, đọc thêm yêu cầu về nội dung, thẩm quyền và hình thức theo luật chuyên ngành. [Văn bản hợp nhất Luật Giao dịch điện tử, Điều 8–11](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/10/154-vbhn-vpqh.signed.pdf#page=5)

## L06.02 · Lần từ một ảnh chụp sang hồ sơ kiểm được

| Giờ | Sự kiện giả định | Bằng chứng có thể giữ | Câu hỏi còn mở |
|---|---|---|---|
| 09:20 | Gửi báo giá V1 | Email nguyên gốc, tệp V1 | Địa chỉ gửi có thẩm quyền? |
| 10:05 | Bên mua đồng ý nhưng đề nghị đổi định dạng | Email và chuỗi trao đổi | Đây là chấp nhận hay yêu cầu sửa? |
| 10:40 | Gửi V2 | Email, tệp V2 và mã kiểm toàn vẹn | Người nhận có đúng đầu mối? |
| 11:02 | Trả lời “xác nhận V2” | Email nguyên gốc và phần đầu thư | Thời điểm nhận và thẩm quyền? |

Một bản băm hỗ trợ so tệp hiện tại với tệp đã được ghi nhận ở một thời điểm. Nó không tự xác thực người ký. Để kiểm tác giả, cần nguồn nhận diện phù hợp như tài khoản, chứng chỉ ký, sự kiện xác thực và mối nối với phân quyền. Nhật ký hệ thống hỗ trợ thứ tự sự kiện. Khi đối chiếu giờ, ghi múi giờ và phân biệt giờ ứng dụng nhận với giờ một người mở thư.

## L06.03 · Giữ chứng cứ để người khác kiểm lại

Lưu bản xuất gốc ở kho có phân quyền. Tạo bản làm việc để tô đậm, che thông tin cá nhân hoặc chia sẻ theo thẩm quyền. Ghi ai lấy bản, từ hệ thống nào, lúc nào và biến đổi gì. Trong biên bản, đối chiếu với dữ liệu độc lập nếu có, như cả hai phía lưu cùng tệp V2 và sao kê trả đúng số. Thiếu chuỗi thư hoặc thiếu thẩm quyền là lỗ hổng cần nói rõ.

### Bài L06-E1 · Một ảnh cắt mất đầu thư

Ánh chụp màn hình nguyên câu “đồng ý”, không có tệp, ngày và danh tính. Nêu ba dữ kiện cần tìm.

<details>
<summary>Lời giải L06-E1</summary>

Tìm thông điệp đầy đủ và phiên bản được dẫn chiếu; nguồn nhận diện và thẩm quyền của người gửi/nhận; mốc gửi và nhận kèm dữ liệu đối chiếu. Ảnh có thể giúp tìm sự kiện nhưng ba khoảng trống làm yếu khả năng kết luận. Ghi vị trí mỗi bằng chứng và mục đích kiểm của nó.

</details>

### Bài L06-E2 · Hai tệp trùng băm

Hai bên giữ tệp có cùng dấu băm. Bên mua nói người gửi xác nhận đã rời vị trí trước đó. Phép kiểm nào giải quyết được việc còn mở?

<details>
<summary>Lời giải L06-E2</summary>

Dấu băm hỗ trợ kiểm hai bản tệp trùng nhau. Mở hồ sơ ủy quyền và thời điểm thu hồi, đối chiếu định danh và quyền thực tế của người gửi tại lúc xác nhận. Đọc điều khoản giao dịch về người đầu mối và xác minh chứng cứ độc lập. Ghi riêng kết luận về tệp và kết luận về thẩm quyền.

</details>
