**Đầu ra.** Dựng nhật ký thời gian, bảng vai trò và phiếu tra nghĩa vụ từ một sự cố giả định. Các nguồn được đối chiếu ngày 02/12/2026. Áp dụng thực tế cần kiểm tình tiết, văn bản và quy trình đang có hiệu lực.

## L07.01 · Xác định ai quyết định và ai thực hiện

Một nhóm quản lý thư viện chọn trường dữ liệu và mục đích thu danh sách đặt chỗ. Một nhà cung cấp lưu dữ liệu theo hợp đồng. Khi mô tả vai trò, đọc định nghĩa pháp luật và đối chiếu với ai quyết định mục đích, phương tiện hoặc xử lý dữ liệu theo yêu cầu. Một nhà cung cấp có thể làm nhiều việc với vai trò khác nhau. Vẽ từng mục đích và luồng thay vì gán một nhãn chung cho cả tổ chức. Với mỗi luồng, ghi hệ thống, người có quyền, căn cứ, thời hạn lưu, nơi chuyển và điều kiện xóa.

## L07.02 · Giữ đồng hồ và căn cứ

09:00 ngày 01/12, nhân viên thấy liên kết chia sẻ bảng dữ liệu mở ngoài nhóm. 09:07 thu hồi liên kết. 09:40 xuất nhật ký quyền và kênh chia sẻ. 10:15 phát hiện có lượt truy cập bên ngoài nhưng chưa xác định người xem đã tải xuống. Ghi thời điểm quan sát và thời điểm xác định hành vi, bằng chứng của từng mốc, phạm vi tạm tính và ai cần biết. Ưu tiên thu hồi quyền, bảo toàn bằng chứng, giữ một đầu mối ghi hồ sơ và cập nhật kết luận khi dữ kiện đổi.

Khoản 1 Điều 23 Luật Bảo vệ dữ liệu cá nhân quy định thông báo cho cơ quan chuyên trách trong thời hạn chậm nhất 72 giờ kể từ khi phát hiện hành vi vi phạm trong trường hợp, vai trò và mức tác động được điều khoản nêu. Bên xử lý khi phát hiện hành vi có nghĩa vụ thông báo kịp thời cho bên kiểm soát hoặc bên kiểm soát và xử lý. Tra cả nghĩa vụ lập biên bản, quy định chi tiết và cách liên hệ. Khi chưa rõ vụ việc có thuộc diện thông báo, giao ngay người xác định phạm vi và mốc, ghi lý do và duy trì tiến độ xử lý. [Luật 91/2025/QH15, Điều 23](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf#page=13) · [Nghị định 356/2025/NĐ-CP](https://vanban.chinhphu.vn/?docid=216387&pageid=27160&typegroupid=4)

## L07.03 · Báo cáo sự kiện đã biết và dữ kiện còn thiếu

Biên bản diễn tập có sáu dòng: hệ thống và phạm vi, loại dữ liệu, đối tượng có thể bị tác động, diễn tiến, hành động giảm thiểu, chủ hồ sơ và bước tiếp. Ví dụ ghi “nhật ký ghi nhận hai lần truy cập từ ngoài nhóm”, sau đó ghi riêng “cần xác minh danh tính và tải xuống”. Chỉ chia sẻ bản cần thiết cho từng bên và lưu bản gốc ở kho có quyền hạn.

### Bài L07-E1 · Nhà cung cấp biết trước

Đơn vị lưu trữ thuê ngoài nhận cảnh báo trước nhóm thư viện, và theo giả định chỉ thực hiện xử lý theo yêu cầu. Ghi việc cần làm ngay.

<details>
<summary>Lời giải L07-E1</summary>

Xác định vai trò với đúng luồng xử lý. Trong giả định này, thông báo kịp thời cho bên kiểm soát hoặc bên kiểm soát và xử lý, cung cấp mốc, phạm vi tạm tính và dữ kiện còn thiếu. Cùng bảo toàn log và xem điều khoản hợp đồng về phối hợp. Bên nhận đánh giá nghĩa vụ của mình theo căn cứ tương ứng.

</details>

### Bài L07-E2 · Tính thời hạn cho giả định rõ

Giả sử bên có nghĩa vụ phát hiện hành vi thuộc khoản 1 Điều 23 lúc 09:00 ngày 01/12, cùng múi giờ trong toàn bài. Mốc 72 giờ là lúc nào?

<details>
<summary>Lời giải L07-E2</summary>

09:00 ngày 04/12 trong giả định. Đây là phép tính từ mốc phát hiện đã cho. Hồ sơ thực tế cần căn cứ cho mốc ghi, xác định vai trò, phạm vi tác động, quy trình thông báo và người có thẩm quyền. Mốc thu hồi liên kết là sự kiện khác trong nhật ký.

</details>

### Bài L07-E3 · Viết lại kết luận vội

Biên bản ghi “mọi người đã thấy bảng và tải hết”. Căn cứ hiện có chỉ là hai lượt truy cập ngoài nhóm. Viết lại.

<details>
<summary>Lời giải L07-E3</summary>

Ghi “đã xác định hai lượt truy cập từ ngoài nhóm theo nhật ký đã lưu, đang kiểm người truy cập và việc tải xuống”. Theo dõi tên nguồn log, khung giờ và chính sách lưu. Biên bản mới giữ ranh giới giữa sự kiện, suy luận và điều cần xác minh, đồng thời đủ rõ để người phụ trách tiếp tục xử lý.

</details>
