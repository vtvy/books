**Đầu ra.** So hiệu quả hai nhóm đã định trước, tính mức chênh giữa hai hiệu quả và biết khi nào cần một thử nghiệm riêng để xác nhận. Chỉ số là người mở trang sau khi được gán, mỗi người chỉ xuất hiện ở một dòng thiết bị đã xác định trước khi thử.

## M12.01 · Nêu giả thuyết trước khi chia nhóm

Nhóm nghi phần hiển thị số chỗ có tác dụng khác nhau ở máy tính và thiết bị di động. Ghi giả thuyết, cách phân thiết bị trước can thiệp, mẫu số, mục tiêu đo và việc người dùng có đổi thiết bị hay không. Nếu thiết bị được suy từ đường đi sau can thiệp, phép chia có thể chọn ra các nhóm khác nhau qua chính hành vi bị tác động. Kiểm hợp đồng dữ liệu ở [M10](10-dac-ta-su-kien.md).

| Nhóm | A mở / đã gán | B mở / đã gán | Chênh B − A |
|---|---:|---:|---:|
| Máy tính | 100 / 500 = 20% | 120 / 500 = 24% | +4,0 điểm |
| Di động | 100 / 1.000 = 10% | 105 / 1.000 = 10,5% | +0,5 điểm |
| Gộp | 200 / 1.500 ≈ 13,33% | 225 / 1.500 = 15% | +1,67 điểm |

Mức gộp là kết quả trên cơ cấu đã quan sát. Nếu niêm yết mức trung bình đều của +4 và +0,5 thì ra 2,25, khác vì máy tính chỉ chiếm một phần ba. Chọn số theo câu hỏi, ghi cơ cấu và mẫu số. [M07 về thay đổi cơ cấu](07-nhom-quay-lai.md)

## M12.02 · Tính trực tiếp sự khác nhau

Hiệu quả máy tính trừ hiệu quả di động là 4 − 0,5 = 3,5 điểm. Để ước khoảng cho chính chênh này, cộng phương sai xấp xỉ của bốn tỷ lệ độc lập theo giả định bài, rồi lấy căn. Dùng `p(1−p)/n` cho từng tỷ lệ. Sai số chuẩn khoảng 2,95 điểm. Khoảng 95% thô khoảng −2,28 đến +9,28 điểm. Khác nhau về độ chắc chắn của hai kết quả riêng chưa tự chứng minh hiệu quả khác nhau. Kiểm tương tác ngay trên hiệu quả chênh và nêu phạm vi bất định. Nếu các nhóm chồng lấn theo tài khoản, mô hình cộng phương sai độc lập cần được thay bằng cách phù hợp.

## M12.03 · Tách phân tích xác nhận khỏi tìm ý tưởng

Một thử nghiệm có thể mở thêm nhiều phân khúc sau khi xem số. Ghi chúng là thăm dò. Nêu nhóm nào từng được định trước, có bao nhiêu so sánh và phương pháp kiểm. Với mười phép kiểm hợp lệ trong một họ đã xác định, chia mức 5% thành 0,5% mỗi phép là một cách Bonferroni để khống chế xác suất có ít nhất một báo sai trong họ. Cách này có thể giảm lực kiểm định. Chỉ dùng nếu khớp bài toán và kế hoạch, rồi xác nhận giả thuyết khám phá bằng dữ liệu mới. [NIST về Bonferroni](https://www.itl.nist.gov/div898/handbook/prc/section4/prc473.htm)

### Bài M12-E1 · Tính theo cơ cấu mới

Giả sử mục tiêu tương lai có 50% máy tính, 50% di động và hiệu quả trong từng nhóm có thể chuyển sang bối cảnh đó. Tính chênh chuẩn hóa.

<details>
<summary>Lời giải M12-E1</summary>

0,5 × 4 + 0,5 × 0,5 = 2,25 điểm. Đây là hiệu quả dưới cơ cấu giả định, với điều kiện hiệu quả từng nhóm có thể chuyển. Cần giữ số gộp +1,67 điểm cho thử nghiệm đã chạy; thay cơ cấu của mục tiêu không đổi số quan sát.

</details>

### Bài M12-E2 · Chọn phạm vi kết luận

Một báo cáo viết “chỉ máy tính có ích, di động vô hiệu”. Sửa dựa trên khoảng của chênh hiệu quả.

<details>
<summary>Lời giải M12-E2</summary>

“Điểm ước tính cao hơn ở máy tính, nhưng khoảng chênh hiệu quả thô gồm cả 0. Dữ liệu chưa đủ để kết luận khác biệt theo thiết bị.” Nếu thiết bị là giả thuyết quyết định quan trọng, dùng mức chênh hữu ích giữa nhóm để lên cỡ mẫu cho phép kiểm tương tác.

</details>

### Bài M12-E3 · Tìm thấy một nhóm sau khi xem

Trong mười phân khúc dự tính phân tích, một nhóm có p = 0,02. So với ngưỡng 0,005 đã chọn và nêu hành động.

<details>
<summary>Lời giải M12-E3</summary>

0,02 không qua ngưỡng của kế hoạch. Báo kết quả như tín hiệu thăm dò nếu phù hợp và xem lại chất lượng đo, kích thước phân khúc, khả năng tác động. Nếu có lý do sản phẩm, xây thử nghiệm xác nhận riêng và định trước phân khúc, chỉ số, cỡ mẫu.

</details>
