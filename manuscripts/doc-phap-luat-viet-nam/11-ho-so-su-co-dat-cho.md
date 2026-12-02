**Đầu ra.** Lập hai nhật ký xử lý từ [đợt đặt chỗ của thư viện Mộc](../lo-trinh.html#tinh-huong-chung). Tách việc cung cấp dịch vụ khỏi đánh giá sự cố dữ liệu. Bài pháp luật dùng tình huống giả định, đối chiếu nguồn ngày 02/12/2026.

## L11.01 · Một buổi sáng có hai vấn đề

Ngày 2, một người dùng báo nhận hai email xác nhận cho cùng một khung. Nhật ký giao dịch đang được rà để xác định đặt chỗ có bị ghi hai lần không. Cùng ngày, nhóm thấy liên kết bảng chứa tên và email người đặt có quyền đọc từ bên ngoài lúc 09:10. Quyền được thu hồi lúc 09:18. Chưa có chứng cứ về ai đã mở hoặc tải bảng. Lập nhật ký riêng cho mỗi vấn đề và giữ mã chứng cứ thay vì chuyển tiếp bảng có thông tin cá nhân.

| Vấn đề | Đã xác định | Cần xác minh |
|---|---|---|
| Xác nhận đặt chỗ | Người dùng báo nhận hai email | Có một hay hai bản ghi đặt chỗ, điều khoản và mã giao dịch nào được xác nhận |
| Phạm vi dữ liệu | Quyền đọc bên ngoài được phát hiện và đã thu hồi | Khoảng thời gian liên kết mở, danh tính và lượt truy cập, loại dữ liệu, phát hiện vi phạm theo hồ sơ |

## L11.02 · Đọc hai nhóm nghĩa vụ theo câu hỏi

Với giao kết dịch vụ, kiểm nội dung người dùng đã xem, lựa chọn xác nhận và khả năng tải lại đúng phiên bản. Theo vụ việc, kiểm có khoản thu hay hoàn nào cần xử lý, giữ đủ chứng từ để biết ai thực hiện bước nào. Xem [L09 về giao dịch từ xa](09-giao-dich-tu-xa.md). Hệ thống đặt chỗ có thể gửi thông báo lặp dù giao dịch chỉ ghi một lần, nên thu cả log nghiệp vụ và bản người dùng nhận.

Với dữ liệu, xác định vai trò theo luồng xử lý, quyền của người nhận và các điều kiện làm phát sinh nghĩa vụ. Điều 23 Luật Bảo vệ dữ liệu cá nhân quy định khoản thời hạn và nghĩa vụ theo vai trò, phát hiện hành vi và tác động thuộc điều khoản. Giữ mốc 09:10 và 09:18 là hai sự kiện khác nhau. Nếu đánh giá có căn cứ xác định nghĩa vụ thông báo, ghi thời điểm phát hiện theo điều khoản, cơ quan, cách thông báo và nguồn chứng minh. [Luật Bảo vệ dữ liệu cá nhân, Điều 23](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/7/91qh.signed.pdf#page=13) · [Nghị định 356/2025/NĐ-CP](https://vanban.chinhphu.vn/?docid=216387&pageid=27160&typegroupid=4)

## L11.03 · Một phiếu ra quyết định có mức chắc chắn

Phiếu gồm hiện tượng, người xử lý, căn cứ có ngày, việc đã làm, dữ liệu thiếu, hạn rà lại và người có thẩm quyền quyết định. Tài liệu gốc được giữ có phân quyền. Bản làm việc dùng mã đặt chỗ và che thông tin cần bảo vệ. Dựng phần liên lạc cho khách từ tình trạng giao dịch đã xác minh, có bước liên hệ riêng thay vì đưa tên hoặc email vào báo cáo mở. [E13](../tieng-anh-va-ielts/13-thong-bao-thay-doi-dat-cho.html) tập cách chuyển nội dung đã kiểm sang lời nhắn.

### Bài L11-E1 · Số email có phải số giao dịch

Hai email cùng nhắc một mã đặt. Cần giữ gì trước khi xác nhận khách chỉ có một lượt?

<details>
<summary>Lời giải L11-E1</summary>

Giữ hai email và thời điểm gửi, kiểm mã đặt, trạng thái trong sổ và mã giao dịch thanh toán nếu có. Đối chiếu sổ thao tác với hạn mức của khung để biết có lần tạo lặp hay chỉ gửi lặp. Khi hồ sơ đủ, thông báo đúng số lượt và hướng xử lý. [W11 về bất biến đặt chỗ](../web-va-ung-dung/11-dat-cho-dung-cho.html)

</details>

### Bài L11-E2 · Câu kết luận quá sớm

Một báo cáo nội bộ ghi “09:18 toàn bộ bảng đã bị tải xuống”. Chỉ ra cần sửa phần nào.

<details>
<summary>Lời giải L11-E2</summary>

09:18 chỉ xác nhận việc thu hồi quyền theo đề bài. Lời viết phù hợp hơn là “Phát hiện quyền đọc bên ngoài lúc 09:10 và thu hồi lúc 09:18; đang kiểm lượt truy cập và tải xuống”. Giữ loại quyền và nguồn log để truy vết, rồi tiếp tục đánh giá nghĩa vụ và mức tác động.

</details>

### Bài L11-E3 · Tính thử với giả định rõ

Giả sử sau khi xác minh, báo cáo kết luận đơn vị thuộc vai trò và điều kiện thông báo của khoản 1 Điều 23, phát hiện hành vi lúc 09:10 ngày 02/12. Tính mốc 72 giờ theo cùng múi giờ.

<details>
<summary>Lời giải L11-E3</summary>

Mốc là 09:10 ngày 05/12. Thời hạn phát sinh theo giả định đã cho, không lấy giờ thu hồi 09:18 để tính. Khi làm thật, người phụ trách kiểm cả vai trò, mốc phát hiện, căn cứ tác động và kênh gửi thông báo theo quy định áp dụng. Ghi người duyệt, thời điểm gửi và bằng chứng tiếp nhận.

</details>
