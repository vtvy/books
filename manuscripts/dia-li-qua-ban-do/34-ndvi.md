Vệ tinh nhìn rừng bằng một thứ ánh sáng mà mắt ta không thấy. Lá cây khỏe hấp thụ ánh sáng đỏ để quang hợp, nhưng phản xạ mạnh ánh sáng cận hồng ngoại. So hai lượng ánh sáng ấy, ta được một con số cho biết nơi nào có nhiều lá: chỉ số thực vật NDVI. Bài này tính NDVI, đọc bản đồ của nó và xem khi nào một vùng “mất xanh” không phải là mất rừng. Số liệu trong bài là giả định. [Chỉ số thực vật NDVI, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Normalized_difference_vegetation_index)

## Một phép trừ chia cho một phép cộng

NDVI = (cận hồng ngoại − đỏ) / (cận hồng ngoại + đỏ)

Hai đại lượng là phần ánh sáng được phản xạ, từ 0 đến 1. Kết quả nằm giữa −1 và 1:

| Mặt đất | Cận hồng ngoại | Đỏ | NDVI |
| --- | --- | --- | --- |
| Rừng rậm | 0,45 | 0,05 | 0,80 |
| Đất trống | 0,25 | 0,20 | 0,11 |
| Mặt hồ | 0,02 | 0,05 | −0,43 |

Nhờ chia cho tổng, chỉ số ít bị ảnh hưởng hơn khi nắng mạnh hay yếu đều nhau ở cả hai dải ánh sáng. Theo nguồn, cây bụi và đồng cỏ thường có giá trị khoảng 0,2–0,4; rừng rậm cao hơn nhiều; đá, cát và tuyết gần 0; nước thường âm hoặc gần 0.

## Con số không biết đó là cây gì

NDVI cho biết *có bao nhiêu lá xanh*, không cho biết đó là rừng tự nhiên, đồn điền cao su hay ruộng lúa sắp trổ. Ruộng lúa có thể xanh như rừng vào tháng này và trơ gốc rạ vào tháng sau. Mây che cũng làm chỉ số tụt xuống.

Vì thế người ta so ảnh cùng mùa của nhiều năm, xem cả một chuỗi thời gian, và đi kiểm tra thực địa ở một số điểm. Bản đồ NDVI chỉ ra *nơi cần đến xem*, chưa phải là câu trả lời.

### Bài G34-E1 · Tính ba ô ảnh

Ô A: cận hồng ngoại 0,40, đỏ 0,08. Ô B: 0,30 và 0,24. Ô C: 0,03 và 0,06. Tính NDVI và đoán mặt đất. Nếu mây mỏng làm cả hai giá trị của ô A giảm đúng một nửa thì NDVI đổi thế nào?

<details>
<summary>Lời giải G34-E1</summary>

A: 0,32 / 0,48 ≈ 0,67, nhiều lá xanh. B: 0,06 / 0,54 ≈ 0,11, đất trống hoặc ít cây. C: −0,03 / 0,09 ≈ −0,33, có thể là nước. Nếu cả hai giá trị của A giảm một nửa: (0,20 − 0,04) / (0,20 + 0,04) ≈ 0,67, không đổi. Mây thật không giảm hai dải ánh sáng đều nhau như vậy, và còn tự phản xạ ánh sáng, nên ảnh có mây vẫn phải loại bỏ hoặc sửa.

</details>

### Bài G34-E2 · Mất rừng hay gặt lúa?

Hai vùng có NDVI như sau. Vùng M: tháng 5/2024 là 0,78; tháng 6/2024 là 0,22; tháng 5/2025 là 0,77. Vùng N: tháng 5/2024 là 0,80; tháng 6/2024 là 0,30; tháng 5/2025 là 0,31. Vùng nào có thể đã mất rừng? Cần làm gì trước khi báo tin?

<details>
<summary>Lời giải G34-E2</summary>

Vùng M tụt rồi trở lại đúng mức cũ sau một năm, giống ruộng lúa được gặt rồi cấy lại. Vùng N tụt và ở lại mức thấp vào cùng mùa năm sau, nên có thể đã mất rừng, hoặc đã đổi sang loại đất khác. Trước khi báo tin: xem ảnh màu thường của cùng ngày, kiểm mây, xem thêm các tháng ở giữa, và nhờ người đến tận nơi. Nếu chỉ so tháng 5 với tháng 6/2024, cả hai vùng đều bị gọi nhầm là “mất rừng”.

</details>

### Bài G34-E3 · Một ô nửa cây, nửa đất

Một ô ảnh rộng 30 m có một nửa là rừng rậm và một nửa là đất trống, với số liệu trong bảng. Tính NDVI của cả ô từ giá trị phản xạ trung bình. Nó có bằng trung bình của 0,80 và 0,11 không? Điều này nhắc ta gì khi đọc bản đồ?

<details>
<summary>Lời giải G34-E3</summary>

Trung bình cận hồng ngoại: (0,45 + 0,25) / 2 = 0,35. Trung bình đỏ: (0,05 + 0,20) / 2 = 0,125. NDVI = 0,225 / 0,475 ≈ 0,47. Trung bình của hai NDVI là khoảng 0,46: gần nhưng không bằng, vì NDVI là một tỷ số, không cộng chia đơn giản được.

Điều quan trọng hơn: giá trị 0,47 không giống rừng rậm, cũng không giống đất trống. Người đọc có thể tưởng đó là một vùng cây thưa đều nhau. Một ô ảnh lớn che mất ranh giới bên trong nó, giống như cách chia vùng ở G07.

</details>
