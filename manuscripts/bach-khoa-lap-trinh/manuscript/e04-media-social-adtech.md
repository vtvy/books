# E04 — Media, truyền phát, mạng xã hội và AdTech

## Bài toán mở đầu

Người xem ở mạng di động muốn chuyển chất lượng mà không đứng hình. Cùng lúc feed có nội dung bị báo cáo ở một máy chủ khác và hệ quảng cáo chỉ được đo theo quyền. Chương này nối media delivery với vòng đời nội dung và tín hiệu đo.

## Từ cách cũ đến cách hiện đại

Tải cả tệp và feed theo thời gian đơn giản. Media streaming tách encode, định dạng phân phối và lựa chọn chất lượng. Social feeds và AdTech tách xếp hạng, quản trị và consent để có thể giải thích quyết định.

## E04.01 — Audio, video và phân phối

Đo quality of experience và trace dữ liệu từ nội dung gốc đến người xem.

### E04.01.01 — Codec, container, transcoding và adaptive bitrate

Codec mã hóa audio/video, container gộp luồng và metadata. Transcoding tạo rendition khác về bitrate hoặc kích thước. Adaptive bitrate chọn phiên bản theo mạng và buffer. Chọn chiều dài segment và khả năng đổi loại stream. Khi người dùng đứng hình, tách thời gian tải manifest, segment, decode và buffer.

[RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)

### E04.01.02 — Live, WebRTC, latency và QoE

Live có độ trễ từ capture tới playback. WebRTC phù hợp nhiều luồng tương tác cần delay thấp với hợp đồng mạng theo spec. Streaming phân đoạn thường dễ dùng cache hơn, với độ trễ tùy thiết kế. QoE gồm thời gian bắt đầu, stall, hình và âm. Tăng buffer giảm giật lúc mạng yếu nhưng làm phản hồi trễ, nên chọn theo mục đích.

[RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)

### E04.01.03 — Metadata, phụ đề, quyền nội dung và CDN

Metadata giữ tiêu đề, ngôn ngữ, quyền và phiên bản. Phụ đề có timing, định dạng và khả năng trợ năng. CDN giúp cache theo đường dẫn và policy. Nếu quyền thay theo vùng hoặc ngày, xác định điểm kiểm quyền, tín hiệu cache và trường hợp đổi sau khi phát hành. Test nhiều ngôn ngữ với cùng nội dung và thời điểm.

[W3C WebVTT](https://www.w3.org/TR/webvtt1/) · [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216)

## E04.02 — Social graph, quảng cáo và quản trị nội dung

Feed và AdTech cần policy theo dữ liệu, quyền và đích phát.

### E04.02.01 — Feed, social graph, federation và moderation

Social graph giữ quan hệ và quyền thấy. Feed chọn ứng viên và xếp theo thời gian hoặc tín hiệu. Federation gửi hoạt động qua miền có chính sách khác nhau. Khi báo cáo, ghi nội dung, mốc và quyết định trong phạm vi quyền; xử lý ẩn ở miền mình khác yêu cầu phía khác gỡ. Có đường khiếu nại và rà quyền chia sẻ.

[ActivityPub](https://www.w3.org/TR/activitypub/) · [W3C ActivityStreams](https://www.w3.org/TR/activitystreams-core/)

### E04.02.02 — Ad auction, ad server, consent và attribution

Ad auction chọn ứng viên theo bid và quy tắc. Ad server phân phối theo điều kiện chiến dịch. Event impression hoặc click là kết quả quan sát có thời điểm. Consent và cấu hình hạn chế dữ liệu nào đi qua, attribution chọn cửa sổ và cách gán. Báo cáo cùng một giao dịch có thể khác tùy gán nguồn; giữ định nghĩa và xem trùng.

[IAB Tech Lab OpenRTB](https://iabtechlab.com/standards/openrtb/) · [W3C Privacy Principles](https://www.w3.org/TR/privacy-principles/)

## Buffer mua được bao nhiêu thời gian?

Trình phát có sẵn 12 giây video mã hóa ở 4 Mbit/s. Mạng chỉ tải thêm được 2 Mbit/s. Bỏ qua overhead và giả sử bitrate đều, mỗi giây phát tiêu hao ròng nửa giây buffer. Sau 24 giây bộ đệm sẽ cạn. Chuyển sớm sang rendition thấp hơn có thể duy trì phát liên tục. Với video trực tiếp cần tương tác, tăng buffer cũng làm người xem chậm hơn sự kiện thật.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ pipeline video với ba rendition, một mạng đổi bitrate và hai ngôn ngữ. Trace một báo cáo nội dung federation và một campaign có hạn chế đo.

**Đợt rà kỹ thuật:** Kiểm playback trên thiết bị, đối chiếu chuẩn phụ đề, giao thức media và policy dữ liệu.

**Đề cương gốc:** [E04 — Media, truyền phát, mạng xã hội và AdTech](../outline/e04-media-social-adtech.md).
