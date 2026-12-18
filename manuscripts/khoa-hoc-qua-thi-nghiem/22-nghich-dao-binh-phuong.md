Đứng xa đèn gấp đôi, trang sách không tối đi một nửa mà còn khoảng một phần tư. Đó là định luật nghịch đảo bình phương: độ rọi từ một nguồn sáng điểm tỷ lệ nghịch với bình phương khoảng cách. Bài này đo độ rọi của một bóng đèn LED nhỏ bằng ứng dụng đo ánh sáng trên điện thoại, kiểm định luật và tìm các lý do số đo lệch. Không nhìn thẳng vào bóng đèn ở gần. [Định luật nghịch đảo bình phương, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Inverse-square_law)

## Đo trong phòng tối

Đặt bóng đèn ở đầu một thước dây trên bàn, trong phòng đã tắt mọi đèn khác. Điện thoại nằm ngửa, cảm biến ánh sáng ở cạnh trên màn hình hướng về bóng đèn. Trước hết, tắt bóng đèn và đọc độ rọi nền: 4 lx. Bật đèn và đo ở bốn khoảng cách từ bóng đến cảm biến: 0,25 m đọc 1.924 lx, 0,50 m đọc 494 lx, 1,00 m đọc 129 lx, 1,50 m đọc 62 lx. Trừ nền, độ rọi do bóng đèn là 1.920, 490, 125 và 58 lx.

Theo định luật, E = I / d², nên tích E × d² phải không đổi. Bốn tích là 1.920 × 0,25² = 120, rồi 122,5, 125 và 130,5 lx·m². Các tích gần nhau nhưng tăng dần theo khoảng cách. Một lý do là ánh sáng phản xạ từ tường và trần cộng thêm vào số đo. Phần này gần như không đổi theo khoảng cách, nên chiếm tỷ lệ lớn hơn khi đèn ở xa.

## Khi nào một bóng đèn là nguồn điểm

Định luật chỉ đúng chính xác với nguồn điểm. Theo một quy tắc thực hành, khi kích thước nguồn sáng nhỏ hơn một phần năm khoảng cách tới chỗ đo, sai số do coi nguồn là điểm dưới 1%. Chip LED trong bóng đèn rộng khoảng 2 cm, nên mọi khoảng cách từ 10 cm trở lên đều đủ xa. Với một tấm đèn rộng 60 cm, phải đo từ 3 m trở lên. Ứng dụng điện thoại cũng không được hiệu chuẩn chính xác. Vì vậy bài này so tỷ lệ giữa các số đo, không coi từng số lux là giá trị đúng.

### Bài S22-E1 · Dự đoán ở 2 m

Dùng tích E × d² ở 1,00 m, dự đoán số điện thoại hiển thị khi đặt cách bóng đèn 2,00 m.

<details>
<summary>Lời giải S22-E1</summary>

I ≈ 125 lx·m². Ở 2,00 m, độ rọi do đèn là 125 / 2,00² ≈ 31 lx. Điện thoại còn đọc cả nền 4 lx, nên hiển thị khoảng 35 lx. Theo xu hướng tăng của các tích, số đo thật có thể cao hơn một chút do phản xạ.

</details>

### Bài S22-E2 · Số mũ từ hai điểm

Nếu E tỷ lệ với 1 / dᵖ, tính p từ hai số đo ở 0,25 m và 1,00 m sau khi trừ nền. Tính lại p khi quên trừ nền.

<details>
<summary>Lời giải S22-E2</summary>

p = ln(E₁ / E₂) / ln(d₂ / d₁). Sau khi trừ nền: p = ln(1.920 / 125) / ln 4 ≈ 2,732 / 1,386 ≈ 1,97, rất gần 2. Không trừ nền: p = ln(1.924 / 129) / ln 4 ≈ 1,95. Nền làm số đo ở xa lớn lên, nên số mũ nhỏ đi. Nền càng sáng, ảnh hưởng càng lớn.

</details>

### Bài S22-E3 · Cảm biến nằm sâu trong máy

Cảm biến nằm sâu hơn mép máy khoảng 1 cm, nhưng nhóm đo khoảng cách tới mép. Tính lại tích E × d² ở 0,25 m và 1,00 m với khoảng cách đã sửa. Lỗi này ảnh hưởng mạnh ở đâu?

<details>
<summary>Lời giải S22-E3</summary>

Khoảng cách thật là 0,26 m và 1,01 m. Tích mới là 1.920 × 0,26² ≈ 129,8 và 125 × 1,01² ≈ 127,5 lx·m². Hai tích gần nhau hơn trước, chênh khoảng 2 thay vì 5. Cùng 1 cm là 4% của 0,25 m nhưng chỉ 1% của 1,00 m, và sai số bình phương lên, nên lỗi lệch khoảng cách ảnh hưởng mạnh nhất ở gần đèn.

</details>
