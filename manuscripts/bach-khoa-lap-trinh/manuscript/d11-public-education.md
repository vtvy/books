# D11 — GovTech, pháp lý, giáo dục và thư viện

## Bài toán mở đầu

Một người nộp hồ sơ công, cần kiểm bản đã ký sau khi sửa một trường. Cùng lúc trường học muốn nối công cụ bài tập bên ngoài với sổ điểm, còn thư viện cần công bố metadata. Các hệ đều trao đổi hồ sơ nhưng có thẩm quyền và vòng đời khác nhau.

## Từ cách cũ đến cách hiện đại

Quầy giấy và sổ nội bộ xử lý trực tiếp được nhưng khó audit và liên thông. Dịch vụ số giữ bản theo phiên bản, dùng chuẩn trao đổi và catalog, đồng thời cần quyền và chính sách lưu.

## D11.01 — Dịch vụ công, hồ sơ và dữ liệu mở

Dịch vụ công và legal systems phải liên kết chứng cứ với quy trình hiện hành.

### D11.01.01 — Định danh, hồ sơ, chữ ký và phê duyệt

Định danh gắn hồ sơ với người hoặc tổ chức và quyền. Khi nộp, giữ phiên bản, giờ nhận và mã theo dõi. Sửa sau nộp có thể tạo phiên bản mới hoặc yêu cầu bổ sung theo quy trình. Chữ ký gắn với nội dung và bằng chứng, còn phê duyệt là quyết định có thẩm quyền. Thu hồi cần lý do, chủ thể và mốc rõ.

[OECD Digital Government](https://www.oecd.org/en/topics/digital-government.html) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

### D11.01.02 — Open data, licensing và lưu trữ bản ghi

Open data có thể chia sẻ nếu phân loại và điều khoản cho phép. Catalog ghi nguồn, bản cập nhật, chu kỳ và license. Lưu trữ bản ghi xác định retention, phiên bản và khả năng truy. Dataset đã sửa schema cần changelog để consumer hiểu biến động. Đánh giá khả năng tái định danh trước khi công bố thông tin tổng hợp nhạy cảm.

[OECD Digital Government](https://www.oecd.org/en/topics/digital-government.html) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

### D11.01.03 — LegalTech, evidence, retention và hợp đồng điện tử

Luồng ký giữ ai được mời, ai đã ký và kết quả. Bộ chứng cứ cần nội dung, mốc, chứng thực và lịch sử đủ xác minh theo phạm vi áp dụng. Retention xác định nơi lưu, quyền, thời điểm và yêu cầu giữ liên quan tranh chấp. Tách trạng thái hợp đồng khỏi trạng thái ký, vì còn điều kiện có hiệu lực khác ở từng trường hợp.

[UNCITRAL Electronic Commerce](https://uncitral.un.org/en/texts/ecommerce)

## D11.02 — EdTech, thư viện và xuất bản tri thức

Giáo dục và thư viện cần phân biệt bản ghi chính thức, telemetry học tập và quyền nội dung.

### D11.02.01 — SIS, LMS, roster và assessment

SIS giữ hồ sơ học viên, lớp, đăng ký và điểm chính thức theo thiết kế. LMS điều phối bài học, bài nộp và hoạt động. Roster đồng bộ dữ liệu lớp, assessment có lần làm, rubric và quyền cập nhật điểm. Điểm tự chấm có thể vào hàng chờ duyệt trước khi ghi sổ. Tách dữ liệu dùng học tập khỏi hồi cứu hành vi theo chính sách riêng tư.

[1EdTech Standards](https://www.1edtech.org/standards)

### D11.02.02 — LTI, xAPI, credential và liên thông học tập

LTI hỗ trợ tích hợp công cụ học với launch và ngữ cảnh theo phiên bản. xAPI biểu diễn sự kiện trải nghiệm theo cấu trúc. Credential mô tả thành tích theo issuer và bằng chứng. Trace launch, chấm bài và truyền kết quả, rồi kiểm một lần gửi lại. Đặt cách xử lý khi roster hoặc ứng dụng ngoài dùng ID khác.

[1EdTech LTI](https://www.1edtech.org/standards/lti) · [ADL xAPI](https://github.com/adlnet/xAPI-Spec)

### D11.02.03 — Catalog, metadata, quyền mượn và lưu trữ số

Catalog thư viện có metadata như tác giả, ấn bản và chủ đề. Bản số có quyền đọc hoặc mượn theo license và thông tin thời hạn. Ingest kiểm định dạng, metadata và khả năng truy. Thu hồi quyền mượn theo hợp đồng nhưng lưu provenance về phép truy cập. Với bản có sửa, giữ định danh ấn bản và phiên bản file để trích dẫn.

[Library of Congress MARC](https://www.loc.gov/marc/) · [W3C EPUB](https://www.w3.org/TR/epub-33/)

## Tách bản đã ký khỏi bản đang sửa

Hồ sơ H6 được nộp với tài liệu v1 và bằng chứng ký gắn nội dung v1. Người nộp bổ sung một trang thành v2. Hệ thống lưu quan hệ thay thế và áp quy trình phê duyệt cho phiên bản cần xét. Người duyệt mở v2 thấy trạng thái ký tương ứng của v2. Kiểm tra ngược từ chữ ký cũ phải tìm được đúng nội dung v1. Yêu cầu hiệu lực thực tế phụ thuộc loại hồ sơ và cơ quan tiếp nhận.

## Bài thực hành và tiêu chí kiểm chứng

Thiết kế vòng đời hồ sơ công có sửa và ký lại. Thêm ví dụ LTI launch và báo điểm, rồi thiết kế metadata cho tập dữ liệu công khai.

**Đợt rà kỹ thuật:** Rà yêu cầu pháp lý theo phạm vi, kiểm version chuẩn và nhóm quyền đọc từng loại hồ sơ.

**Đề cương gốc:** [D11 — GovTech, pháp lý, giáo dục và thư viện](../outline/d11-public-education.md).
