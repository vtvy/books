**Đầu ra.** Viết kế hoạch đánh giá “Hiện thời lượng đọc giúp người dùng mở thêm bài” và bảng phân biệt kết quả quan sát với tác động tăng thêm.

## M06.01 · Xác định người được tính

Bản đồ Đọc chia ngẫu nhiên người đủ điều kiện trước khi hiển thị danh mục. Một nhánh giữ giao diện cũ, nhánh kia thêm nhãn thời lượng. Đơn vị phân nhóm là người nếu có cách nhận diện phù hợp. Phân tích chính giữ người theo nhóm được gán, gồm cả người rời trang trước khi thực sự thấy nhãn. Chỉ phân tích người đã thấy nhãn có thể chọn ra nhóm khác nhau do chính can thiệp gây ra.

Giữ chi tiết từ lúc phân nhóm đến lúc ghi sự kiện: thời điểm, nhóm, eligibility trước can thiệp, phiên bản, kết quả trong cửa sổ, lỗi đo. Dùng cùng bước loại bot và bản ghi thiếu cho hai nhánh theo quy tắc định trước. Nếu một người có thể xuất hiện trên hai thiết bị, ghi giới hạn tin cậy và kiểm mức lẫn nhóm.

## M06.02 · Kiểm tỷ lệ phân nhóm trước khi đọc kết quả

Dự kiến 50/50. Kết quả có 2.500 người đủ điều kiện ở khâu gán nhóm mỗi bên, nhưng bảng phân tích chỉ còn 2.000 ở A và 1.400 ở B. Chênh lệch mẫu có thể đến từ kết xuất lỗi, mất sự kiện hay bộ lọc phụ thuộc vào tác động. Nó là tín hiệu cần điều tra theo từng bước, không tự chỉ ra nguyên nhân. Gộp theo ngày và phiên bản, tìm lúc chênh bắt đầu rồi so nguồn gán với nguồn sự kiện. [Microsoft Research, chẩn đoán lệch tỷ lệ mẫu](https://www.microsoft.com/en-us/research/publication/diagnosing-sample-ratio-mismatch-in-online-controlled-experiments-a-taxonomy-and-rules-of-thumb-for-practitioners/)

## M06.03 · Tính phần tăng và nhìn giới hạn

Trong bộ số sạch khác, mỗi nhánh có 2.500 người. A mở bài 250, B mở bài 300. Chênh tuyệt đối 12% − 10% = 2 điểm phần trăm; chênh tương đối 20%. Ước tính số mở tăng thêm trong 2.500 người B là 50. Với chi phí thử là 1,5 triệu và quy ước gán toàn bộ chi phí cho phần tăng của kỳ, tỷ lệ quan sát là 30 nghìn mỗi lượt mở tăng thêm. Khi chênh nhỏ hoặc khoảng bất định bao gồm 0, tỷ lệ chi phí trên kết quả tăng thêm kém ổn định. Ghi cả chi phí và khoảng kết quả thay vì coi một tỷ lệ là chắc chắn.

Phần tăng thêm ước bằng chênh giữa nhóm thử với đối chứng phù hợp. Số lần mở được một kênh gán công lao cho thấy một quy tắc ghi nhận. Một người có thể tự mở bài dù không thấy nội dung kênh đó. [Google Ads, nghiên cứu Conversion Lift và nhóm giữ lại](https://support.google.com/google-ads/answer/12005564)

### Bài M06-E1 · Số quan sát và số tăng thêm

A có 200 lượt mở từ 2.000 người. B có 360 từ 3.000, tỷ lệ khác nhau do thiết kế gán 40/60. Ước phần tăng ở B.

<details>
<summary>Lời giải M06-E1</summary>

A 10%, B 12%. Ước phần tăng ở B là (0,12 − 0,10) × 3.000 = 60, nếu gán nhóm và ghi nhận hợp lệ. Lấy 360 − 200 sẽ gộp cả chênh cỡ nhóm.

</details>

### Bài M06-E2 · Chênh chỉ xuất hiện sau lọc

Nhật ký gán 1.000/1.000. Bảng giữ người đã mở danh mục còn 900/800. Một lập trình viên đề xuất dùng 900/800 và công bố chênh chuyển đổi. Bạn kiểm gì trước?

<details>
<summary>Lời giải M06-E2</summary>

Kiểm việc mở danh mục có thể bị chính giao diện ảnh hưởng không, và sự kiện có thiếu theo nhánh hoặc theo phiên bản không. So nhóm từ nhật ký gốc và hợp đồng đo đã định. Nếu mục tiêu là tác động trên người được gán, giữ mẫu số 1.000 mỗi bên khi dữ liệu kết quả cho cả hai nhánh đủ đáng tin. Báo hạn chế nếu bản hiện tại thiếu quan sát đáng kể.

</details>

### Bài M06-E3 · Tính ngưỡng giá trị

Phần tăng thêm ước 50 hành động, mỗi hành động mang lại 18 nghìn biên đóng góp kỳ vọng và chi tăng thêm 1,5 triệu. Tính ngưỡng hòa vốn về số hành động.

<details>
<summary>Lời giải M06-E3</summary>

1.500.000/18.000 = 83,33, tức cần ít nhất 84 hành động theo giả định tuyến tính. Tại 50, phần đóng góp 0,9 triệu, thiếu 0,6 triệu. Kiểm giá trị 18 nghìn và khoảng bất định trước khi dùng làm quyết định.

</details>
