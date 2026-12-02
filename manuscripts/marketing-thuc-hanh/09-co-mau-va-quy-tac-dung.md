**Đầu ra.** Viết kế hoạch thử nghiệm có cỡ mẫu, thời gian và các điều kiện dừng riêng cho đo lường, an toàn và quyết định. Tình huống tiếp nối [M08](08-lab-bao-cao-thu-nghiem.md) với chỉ số người mở ít nhất một bài.

## M09.01 · Tách ngưỡng ra quyết định và nhiễu

Bản đồ Đọc có khoảng 10% người mới mở bài. Nhóm muốn thiết kế phép thử đủ nhạy nếu tỷ lệ mới là 12%. Chênh được thiết kế để phát hiện là **2 điểm phần trăm**, tương ứng 20% so với mức cũ. Đặt ngưỡng có ích trước khi xem kết quả. Một thay đổi tốn nhiều công phát triển có thể cần mức tăng lớn hơn hoặc chứng cứ về chất lượng đọc. Một thay đổi chi phí thấp, dễ đảo lại có thể dùng mức khác.

Với hai nhóm độc lập, gán đều, kiểm định hai phía mức 5% và lực kiểm định 80%, cỡ mẫu xấp xỉ 3.841 người mỗi nhánh cho 10% → 12%. Dùng 3.850 mỗi nhánh làm mục tiêu tính tròn trong ví dụ. Có thể kiểm qua `power.prop.test(p1=.10, p2=.12, sig.level=.05, power=.80)`. Lực kiểm định là xác suất phát hiện chênh theo mô hình khi chênh thật đúng mức đã định. Đây là phép tính triển khai, không phải xác suất kết quả tương lai đúng. [Tài liệu hàm tính cỡ mẫu của R](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/power.prop.test.html)

## M09.02 · Chuyển cỡ mẫu thành lịch quan sát

Có trung bình 450 người đủ điều kiện mỗi ngày ở cả hai nhánh. Tổng 7.700 cần khoảng 18 ngày mới gán đủ, theo giả định tốc độ này ổn định. Nếu chỉ số bảo vệ cần bảy ngày sau gia nhập, sau lượt gán cuối còn phải đợi đủ cửa sổ đó và thời gian sự kiện đến muộn. Chốt lịch có các ngày khác nhau trong tuần và ghi biến cố như dịp lễ hoặc bài đăng đột biến. Dùng số người đủ điều kiện đã định, thay vì lượt xem hoặc tài khoản trùng.

Nếu phân nhóm theo trường học, những người cùng trường có thể giống nhau. Lúc đó 7.700 người với vài trường không cung cấp lượng thông tin giống 7.700 lượt gán độc lập. Thiết kế theo cụm và xem lại lực kiểm định. Nếu nhánh B tải chậm làm sự kiện ít được ghi, tăng cỡ mẫu chỉ đo sai lệch đó với độ chính xác cao hơn. Kiểm [luồng gán và ghi nhận](06-tac-dong-tang-them.md) trước khi suy luận.

## M09.03 · Chốt khi nào được nhìn và khi nào được dừng

Kế hoạch có thể ghi: phân tích chính khi đủ mẫu và đủ cửa sổ; giám sát ngay lỗi hiển thị hoặc sai tỷ lệ gán; dừng an toàn nếu tỷ lệ trang không mở vượt mức đã định. Ghi riêng lý do dừng do lỗi vận hành và lý do kết luận hiệu quả. Liên tục nhìn kiểm định hai phía cố định rồi dừng ngay khi kết quả vừa đạt mốc làm thay đổi xác suất báo dương tính giả. Nếu cần quyết định theo nhiều lượt, chọn phương pháp tuần tự hoặc lịch đọc đã hiệu chỉnh và ghi trước. [Microsoft Research, kiểm tra trong khi thử nghiệm](https://www.microsoft.com/en-us/research/articles/patterns-of-trustworthy-experimentation-during-experiment-stage/)

Ví dụ kết quả +1,6 điểm với khoảng 95% từ −0,2 đến +3,4. Dữ liệu còn phù hợp với mức thấp hơn 0 và mức cao hơn ngưỡng 2 điểm. Với phép thử nhằm xác nhận mức hữu ích, xem đây là kết quả còn bất định. Nếu dùng điều kiện “cận dưới vượt 2 điểm”, thiết kế lực kiểm định cho ngưỡng 2 và một hiệu ứng kỳ vọng lớn hơn. Cỡ mẫu để phát hiện chênh so với 0 chưa mặc nhiên đủ để chứng minh vượt 2.

### Bài M09-E1 · Giảm lưu lượng

Chỉ có 300 người đủ điều kiện mỗi ngày, vẫn cần 3.850 mỗi nhánh. Dự kiến bao lâu có số bảy ngày cho người cuối cùng?

<details>
<summary>Lời giải M09-E1</summary>

7.700/300 ≈ 25,67, nên cần khoảng 26 ngày gán. Sau đó đợi ít nhất bảy ngày để làm chín cửa sổ của nhóm cuối, tức khoảng 33 ngày, cộng thời gian xử lý dữ liệu nếu có. Đây là ước lượng dựa vào tốc độ đều. Cập nhật từ số gán thật mà vẫn giữ quy tắc kết luận đã định.

</details>

### Bài M09-E2 · Nhìn kết quả ở ngày thứ tư

B tăng 3 điểm ở ngày thứ tư, nhưng đã có lỗi dữ liệu khiến sự kiện ở A bị bỏ ghi. Chọn điều cần làm.

<details>
<summary>Lời giải M09-E2</summary>

Giữ nhật ký, đánh dấu dữ liệu lỗi, dừng hoặc sửa theo quy tắc vận hành, rồi xác định có thể khôi phục đủ thông tin từ nguồn độc lập hay cần chạy lại. Mức tăng 3 điểm từ bảng ghi không đủ căn cứ. Nếu ghi nhận được khôi phục, phân tích theo kế hoạch gốc hoặc ghi rõ đổi kế hoạch và lý do.

</details>

### Bài M09-E3 · Dương nhưng chưa đủ ích

Thử nghiệm hoàn chỉnh cho chênh +0,8 điểm, khoảng 95% từ +0,3 đến +1,3. Ngưỡng đã định 2 điểm. Viết một câu kết luận.

<details>
<summary>Lời giải M09-E3</summary>

Ước lượng cho thấy tỷ lệ mở tăng và toàn khoảng ước tính nằm dưới 2 điểm, nên kết quả chưa đạt ngưỡng hữu ích đã định cho thay đổi này. Ghi cả định nghĩa chỉ số và chi phí liên quan. Nếu điều kiện sản phẩm thay đổi, đánh giá lại trong một kế hoạch riêng.

</details>
