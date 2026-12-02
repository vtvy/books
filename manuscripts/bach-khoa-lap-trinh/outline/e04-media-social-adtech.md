# E04 — Media, truyền phát, mạng xã hội và AdTech

- **Bàn giao khi viết:** Trace nội dung từ ingest đến delivery, kiểm duyệt và đo lường.
- **Mạch cũ → mới:** Tải nguyên tệp và feed tuần tự → adaptive streaming, ranking và phân phối theo chính sách.
- **Kiến thức nối sang:** [A05](a05-networks.md), [B09](b09-specialized-stores.md), [C07](c07-data-engineering.md), [C08](c08-ml-engineering.md).

**Nguồn cấp chương.** [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [ActivityPub](https://www.w3.org/TR/activitypub/)

## E04.01 — Audio, video và phân phối

**Nguồn cấp mục.** [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)

- **E04.01.01 Codec, container, transcoding và adaptive bitrate.** Theo dấu một video qua encode, package và chuyển bitrate. [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)
- **E04.01.02 Live, WebRTC, latency và QoE.** So dạng trễ và đánh đổi buffering theo tương tác. [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)
- **E04.01.03 Metadata, phụ đề, quyền nội dung và CDN.** Thiết kế phát lại nhiều ngôn ngữ và quyền theo vùng. [W3C WebVTT](https://www.w3.org/TR/webvtt1/) · [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216)

## E04.02 — Social graph, quảng cáo và quản trị nội dung

**Nguồn cấp mục.** [ActivityPub](https://www.w3.org/TR/activitypub/) · [IAB Tech Lab OpenRTB](https://iabtechlab.com/standards/openrtb/)

- **E04.02.01 Feed, social graph, federation và moderation.** Trace xử lý báo cáo và giới hạn chia sẻ qua biên hệ thống. [ActivityPub](https://www.w3.org/TR/activitypub/) · [W3C ActivityStreams](https://www.w3.org/TR/activitystreams-core/)
- **E04.02.02 Ad auction, ad server, consent và attribution.** Tách sự kiện phân phối, đo lường và quyền xử lý dữ liệu. [IAB Tech Lab OpenRTB](https://iabtechlab.com/standards/openrtb/) · [W3C Privacy Principles](https://www.w3.org/TR/privacy-principles/)
