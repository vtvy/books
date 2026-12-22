Một trận mưa rơi trên lưu vực rộng 100 km², nhưng chỉ có ba trạm đo. Lấy trung bình ba con số thì dễ, nhưng ba trạm không đại diện cho ba vùng rộng bằng nhau. Năm 1911, nhà khí tượng Mỹ Alfred Thiessen đề xuất một cách chia: mỗi điểm trên bản đồ dùng số liệu của trạm gần nó nhất. Bài này vẽ các đa giác ấy và xem chúng hỏng ở đâu. Lưu vực và số liệu là giả định. [Sơ đồ Voronoi, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Voronoi_diagram)

## Vẽ ranh giới

Nối hai trạm cạnh nhau bằng một đoạn thẳng. Vẽ đường trung trực của đoạn ấy: mọi điểm trên đường này cách đều hai trạm. Các đường trung trực cắt nhau và chia bản đồ thành các đa giác, mỗi đa giác có một trạm. Đo diện tích từng đa giác nằm trong lưu vực, chẳng hạn bằng lưới chấm ở G40.

## Trung bình có trọng số

| Trạm | Mưa (mm) | Diện tích đa giác (km²) |
| --- | --- | --- |
| A, trên núi | 120 | 10 |
| B, ở chân núi | 60 | 30 |
| C, dưới đồng bằng | 30 | 60 |

Mưa trung bình = (120 × 10 + 60 × 30 + 30 × 60) / 100 = 4.800 / 100 = 48 mm.

Trung bình cộng đơn giản là (120 + 60 + 30) / 3 = 70 mm. Nó cao hơn nhiều vì cho trạm A, chỉ đại diện 10 km², sức nặng bằng trạm C.

### Bài G42-E1 · Bao nhiêu nước?

1 mm mưa trên 1 km² là 1.000 m³. Tính lượng nước rơi xuống lưu vực theo mỗi cách tính trung bình. Chênh lệch là bao nhiêu? Nếu số này dùng để vận hành hồ chứa, sai theo hướng nào nguy hiểm hơn?

<details>
<summary>Lời giải G42-E1</summary>

48 × 100 × 1.000 = 4,8 triệu m³. 70 × 100 × 1.000 = 7,0 triệu m³. Chênh 2,2 triệu m³, tức cao hơn khoảng 46%.

Đánh giá quá cao có thể khiến người ta xả nước không cần thiết, gây lũ ở hạ lưu và thiếu nước về sau. Đánh giá quá thấp có thể khiến hồ không kịp chừa chỗ cho lũ. Cả hai đều có hại; vì thế nên báo cáo kèm khoảng sai số. Không phải toàn bộ nước mưa đều chảy vào hồ: một phần ngấm và bốc hơi, như ở G08.

</details>

### Bài G42-E2 · Thung lũng một chiều

Một thung lũng hẹp dài 12 km, bề rộng đều. Trạm A ở km 0 (120 mm), B ở km 4 (60 mm), C ở km 10 (30 mm). Tìm ranh giới các vùng và mưa trung bình.

<details>
<summary>Lời giải G42-E2</summary>

Giữa A và B: km 2. Giữa B và C: km 7. A phụ trách 2 km, B 5 km, C 5 km. Trung bình = (120 × 2 + 60 × 5 + 30 × 5) / 12 = 690 / 12 = 57,5 mm. Vì bề rộng đều, chiều dài thay được cho diện tích.

</details>

### Bài G42-E3 · Trạm B hỏng

Trong thung lũng ở E2, trạm B mất số liệu. Tính lại chỉ với A và C. Kết quả đổi bao nhiêu? Vì sao phương pháp này yếu ở vùng núi, và có thể làm gì?

<details>
<summary>Lời giải G42-E3</summary>

Ranh giới A–C ở km 5. Trung bình = (120 × 5 + 30 × 7) / 12 = 810 / 12 = 67,5 mm, cao hơn 10 mm, khoảng 17%, dù trận mưa không đổi. Khi so các năm, phải xem mạng trạm có đổi không; nếu có, sự “tăng” có thể chỉ do trạm.

Ở vùng núi, mưa đổi theo độ cao và hướng sườn, còn phương pháp chỉ biết khoảng cách. Mưa cũng nhảy đột ngột ở ranh giới đa giác, điều không có ngoài thực địa. Có thể thêm trạm ở độ cao khác nhau, dùng radar mưa, hoặc tính theo quan hệ giữa mưa và độ cao. Khi không có gì khác, đa giác Thiessen vẫn tốt hơn trung bình cộng khi các trạm phân bố không đều.

</details>
