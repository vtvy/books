**Đầu ra.** Dựng bảng cầu nối từ ba đơn đến một khoản tiền về ngân hàng, nhận ra số đang nằm ở cổng và sửa một giao dịch bị ghi trùng. Số liệu minh họa tính bằng triệu đồng. Sổ quản trị áp dụng giả định bỏ qua thuế của Kho giấy Mây. [Đối chiếu ngân hàng, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Bank_reconciliation)

## K09.01 · Mở ba nguồn cùng lúc

Sổ đơn cho biết hàng nào đã giao và bên mua còn phải trả gì. Báo cáo cổng cho biết tiền đã thu, phí, khoản hoàn, số giữ lại và lịch trả. Sao kê ngân hàng cho biết khoản nào thực sự vào tài khoản. Mỗi nguồn trả lời một câu khác nhau. Một khoản tiền về ngân hàng có thể gộp nhiều đơn và chênh ngày so với doanh thu.

| Đơn | Đã thu qua cổng | Tình trạng tại mốc chốt | Cách phân loại trong bài |
|---|---:|---|---|
| O126 | 1,8 | Đã giao, đủ điều kiện ghi nhận | Doanh thu |
| O127 | 2,4 | Đã giao, đủ điều kiện ghi nhận | Doanh thu |
| O128 | 1,2 | Chưa giao, đã hoàn đủ | Nhận trước rồi tất toán khi hoàn |

Giả sử các khoản thu đã được xác nhận ở cổng. Số tiền khách đã nộp tăng tài khoản thanh toán trung gian. Với đơn chưa giao, khoản đối ứng ban đầu là nhận trước của khách. Nếu thứ tự là giao trước rồi thu qua cổng, sổ có thể ghi giảm phải thu khi cổng xác nhận thu. Giữ lớp ngày từ hệ thống gốc để giải thích thời điểm.

## K09.02 · Đi từ gross đến net

Bảng cổng cho batch P72 ghi thu xác nhận 5,4, hoàn được thực hiện 1,2, phí 0,15 và giữ lại 0,4. Khoản trả là 5,4 − 1,2 − 0,15 − 0,4 = 3,65. Đơn O128 không còn nghĩa vụ nhận trước sau hoàn. Doanh thu từ hai đơn đã giao là 4,2 và phí 0,15 được theo dõi riêng theo giả định của bài. Số 0,4 giữ lại vẫn là khoản phải thu phù hợp với điều khoản đủ căn cứ. Kiểm kỳ hạn, điều kiện giải phóng và khả năng thu hồi. Giấy báo cổng chốt 31/10, ngân hàng thực nhận 02/11.

Ở 31/10, trong sổ quản trị có thể tách 3,65 tiền đang chuyển khỏi 0,4 cổng giữ lại, nếu bằng chứng lệnh chuyển đủ và chính sách nói rõ cách phân loại. Cả hai nằm ngoài dòng tiền đã vào ngân hàng. Khi tiền về, đối chiếu mã P72 và ghi chuyển đúng tài khoản. Cách thể hiện trong báo cáo dòng tiền cần theo định nghĩa tiền, tương đương tiền và chế độ áp dụng cho chủ thể, đồng thời nhất quán với bảng tình hình tài chính.

## K09.03 · Dùng khóa khác nhau cho đơn và lô trả

Giữ mã đơn, mã giao dịch cổng, mã sự kiện hoàn, mã lô trả và mã sao kê. Một đơn có thể nhiều lần thu hoặc hoàn. Một lô trả có nhiều đơn. Nhập sự kiện theo mã duy nhất trong phạm vi của nguồn và kênh. Sau đó lập bảng đối chiếu để phân bổ theo mã đơn. Nếu số chênh, tìm lượt hoàn sát giờ chốt, phí khác kỳ, khoản giữ lại hoặc lệnh chuyển trả về. Đừng phân bổ vào đơn đầu danh sách chỉ vì số tiền khớp.

### Bài K09-E1 · Lấy tiền về làm doanh thu

Người nhập dùng 3,65 tiền ngân hàng làm doanh thu. Chỉ ra số đúng trong bài và hai phần cần truy từ báo cáo cổng.

<details>
<summary>Lời giải K09-E1</summary>

Doanh thu 4,2 từ O126 và O127. Số net 3,65 bằng doanh thu đã thu 4,2 trừ phí 0,15 và khoản giữ 0,4. Trong cầu nối đầy đủ, O128 đi qua thu 1,2 rồi hoàn 1,2, nên hai đầu bù nhau. Phí và số giữ lại có ảnh hưởng khác nhau tới báo cáo.

</details>

### Bài K09-E2 · Khoản trả về tháng sau

Ngày 31/10 sổ ngân hàng chưa có 3,65. Ngày 02/11 sao kê có đúng số đó. Chọn ba bằng chứng để chốt đối chiếu.

<details>
<summary>Lời giải K09-E2</summary>

Lấy bảng P72 có mã và điều chỉnh, bằng chứng cổng đã khởi tạo khoản trả, sau đó sao kê ngày 02/11 có tham chiếu hoặc chứng cứ liên hệ đủ rõ. Giữ số 0,4 ở dòng riêng theo kỳ hạn. Xác lập trạng thái tại 31/10 dựa theo điều khoản và dữ liệu đã biết, rồi gỡ trạng thái tiền đang chuyển đúng ngày nhận.

</details>

### Bài K09-E3 · Webhook hoàn gửi lại

Sự kiện hoàn O128 đến hai lần cùng mã, báo cáo P72 chỉ có một lần hoàn. Tính sai lệch nếu ghi cả hai cùng cách.

<details>
<summary>Lời giải K09-E3</summary>

Sổ thanh toán trung gian bị giảm dư thêm 1,2 và nghĩa vụ nhận trước bị giảm 1,2 lần nữa ngoài số dư cần tất toán. Mở đối chiếu theo mã sự kiện, đảo lần nhập lặp qua bút toán có liên kết và kiểm ràng buộc chống lặp theo nguồn. Mã đơn vẫn được giữ vì một đơn có thể có hai lượt hoàn hợp lệ mang hai mã sự kiện khác nhau.

</details>
