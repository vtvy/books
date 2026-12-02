**Đầu ra.** Từ dữ liệu [đợt đặt chỗ ở thư viện Mộc](../lo-trinh.html#tinh-huong-chung), dựng cầu nối giữa doanh thu, nghĩa vụ và tiền qua cổng. Đơn vị là **nghìn đồng**. Đây là bài sổ quản trị giả định, bỏ qua thuế và giả sử mỗi lượt có một nghĩa vụ cung cấp hoàn tất trong một khung giờ.

## K11.01 · Trạng thái đặt chỗ tạo loại số khác nhau

Có 20 lượt đã nộp 60 mỗi lượt. Trong cùng đợt, 5 lượt đã hủy và hoàn đủ, 12 lượt đã được phục vụ, 3 lượt chưa đến giờ. Tổng thu 1.200. Khi cổng xác nhận thu trước, bài ghi tăng số phải nhận từ cổng và tăng khoản người đặt trả trước. Khi 5 lượt hoàn xong, giảm cả số phải nhận và nghĩa vụ tương ứng 300. Khi 12 lượt được cung cấp, chuyển 720 từ khoản nhận trước sang doanh thu. Số nhận trước còn lại 180 chưa đi qua sự kiện cung cấp.

Thời điểm ghi nhận đi theo điều khoản và cách thực hiện. Ví dụ này dùng sự kiện hoàn thành khung giờ cho đơn giản. Với hồ sơ áp dụng IFRS, xem nghĩa vụ thực hiện, chuyển giao dịch vụ và cách đo tiến độ khi ghi theo thời gian. Với thực tế, cần đúng chế độ và bằng chứng của chủ thể. [IFRS Foundation về thời điểm ghi nhận doanh thu dịch vụ](https://www.ifrs.org/issued-standards/list-of-standards/ifrs-15-revenue-from-contracts-with-customers/)

## K11.02 · Cầu nối sang sao kê

| Dòng đối chiếu qua cổng | Giá trị |
|---|---:|
| Lượt nộp đã xác nhận | 1.200 |
| Trừ lượt đã hoàn | −300 |
| Trừ phí | −24 |
| Trừ phần giữ lại | −60 |
| Khoản trả ròng | 816 |

Phí 24 là một khoản chi phí theo giả định của bài. 60 giữ lại vẫn là khoản phải nhận nếu có căn cứ về quyền thu, kỳ hạn và khả năng thu hồi. Tách từ tài khoản thanh toán trung gian sang tiểu khoản giữ lại để theo dõi. 816 về ngày 3 theo giả định. Trước mốc ngân hàng ghi có, đối chiếu trạng thái lệnh trả và xử lý khoản đang chuyển theo chính sách đang dùng. Mẫu cầu nối chi tiết ở [K09](09-doi-soat-kenh-thanh-toan.md).

Sau khi về đủ, nếu bỏ qua các giao dịch khác, phần tăng tài sản liên quan là 816 ngân hàng + 60 còn phải nhận = 876. Phần tăng nghĩa vụ và kết quả là 180 nhận trước + 720 doanh thu − 24 phí = 876. Đây là phép kiểm vì dòng tiền ròng khác với doanh thu. [F11](../tai-chinh-ung-dung/11-dong-tien-khi-ra-mat.html) tiếp tục từ lịch ngân hàng thực tế.

### Bài K11-E1 · Chốt bốn số

Tính doanh thu, nhận trước còn lại, phí, và tiền vào ngân hàng khi nhận batch. Đối chiếu tổng từng phía.

<details>
<summary>Lời giải K11-E1</summary>

Doanh thu 720, nhận trước 180, phí 24 và ngân hàng 816. Thêm phải nhận 60, tổng tài sản liên quan là 876. Phía nghĩa vụ và kết quả cũng là 180 + 720 − 24 = 876. Kiểm ba mã độc lập: đặt chỗ, giao dịch thu/hoàn, lô trả.

</details>

### Bài K11-E2 · Hoàn xong sau ngày chốt

Giả sử một trong năm khoản hủy đã được duyệt trước chốt nhưng chưa hoàn qua cổng. Chọn hai sự kiện phải phân biệt và tính số cổng đang giữ so với bài chính, trước các khoản trả.

<details>
<summary>Lời giải K11-E2</summary>

Phân biệt chấp nhận hoàn và thực trả. Cổng chưa chuyển khoản hoàn 60 nên số trước trả còn cao hơn 60, mọi phần khác giữ nguyên. Trên sổ nghĩa vụ, khoản này có thể cần trình bày là phải hoàn thay vì nhận trước dự kiến phục vụ theo chính sách. Doanh thu 12 lượt đã hoàn thành vẫn 720. Chưa ghi giảm tiền trung gian như đã hoàn xong khi không có chứng từ.

</details>

### Bài K11-E3 · Hoàn phần dịch vụ chưa cung cấp

Sau mốc đã nêu, một trong ba lượt còn lại được hoàn trọn 60, dùng số từ ngân hàng và không thêm phí. Tính thay đổi.

<details>
<summary>Lời giải K11-E3</summary>

Tiền ngân hàng giảm 60 và nghĩa vụ nhận trước giảm 60, còn 120. Doanh thu không đổi vì lượt này chưa được cung cấp. Nếu thực tế tiền do cổng ứng rồi bù vào lô sau, thay dòng giảm ngân hàng trực tiếp bằng biến động thanh toán trung gian phù hợp với chứng từ.

</details>
