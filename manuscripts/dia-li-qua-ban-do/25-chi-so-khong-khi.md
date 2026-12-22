Ứng dụng thời tiết báo chỉ số không khí hôm nay là 124 và tô màu cam. Con số ấy không phải nồng độ bụi. Đó là chỉ số AQI, được đổi từ nồng độ sang một thang chung để dễ cảnh báo. Bài này đổi nồng độ bụi mịn PM2.5 sang AQI, xem vì sao AQI gấp đôi không có nghĩa là bụi gấp đôi và đọc bản đồ các trạm đo. Số liệu trạm trong bài là giả lập. [Chỉ số chất lượng không khí, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Air_quality_index)

## Từ nồng độ đến chỉ số

PM2.5 là các hạt bụi có đường kính từ 2,5 micrômét trở xuống. Nồng độ tính bằng microgam trên mét khối (µg/m³), lấy trung bình 24 giờ. Bảng ngưỡng của Cơ quan Bảo vệ Môi trường Mỹ (EPA), phần dùng trong bài:

| PM2.5 (µg/m³) | AQI | Mức |
| --- | --- | --- |
| 0,0–9,0 | 0–50 | Tốt |
| 9,1–35,4 | 51–100 | Trung bình |
| 35,5–55,4 | 101–150 | Không tốt cho nhóm nhạy cảm |
| 55,5–125,4 | 151–200 | Không tốt cho sức khỏe |

Trong mỗi dòng, AQI tăng đều theo nồng độ. Với 45,0 µg/m³, thuộc dòng thứ ba: AQI = 101 + (150 − 101) × (45,0 − 35,5) / (55,4 − 35,5) ≈ 124.

Mỗi nước có thể đặt ngưỡng riêng. Trong bảng VN_AQI của Việt Nam, PM2.5 ở 25, 50 và 80 µg/m³ ứng với chỉ số 50, 100 và 150. Với cùng 45,0 µg/m³, phép nội suy ấy cho 50 + 50 × (45 − 25) / 25 = 90, trong khi bảng của Mỹ cho 124. [Quyết định 1459/QĐ-TCMT về tính VN_AQI](https://cem.gov.vn/storage/news_file_attach/QD%201459%20TCMT%20ngay%2012.11.2019%20AQI.pdf) EPA cũng từng thay đổi ngưỡng. Khi so hai con số AQI, kiểm trước xem chúng có dùng cùng một bảng không.

## Thang không đều và bản đồ trạm đo

AQI 50 ứng với 9,0 µg/m³, còn AQI 100 ứng với 35,4 µg/m³. Chỉ số gấp đôi nhưng nồng độ gấp gần 4 lần. Vì thế AQI hợp để cảnh báo sức khỏe, còn muốn nói bụi tăng mấy lần thì phải dùng nồng độ.

Bản đồ không khí thường tô màu cả thành phố từ vài trạm đo. Phần giữa các trạm là nội suy, không phải số đo. Một trạm đặt cạnh đường lớn cho biết không khí ở gần đường ấy, chưa chắc đúng cho công viên cách đó 2 km. Trước khi tin màu ở khu mình ở, tìm trạm gần nhất, xem nó đặt ở đâu và đo lúc nào.

### Bài G25-E1 · Hai trạm

Trạm A đo được 20,0 µg/m³, trạm B đo được 90,0 µg/m³, đều là trung bình 24 giờ. Tính AQI từng trạm theo bảng trên và nêu mức.

<details>
<summary>Lời giải G25-E1</summary>

Trạm A thuộc dòng thứ hai: 51 + 49 × (20,0 − 9,1) / 26,3 ≈ 71, mức trung bình. Trạm B thuộc dòng thứ tư: 151 + 49 × (90,0 − 55,5) / 69,9 ≈ 175, không tốt cho sức khỏe. Nồng độ ở B gấp 4,5 lần ở A, còn AQI chỉ gấp khoảng 2,5 lần.

</details>

### Bài G25-E2 · “Ô nhiễm gấp đôi”

Báo viết: “AQI tăng từ 50 lên 100, không khí ô nhiễm gấp đôi hôm qua.” Sửa câu này.

<details>
<summary>Lời giải G25-E2</summary>

“AQI tăng từ 50 lên 100, tương ứng nồng độ PM2.5 tăng từ khoảng 9 lên khoảng 35 µg/m³, tức gần gấp bốn lần.” Câu gốc áp phép nhân lên một thang không đều. Với AQI, chỉ nên nói về mức và lời khuyên đi kèm. Muốn nói số lần, hãy dùng nồng độ.

</details>

### Bài G25-E3 · Trung bình cái gì trước?

Trong một ngày, 12 giờ đầu nồng độ là 10 µg/m³ và 12 giờ sau là 60 µg/m³. Tính AQI theo hai cách: lấy trung bình nồng độ rồi đổi, và đổi từng nửa ngày rồi lấy trung bình AQI. Cách nào đúng với định nghĩa?

<details>
<summary>Lời giải G25-E3</summary>

Cách một: trung bình (10 + 60) / 2 = 35 µg/m³, AQI = 51 + 49 × (35,0 − 9,1) / 26,3 ≈ 99, mức trung bình. Cách hai: 10 µg/m³ cho khoảng 53, 60 µg/m³ cho khoảng 154, trung bình khoảng 103, đã sang mức tiếp theo. Bảng định nghĩa theo nồng độ trung bình 24 giờ, nên cách một đúng. Hai cách khác nhau vì thang không đều. Nhưng con số 99 cũng che mất 12 giờ sau rất bụi. Người cần tránh bụi nên xem thêm số liệu theo giờ.

</details>
