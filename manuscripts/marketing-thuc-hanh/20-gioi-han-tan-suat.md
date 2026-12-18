Một chiến dịch hiển thị quảng cáo cho cùng một người nhiều lần. Lần đầu thường có tác dụng lớn nhất, những lần sau thêm ít hơn. Giới hạn tần suất là số lần tối đa một người được thấy quảng cáo trong một khoảng thời gian. Bài này chọn giới hạn bằng giá trị biên, tức phần lợi ích mà riêng lần hiển thị thêm mang lại, rồi so với chi phí của chính lần ấy. [Giới hạn tần suất, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Frequency_capping)

## Đọc giá trị biên

Giả sử một thử nghiệm đã chia ngẫu nhiên người dùng vào các nhánh giới hạn 1, 2, 3, 4 và 5 lần. So các nhánh liền kề cho xác suất đăng ký tăng thêm của từng lần hiển thị: lần 1 là 2,0%, lần 2 là 1,2%, lần 3 là 0,6%, lần 4 là 0,3%, lần 5 là 0,1%. Mỗi lần hiển thị tốn 200 đồng. Mỗi lượt đăng ký mang lại 30.000 đồng phần đóng góp.

Giá trị biên của từng lần bằng xác suất tăng thêm nhân 30.000: 600, 360, 180, 90 và 30 đồng. Lần thứ ba mang lại 180 đồng nhưng tốn 200. Giới hạn có lợi nhất là **2 lần**. Ở giới hạn 5 lần, giá trị trung bình mỗi lần hiển thị là (600 + 360 + 180 + 90 + 30) / 5 = 252 đồng, cao hơn 200. Con số trung bình làm cả chiến dịch trông có lãi, trong khi ba lần cuối đều làm giảm lợi nhuận.

## Vì sao cần nhánh ngẫu nhiên

Báo cáo thông thường cho thấy người xem 5 lần đăng ký nhiều hơn người xem 1 lần. Người hay dùng mạng thấy nhiều quảng cáo hơn và cũng thường quan tâm hơn, nên số liệu quan sát lẫn tác động của quảng cáo với đặc điểm của người xem. Khi chưa thử nghiệm được, ghi rõ giới hạn đang dùng là giả định và lập kế hoạch thử các mức gần đó.

### Bài M20-E1 · Giá trị đăng ký cao hơn

Nếu mỗi lượt đăng ký mang lại 40.000 đồng, giới hạn nên là bao nhiêu?

<details>
<summary>Lời giải M20-E1</summary>

Giá trị biên thành 800, 480, 240, 120 và 40 đồng. Lần thứ ba có 240 > 200, lần thứ tư có 120 < 200. Giới hạn nên là 3 lần.

</details>

### Bài M20-E2 · Lợi nhuận theo từng giới hạn

Với giá trị 30.000 đồng, tính lợi nhuận trên mỗi người khi giới hạn là 2 và 5, giả sử ai cũng xem đủ số lần.

<details>
<summary>Lời giải M20-E2</summary>

Giới hạn 2: lợi ích 960, chi phí 400, lợi nhuận 560 đồng. Giới hạn 5: lợi ích 1.260, chi phí 1.000, lợi nhuận 260 đồng. Ba lần cuối có giá trị 300 nhưng tốn 600, làm mất 300 đồng mỗi người.

</details>

### Bài M20-E3 · Ai cũng xem đủ?

Thực tế chỉ 40% người dùng xuất hiện đủ nhiều để thấy lần thứ hai. Tính toán trên đổi gì?

<details>
<summary>Lời giải M20-E3</summary>

Quyết định cho từng lần hiển thị vẫn dựa trên giá trị biên của lần ấy, nên giới hạn 2 vẫn hợp lý nếu các xác suất áp dụng cho nhóm người xem được lần hai. Kiểm xem nhóm 40% này có giống phần còn lại không. Nếu họ quan tâm nhiều hơn, xác suất tăng thêm đo trên toàn bộ mẫu có thể không đúng cho nhóm này.

</details>
