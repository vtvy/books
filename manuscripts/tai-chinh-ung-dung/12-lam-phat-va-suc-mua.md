**Đầu ra.** Tính cùng một NPV theo dòng tiền danh nghĩa và dòng tiền thực, nhận diện sai đơn vị và kiểm một biến động giá riêng. Mọi số tính theo triệu đồng, mỗi dòng đến cuối năm, trừ vốn đầu tư ở ngày 0.

## F12.01 · Chọn đồng tiền của ngày nào

Số danh nghĩa là lượng tiền ghi tại thời điểm thu hoặc chi. Số thực trong bài là sức mua quy về giá ngày 0. Nếu lạm phát đều 4% mỗi năm, món 100 theo giá ngày 0 tương ứng 104 sau một năm và 108,16 sau hai năm theo giả định chỉ số giá. Riêng giá giấy hoặc lương thuê có thể đổi theo tỷ lệ khác. Tách lạm phát chung khỏi thay đổi giá tương đối. [OpenStax về suất thực và danh nghĩa](https://openstax.org/books/principles-finance/pages/7-4-applications-of-tvm-in-finance)

Nếu suất thực là 6% và lạm phát giả định 4%, suất danh nghĩa nhất quán thỏa `(1 + r_danh_nghia) = (1 + r_thuc)(1 + lạm_phát)`. Bài cho 1,06 × 1,04 − 1 = 10,24%. Phép cộng 6% + 4% là xấp xỉ, bỏ phần tích 0,24 điểm. Chọn suất với cùng kỳ và cùng cách thể hiện tiền, rồi giữ đó làm hợp đồng của mô hình.

## F12.02 · Chạy hai cột và so kết quả

Quỹ tài liệu có thể chi 180 ngay để thu ròng 100 mỗi năm trong hai năm, đo theo sức mua ngày 0. Dùng lạm phát 4% cố định vào cả hai dòng thu ròng của ví dụ.

| Cách tính | Ngày 0 | Năm 1 | Năm 2 | Suất |
|---|---:|---:|---:|---:|
| Theo tiền thực | −180 | 100 | 100 | 6% |
| Theo tiền danh nghĩa | −180 | 104 | 108,16 | 10,24% |

Hai cách cho NPV khoảng 3,34. Hệ số lạm phát ở tử số bù đúng phần chuyển đổi suất ở mẫu số. Nếu lấy 104 và 108,16 rồi dùng 6%, NPV tăng sai lên khoảng 14,38. Nếu lấy 100 và 100 chiết theo 10,24%, NPV giảm sai xuống khoảng −7,00. Ghi đơn vị giá, ngày gốc và nguồn giả định cho mỗi dòng.

## F12.03 · Bóc dòng chi theo mức tăng riêng

Trong năm 1, một phương án có thu danh nghĩa 150 đã cố định theo hợp đồng. Chi phí vật tư theo giá ngày 0 là 50 và tăng riêng 8% trong năm 1. Dòng danh nghĩa là 150 − 54 = 96. Nếu suất danh nghĩa theo mô hình vẫn 10,24%, giá trị hiện tại là 96/1,1024 ≈ 87,08. Đổi 96 thành lượng tiền thực bằng cách chia cho 1,04 rồi chiết 6% vẫn cho cùng kết quả. Đưa điều khoản giá đã cố định vào đúng dòng, tránh tăng trùng theo chỉ số chung. Lịch tiền vẫn dùng số danh nghĩa cần trả ở ngày đến hạn.

### Bài F12-E1 · Tính đúng đơn vị

Một dịch vụ trả 121 cuối năm 2 theo hợp đồng danh nghĩa. Lạm phát 10% mỗi năm. Tính sức mua ngày 0 và giá trị hiện tại nếu suất thực là 5%.

<details>
<summary>Lời giải F12-E1</summary>

Sức mua ngày 0 của khoản ngày nhận là 121/1,1² = 100. Giá trị hiện tại đã tính suất thực là 100/1,05² ≈ 90,70. Dùng suất danh nghĩa 1,1 × 1,05 − 1 = 15,5% để chiết 121 cũng cho cùng kết quả.

</details>

### Bài F12-E2 · Suất cần ghi rõ

Một bảng ghi “12%/năm”, dòng tiền ghi theo giá ngày 0, nhưng không nói loại suất. Viết câu cần hỏi và đối chiếu nhanh.

<details>
<summary>Lời giải F12-E2</summary>

Hỏi 12% là suất thực hay danh nghĩa, chọn từ tiêu chí nào, so với lạm phát bao nhiêu và dùng kỳ nào. Sau đó tạo cột quy đổi và kiểm một dòng theo hai cách. Nếu đầu vào đang dùng suất danh nghĩa với tiền thực, chuyển dòng hoặc suất theo mô hình nhất quán rồi mới đọc NPV.

</details>

### Bài F12-E3 · Giữ ngân sách tiền thật

Tiền thuê là 50 theo giá hiện nay và tăng 8% tại kỳ trả tiếp theo. Ngân sách tại kỳ đó chỉ còn 53 triệu đồng danh nghĩa. Tính thiếu.

<details>
<summary>Lời giải F12-E3</summary>

Chi danh nghĩa cần 50 × 1,08 = 54, thiếu 1. Dự báo dòng tiền theo ngày dùng số 54. Giá trị thực và trị hiện tại hữu ích khi so phương án, còn mốc thanh toán cần đủ số danh nghĩa theo hợp đồng.

</details>
