Một chiếc phao đo sóng đứt dây neo và trôi mất. Trạm nghiên cứu trên đảo A có một chiếc tàu cũ, một đồng hồ giữ giờ Greenwich và danh sách những thứ dân các đảo nhặt được. Bài tổng hợp này dùng lại hải lưu và dữ liệu nhặt được ở G59, bài toán bảy cây cầu ở G60 và đồng hồ kinh độ ở G61. Quần đảo và mọi con số đều là giả định. [Kinh độ, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Longitude) · [Đường đi Euler, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Eulerian_path)

## Hồ sơ của trạm

*Vị trí tàu.* Thiết bị định vị hỏng. Lúc trưa địa phương, đồng hồ giờ Greenwich trên tàu chỉ 7 giờ 00. Vĩ độ đo được là 20° Nam. Đồng hồ có thể sai tới 1 phút.

*Các tuyến giữa bốn đảo (km):*

| AB | BC | CD | DA | AC | BD |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 6 | 5 | 7 | 4 | 8 | 9 |

*Thẻ trôi.* Để biết dòng chảy, trạm đã thả 1.200 tấm thẻ gỗ tại một điểm cách bãi Bắc 90 km. Tấm đầu tiên dạt vào bãi Bắc sau 10 ngày. Kết quả đến nay:

| Bãi | Số thẻ tìm thấy | Công tìm (người × giờ) |
| --- | ---: | ---: |
| Bắc | 30 | 20 |
| Nam | 12 | 4 |

### Bài G62-E1 · Tàu đang ở đâu?

Tính kinh độ của tàu, bỏ qua phương trình thời gian. Sai 1 phút đồng hồ thành bao nhiêu km ở vĩ độ này? Lấy 1° ≈ 111 km ở xích đạo. Bỏ qua phương trình thời gian có phải chuyện nhỏ không?

<details>
<summary>Lời giải G62-E1</summary>

Trưa địa phương đến sớm hơn trưa Greenwich 5 giờ, nên tàu ở phía đông: 5 × 15 = 75° Đông.

Sai 1 phút là 0,25°. Ở 20° Nam, một độ kinh dài 111 × cos 20° ≈ 104,3 km, nên sai khoảng 26 km về mỗi phía. Vùng phải tìm theo chiều đông–tây rộng tới 52 km.

Bỏ qua phương trình thời gian không phải chuyện nhỏ. Tùy ngày trong năm, Mặt Trời thật có thể sớm hay muộn hơn Mặt Trời trung bình đến khoảng 16 phút, tức 4° kinh độ, hơn 400 km ở đây. Bài tập được phép bỏ qua, người đi biển thì không: phải tra bảng theo ngày. Đọc lại G61.

</details>

### Bài G62-E2 · Tuần tra sáu tuyến

Tàu muốn đi dọc mỗi tuyến ít nhất một lần để tìm phao. Có thể đi mỗi tuyến đúng một lần không? Nếu xuất phát và kết thúc ở A thì quãng đường ngắn nhất là bao nhiêu? Nếu được bỏ một tuyến, xuất phát ở A và kết thúc ở C, nên bỏ tuyến nào?

<details>
<summary>Lời giải G62-E2</summary>

Mỗi đảo có ba tuyến. Cả bốn đảo đều lẻ, mà nhiều nhất chỉ hai đảo được lẻ. Không đi được.

Sáu tuyến dài tổng cộng 39 km. Muốn về A, mọi đảo phải chẵn, nên phải đi lại một số tuyến nối bốn đảo thành hai cặp:

| Ghép cặp | Đi lại thêm |
| --- | ---: |
| AB và CD | 6 + 7 = 13 km |
| AC và BD | 8 + 9 = 17 km |
| DA và BC | 4 + 5 = 9 km |

Chọn DA và BC: 39 + 9 = 48 km. Một lộ trình: A–B–C–B–D–C–A–D–A. Ở đây không có đường vòng nào ngắn hơn tuyến thẳng, nên không cần xét thêm.

Để đi từ A đến C, chỉ A và C được lẻ, vậy phải bỏ BD, nối hai đảo còn lại. Còn 30 km, ví dụ A–B–C–D–A–C. May là BD cũng là tuyến dài nhất; nếu phao có khả năng nằm đúng ở đó thì đây lại là lựa chọn tồi. Phép đếm cho biết đi được hay không, chưa cho biết nên tìm ở đâu. Đọc lại G60.

</details>

### Bài G62-E3 · Bãi nào nhiều thẻ hơn?

Tính tốc độ trung bình của tấm thẻ đầu tiên theo m/s. Tính tỉ lệ thẻ đã tìm được. Trưởng trạm viết: “Dòng chảy đưa đồ về bãi Bắc nhiều hơn, nên tìm phao ở đó.” Số liệu có ủng hộ không? Viết một đề nghị trong ba câu.

<details>
<summary>Lời giải G62-E3</summary>

90 km / 10 ngày = 9 km mỗi ngày ≈ 0,10 m/s. Đây là mức thấp nhất hợp lý cho tấm thẻ ấy: nó có thể đi vòng, và có thể đã nằm trên bãi trước khi có người thấy.

Đã tìm được 42 / 1.200 = 3,5%. Hơn 96% còn lại chưa ai biết ở đâu.

Bãi Bắc: 30 / 20 = 1,5 thẻ mỗi giờ công. Bãi Nam: 12 / 4 = 3 thẻ mỗi giờ công. Bãi Bắc có nhiều thẻ hơn vì có nhiều người tìm hơn. Xét theo công tìm, bãi Nam được gấp đôi. Nhưng bốn giờ công là ít, và thẻ dễ thấy thường được nhặt trước, nên kết luận ngược lại cũng chưa chắc.

Đề nghị: “Trong tuần này, cho mỗi bãi cùng số người và cùng số giờ, ghi cả những lần không thấy gì. Tàu đi tuần các tuyến trong lúc chờ. Nhớ rằng phao nhô cao và hứng gió nhiều hơn thẻ gỗ, nên nó có thể trôi theo hướng khác.” Đọc lại G59.

</details>
