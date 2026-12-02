**Đầu ra.** Viết bảng lý do giữ cho từng nhóm dữ liệu, xử lý một yêu cầu xóa và xác định bằng chứng cho việc đã thực hiện. Tình huống giả định tiếp nối [hồ sơ thư viện Mộc](11-ho-so-su-co-dat-cho.md). Nguồn được đối chiếu ngày 02/12/2026.

## L13.01 · Tách dữ liệu theo mục đích

Thư viện có địa chỉ liên hệ phục vụ đặt chỗ, bản sao giao dịch dùng để đối chiếu và tệp xuất tạm phục vụ một buổi điều phối. Ba nhóm có vòng đời khác nhau. Hỏi ai quyết định mục đích, dữ liệu nào thực sự cần, căn cứ giữ là gì, trong bao lâu và ai rà lại. Viết mốc theo sự kiện, ví dụ kết thúc buổi điều phối, thay vì chỉ ghi “lưu đến khi cần”. Số tháng hay năm thật phải đến từ quy định áp dụng hoặc căn cứ phù hợp đã kiểm theo từng mục đích.

| Nhóm trong bài | Mục đích | Việc cần kiểm khi xử lý xóa |
|---|---|---|
| Liên hệ dùng cho khách đặt | Gửi xác nhận và hỗ trợ | Lượt đã xong hay còn xử lý, có căn cứ nào cần giữ tiếp |
| Dữ liệu dùng để đối chiếu tiền | Lập và kiểm chứng từ | Nghĩa vụ giữ theo chế độ, thành phần nào cần bảo toàn |
| Tệp xuất tạm | Điều phối buổi học | Mục đích còn tồn tại không, có bản sao nào ở nơi khác |

## L13.02 · Đọc nguồn theo căn cứ và giới hạn

Điều 14 Luật Bảo vệ dữ liệu cá nhân bao gồm các tình huống xóa, hủy, chẳng hạn yêu cầu của chủ thể có điều kiện áp dụng, hoàn thành mục đích hoặc hết thời hạn lưu trữ theo luật. Điều này cũng nêu trường hợp không thực hiện yêu cầu và trách nhiệm thông báo khi không thể xóa, hủy vì lý do chính đáng. Đọc đầy đủ các khoản liên quan, Điều 19 và nguyên tắc được dẫn chiếu; kiểm quy trình thực hiện quyền theo văn bản hướng dẫn có hiệu lực. Ghi lý do và phạm vi cho mỗi quyết định, tránh lấy một căn cứ giữ chứng từ để kéo dài cả bản xuất tạm. [Luật 91/2025/QH15, Điều 14](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf#page=8) · [Nghị định 356/2025/NĐ-CP](https://vanban.chinhphu.vn/?docid=216387&pageid=27160&typegroupid=4)

Khử nhận dạng cũng cần đánh giá nguy cơ nhận diện lại. Một bảng đã bỏ email vẫn có thể lộ người nếu còn mã đặt chỗ có thể tra, địa điểm và thời gian hiếm. Kiểm dữ liệu phụ hoặc bảng ánh xạ mà bên sử dụng có thể tiếp cận. Nếu còn khả năng nối lại, phân loại và bảo vệ tương ứng theo căn cứ. Kết quả nên ghi cấp tổng hợp, phạm vi sử dụng và ai được phép đối chiếu.

## L13.03 · Theo dấu bản sao và việc khôi phục

Khi quyết định được duyệt, lập danh sách nguồn chính, bản xuất, bản gửi cho bên xử lý và bản sao lưu. Ghi việc đã thực hiện, việc còn chờ, cơ chế ngăn dữ liệu đã xử lý xuất hiện lại khi khôi phục và cách kiểm hiệu lực. Tách nhật ký ghi nhận công việc khỏi tệp gốc chứa dữ liệu. Nếu bản sao lưu chưa thể xử lý ngay, xác định căn cứ, quyền truy cập, thời hạn và giới hạn sử dụng, rồi phản hồi theo tình trạng thực. Xem [L07](07-dien-tap-du-lieu.md) để dựng phiếu người phụ trách và mốc đánh giá.

### Bài L13-E1 · Giữ một tập, xóa một tập

Khách yêu cầu xóa toàn bộ. Hệ thống có tệp xuất tạm đã hết mục đích và chứng từ đang chịu một nghĩa vụ lưu được xác minh. Viết hai dòng xử lý.

<details>
<summary>Lời giải L13-E1</summary>

Kiểm điều kiện và xử lý tệp tạm theo quy định khi mục đích đã hoàn thành, rà cả bản xuất thêm. Với chứng từ, xác định rõ phần cần giữ, căn cứ, đến ngày nào, ai có quyền truy cập và cách thông báo phù hợp cho khách. Ghi riêng hai quyết định vào phiếu thay vì dùng câu “đã xóa hết”.

</details>

### Bài L13-E2 · Dữ liệu tưởng đã ẩn danh

Bảng bỏ tên, nhưng giữ mã đặt và giờ của từng khung. Người nhận có thể nối mã với email trong một hệ thống khác. Nêu việc rà.

<details>
<summary>Lời giải L13-E2</summary>

Kiểm đường nối và quyền truy cập. Với khả năng nhận diện lại đã nêu, chưa thể xem bảng là đã khử nhận dạng chỉ nhờ bỏ tên. Hỏi có thể loại mã, gộp thời gian hoặc thu hẹp phạm vi truy cập cho đúng mục đích không. Ghi rủi ro còn lại và thực hiện quy trình theo cách phân loại được xác minh.

</details>

### Bài L13-E3 · Khôi phục bản sao cũ

Một bản khôi phục làm xuất hiện lại tệp xuất tạm đã xử lý. Viết cách kiểm trước khi đưa hệ thống trở lại phục vụ.

<details>
<summary>Lời giải L13-E3</summary>

Giữ môi trường khôi phục có kiểm soát. Đối chiếu nhật ký xử lý để phát hiện bản ghi cần áp lại quyết định, kiểm đúng phạm vi và phân quyền, rồi xác nhận tệp đã được xử lý trước khi dùng dữ liệu. Lưu kết quả kỹ thuật và người duyệt. Kiểm căn cứ giữ bản sao lưu và cách ngăn lặp theo quy định áp dụng.

</details>
