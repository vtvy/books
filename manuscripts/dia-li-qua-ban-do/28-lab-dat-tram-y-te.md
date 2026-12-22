Bài tổng hợp này chọn nơi đặt một trạm y tế mới cho một huyện ven biển. Huyện và số liệu là giả định. Bài dùng lại thủy triều ở G24, chỉ số không khí ở G25, cách thay khoảng cách bằng thời gian ở G26 và mạng lưới đường ở G27. Không có đáp án hoàn hảo: mỗi tiêu chí có thể chọn một nơi khác, và người làm phải nói rõ mình ưu tiên điều gì. [Các chỉ số mạng lưới, The Geography of Transport Systems (tiếng Anh)](https://transportgeography.org/contents/methods/graph-theory-measures-indices/)

## Hồ sơ của huyện

Huyện có năm xã trên đất liền, đánh số từ 1 đến 5, nối bằng năm đoạn đường: 1–2 dài 10 km, 2–3 dài 8 km, 3–4 dài 12 km, 4–1 dài 15 km, 3–5 dài 6 km. Mùa mưa, đoạn 2–3 thường bị ngập.

Quãng đường ngắn nhất giữa các xã khi đường thông:

| Từ / đến | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 10 | 18 | 15 | 24 |
| 2 | 10 | 0 | 8 | 20 | 14 |
| 3 | 18 | 8 | 0 | 12 | 6 |
| 4 | 15 | 20 | 12 | 0 | 18 |
| 5 | 24 | 14 | 6 | 18 | 0 |

Ngoài khơi có một đảo nhỏ. Tàu y tế chỉ cập bến đảo khi mực triều từ 1,5 m trở lên. Hôm khảo sát, nước ròng lúc 7:00 cao 0,5 m, nước lớn lúc 13:00 cao 2,9 m, nước ròng tiếp theo lúc 19:00 cao 0,5 m.

Ở xã 3 có hai khu đất. Khu P cạnh quốc lộ đo được PM2.5 là 60 µg/m³. Khu Q cách đường 800 m đo được 20 µg/m³. Mỗi nơi chỉ đo trong một ngày.

## Chọn theo tiêu chí nào?

Có hai cách hiểu “gần dân”. Cách thứ nhất lấy tổng quãng đường từ mọi xã nhỏ nhất, tốt cho số đông. Cách thứ hai lấy quãng đường xa nhất là nhỏ nhất, để không xã nào bị bỏ quá xa. Hai cách không phải lúc nào cũng chọn cùng một nơi. Bảng trên cũng coi mỗi xã như một điểm và có số dân như nhau, nên khi làm thật phải nhân thêm số dân.

### Bài G28-E1 · Giờ ra đảo

Dùng quy tắc phần mười hai để tìm khoảng thời gian tàu cập được bến đảo. Nếu mỗi lượt khám trên đảo cần 5 giờ thì tàu có kịp về trong cùng con nước không?

<details>
<summary>Lời giải G28-E1</summary>

Độ lớn triều là 2,4 m, một phần mười hai là 0,2 m. Mực nước: 7:00 là 0,5; 8:00 là 0,7; 9:00 là 1,1; 10:00 là 1,7; 11:00 là 2,3; 12:00 là 2,7; 13:00 là 2,9 m. Mức 1,5 m nằm giữa 9:00 và 10:00: (1,5 − 1,1) / 0,6 ≈ 0,67 giờ, nên khoảng 9:40. Nước xuống đối xứng, nên tàu còn rời bến được đến khoảng 16:20. Khoảng thời gian là 6 giờ 40 phút, đủ cho 5 giờ khám nếu tàu đến sớm.

Nên chừa lề an toàn, chẳng hạn chỉ tính từ 10:00 đến 16:00, vì quy tắc là gần đúng. Đi thật phải dùng bảng triều chính thức. Đọc lại G24.

</details>

### Bài G28-E2 · Đặt ở xã nào?

Với mỗi xã, tính tổng quãng đường từ các xã khác và quãng đường xa nhất. Chọn nơi đặt trạm. Sau đó giả sử đoạn 2–3 bị ngập: xã 3 và xã 4, nơi nào tốt hơn?

<details>
<summary>Lời giải G28-E2</summary>

Tổng và xa nhất, tính bằng km: xã 1 là 67 và 24; xã 2 là 52 và 20; xã 3 là 44 và 18; xã 4 là 65 và 20; xã 5 là 62 và 24. Xã 3 tốt nhất theo cả hai cách.

Khi mất đoạn 2–3, từ xã 3 đến xã 1 phải đi 3–4–1, dài 27 km, đến xã 2 dài 37 km. Tổng của xã 3 là 27 + 37 + 12 + 6 = 82, xa nhất 37. Từ xã 4: đến xã 1 là 15, xã 2 là 25, xã 3 là 12, xã 5 là 18, tổng 70, xa nhất 25. Vậy trong mùa ngập, xã 4 tốt hơn theo cả hai cách.

Có thể đặt trạm ở xã 3 rồi nâng cao đoạn 2–3, hoặc đặt trạm ở xã 3 và mở điểm trực mùa mưa ở xã 1 hoặc xã 2. Quyết định phụ thuộc số ngày ngập trong năm và chi phí. Đọc lại G27.

</details>

### Bài G28-E3 · Khu đất nào?

Dùng bảng của EPA ở G25 để tính AQI của hai khu đất. Một bạn viết: “AQI ở P gấp hơn hai lần ở Q nên bụi gấp hơn hai lần. Chọn Q.” Kiểm câu này và nêu điều còn thiếu trước khi quyết định.

<details>
<summary>Lời giải G28-E3</summary>

P: 151 + 49 × (60 − 55,5) / 69,9 ≈ 154, không tốt cho sức khỏe. Q: 51 + 49 × (20 − 9,1) / 26,3 ≈ 71, trung bình. AQI gấp khoảng 2,2 lần nhưng nồng độ bụi gấp 60 / 20 = 3 lần. Thang AQI không đều, nên số lần phải tính bằng nồng độ.

Chọn Q có thể đúng, nhưng lý do chưa đủ. Mỗi nơi mới đo một ngày, nên gió và lượng xe hôm đó có thể khác thường. Khu Q xa đường hơn 800 m: xe cứu thương mất thêm bao lâu, đường vào có ngập không? Đề xuất: đo thêm nhiều ngày ở cả hai mùa, và so thời gian vào trạm của hai khu. Đọc lại G25 và G26.

</details>
