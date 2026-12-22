## Đọc Nợ và Có theo loại tài khoản

Tài sản và chi phí thường tăng bên Nợ. Nợ phải trả, vốn chủ và doanh thu thường tăng bên Có. Tài khoản điều chỉnh giảm tài sản như hao mòn lũy kế có số dư Có. Tổng Nợ và tổng Có bằng nhau trong từng bút toán. Nguyên tắc này bắt được lỗi lệch số. Bạn vẫn cần chứng từ và sổ chi tiết để tìm khoản ghi hai lần hoặc phân loại sai.

| Mã | Nợ | Có |
|---|---|---|
| M01 | Tiền 30 | Vốn góp 30 |
| M02 | Hàng tồn kho 12 | Phải trả nhà cung cấp 12 |
| M03a | Tiền 2, phải thu 3 | Doanh thu 5 |
| M03b | Giá vốn 3 | Hàng tồn kho 3 |
| M04 | Phải trả nhà cung cấp 4 | Tiền 4 |
| M05 | Tiền 1 | Phải thu 1 |
| M06 | Kệ 6 | Tiền 6 |
| M07 | Chi phí điện 0,6 | Điện phải trả 0,6 |
| M08 | Chi phí khấu hao 0,5 | Hao mòn lũy kế 0,5 |

Ngày 08 có hai khía cạnh: giấy rời kho và nghĩa vụ thanh toán được xác lập. Giá vốn thuộc số giấy đã giao; phần tồn 9 vẫn đi cùng kỳ sau. Giả định kệ được phân bổ đường thẳng qua 12 kỳ bằng nhau và ghi trọn một kỳ trong bài. Một hồ sơ thực tế cần chính sách vốn hóa, thời gian hữu ích và ngày bắt đầu tính theo quy định của chủ thể.

### Sổ chi tiết

Tạo một dòng thẻ nợ nhà cung cấp cho M02 với số tăng 12, một dòng giảm 4 cho M04 và kỳ hạn theo hợp đồng. Thẻ khách theo M03a và M05. Trên thẻ kho, ghi cả lượng và giá trị. Chẳng hạn nhập 12 ram giống nhau tổng 12, xuất 3 ram giá 3, còn 9 ram giá 9. Nếu lô có giá khác nhau, chọn phương pháp giá vốn phù hợp và áp dụng nhất quán qua các lần xuất.

### Tự kiểm tra

Kho nhập một lô 4 triệu, đã chuyển 1 và nợ 3. Bút toán đúng là Nợ hàng tồn kho 4, Có tiền 1, Có phải trả 3. Lúc trả thêm 2, ghi Nợ phải trả 2 và Có tiền 2. So khớp sổ chi tiết còn 1 với điều khoản thanh toán. Trong bài chính, tổng các dòng Nợ và tổng các dòng Có đều là 62,1.

### Bài K02-E1 · Ghi nhầm kệ vào chi phí

Nhân viên ghi M06 là Nợ chi phí 6, Có tiền 6, và không ghi M08. Tổng Nợ có bằng tổng Có không? Lập bút toán sửa. Kết quả trước thuế bị lệch bao nhiêu?

<details>
<summary>Lời giải K02-E1</summary>

Tổng hai bên vẫn bằng nhau, nên bảng cân đối thử không báo lỗi.

Sửa: Nợ kệ 6, Có chi phí 6. Sau đó ghi khấu hao: Nợ chi phí khấu hao 0,5, Có hao mòn lũy kế 0,5. Bản sai tính chi phí 6 thay vì 0,5, nên kết quả thấp hơn 5,5 so với bản đúng.

</details>

### Bài K02-E2 · Một bút toán ghi hai lần

M05 bị nhập hai lần. Tổng Nợ và tổng Có của bài chính thành bao nhiêu? Sổ cho tiền và phải thu bằng bao nhiêu? Nguồn nào giúp tìm ra lỗi?

<details>
<summary>Lời giải K02-E2</summary>

Cả hai tổng là 62,1 + 1 = 63,1, vẫn bằng nhau. Sổ cho tiền 24 và phải thu 1; số đúng là 23 và 2.

Sao kê chỉ có một lần khách chuyển 1, nên đối chiếu tiền lộ chênh lệch 1. Mã giao dịch ngân hàng duy nhất cũng chặn được lỗi này ngay khi nhập.

</details>

### Bài K02-E3 · Thẻ kho khi có hai giá

Sau tháng đầu còn 9 ram giá 9. Kho nhận thêm 5 ram, tổng giá 6, rồi xuất 10 ram. Tính giá vốn và tồn cuối theo nhập trước xuất trước và theo bình quân.

<details>
<summary>Lời giải K02-E3</summary>

Có 14 ram trị giá 15.

Nhập trước xuất trước: 9 ram giá 9 cộng 1 ram giá 1,2, giá vốn 10,2; còn 4 ram giá 4,8.

Bình quân: 15 / 14 ≈ 1,0714 mỗi ram, giá vốn ≈ 10,71; tồn ≈ 4,29.

Cả hai cách đều có giá vốn cộng tồn bằng 15. Nếu tổng không về 15 thì thẻ kho tính sai.

</details>
