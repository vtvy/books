Bài tổng hợp này góp ý cho một dự án khu dân cư ven sông. Xã sẽ tăng từ 1.000 lên 2.000 người và phải chọn khu đất, tính lại nơi đặt trường và xem có đủ nước không. Xã và số liệu là giả định. Bài dùng lại G29, G30, G31 và G32. [Lũ trăm năm, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/100-year_flood)

## Hồ sơ dự án

*Hai khu đất.* Khu X sát sông, thấp hơn mức lũ năm mươi năm (mỗi năm 2% khả năng bị ngập). Khu Y ở xa sông hơn, mỗi năm 0,5% khả năng bị ngập. Người bán khu X nói: “Trận lũ lớn mới xảy ra ba năm trước, nên phải gần năm mươi năm nữa mới có trận tiếp theo.”

*Dân cư.* Trên lưới ô vuông tính bằng km, xã có ba thôn: thôn 1 ở (0; 0) có 300 người, thôn 2 ở (6; 0) có 500 người, thôn 3 ở (3; 6) có 200 người. Khu Y ở (9; 3) sẽ đón 1.000 người từ nơi khác đến.

*Nước.* Mỗi năm xã có 2,4 triệu m³ nước, 25% trong số đó đến trong 6 tháng mùa khô.

*Nhiệt độ.* Lúc 2 giờ sáng, trạm trong thị trấn ở độ cao 5 m đo được 28,4 °C; trạm trên đồi ở độ cao 205 m đo được 25,2 °C. Tờ quảng cáo viết: “Ở đây mát hơn thị trấn 3,2 °C vì không có bê tông.”

## Đọc hồ sơ bằng ba câu hỏi

Con số này tính cho bao nhiêu năm? Tính cho bao nhiêu người? Và đo ở đâu? Phần lớn sai lầm trong hồ sơ nằm ở chỗ một con số đúng bị đem sang một khoảng thời gian, một số dân hoặc một nơi khác.

### Bài G33-E1 · Chọn khu đất

Tính xác suất mỗi khu bị ngập ít nhất một lần trong 25 năm. Trả lời người bán khu X.

<details>
<summary>Lời giải G33-E1</summary>

Khu X: 1 − 0,98²⁵ ≈ 40%. Khu Y: 1 − 0,995²⁵ ≈ 12%. Khu Y an toàn hơn nhiều, nhưng không phải không có rủi ro.

Trả lời người bán: xác suất năm sau vẫn là khoảng 2%, dù ba năm trước đã có lũ. “Năm mươi năm” là cách nói xác suất, không phải khoảng cách giữa hai trận. Nên hỏi thêm con số 2% được ước lượng từ bao nhiêu năm số liệu. Đọc lại G31.

</details>

### Bài G33-E2 · Trọng tâm mới

Tính trọng tâm dân số trước và sau khi khu Y có 1.000 người. Trọng tâm dời bao xa? Có thể nói người dân ba thôn đang chuyển về phía đông không? Có nên đặt trường đúng ở trọng tâm mới không?

<details>
<summary>Lời giải G33-E2</summary>

Trước: x = (0 + 3.000 + 600) / 1.000 = 3,6; y = (0 + 0 + 1.200) / 1.000 = 1,2. Sau: x = (3.600 + 9.000) / 2.000 = 6,3; y = (1.200 + 3.000) / 2.000 = 2,1. Trọng tâm dời 2,7 km về phía đông và 0,9 km về phía bắc, tức khoảng 2,8 km.

Không ai trong ba thôn chuyển nhà; trọng tâm dời vì có người mới đến. Trọng tâm cũng chưa chắc là chỗ đặt trường tốt: nó không làm tổng quãng đường nhỏ nhất, và có thể nằm giữa ruộng, không có đường vào. Dùng nó làm điểm bắt đầu, rồi so vài vị trí có thật bằng quãng đường đi. Đọc lại G30.

</details>

### Bài G33-E3 · Nước và hơi mát

Tính lượng nước mỗi người mỗi năm trước và sau dự án, rồi lượng nước mỗi người mỗi tháng trong mùa khô sau dự án. So với ngưỡng Falkenmark. Sau đó kiểm câu quảng cáo về nhiệt độ.

<details>
<summary>Lời giải G33-E3</summary>

Trước: 2,4 triệu / 1.000 = 2.400 m³. Sau: 2,4 triệu / 2.000 = 1.200 m³, nằm trong mức căng thẳng, từ 1.000 đến dưới 1.700. Mùa khô: 1.200 × 0,25 / 6 = 50 m³ mỗi tháng, so với khoảng 142 m³ nếu chia đều ngưỡng 1.700. Dự án cần có hồ chứa hoặc nguồn nước khác trước khi đón thêm người. Ngưỡng này gồm cả nước tưới, nên cần hỏi xã dùng nước vào việc gì.

Nhiệt độ: trạm đồi cao hơn 200 m, nên riêng độ cao đã làm mát khoảng 1,3 °C. Quy về cùng độ cao, trạm đồi là 26,5 °C, và thị trấn nóng hơn khoảng 1,9 °C, không phải 3,2 °C. Khi 1.000 người đến cùng nhà cửa và đường nhựa, một phần chênh lệch ấy cũng sẽ mất. Số đo của một đêm chưa đủ để quảng cáo. Đọc lại G29 và G32.

</details>
