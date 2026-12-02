# A05 — Mạng máy tính và giao thức Internet

- **Bàn giao khi viết:** Sơ đồ gói tin từ thiết bị đến ứng dụng và bảng lỗi theo lớp.
- **Mạch cũ → mới:** Liên kết điểm–điểm → chuyển mạch gói và phân lớp → giao thức phục vụ web và mobile.
- **Kiến thức nối sang:** [A03](a03-representations-hardware.md), [A04](a04-os-storage.md).

**Nguồn cấp chương.** [IETF Internet Host Requirements](https://www.rfc-editor.org/rfc/rfc1122)

## A05.01 — Link, IP, định tuyến và DNS

**Nguồn cấp mục.** [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) · [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)

- **A05.01.01 Ethernet, Wi-Fi, địa chỉ, subnet và NAT.** Theo dõi cách địa chỉ nguồn đổi qua cổng ra. [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022) · [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122)
- **A05.01.02 IPv4/IPv6, routing và MTU.** Tìm nhánh hỏng khi gói nhỏ đi qua còn gói lớn bị rơi. [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) · [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201)
- **A05.01.03 Recursive DNS, TTL và negative cache.** Giải thích hai máy có thể thấy hai bản ghi trong lúc chuyển vùng. [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034) · [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308)

## A05.02 — Transport, TLS và HTTP

**Nguồn cấp mục.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000)

- **A05.02.01 TCP, UDP, flow control và congestion control.** Tách quá tải bộ đệm phía nhận khỏi tắc nghẽn đường truyền. [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) · [RFC 768](https://www.rfc-editor.org/rfc/rfc768)
- **A05.02.02 TLS, chứng chỉ và phân giải sự cố kết nối.** Mô tả ranh giới giữa mã hóa kênh và xác thực endpoint. [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446)
- **A05.02.03 HTTP/1.1, HTTP/2, HTTP/3 và QUIC.** Giải thích độ trễ khi mất một gói trong kết nối nhiều stream. [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) · [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114)
