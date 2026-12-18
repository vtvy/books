Mỗi điểm trên Trái Đất được xác định bằng vĩ độ và kinh độ. Trung tâm Hà Nội ở khoảng 21,03° Bắc, 105,85° Đông. Trung tâm Thành phố Hồ Chí Minh ở khoảng 10,82° Bắc, 106,63° Đông. Bài này đọc tọa độ, tính khoảng cách theo đường tròn lớn trên mặt cầu và so với quãng đường di chuyển thật. [Công thức haversine, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Haversine_formula)

## Một độ dài bao nhiêu

Coi Trái Đất là mặt cầu bán kính trung bình khoảng 6.371 km. Một độ vĩ ứng với khoảng 2π × 6.371 / 360 ≈ 111,2 km theo hướng bắc–nam. Hai thành phố lệch nhau khoảng 10,2 độ vĩ, nên chỉ riêng phần bắc–nam đã khoảng 1.135 km. Một độ kinh ngắn dần khi đi về phía cực, vì các đường kinh tuyến hội tụ. Ở vĩ độ φ, một độ kinh dài khoảng 111,2 × cos φ km.

## Công thức haversine

Khoảng cách ngắn nhất giữa hai điểm trên mặt cầu đi theo đường tròn lớn. Công thức haversine cho khoảng cách ấy từ tọa độ hai điểm. Với tọa độ trên, khoảng cách Hà Nội–Thành phố Hồ Chí Minh vào khoảng 1.138 km. Quãng đường đi bộ hay đi ô tô dài hơn nhiều vì đường bộ đi theo địa hình và các đô thị. Khi báo một khoảng cách, ghi rõ đó là đường chim bay hay quãng đường di chuyển.

### Bài G02-E1 · Phần đông–tây

Hai thành phố lệch nhau khoảng 0,78 độ kinh. Ở vĩ độ trung bình khoảng 16°, phần đông–tây dài bao nhiêu kilômét?

<details>
<summary>Lời giải G02-E1</summary>

111,2 × cos 16° ≈ 106,9 km cho một độ. Nhân 0,78 được khoảng 83 km. Phần này nhỏ so với phần bắc–nam, nên đường chim bay chỉ dài hơn khoảng cách bắc–nam vài kilômét.

</details>

### Bài G02-E2 · Kiểm nhanh

Dùng định lý Pitago trên mặt phẳng với hai phần bắc–nam và đông–tây. Kết quả gần công thức haversine không? Khi nào cách này sai nhiều?

<details>
<summary>Lời giải G02-E2</summary>

√(1.135² + 83²) ≈ 1.138 km, rất gần kết quả haversine. Cách xấp xỉ phẳng sai nhiều khi khoảng cách lớn, như giữa hai châu lục, hoặc khi gần cực.

</details>

### Bài G02-E3 · Tọa độ ghi sai

Một tài liệu ghi Hà Nội ở 105,85° Bắc, 21,03° Đông. Lỗi gì đã xảy ra?

<details>
<summary>Lời giải G02-E3</summary>

Vĩ độ và kinh độ bị đổi chỗ. Vĩ độ chỉ nằm từ 0° đến 90°, nên 105,85° không thể là vĩ độ. Khi nhập tọa độ vào bản đồ số, kiểm thứ tự mà công cụ yêu cầu, vì có công cụ nhận kinh độ trước.

</details>
