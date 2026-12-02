**Đầu ra.** Vẽ đường đi của dữ liệu, chỉ ra ai quyết định mục đích ở từng công đoạn và lập phiếu rà trước khi chuyển. Tình huống giả định: thư viện dùng một đơn vị gửi nhắc lịch. Nguồn được đối chiếu ngày 02/12/2026.

## L16.01 · Xem vai trò theo việc thực hiện

Thư viện đặt mục đích gửi lời nhắc, chọn trường và thời hạn. Nhà cung cấp nhận địa chỉ liên hệ và thời gian buổi đặt để thực hiện theo yêu cầu trong giả định. Điều 2 Luật Bảo vệ dữ liệu cá nhân định nghĩa vai trò theo việc quyết định mục đích, phương tiện và việc thực hiện theo yêu cầu thông qua hợp đồng. Tên của hợp đồng chưa giải thích mọi luồng. Nếu nhà cung cấp muốn dùng lịch sử này cho mục đích riêng, dựng dòng xử lý riêng và đánh giá lại vai trò, căn cứ và phạm vi. [Luật 91/2025/QH15, Điều 2](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf#page=2)

## L16.02 · Ghi thỏa thuận cùng bằng chứng kỹ thuật

Điều 7 Nghị định 356/2025/NĐ-CP nêu các nội dung thỏa thuận với bên nhận cho những trường hợp viện dẫn tại khoản 1. Đọc khoản này cùng Điều 17 của Luật để xác định mẫu tình huống, rồi kiểm phần còn lại và quy định liên quan. Phiếu thử dưới đây dùng một số điểm tra, gồm mục đích, nhóm người và loại dữ liệu, thời hạn và xóa, cơ sở pháp lý, trách nhiệm bảo vệ và thực hiện quyền. [Nghị định 356/2025/NĐ-CP, Điều 7](https://datafiles.chinhphu.vn/cpp/files/vbpq/2026/01/356-nd.signed.pdf#page=6)

| Câu hỏi | Bằng chứng trong bài |
|---|---|
| Chuyển gì và vì sao? | Danh sách trường gửi, ví dụ thư nhắc và mục đích từng trường |
| Ai có quyền, có bên khác tham gia không? | Hợp đồng, danh sách vai trò, nhà cung cấp phụ, nơi xử lý |
| Giữ bao lâu và khi hết dịch vụ thì sao? | Điều khoản, cấu hình, kiểm xuất hoặc hủy ở môi trường thử |
| Khi có yêu cầu quyền hoặc sự cố thì báo ai? | Quy trình tiếp nhận, người trực, mốc chuyển và log đã làm sạch |

Rà từng đường thực tế, gồm log, sao lưu, hỗ trợ và hệ thống của bên phụ. Kiểm việc chuyển xuyên biên giới và đánh giá tác động nếu tình huống đặt ra, theo quy định áp dụng. Không suy ra vị trí xử lý chỉ từ địa chỉ đăng ký của nhà cung cấp. Một bản ghi giả có thể cho thấy trường không cần thiết đi vào log hoặc lưu lâu hơn mô tả.

### Bài L16-E1 · Nhà cung cấp muốn dùng lại dữ liệu

Bên gửi nhắc lịch đề nghị dùng giờ đặt và email để đo nhu cầu của sản phẩm khác. Nêu việc rà trước khi quyết định.

<details>
<summary>Lời giải L16-E1</summary>

Tách mục đích mới khỏi gửi nhắc theo yêu cầu. Xác định ai quyết định cách dùng, trường tối thiểu, cơ sở xử lý, phạm vi đã thông báo và nghĩa vụ khác có thể phát sinh. Ghi quyết định trước khi mở đường dữ liệu mới. Thỏa thuận của luồng nhắc lịch không đương nhiên bao phủ việc dùng cho sản phẩm khác.

</details>

### Bài L16-E2 · Địa điểm lưu được mô tả quá ngắn

Hợp đồng ghi máy chủ chính trong nước. Nhà cung cấp hỗ trợ và sao lưu qua nơi khác nhưng chưa nêu địa điểm. Cần hỏi gì?

<details>
<summary>Lời giải L16-E2</summary>

Hỏi đầy đủ nơi lưu, truy cập hỗ trợ, bản sao, bên phụ và trường dữ liệu đi qua mỗi luồng. Đối chiếu với bằng chứng cấu hình hoặc mô tả đáng tin cậy. Sau đó đánh giá quy định về chuyển dữ liệu và hồ sơ liên quan theo tình tiết đã xác minh. Dòng “máy chủ chính” chỉ mô tả một phần đường đi.

</details>

### Bài L16-E3 · Kết thúc dịch vụ

Hợp đồng đã chấm dứt, dữ liệu chính đã trả lại nhưng còn bản sao lưu ở nhà cung cấp. Ghi xong hay đang chờ?

<details>
<summary>Lời giải L16-E3</summary>

Ghi đã trả lại phần chính và đang rà bản sao. Đối chiếu thời hạn, căn cứ giữ, phạm vi truy cập, cách khôi phục và bằng chứng xóa hoặc xử lý phù hợp. Chỉ chốt hoàn thành từng mục có chứng cứ. [L13 về lưu giữ và xóa](13-luu-giu-va-xoa-du-lieu.md)

</details>
