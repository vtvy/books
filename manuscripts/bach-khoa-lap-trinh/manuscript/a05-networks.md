# A05 — Mạng máy tính và giao thức Internet

## Bài toán mở đầu

Máy truy cập được website lúc dùng mạng công ty nhưng tải tệp lớn thì đứng. Máy khác nhận địa chỉ server cũ trong lần đổi vùng. Chương này chỉ cách kiểm từng lớp mà không nhầm phân giải tên, đường đi, truyền tải và xác thực.

## Từ cách cũ đến cách hiện đại

Kết nối điểm–điểm giải một liên kết. Chuyển mạch gói, định tuyến và giao thức phân lớp giúp nhiều mạng dùng chung hạ tầng. HTTP đưa contract ứng dụng trên các transport khác nhau, còn TLS và các cơ chế quản lý lưu lượng có trạng thái riêng.

## A05.01 — Link, IP, định tuyến và DNS

Trace tên và địa chỉ qua các lớp. Tạo giả thuyết trước khi kết luận tệp lớn gặp lỗi ở ứng dụng.

### A05.01.01 — Ethernet, Wi-Fi, địa chỉ, subnet và NAT

Ethernet hoặc Wi-Fi chuyển frame qua liên kết. Địa chỉ IP giúp định tuyến giữa các subnet. Máy dùng prefix và bảng route để quyết định gửi trực tiếp hay qua gateway. NAT ở biên có thể đổi địa chỉ và port nguồn, theo dõi trạng thái để trả dữ liệu về đúng host. Trace một request ghi IP:port trước và sau gateway, đồng thời tách địa chỉ link thay theo từng chặng.

[RFC 3022](https://www.rfc-editor.org/rfc/rfc3022) · [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122)

### A05.01.02 — IPv4/IPv6, routing và MTU

IPv4 và IPv6 định dạng địa chỉ và có cơ chế định tuyến, phân mảnh khác nhau. MTU giới hạn kích thước gói trên liên kết. Khi gói nhỏ đi qua, gói lớn rơi, xem Path MTU Discovery, thông báo ICMP và đường hầm giảm MTU. Kiểm bằng phép đo có kiểm soát, tránh quy lỗi đường tải cho DNS chỉ vì tìm thấy server vẫn chậm.

[RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) · [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201)

### A05.01.03 — Recursive DNS, TTL và negative cache

Resolver đệ quy hỏi hoặc dùng cache để trả tên. TTL ảnh hưởng thời gian giữ bản ghi. Negative cache có thể lưu kết quả tên không tồn tại. Sau khi đổi vùng, client đi qua các resolver khác có thể nhận địa chỉ khác cho tới lúc cache hết hạn. So kết quả từ authoritative và resolver, theo kèm TTL, thay vì chỉ thử từ một máy.

[RFC 1034](https://www.rfc-editor.org/rfc/rfc1034) · [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308)

Khi đã có địa chỉ IP và đường đi, vẫn còn ba câu hỏi riêng về truyền dữ liệu, danh tính máy bên kia và ý nghĩa của phản hồi ứng dụng.

## A05.02 — Transport, TLS và HTTP

Transport vận chuyển; TLS xác thực và bảo vệ kênh; HTTP mô tả giao tiếp ứng dụng.

### A05.02.01 — TCP, UDP, flow control và congestion control

TCP cung cấp luồng byte có thứ tự và phục hồi truyền theo giao thức. UDP gửi datagram, để ứng dụng thêm cơ chế cần thiết. Flow control tránh làm phía nhận quá tải. Congestion control điều chỉnh tải theo dấu hiệu mạng. Một kết nối chậm có thể do receiver window nhỏ, mất gói, ứng dụng không đọc kịp hoặc network queue. Xác định dấu hiệu theo từng giả thuyết.

[RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) · [RFC 768](https://www.rfc-editor.org/rfc/rfc768)

### A05.02.02 — TLS, chứng chỉ và phân giải sự cố kết nối

TLS thương lượng phiên và khóa, bảo vệ nội dung truyền và xác thực theo cấu hình. Client cần kiểm chuỗi chứng chỉ, tên host, hiệu lực và chính sách tin cậy. Một kết nối đã mã hóa không tự chứng minh endpoint là tên cần gọi nếu kiểm xác thực bị cấu hình sai. Tách lỗi DNS, TCP hoặc QUIC, TLS handshake và lỗi HTTP khi điều tra.

[RFC 8446](https://www.rfc-editor.org/rfc/rfc8446)

### A05.02.03 — HTTP/1.1, HTTP/2, HTTP/3 và QUIC

HTTP/1.1 và HTTP/2 có thể chạy trên TCP, với HTTP/2 phân stream ở lớp HTTP. Một đoạn TCP rơi có thể trì hoãn dữ liệu của nhiều stream dùng cùng kết nối tới khi được phục hồi. HTTP/3 dùng QUIC với stream có chuyển giao riêng, có thể giảm blocking giữa stream do loss, đồng thời chia sẻ congestion control và tài nguyên kết nối. Đo với lưu lượng đại diện thay vì suy rằng mọi trang sẽ nhanh hơn.

[RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) · [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114)

## Ví dụ có lời giải

Sau khi chuyển máy chủ, máy A nhận địa chỉ cũ với TTL còn 45 giây, máy B nhận địa chỉ mới. Ghi lại resolver và thời điểm của mỗi câu trả lời. Nếu A kết nối được tới địa chỉ cũ nhưng bị lỗi chứng chỉ, bằng chứng đó cho thấy ít nhất hai việc khác nhau: cache còn giữ bản ghi và endpoint cũ không đáp ứng yêu cầu xác thực. Xóa cache có thể che mất nguyên nhân thứ hai.

## Bài thực hành và tiêu chí kiểm chứng

Lập bản trace từ Wi-Fi đến gateway, resolver và server. Nêu dữ liệu cần thu nếu tệp lớn bị rơi, chứng chỉ không khớp tên và hai resolver trả địa chỉ khác. Giải thích ranh giới tái truyền giữa HTTP/2 và HTTP/3.

**Đợt rà kỹ thuật:** Đối chiếu RFC theo giao thức dùng trong lab, ghi topology và phân biệt loss đo được với giả thuyết.

**Đề cương gốc:** [A05 — Mạng máy tính và giao thức Internet](../outline/a05-networks.md).
