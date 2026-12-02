**Đầu ra.** Dựng vòng đời một thông báo xác nhận đặt chỗ từ lúc commit đến lúc nhà cung cấp chấp nhận; thử hai điểm ngắt và phân biệt trạng thái chưa biết với đã gửi. Bài tiếp nối [W11](11-dat-cho-dung-cho.md) và [W12](12-truy-vet-khi-timeout.md).

## W15.01 · Một giao dịch ghi hai ý có liên quan

Trong cùng giao dịch, lưu B17 và một dòng outbox N17 nói có thông báo xác nhận cần gửi. Nếu giao dịch rollback thì cả hai vắng mặt. Việc gửi ra ngoài diễn ra sau commit. Dòng outbox mang loại sự kiện, mã đặt chỗ, phiên bản, trạng thái và dữ liệu tối thiểu cần thiết. Nếu để nhiều hệ thống nhận cùng sự kiện, ghi mã ổn định để bên nhận có cơ chế xử lý lặp của mình. [AWS, transactional outbox và yêu cầu xử lý thông điệp lặp](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html)

| Trạng thái trong bài | Ý nghĩa | Cách chuyển |
|---|---|---|
| `pending` | Đã ghi việc, chưa có worker giữ | Worker chọn khi đến giờ thử |
| `sending` | Có worker giữ lượt tới một hạn | Nhận phản hồi, hoặc thu hồi khi quá hạn |
| `accepted` | Nhà cung cấp đã xác nhận nhận yêu cầu | Ghi ID phản hồi, theo dõi kết quả phát riêng nếu có |
| `needs_review` | Đã hết chính sách thử tự động hoặc cần xác minh thủ công | Giữ bằng chứng và phân công người xử lý |

Nhà cung cấp chấp nhận yêu cầu chưa chứng minh người nhận đã mở hoặc hệ thống thư đã phát thành công. Nếu nghiệp vụ cần trạng thái phát, thiết kế một nguồn cập nhật riêng và giữ rõ định nghĩa.

## W15.02 · Không để lượt cũ ghi đè lượt mới

Worker giữ bản ghi trong một giao dịch ngắn, ghi mã lượt `claim_token` và hạn giữ, rồi thực hiện gọi mạng bên ngoài giao dịch. Khi ghi nhận kết quả, chỉ lượt giữ hiện hành được cập nhật bản ghi. Ví dụ:

~~~sql
UPDATE outbox
SET state = 'accepted', provider_ref = :provider_ref
WHERE event_id = :event_id
  AND state = 'sending'
  AND claim_token = :claim_token;
~~~

Nếu không đổi hàng, dừng cập nhật và xét dữ liệu hiện tại. Lệnh này bảo vệ sổ trạng thái, nhưng không ngăn hai lần gọi mạng khi lượt cũ còn chạy. Nếu nhà cung cấp hỗ trợ khóa chống lặp, gửi một mã ổn định theo sự kiện, không dùng mã lượt giữ mới. Kiểm giới hạn tồn tại của khóa và điều kiện so đầu vào. Khi không có cơ chế phù hợp, timeout sau gửi có thể là “chưa biết đã nhận hay chưa”. Nên tra chứng cứ hoặc cho người xử lý trước khi thử lại những việc có hậu quả lớn.

## W15.03 · Đặt luật thử lại và kiểm độ trễ

Mô phỏng lỗi tạm thời, lỗi dữ liệu không thể sửa bằng gửi lại, và phản hồi về muộn. Chọn khoảng chờ tăng dần có nhiễu, hạn tổng và số lần tối đa phù hợp. Giữ ngày thử tiếp và lỗi đã làm sạch. Theo dõi tuổi lớn nhất của việc đang chờ, tỷ lệ tới hàng cần rà và thời gian từ commit đến chấp nhận. Sau sự cố, kiểm thứ tự thông báo theo từng lượt đặt nếu việc hủy và xác nhận đến sát nhau.

### Bài W15-E1 · Hệ thống dừng sau khi commit

B17 và N17 đã commit, ứng dụng dừng trước khi gọi nhà cung cấp. Sau phục hồi cần tìm gì?

<details>
<summary>Lời giải W15-E1</summary>

Tìm N17 tồn tại và đang chờ. Worker có thể giữ và gửi sau phục hồi theo chính sách. Không cần tạo B17 lần nữa. Một ca thử log cả thời điểm commit, thời điểm worker nhận và trạng thái cuối để kiểm việc nằm lại trong hàng.

</details>

### Bài W15-E2 · Phản hồi cũ về sau

Worker X giữ lượt C1 rồi hết hạn. Y nhận C2. Phản hồi của X đến trước phản hồi Y. Điều kiện đưa X ra khỏi đường cập nhật là gì?

<details>
<summary>Lời giải W15-E2</summary>

Bản ghi hiện mang C2, nên câu UPDATE với C1 đổi 0 hàng. Giữ quyết định theo trạng thái hiện tại và đối chiếu lần gọi nếu cần. Khi gọi nhà cung cấp, cả hai lượt dùng cùng khóa theo N17 nếu dịch vụ hỗ trợ chống lặp. C1 và C2 vẫn khác nhau để bảo vệ quyền cập nhật nội bộ.

</details>

### Bài W15-E3 · Hết lượt thử nhưng người đọc cần biết

Liên hệ của người dùng bị thiếu và không thể gửi thành công chỉ bằng thử lại. Chọn hành động và thông tin cho bộ phận hỗ trợ.

<details>
<summary>Lời giải W15-E3</summary>

Dừng thử tự động và đưa N17 vào trạng thái cần rà theo chính sách. Ghi mã hoạt động, loại lỗi đã làm sạch và việc cần xác minh. Giữ B17 đã đặt nếu chính sách nghiệp vụ không phụ thuộc việc phát thông báo. Bộ phận hỗ trợ kiểm thông tin qua đường có quyền và dùng mã mới nếu cần một thông báo khác theo luồng.

</details>
