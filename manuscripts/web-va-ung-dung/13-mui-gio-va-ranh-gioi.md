**Đầu ra.** Từ một yêu cầu đặt chỗ, tách giờ người dùng thấy khỏi thời điểm máy chủ so sánh, rồi kiểm ca sát nửa đêm và ngày đổi giờ. Bài nối [W11 về bất biến đặt chỗ](11-dat-cho-dung-cho.md) và [W12 về thời điểm trong log](12-truy-vet-khi-timeout.md).

## W13.01 · Lưu thời điểm, giữ quy tắc địa phương

Một thời điểm là một mốc trên trục UTC. Giờ địa phương là cách mốc đó hiện trên lịch. Độ lệch `+07:00` nói chênh với UTC tại một mốc. Tên vùng `Asia/Ho_Chi_Minh` cung cấp bộ quy tắc để diễn giải nhiều ngày khác nhau, kể cả các ranh giới lịch. Với một khung đã đặt, lưu hai đầu thời điểm UTC và giữ tên vùng của địa điểm. Với lịch lặp “mỗi thứ Năm lúc 9 giờ” hoặc ý định đặt thẳng theo giờ địa phương, giữ quy tắc, ngày/giờ và vùng cần diễn giải. Hai ý nghĩa này cần trường dữ liệu và cách xử lý thay đổi quy tắc khác nhau. [RFC 9557 về thời điểm, độ lệch và vùng](https://www.rfc-editor.org/rfc/rfc9557.html)

Ví dụ lịch mở thứ Năm, 03/12/2026 từ 01:30 tới 02:30 tại Việt Nam. Theo độ lệch +07:00, hai mốc UTC là 18:30 và 19:30 ngày 02/12. Báo cáo “lượt đặt cho ngày 03/12” ở thư viện phải dùng ngày của vùng địa điểm. Tách “ngày tạo yêu cầu” khỏi “ngày diễn ra khung”. Dùng khoảng từ đầu ngày địa phương đến đầu ngày tiếp theo rồi đổi hai đầu sang thời điểm để truy vấn. Cách đó áp dụng được cả ngày dài hoặc ngắn hơn 24 giờ.

## W13.02 · Đặt quy tắc cho giờ trùng và giờ vắng

Ở một vùng có đổi giờ mùa hè, giờ địa phương có thể rơi vào khoảng trống hoặc xuất hiện hai lần. Ví dụ Berlin ngày 29/03/2026, 02:30 địa phương không xuất hiện theo quy tắc dùng trong bài. Ngày 25/10/2026, 02:30 có hai thời điểm: 00:30 UTC với độ lệch +02:00, hoặc 01:30 UTC với +01:00. Khi nhận khung ngoài giờ thư viện, quy tắc có thể từ chối giờ vắng hoặc hỏi chọn bản trước/sau cho giờ trùng. Khi cần chuyển lịch tự động, thông báo thay đổi theo hợp đồng sản phẩm. Đừng tự ép một giờ vắng sang giờ khác rồi hiển thị lời xác nhận cũ.

Ở API, gửi và nhận dạng có độ lệch rõ ràng. Nếu nhận cả tên vùng và độ lệch, kiểm hai phần có nhất quán tại thời điểm đó theo quy tắc đang dùng. Lưu phiên bản cơ sở dữ liệu múi giờ khi cần tái hiện quyết định lịch dài hạn. Ở giao diện, hiển thị giờ thư viện là chính và ghi nhãn vùng hoặc độ lệch nếu khách nhìn từ vùng khác. [RFC 3339 về biểu diễn thời gian trao đổi](https://www.rfc-editor.org/info/rfc3339/)

## W13.03 · Chọn khoảng nửa mở

Dùng khoảng `[start, end)`: gồm mốc bắt đầu, loại mốc kết thúc. Hai lịch chỉ chồng khi `A.start < B.end` và `B.start < A.end`. Như vậy một ca 09:00–10:00 và ca 10:00–11:00 có thể liền nhau. Nếu phòng cần 15 phút dọn, mô hình hóa đệm rõ và so khoảng thực sự chiếm phòng. Dùng ràng buộc riêng để từ chối giờ kết thúc không sau bắt đầu. Việc tách hai thời điểm giúp kiểm cả ca vượt nửa đêm.

### Bài W13-E1 · Hôm nào theo thư viện?

Yêu cầu có khung bắt đầu `2026-12-02T18:30:00Z` tại thư viện Việt Nam. Chốt ngày địa phương và phạm vi truy vấn ngày đó.

<details>
<summary>Lời giải W13-E1</summary>

Hiện 01:30 ngày 03/12 với độ lệch +07:00. Ngày địa phương 03/12 bao phủ từ `2026-12-02T17:00:00Z` đến trước `2026-12-03T17:00:00Z`. Nếu báo cáo đếm mọi ca chạm ngày, kể cả bắt đầu hôm trước, dùng điều kiện giao nhau thay vì chỉ lấy giờ bắt đầu trong khoảng.

</details>

### Bài W13-E2 · Cùng giờ in trên vé

Hai vé Berlin ghi 02:30 ngày 25/10/2026, vé thứ nhất +02:00, vé thứ hai +01:00. Thời điểm có giống nhau không?

<details>
<summary>Lời giải W13-E2</summary>

Vé thứ nhất là 00:30 UTC, vé thứ hai 01:30 UTC, cách một giờ. Thử xác nhận cả hai trên màn hình, lịch gửi và log. So theo thời điểm; giữ tên vùng hoặc độ lệch trong thông báo để hai vé có thể phân biệt.

</details>

### Bài W13-E3 · Ca liền nhau có đủ thời gian dọn?

Ca A 09:00–10:00, B 10:00–11:00. Phòng cần dọn 15 phút sau A. Tính mốc B sớm nhất.

<details>
<summary>Lời giải W13-E3</summary>

Nếu chỉ xét thời gian khách sử dụng, hai khoảng nửa mở không chồng. Nếu A chiếm phòng thêm 15 phút để dọn, thời gian sử dụng kéo dài đến 10:15. B có thể bắt đầu sớm nhất lúc 10:15 nếu không có điều kiện khác. Giữ giờ đặt cho khách, giờ phòng bận và việc dọn trong các trường thích hợp.

</details>
