**Đầu ra.** Sửa số đếm thử nghiệm, trình bày khoảng bất định và viết yêu cầu cho lượt đo tiếp. Xem [hồ sơ chung thư viện Mộc](../lo-trinh.html#tinh-huong-chung). Chỉ số chính là **người đã mở trang chi tiết trong vòng 30 phút sau gán**. Đây là nhóm thử nghiệm, khác với lô 20 lượt có thanh toán trong sổ kế toán.

## M11.01 · Đặt log vào đúng thứ tự

Nhóm gán ngẫu nhiên 400 người mỗi nhánh có dữ liệu hoạt động theo giả định bài. A dùng mô tả cũ, B hiển thị thêm số chỗ. Bảng A có 64 người hợp lệ. Bảng B thô ghi 92 dòng: 8 dòng gửi lại cùng mã, 4 ngoài cửa sổ và 80 dòng còn lại của 80 người khác nhau. Vết thời gian đã được đối chiếu. Đếm `event_id` sau kiểm tính hợp lệ và đếm người theo định nghĩa. Nhân viên phát hiện một báo cáo nhầm gọi 92 dòng là 92 người.

| Cách đọc | A | B | Chênh |
|---|---:|---:|---:|
| Nhầm lấy dòng thô B làm số người | 64/400 = 16% | 92/400 = 23% | +7 điểm |
| Theo người đủ điều kiện và cửa sổ | 64/400 = 16% | 80/400 = 20% | +4 điểm |

Dùng mã đã được phép ghi và phạm vi đo đã chọn. Xem [M10](10-dac-ta-su-kien.md) về hợp đồng sự kiện và [W11](../web-va-ung-dung/11-dat-cho-dung-cho.html) về sự khác nhau giữa gửi lại và thay đổi trạng thái.

## M11.02 · Viết điều có thể kết luận

Với mô hình hai tỷ lệ độc lập, sai số chuẩn của chênh là `sqrt((0,16×0,84 + 0,20×0,80)/400)` ≈ 0,02713. Khoảng 95% thô cho chênh +0,04 là khoảng −1,32 đến +9,32 điểm phần trăm. Giá trị ước là 16 người mở thêm trong 400 người B nếu phân nhóm và phép đo đáng tin. Đây là lượt mở trang theo người, chưa chứng minh số chỗ đã xác nhận, đã trả tiền hay đã sử dụng tăng.

Trong thử nghiệm thật, kiểm lỗi đo theo nhánh, độ đủ của cửa sổ và định nghĩa mẫu số trước khi dùng khoảng. Ví dụ này chỉ minh họa việc sửa số và tính khoảng. Muốn chốt triển khai, áp ngưỡng hữu ích và kiểm các chỉ số bảo vệ từ kế hoạch, chẳng hạn tỷ lệ xác nhận khi còn chỗ hoặc tỷ lệ hủy. [NIST về xấp xỉ chuẩn cho chênh hai tỷ lệ](https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/diffprop.htm)

## M11.03 · Tái kiểm ở lớp không dùng log lỗi

Đối chiếu mẫu thao tác với nguồn độc lập như log trả trang chi tiết, bản ghi gán và mã hành vi được phép giữ. Một trang trả thành công vẫn cần kiểm có khớp định nghĩa “nội dung đã mở” hay không. Chốt báo cáo mọi người đều đủ cửa sổ. Nếu còn thiếu dữ liệu ở một nhánh, nêu giới hạn, đánh giá ảnh hưởng và sửa công cụ trước lần thử tiếp. [Đọc M09 về cỡ mẫu và quy tắc dừng](09-co-mau-va-quy-tac-dung.md)

### Bài M11-E1 · Giữ đúng cửa sổ

Nếu bốn dòng ngoài cửa sổ đều thuộc bốn người chưa mở trước đó, tổng người mở trong cả ngày của B có thể là bao nhiêu trong phạm vi dữ kiện?

<details>
<summary>Lời giải M11-E1</summary>

Nếu tất cả bốn dòng vẫn hợp lệ trong cửa sổ ngày đang định nghĩa, có 84 người mở trong ngày. Chỉ số 30 phút giữ 80. Hai câu hỏi cần ghi mẫu số, cửa sổ và mốc gán ngay trong tên chỉ tiêu hoặc chú thích.

</details>

### Bài M11-E2 · Từ mở sang đặt chỗ

B có 80 người mở và 20 đặt chỗ trong báo cáo nhóm. Sổ kế toán của ngày cũng có 20 lượt đã nộp. Có thể dùng hai số 20 thay nhau không?

<details>
<summary>Lời giải M11-E2</summary>

So phạm vi: một số nằm trong nhánh B, theo người hoặc lượt đặt tùy hợp đồng. Số còn lại là lô thu qua cổng, có thể gồm nhánh khác và người ngoài thử nghiệm. Muốn đối chiếu, cần mối nối được phép sử dụng, cửa sổ và trạng thái thống nhất. [K11 về lô thu qua cổng](../ke-toan-thuc-hanh/11-dat-cho-va-nhan-truoc.html)

</details>

### Bài M11-E3 · Viết tóm tắt hai câu

Nêu kết quả sau đối chiếu và nêu một việc cần làm trước khi quyết định mở rộng.

<details>
<summary>Lời giải M11-E3</summary>

“Sau khi loại lượt lặp và phần ngoài cửa sổ, tỷ lệ mở chi tiết là 20% ở B và 16% ở A, chênh ước +4 điểm với khoảng 95% thô từ −1,32 đến +9,32 điểm. Trước khi mở rộng, kiểm tỷ lệ xác nhận thành công và hủy theo nhóm đã gán, rồi đối chiếu với ngưỡng quyết định đã đặt.”

</details>
