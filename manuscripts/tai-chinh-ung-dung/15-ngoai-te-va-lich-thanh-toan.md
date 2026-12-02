**Đầu ra.** Lập lịch theo từng đồng tiền, tính ba kịch bản quy đổi và chỉ ra rủi ro còn lại khi cố định tỷ giá một phần. Mọi tỷ giá, phí và lịch dưới đây do bài giả định. Bài so dòng tiền, tách khỏi cách ghi tỷ giá trong kế toán và điều kiện giao dịch thực tế.

## F15.01 · Bù dòng ngoại tệ khi đúng cả đồng tiền lẫn thời hạn

Xưởng cần trả 4.000 USD; cùng ngày dự kiến nhận chắc chắn 1.500 USD trước giờ trả và được dùng khoản này. Phần phải mua thêm là 2.500 USD. Lịch phải giữ hai khoản gộp lẫn phần ròng để thấy điều gì xảy ra nếu khoản thu trễ, bị hạn chế sử dụng hoặc đến sau giờ cắt. Một khoản thu có thể bù rủi ro giá trong nhiều trường hợp nhưng không tự bù nhu cầu thanh khoản đúng ngày. Xem [F05 về lịch vốn lưu động](05-von-luu-dong.md).

## F15.02 · Chạy ba kịch bản với cùng giả định

So mua đủ 2.500 USD tại tỷ giá ngày trả và phương án giả định đã chốt 1.000 USD kỳ hạn với giá 25.300 đồng/USD, còn 1.500 mua theo tỷ giá ngày trả. Phí cố định 0,15 triệu ở ngày thanh toán. Bỏ qua spread khác và giả sử hợp đồng được giao đủ đúng giờ. Hợp đồng kỳ hạn là cam kết theo điều khoản, nên kiểm nghĩa vụ giao nhận, phí, tài sản bảo đảm, khả năng hủy hoặc đổi ngày trước khi đưa vào mô hình thật. [BIS, định nghĩa hợp đồng ngoại hối kỳ hạn](https://data.bis.org/help/glossary?item=Outright+forwards)

| Tỷ giá giả định ngày trả, đồng/USD | Mua đủ ở ngày trả, triệu đồng | Cố định một phần và phí, triệu đồng |
|---|---:|---:|
| 24.500 | 61,25 | 62,20 |
| 25.000 | 62,50 | 62,95 |
| 26.500 | 66,25 | 65,20 |

Phương án cố định một phần thu hẹp chênh giữa hai đầu kịch bản từ 5,00 xuống 3,00 triệu. Trong kịch bản tỷ giá thấp nó tốn hơn. Hai phương án bằng nhau khi tỷ giá giao ngay là 25.450 đồng/USD trong giả định này. So mức chịu rủi ro và dòng tiền theo ngày; tỷ giá hòa chỉ là ngưỡng tính từ hai cấu trúc chi phí.

## F15.03 · Khi khoản thu bị trễ hoặc hóa đơn đổi

Nếu 1.500 USD về ngày hôm sau, ngày trả vẫn cần đủ 4.000 USD. Ngay cả khi đã cố định 1.000, phần chưa có ngay hôm đó là 3.000, thay vì 1.500 trong lịch cơ sở. Dự phòng tiền và ngày có thể mua. Trường hợp hóa đơn bị hủy, xem cam kết đã chốt có còn phải thực hiện và cần xử lý lượng ngoại tệ phát sinh thế nào. Đưa các mốc vào một bảng theo đồng tiền, thời điểm và độ chắc chắn, rồi kiểm kịch bản như [F10](10-gia-tri-ky-vong-va-rui-ro.md).

### Bài F15-E1 · Tìm điểm hòa theo tỷ giá

Gọi tỷ giá ngày trả là `s`. Viết phương trình hòa giữa hai phương án gồm đúng phí giả định.

<details>
<summary>Lời giải F15-E1</summary>

Theo đồng Việt Nam, `2.500s = 1.000×25.300 + 1.500s + 150.000`. Suy ra `1.000s = 25.450.000`, tức 25.450 đồng/USD. Nếu phí có ở ngày khác, còn phải xét thời điểm hoặc giá trị hiện tại tùy câu hỏi.

</details>

### Bài F15-E2 · Nhận chậm một ngày

Tỷ giá ngày trả 26.500. Đã cố định 1.000 và khoản thu 1.500 chưa tới. Tính tiền phải bố trí ngày trả theo giả định phí trong bài.

<details>
<summary>Lời giải F15-E2</summary>

Cần mua 3.000 theo giá ngày trả: 79,50 triệu. Thêm 25,30 cho phần cố định và 0,15 phí, tổng 104,95 triệu trong ngày. Khoản 1.500 USD đến ngày hôm sau là dòng riêng. Nếu sẽ bán lại ngoại tệ đó, phải lập một giao dịch và tỷ giá của ngày nhận, không tự trừ theo giá ngày trước.

</details>

### Bài F15-E3 · Phí tăng

Nếu phí đổi thành 0,30 triệu, giữ giá 25.300 cho 1.000 USD, ngưỡng hòa mới là bao nhiêu?

<details>
<summary>Lời giải F15-E3</summary>

Thêm 300.000 vào 25.300.000, chia 1.000, được 25.600 đồng/USD. Kịch bản tỷ giá cao vẫn giảm độ nhạy trên phần cố định, nhưng phải thủ tiêu phần phí cũ khi cập nhật mô hình và ghi mốc trả phí đúng hợp đồng.

</details>
