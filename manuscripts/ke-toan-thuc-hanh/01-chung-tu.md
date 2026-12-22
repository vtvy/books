## Một khoản tiền có thể kể nhiều câu chuyện

Ngân hàng báo có 2 triệu đồng. Nếu đây là tiền thu từ một giao dịch vừa thực hiện, khoản này có thể đi cùng doanh thu mới. Nếu là khoản khách trả nợ, đó là tiền thu và giảm phải thu. Nếu là khoản góp vốn, tài sản tiền và vốn chủ cùng tăng. Hãy đọc chứng từ bàn giao, sổ công nợ và đối chiếu mã giao dịch trước khi đặt tên.

Chứng từ xác nhận sự kiện: phiếu giao hàng xác nhận hàng đã giao, bảng sao kê xác nhận dòng tiền, biên bản kiểm kê xác nhận số lượng đếm được. Một giao dịch có thể cần nhiều chứng từ vì ngày ký, ngày giao và ngày trả tiền khác nhau. Nhật ký nên chứa mã sự kiện, ngày kinh tế, ngày nhập, bên liên quan, nội dung, số tiền, loại tiền và liên kết tài liệu.

### Hồ sơ tháng đầu của Kho giấy Mây

| Mã | Ngày | Sự kiện | Giá trị |
|---|---|---|---:|
| M01 | 01 | Chủ góp vốn bằng chuyển khoản | 30 |
| M02 | 03 | Nhận giấy vào kho và ghi nợ nhà cung cấp | 12 |
| M03 | 08 | Giao giấy, giá bán 5. Khách chuyển 2 và còn nợ 3. Giá vốn 3 | 5 |
| M04 | 12 | Chuyển tiền trả bớt nợ nhà cung cấp | 4 |
| M05 | 20 | Khách trả thêm vào công nợ M03 | 1 |
| M06 | 22 | Mua kệ và thanh toán. Kệ sẵn sàng dùng trong kỳ | 6 |
| M07 | 30 | Xác nhận điện đã dùng tháng này, thanh toán tháng sau | 0,6 |
| M08 | 30 | Khấu hao kệ theo giả định bài tập | 0,5 |

Ví dụ thẻ hồ sơ cho M03: “Phiếu giao G08 và bảng giá, ngày 08, thu 2 theo giao dịch NH08, còn 3 trên thẻ khách KH01”. Hệ thống tìm được chứng từ từ giao dịch và tìm lại giao dịch từ chứng từ. Đưa thông tin tài khoản hoặc định danh khách vào kho lưu có phân quyền.

### Tự kiểm tra

Gắn M02, M04 và M07 với loại chứng từ vừa nêu. Với M05, hãy trả lời điều gì xảy ra cho tiền và phải thu. Tiền tăng 1, phải thu giảm 1. M05 thanh toán một phần sự kiện M03, do đó trên thẻ khách phải còn 2. M07 cần căn cứ mức đã dùng trong kỳ và trạng thái chưa thanh toán.

### Bài K01-E1 · Ba dòng “tiền vào 2 triệu”

Sao kê có ba dòng, mỗi dòng 2 triệu: (a) khách cũ trả nợ tháng trước; (b) khách mới chuyển trước cho đơn giấy chưa giao; (c) ngân hàng giải ngân khoản vay. Dòng nào là doanh thu? Ngoài tiền, khoản nào thay đổi?

<details>
<summary>Lời giải K01-E1</summary>

Không dòng nào là doanh thu của ngày nhận tiền. Tiền đều tăng 2. Với (a), phải thu giảm 2. Với (b), nghĩa vụ giao hàng cho khách tăng 2. Với (c), nợ vay tăng 2.

Ba dòng sao kê giống nhau về số tiền. Thẻ công nợ, đơn đặt hàng và hợp đồng vay mới phân biệt được chúng.

</details>

### Bài K01-E2 · Ba ngày của một đơn

Khách ký đơn giá 3 triệu ngày 28, nhận hàng ngày 30 và chuyển tiền ngày 4 tháng sau. Theo giả định của sách, doanh thu ghi khi giao hàng. Cuối tháng có bao nhiêu doanh thu, tiền và phải thu từ đơn này? Mỗi số cần chứng từ nào?

<details>
<summary>Lời giải K01-E2</summary>

Doanh thu 3, tiền 0, phải thu 3. Phiếu giao có xác nhận ngày 30 bảo vệ doanh thu và phải thu; bảng giá hoặc đơn đặt hàng bảo vệ số tiền. Sao kê ngày 4 thuộc tháng sau: nó ghi việc thu nợ, không tạo thêm doanh thu.

</details>

### Bài K01-E3 · Lọc các sự kiện có tiền

Trong M01–M08, sự kiện nào làm tiền thay đổi? Tính số tiền cuối tháng khi đầu kỳ bằng 0. Vì sao không thể cộng cả cột “Giá trị”?

<details>
<summary>Lời giải K01-E3</summary>

M01 +30, M03 +2, M04 −4, M05 +1, M06 −6. Tiền cuối tháng là 23. M02 mua chịu, M07 chưa thanh toán và M08 là phân bổ nên không làm tiền thay đổi.

Cột “Giá trị” trộn tiền vào, tiền ra và sự kiện không có tiền. M03 trị giá 5 nhưng lúc đó chỉ thu 2.

</details>
