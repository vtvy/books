Bài tổng hợp này dùng lại các chương W19, W20, W22 và W06 trên một tính năng mới của Thư viện Mộc: đặt phòng theo nhóm. Một người trả 100.000 đồng cho ba chỗ, rồi mời hai người bạn. Hệ thống phải chia phần tiền của từng người để hoàn đúng khi có người hủy, giới hạn việc gửi lời mời và có báo cáo khi xảy ra sự cố. Tự làm từng phần trước khi mở lời giải. Mọi dữ liệu là giả lập. [Google SRE, văn hóa báo cáo sau sự cố](https://sre.google/sre-book/postmortem-culture/)

## Hồ sơ tính năng

Phần tiền chia đều cho ba người theo mã thành viên tăng dần, dùng hàm chia số nguyên với phần dư lớn nhất ở chương W19. Kết quả được lưu vào từng dòng thành viên ngay khi thanh toán xong. Điểm cuối gửi lời mời dùng thùng token ở chương W20, sức chứa 3, nạp 1 token mỗi 20 giây cho mỗi tài khoản. Mục tiêu độ tin cậy là 99,9% yêu cầu đặt nhóm thành công mỗi 30 ngày, lưu lượng trung bình 50 yêu cầu mỗi phút.

Sau phát hành, một lỗi làm 8% yêu cầu đặt nhóm trong 20 phút bị trừ tiền hai lần rồi báo lỗi. Hệ thống đã ghi nhận đúng một lượt đặt cho mỗi yêu cầu, nhưng cổng thanh toán nhận hai lệnh trừ tiền.

## Cách nộp bài

Nộp ba phần. Phần một là bảng chia tiền và số hoàn khi một người hủy. Phần hai là dòng thời gian của các lời mời và phản hồi HTTP. Phần ba là báo cáo sau sự cố theo khung chương W22, có ảnh hưởng tính bằng số và hai việc cần làm có người phụ trách. Người kiểm đối chiếu từng con số với lời giải dưới đây.

### Bài W23-E1 · Chia và hoàn

Chia 100.000 đồng cho ba thành viên M1, M2, M3. M2 hủy. Hoàn cho M2 bao nhiêu, và phần đã lưu của M1, M3 có đổi không?

<details>
<summary>Lời giải W23-E1</summary>

Phần nguyên là 33.333 cho mỗi người, tổng 99.999. Đồng còn lại đi vào M1, mã nhỏ nhất. Kết quả là 33.334, 33.333 và 33.333. M2 được hoàn 33.333 đồng theo số đã lưu. Phần của M1 và M3 giữ nguyên, không chia lại.

</details>

### Bài W23-E2 · Gửi năm lời mời

Một tài khoản gửi năm lời mời ở giây 0, rồi thêm một lời mời ở giây 30. Mỗi lần nhận phản hồi gì?

<details>
<summary>Lời giải W23-E2</summary>

Ba lời mời đầu thành công. Hai lời mời tiếp nhận 429 với `Retry-After: 20`, vì cần 20 giây để nạp một token. Ở giây 30, thùng có 1,5 token nên lời mời thứ sáu thành công và còn 0,5 token.

</details>

### Bài W23-E3 · Ảnh hưởng của sự cố

Tính số yêu cầu lỗi, phần ngân sách lỗi đã dùng và nêu vì sao con số ấy chưa đủ mô tả mức nghiêm trọng.

<details>
<summary>Lời giải W23-E3</summary>

Trong 20 phút có 1.000 yêu cầu. 8% là 80 yêu cầu lỗi. Ngân sách 30 ngày là 0,1% × 2.160.000 = 2.160 yêu cầu, nên sự cố dùng khoảng 3,7%. Con số này nhỏ, nhưng 80 khách bị trừ tiền hai lần. Báo cáo phải có danh sách giao dịch cần hoàn, tổng tiền hoàn và hạn hoàn. Thêm việc cần làm: gửi lệnh trừ tiền kèm mã thao tác duy nhất và lưu kết quả theo mã ấy, như ở chương W06, kèm người phụ trách và hạn.

</details>
