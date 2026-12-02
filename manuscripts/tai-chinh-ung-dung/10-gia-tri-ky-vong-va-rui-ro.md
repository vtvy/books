**Đầu ra.** Tính giá trị kỳ vọng của một quyết định, kiểm liệu có đủ tiền trong từng kịch bản và tìm ngưỡng làm đổi lựa chọn. Tất cả số tiền tính theo triệu đồng. Xác suất là giả định để tập tính, lấy từ ba kịch bản bao phủ bài toán.

## F10.01 · Đặt xác suất vào đúng câu hỏi

Thay đổi một ô để xem độ nhạy khác với đặt xác suất lên những thế giới có thể xảy ra. Một kịch bản nên liên kết các thay đổi hợp lý, ví dụ khách thu chậm và tiến độ lắp đặt trễ trong ca xấu. Chọn tập kịch bản loại trừ nhau, bao phủ phạm vi bài và tổng xác suất 100%. Nguồn xác suất có thể là dữ liệu lịch sử hoặc đánh giá có lý do. Ghi ngày và điều kiện để cập nhật. Giá trị kỳ vọng là trung bình có trọng số theo xác suất, có thể nằm giữa các kết quả và không nhất thiết là kết quả nào xảy ra. [OpenStax, giá trị kỳ vọng](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation)

## F10.02 · Đọc hai bảng, đưa ra một quyết định

Mây so mua thiết bị A với thuê theo lượt B. Tất cả NPV dùng cùng ngày 0 và suất so sánh trong ví dụ. Bảng tiền thấp nhất được tính riêng từ lịch tiền theo tuần sau các khoản đã cam kết. Mức đệm cần giữ là 4.

| Kịch bản | Xác suất | NPV A | Tiền thấp nhất A | NPV B | Tiền thấp nhất B |
|---|---:|---:|---:|---:|---:|
| Thu chậm và ít đơn | 25% | −6 | 1 | −2 | 4 |
| Cơ sở | 50% | 4 | 5 | 2 | 6 |
| Đơn nhiều, thu đúng | 25% | 12 | 7 | 6 | 8 |

NPV kỳ vọng A bằng −1,5 + 2 + 3 = **3,5**. Của B bằng −0,5 + 1 + 1,5 = **2,0**. A có xác suất xuống dưới đệm 25% trong mô hình, với khoảng thiếu 3 ở kịch bản đó. B giữ được đệm trong cả ba kịch bản và chạm đúng mức 4 ở ca xấu. B đáp ứng điều kiện giữ đệm trong mọi kịch bản đã xét. Nếu có cách tăng đệm của A, kiểm thời điểm, chi phí, độ chắc chắn và lịch trả lại.

## F10.03 · Thử một ngưỡng làm đổi thứ hạng

Gọi `q` là xác suất ca xấu. Phần còn lại giữ tỷ lệ cơ sở và tốt là 2:1. Khi đó chênh NPV A trừ B là −4 ở ca xấu, +2 ở cơ sở và +6 ở ca tốt. Chênh kỳ vọng bằng `−4q + (1−q)(2×2/3 + 6×1/3)`, hay `10/3 − (22/3)q`. Giá trị kỳ vọng hai phương án bằng nhau khi `q = 5/11 ≈ 45,45%`. Tại đó, ràng buộc tiền có thể vẫn loại A. Mỗi ngưỡng cần ghi rõ tiêu chí và biến nào giữ nguyên. [Đọc tiếp mô hình dòng tiền theo tuần](05-von-luu-dong.md)

### Bài F10-E1 · Biên thay vì trung bình

Tính thiếu hụt tiền kỳ vọng dưới mức 4 của A và B. Dùng `max(4 − tiền thấp nhất, 0)` từng kịch bản.

<details>
<summary>Lời giải F10-E1</summary>

A thiếu 3 chỉ trong ca xấu. Trung bình có trọng số là 0,25 × 3 = 0,75. B bằng 0 trong mô hình. Để chặn thiếu ở ca xấu, vẫn cần đảm bảo 3 đúng lúc. Số 0,75 mô tả phần thiếu trung bình, còn 3 là nhu cầu của ca xấu cụ thể.

</details>

### Bài F10-E2 · Ca xấu có xác suất 50%

Giữ tỷ lệ các ca còn lại 2:1. So NPV kỳ vọng A và B bằng công thức chênh.

<details>
<summary>Lời giải F10-E2</summary>

Chênh là 10/3 − (22/3) × 0,5 = −1/3 triệu. B đứng trước theo giá trị kỳ vọng trong giả định mới. Sau đó chạy lại lịch tiền nếu kịch bản hoặc điều khoản thay đổi. Thay xác suất riêng sẽ không sửa được tiền thấp nhất của từng kịch bản.

</details>

### Bài F10-E3 · Chi phí để giữ một quyền lựa chọn

Có thể đảm bảo bổ sung 3 trước mốc thiếu của A ở ca xấu. Phí chắc chắn trả ngay là 0,4; giả sử phí đã gồm toàn bộ phần chi tăng thêm theo mô hình và khoản 3 có lịch trả không làm thiếu tuần sau. Tính NPV kỳ vọng mới. Nêu một kiểm tra trước khi chọn A.

<details>
<summary>Lời giải F10-E3</summary>

NPV kỳ vọng A còn 3,1, cao hơn B 1,1. Nếu phí 0,4 rút từ cùng quỹ trước thời điểm thiếu, mức thấp nhất ca xấu sau thêm 3 chỉ là 3,6. Phải tìm nguồn cho phí hoặc tăng khoản đảm bảo ở đúng mốc. Dựng lại lịch ngày trả phí, ngày nhận 3 và ngày trả lại vốn theo hợp đồng, rồi kiểm mọi ca. Giá trị kỳ vọng cải thiện tương đối chưa tự đáp ứng ràng buộc tiền.

</details>
