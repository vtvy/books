Một mạch đèn LED đơn giản gồm pin, điện trở và đèn. Điện trở giới hạn dòng điện để đèn không hỏng. Định luật Ohm cho quan hệ giữa hiệu điện thế U, cường độ dòng điện I và điện trở R: U = I × R. Bài này tính dòng điện, chọn điện trở và tính công suất tỏa nhiệt. Chỉ thực hành với pin nhỏ dưới 9 V. Không thử với điện lưới trong nhà. [Định luật Ohm, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Ohm%27s_law)

## Tính dòng điện

Một bộ pin 4,5 V nối với điện trở 220 Ω, chưa có đèn. Dòng điện là I = U / R = 4,5 / 220 ≈ 0,0205 A, tức khoảng 20,5 mA. Nếu thêm một đèn LED cần khoảng 2,0 V để sáng, hiệu điện thế còn lại trên điện trở là 4,5 − 2,0 = 2,5 V. Dòng điện qua mạch khi ấy là 2,5 / 220 ≈ 11,4 mA. Đèn LED cần được nối đúng chiều mới sáng.

## Công suất tỏa nhiệt

Điện trở biến điện năng thành nhiệt. Công suất là P = U × I. Với 2,5 V và 11,4 mA, P ≈ 0,0285 W, khoảng 28 mW. Điện trở loại thường chịu được 0,25 W nên dư sức. Nếu thay bằng điện trở 22 Ω, dòng điện tăng mười lần lên khoảng 114 mA, vượt mức nhiều đèn LED nhỏ chịu được, và đèn có thể hỏng.

### Bài S14-E1 · Chọn điện trở

Muốn dòng qua đèn LED khoảng 15 mA với pin 4,5 V và đèn cần 2,0 V, cần điện trở bao nhiêu ôm?

<details>
<summary>Lời giải S14-E1</summary>

Hiệu điện thế trên điện trở là 2,5 V. R = 2,5 / 0,015 ≈ 167 Ω. Điện trở bán sẵn có các giá trị chuẩn, nên chọn giá trị gần nhất lớn hơn, như 180 Ω, để dòng không vượt mức mong muốn.

</details>

### Bài S14-E2 · Kiểm công suất

Với điện trở 180 Ω trong bài E1, công suất tỏa nhiệt trên điện trở là bao nhiêu?

<details>
<summary>Lời giải S14-E2</summary>

I = 2,5 / 180 ≈ 13,9 mA. P = 2,5 × 0,0139 ≈ 0,035 W, khoảng 35 mW, nhỏ hơn nhiều so với 0,25 W.

</details>

### Bài S14-E3 · Đèn không sáng

Mạch đúng như tính toán nhưng đèn không sáng. Nêu ba nguyên nhân cần kiểm.

<details>
<summary>Lời giải S14-E3</summary>

Đèn LED nối ngược chiều. Pin đã yếu, hiệu điện thế thấp hơn 2,0 V cần cho đèn. Có mối nối lỏng làm hở mạch. Kiểm lần lượt từng nguyên nhân, và dùng đồng hồ đo nếu có.

</details>
