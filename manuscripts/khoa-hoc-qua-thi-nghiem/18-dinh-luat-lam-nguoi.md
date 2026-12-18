Một cốc cà phê nóng để trên bàn nguội dần, nhanh lúc đầu rồi chậm dần. Định luật làm nguội Newton mô tả gần đúng hiện tượng này: tốc độ nguội tỷ lệ với hiệu nhiệt độ giữa vật và môi trường. Bài này dùng hai số đo để tìm hệ số làm nguội, dự đoán nhiệt độ về sau và kiểm dự đoán. Cẩn thận khi làm với nước nóng. [Định luật làm nguội Newton, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Newton%27s_law_of_cooling)

## Từ hai số đo đến hệ số

Theo mô hình, T(t) = T_phòng + (T₀ − T_phòng) × e^(−k t). Phòng 25 °C, cà phê lúc đầu 90 °C, hiệu nhiệt độ là 65 °C. Sau 10 phút đo được 70 °C, hiệu nhiệt độ còn 45 °C. Từ 45 = 65 × e^(−10k), suy ra k = ln(65/45) / 10 ≈ 0,0368 mỗi phút.

## Dự đoán và kiểm

Sau 20 phút, mô hình dự đoán T = 25 + 65 × e^(−0,0368 × 20) ≈ 56 °C. Thời gian để cà phê còn 50 °C, tức hiệu nhiệt độ 25 °C, là ln(65/25) / 0,0368 ≈ 26 phút. Đo lại ở phút 20 và phút 26 để kiểm. Mô hình chỉ gần đúng: nắp cốc, gió, khuấy hay bay hơi đều làm tốc độ nguội khác.

### Bài S18-E1 · Sau nửa giờ

Theo mô hình, sau 30 phút cà phê còn khoảng bao nhiêu độ?

<details>
<summary>Lời giải S18-E1</summary>

T = 25 + 65 × e^(−0,0368 × 30) ≈ 25 + 21,6 ≈ 46,6 °C. Mỗi 10 phút, hiệu nhiệt độ còn lại khoảng 45/65 ≈ 69% so với trước.

</details>

### Bài S18-E2 · Nguội không bao giờ hết

Theo mô hình, cà phê có bao giờ nguội đúng bằng 25 °C không?

<details>
<summary>Lời giải S18-E2</summary>

Về toán học, hiệu nhiệt độ giảm dần nhưng không bao giờ bằng 0. Trên thực tế, sau một thời gian, hiệu nhiệt độ nhỏ hơn độ chính xác của nhiệt kế, nên ta coi như cà phê đã bằng nhiệt độ phòng.

</details>

### Bài S18-E3 · Số đo lệch mô hình

Ở phút 20, nhiệt kế chỉ 60 °C thay vì 56 °C. Nêu hai nguyên nhân.

<details>
<summary>Lời giải S18-E3</summary>

Có thể cốc được đậy nắp hay chuyển ra chỗ ít gió sau phút 10, làm nguội chậm hơn. Nhiệt kế có thể đặt ở vị trí khác trong cốc, nơi chất lỏng ấm hơn. Ghi rõ điều kiện đo và giữ chúng không đổi trong suốt thí nghiệm.

</details>
