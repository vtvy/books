Phần cuối của sách nhìn vào những mảng biên đang chuyển động nhanh nhất. Đầu tiên là AI trong khoa học. Năm 2024, giải Nobel Hóa học được trao một nửa cho Demis Hassabis và John Jumper của Google DeepMind “vì dự đoán cấu trúc protein” bằng AlphaFold, nửa còn lại cho David Baker vì thiết kế protein bằng máy tính. Bài này tính tay vì sao bài toán gấp protein khó, và sai số của AlphaFold nhỏ cỡ nào. [Thông cáo giải Nobel Hóa học 2024](https://www.nobelprize.org/prizes/chemistry/2024/press-release/)

## Vì sao không thể thử hết

Protein là một chuỗi axit amin gấp lại thành một hình dạng ba chiều, và hình dạng đó quyết định chức năng. Năm 1969, Cyrus Levinthal chỉ ra một nghịch lý. Giả sử mỗi axit amin chỉ có 3 tư thế, một protein 100 axit amin có 3¹⁰⁰ ≈ 5 × 10⁴⁷ cách gấp. Thử 10¹³ cách mỗi giây vẫn cần khoảng 5 × 10³⁴ giây, gấp khoảng 10¹⁷ lần tuổi vũ trụ là 4,4 × 10¹⁷ giây. Thế mà protein thật gấp xong trong vài phần nghìn giây. Vậy tự nhiên không thử hết, và một phương pháp dự đoán cũng không thể làm vậy. [Nghịch lý Levinthal, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Levinthal%27s_paradox)

AlphaFold học từ các cấu trúc đã được đo bằng thí nghiệm, cùng thông tin về các chuỗi protein họ hàng trong tự nhiên. Từ đó nó dự đoán trực tiếp vị trí của các nguyên tử, không tìm kiếm qua mọi cách gấp. Theo Ủy ban Nobel, AlphaFold2 đã dự đoán cấu trúc của gần như toàn bộ 200 triệu protein mà các nhà nghiên cứu đã xác định, và được hơn hai triệu người ở 190 nước sử dụng.

## Sai số tính bằng ångström

Độ chính xác của một cấu trúc dự đoán được đo bằng độ lệch căn quân phương, viết tắt RMSD. Sau khi chồng cấu trúc dự đoán lên cấu trúc thật, lấy khoảng cách giữa từng cặp nguyên tử tương ứng, bình phương, lấy trung bình, rồi khai căn. Ở cuộc thi CASP14 năm 2020, cấu trúc của AlphaFold có RMSD khung xương trung vị 0,96 Å, còn phương pháp tốt thứ hai là 2,8 Å. Một ångström là 10⁻¹⁰ mét. Một liên kết giữa hai nguyên tử carbon dài khoảng 1,54 Å. [Bài báo AlphaFold trên Nature](https://www.nature.com/articles/s41586-021-03819-2)

![Biểu đồ thanh. AlphaFold có sai số trung vị 0,96 Å, phương pháp tốt thứ hai 2,80 Å. Đường nét đứt đánh dấu độ dài liên kết C–C khoảng 1,54 Å, nằm giữa hai thanh.](hinh/t43-alphafold.svg)

Đây là một bước tiến thật, nhưng không phải lời giải cho mọi câu hỏi về protein. AlphaFold dự đoán một cấu trúc tĩnh, trong khi nhiều protein thay đổi hình dạng khi hoạt động. Các nhà khoa học vẫn cần thí nghiệm để kiểm tra, nhất là trước khi dùng cấu trúc dự đoán để thiết kế thuốc.

### Bài T43-E1 · Nghịch lý Levinthal

Một protein nhỏ có 50 axit amin, mỗi axit amin có 3 tư thế. Có bao nhiêu cách gấp? Thử 10¹³ cách mỗi giây thì mất bao lâu? So với một năm, khoảng 3,2 × 10⁷ giây.

<details>
<summary>Lời giải T43-E1</summary>

3⁵⁰ ≈ 7,2 × 10²³ cách. Chia cho 10¹³ được khoảng 7,2 × 10¹⁰ giây, tức khoảng 2.300 năm. Chỉ một protein nhỏ đã cần hàng nghìn năm nếu thử hết. Với 100 axit amin, con số vượt xa tuổi vũ trụ. Số cách tăng theo cấp số nhân với độ dài chuỗi.

</details>

### Bài T43-E2 · Tính RMSD

Sau khi chồng hai cấu trúc, bốn nguyên tử lệch nhau lần lượt 0,5; 1,0; 0,8 và 1,5 Å. Tính RMSD. Nguyên tử nào đóng góp nhiều nhất?

<details>
<summary>Lời giải T43-E2</summary>

Bình phương: 0,25; 1; 0,64; 2,25, tổng 4,14. Trung bình 1,035, khai căn được RMSD ≈ 1,02 Å. Nguyên tử lệch 1,5 Å đóng góp 2,25 trên 4,14, hơn một nửa tổng. Vì bình phương, RMSD nhạy với những chỗ lệch lớn, giống sai số bình phương trung bình ở T02.

</details>

### Bài T43-E3 · Dùng cấu trúc dự đoán

Một nhóm muốn dùng cấu trúc do AlphaFold dự đoán để tìm phân tử thuốc gắn vào một protein. Dựa vào bài, nêu hai việc cần làm trước khi tin kết quả.

<details>
<summary>Lời giải T43-E3</summary>

Một: kiểm tra độ tin cậy của dự đoán ở đúng vùng thuốc sẽ gắn vào, vì sai số trung vị nhỏ không có nghĩa mọi vùng đều chính xác. Hai: xác nhận bằng thí nghiệm, như đo cấu trúc thật hoặc thử khả năng gắn của phân tử, vì protein có thể đổi hình dạng khi gắn với thuốc mà cấu trúc tĩnh không cho thấy.

</details>
