Cắm một miếng kẽm và một miếng đồng vào quả chanh, nối vào đồng hồ đo, và kim báo gần 0,9 vôn. Vậy hai quả chanh có thắp được bóng đèn pin không? Không. Bài này tìm hiểu vì sao có đủ vôn mà vẫn không sáng, và điện thật ra đến từ đâu. Số đo là giả định, cùng cỡ với số liệu trong nguồn. [Pin chanh, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Lemon_battery)

## Ba phần của một viên pin

*Kẽm*, chẳng hạn đinh mạ kẽm: tan dần và nhường electron. *Đồng*: nơi electron đến qua dây dẫn. *Nước chanh*: chất điện li, cho các ion di chuyển giữa hai miếng kim loại.

Hai miếng không được chạm nhau trong quả chanh. Sau khi làm, bỏ quả chanh đi: nó đã chứa kẽm hòa tan, không ăn được.

## Vôn không phải là tất cả

Chanh cản dòng điện nhiều. Người ta coi pin như một nguồn lý tưởng mắc nối tiếp với một *điện trở trong*. Khi không nối gì, đồng hồ thấy đủ điện áp. Khi nối thiết bị, một phần điện áp mất ngay trong quả chanh.

Đo được: để hở, 0,90 V. Nối với điện trở 1.000 Ω, còn 0,50 V.

### Bài S47-E1 · Điện trở trong

Tính dòng điện qua điện trở 1.000 Ω và điện trở trong của quả chanh. Dòng lớn nhất nó có thể cho là bao nhiêu? Vì sao bóng đèn pin cần 200 mA không sáng?

<details>
<summary>Lời giải S47-E1</summary>

I = 0,50 / 1.000 = 0,00050 A = 0,50 mA. Phần điện áp mất bên trong: 0,90 − 0,50 = 0,40 V, nên điện trở trong là 0,40 / 0,00050 = 800 Ω.

Dòng lớn nhất, khi nối tắt: 0,90 / 800 ≈ 1,1 mA. Bóng đèn cần gấp gần 180 lần. Thêm vài quả chanh nối tiếp không giúp được: điện áp tăng nhưng điện trở trong cũng tăng cùng lúc.

</details>

### Bài S47-E2 · Ba quả chanh và một đèn LED

Một đèn LED đỏ cần khoảng 1,8 V. Nối tiếp ba quả chanh như trên. Ước lượng dòng qua đèn. Muốn sáng hơn thì nên làm gì: thêm quả chanh hay dùng miếng kim loại lớn hơn?

<details>
<summary>Lời giải S47-E2</summary>

Ba quả: 2,70 V và 2.400 Ω. Đèn giữ khoảng 1,8 V, còn 0,9 V trên điện trở trong: I ≈ 0,9 / 2.400 ≈ 0,38 mA. Đèn sáng mờ, phải nhìn trong chỗ tối. Lắp ngược chiều thì đèn không sáng.

Miếng kim loại lớn hơn, đặt gần nhau hơn, làm điện trở trong giảm và dòng tăng. Mắc thêm một nhóm ba quả song song cũng làm dòng tăng. Hai quả nối tiếp chỉ đúng 1,8 V khi để hở, nên hầu như không có dòng.

</details>

### Bài S47-E3 · Điện đến từ chanh?

Một bạn nói: “Quả chanh chứa điện.” Nêu hai phép thử. Sau đó tính lượng kẽm tan nếu dòng 0,50 mA chạy một giờ (mỗi culông cần khoảng 0,34 mg kẽm).

<details>
<summary>Lời giải S47-E3</summary>

Thử một: cắm *hai miếng đồng* vào chanh. Đồng hồ chỉ gần 0. Quả chanh vẫn thế mà không có điện. Thử hai: thay chanh bằng giấy thấm nước muối, giữ kẽm và đồng. Vẫn có điện áp. Vậy cần hai kim loại khác nhau và một chất điện li, không cần riêng quả chanh.

Điện lượng: 0,00050 × 3.600 = 1,8 C. Kẽm: 1,8 × 0,34 ≈ 0,6 mg. Năng lượng đến từ phản ứng của kẽm. Cân ở trường không đo được 0,6 mg, nên phải để rất lâu mới thấy. Kẽm còn tự tan trong axit mà không sinh dòng điện, nên lượng mất thật có thể lớn hơn.

</details>
