Có một “hòn đảo” xuất hiện trong rất nhiều bộ dữ liệu bản đồ: ảnh chụp ở Hà Nội, quán ăn ở Paris, đường chạy bộ ở Brazil đều nằm trên đó. Nó ở vĩ độ 0, kinh độ 0, giữa vịnh Guinea, nơi biển sâu gần 5 km. Không có đảo nào cả. Đảo Null là nơi những tọa độ bị mất trôi dạt về. Bài này dùng nó để học cách tìm lỗi trong dữ liệu bản đồ. Danh sách trong bài tập là giả định. [Đảo Null, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Null_Island)

## Một trò đùa có ích

“Null” trong tin học nghĩa là *không có dữ liệu*. Nhưng nhiều phần mềm đổi ô trống thành số 0. Thế là “không biết ở đâu” biến thành “ở 0°, 0°”, một nơi có thật. Khoảng năm 2010, bộ dữ liệu Natural Earth thêm vào điểm ấy một hòn đảo rộng một mét vuông để giúp người làm bản đồ nhận ra lỗi.

Ở đó từng có một thứ thật: một phao thời tiết tên là Soul, cao 3,8 m, được dời đi năm 2021.

## Lỗi để lại dấu vết

Mỗi kiểu lỗi đẩy điểm đến một chỗ riêng. Hà Nội ở khoảng 21,0° bắc, 105,8° đông.

| Lỗi | Tọa độ ghi | Điểm rơi vào đâu |
| --- | --- | --- |
| Ô trống thành số 0 | 0; 0 | đảo Null |
| Quên kinh độ | 21,0; 0 | sa mạc Sahara |
| Sai dấu kinh độ | 21,0; −105,8 | gần bờ biển phía tây Mexico |
| Đổi chỗ hai số | 105,8; 21,0 | không ở đâu cả |

### Bài G55-E1 · Vì sao đổi chỗ lại dễ thấy?

Vì sao tọa độ (105,8; 21,0) chắc chắn sai? Nếu đổi chỗ tọa độ của Paris, (48,9; 2,4), máy có báo lỗi không? Rút ra quy tắc.

<details>
<summary>Lời giải G55-E1</summary>

Vĩ độ chỉ từ −90 đến 90, nên 105,8 là không thể. Với Paris, đổi thành (2,4; 48,9): cả hai số đều hợp lệ, và điểm rơi xuống Ấn Độ Dương ngoài khơi Somalia. Máy không báo gì.

Quy tắc: kiểm “số có hợp lệ không” chỉ bắt được một phần lỗi. Phải kiểm thêm “số có hợp lí không”: quán ăn có nằm trên đất liền, trong đúng nước không? Ở Việt Nam, vĩ độ khoảng 8–24 và kinh độ khoảng 102–110 trên đất liền, nên hai số khó lẫn nhau.

</details>

### Bài G55-E2 · Một số 0 kéo cả trung bình

Vĩ độ của năm trường: 21,02; 21,04; 20,98; 21,00; 0. Tính vĩ độ trung bình khi giữ và khi bỏ số 0. Điểm trung bình sai nằm cách điểm đúng bao nhiêu km, biết một độ vĩ khoảng 111 km?

<details>
<summary>Lời giải G55-E2</summary>

Giữ: 84,04 / 5 = 16,81. Bỏ: 84,04 / 4 = 21,01. Lệch 4,20 độ ≈ 466 km: “trung tâm các trường Hà Nội” rơi xuống tận vùng Huế – Đà Nẵng, nếu kinh độ vẫn đúng.

Dùng trung vị thì đỡ hơn: xếp 0; 20,98; 21,00; 21,02; 21,04, số giữa là 21,00. Nhưng trung vị chỉ che lỗi, không sửa nó. Vẽ điểm lên bản đồ trước khi tính: mắt thấy điểm lạc ngay.

</details>

### Bài G55-E3 · Có nên xóa mọi điểm 0; 0?

Một bạn viết lệnh xóa mọi dòng có số 0. Dữ liệu gồm trạm đo biển, trường học và quán ăn trên khắp thế giới. Lệnh ấy xóa nhầm những gì? Viết quy tắc tốt hơn. Ngoài ra, vì sao có người cố ý ghi 0; 0?

<details>
<summary>Lời giải G55-E3</summary>

Xóa nhầm: những nơi thật nằm đúng trên xích đạo hoặc trên kinh tuyến gốc, và cả phao Soul trước năm 2021.

Quy tắc: nếu *cả hai* bằng 0, đánh dấu “cần kiểm”, đừng xóa; nếu một số bằng 0, kiểm xem có hợp với địa chỉ không. Giữ bản gốc và ghi lại mọi thay đổi. Tốt nhất là sửa ở nguồn: cho phép ô trống, và dùng ô trống khi không biết. “Không biết” là một câu trả lời đúng; số 0 thì không.

Có người dùng ứng dụng chạy bộ ghi 0; 0 để giấu nơi mình ở. Vậy một “lỗi” có thể là lựa chọn bảo vệ riêng tư: đừng cố đoán ra địa chỉ thật của họ.

</details>
