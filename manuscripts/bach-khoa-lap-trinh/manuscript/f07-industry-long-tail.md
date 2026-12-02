# F07 — Các ngành ứng dụng mở rộng và phương pháp bổ sung ngành mới

## Bài toán mở đầu

Một nhóm muốn áp mô hình sách vào hệ quản lý giải đấu, kênh viện trợ và lưu trữ tòa soạn. Mỗi ngành có định danh, bằng chứng và nghĩa vụ công bố khác nhau. Chương này đưa mẫu khảo sát có thể lặp.

## Từ cách cũ đến cách hiện đại

Tự động hóa một nhiệm vụ giúp thấy lợi ích cục bộ. Mô hình ngành nối actor, quy trình và chuẩn trao đổi để tác giả không nhầm tài liệu vendor với luật hoặc mọi cách triển khai.

## F07.01 — Ngành dịch vụ, hoạt động cộng đồng và nội dung

Chọn tình huống, nguồn dữ liệu và lý do lưu theo từng ngành.

### F07.01.01 — Thể thao, giải đấu và wearable

Giải đấu có đội, lịch đấu, kết quả tạm và kết quả xác nhận. Wearable tạo mẫu đo có phương pháp, thiết bị và timestamp. Khi sửa tỷ số, phát sự kiện cập nhật thay vì làm mất bản ghi công bố trước. Định nghĩa độ trễ và quyền dữ liệu cá nhân, phân biệt dữ liệu theo dõi vận động và kết quả chính thức.

[Garmin FIT Protocol](https://developer.garmin.com/fit/protocol/) · [IPTC SportsML](https://iptc.org/standards/sportsml-g2/)

### F07.01.02 — Quyên góp, phi lợi nhuận và viện trợ

Phi lợi nhuận có cam kết tài trợ, điều kiện giải ngân, hoạt động và báo cáo. Một cam kết không đồng nghĩa đã chuyển tiền. Ghi nguồn, loại tiền, thời điểm và mục đích giới hạn. Báo cáo công khai có thể công bố tổng hợp và số đã đối soát, tránh chia quá mức chi tiết người nhận hỗ trợ.

[IATI Standard](https://iatistandard.org/en/iati-standard/)

### F07.01.03 — Báo chí, xuất bản, quyền nội dung và văn hóa

Tòa soạn và kho văn hóa có tác phẩm, edition, revision, ảnh và quyền sử dụng. Bản sửa có lý do, nguồn và thời điểm. Quyền phát hành khác theo vùng, kênh và thời gian. Trace khi ảnh bị thay, đâu là asset mới, bài hiện tại và bản đã được trích. Metadata hỗ trợ liên thông giữa kho và trình xem.

[IPTC NewsML-G2](https://iptc.org/standards/newsml-g2/) · [IIIF Presentation API](https://iiif.io/api/presentation/3.0/)

## F07.02 — Phương pháp lập hồ sơ ngành

Khi thêm ngành, mô tả ranh giới và điều kiện trước khi đặt mã chương.

### F07.02.01 — Actor, capability, process, document và invariant

Actor là bên hành động. Capability là khả năng nghiệp vụ. Process mô tả phối hợp, document giữ bằng chứng, invariant xác định điều cần luôn đúng. Ví dụ giải đấu, trọng tài xác nhận kết quả theo quy định, hệ công bố theo thời điểm, một trận chỉ có một kết quả chính thức hiệu lực. Viết ngoại lệ và nguồn dữ liệu có thẩm quyền trước khi vẽ sơ đồ.

[OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

### F07.02.02 — Chuẩn ngành, phạm vi pháp lý và dữ liệu thật–giả

Chuẩn trao đổi mô tả định dạng hoặc giao thức. Tài liệu minh họa cho một cách làm. Văn bản quy phạm có phạm vi, thẩm quyền và hiệu lực. Khi ví dụ cần dữ liệu, dùng fixture tổng hợp với giả định công khai, tránh sao thông tin cá nhân thật. Nếu luật hoặc thuật ngữ chưa xác định, gắn điểm chờ review theo địa phương.

[OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

## Đặc tả sức chứa cho một lớp học cộng đồng

Phòng có 20 ghế và 19 người đã xác nhận. Khi hai người đăng ký cùng lúc, quy tắc phân bổ cho phép một người nhận ghế cuối, người còn lại vào danh sách chờ. Hỏi người điều phối quyền ưu tiên, thời hạn giữ chỗ và cách xử lý hủy đăng ký. Các câu trả lời xác định trạng thái và thứ tự xét duyệt mà tác giả cần đưa vào hồ sơ ngành.

## Bài thực hành và tiêu chí kiểm chứng

Chọn ngành địa phương, mô tả 5 actor, 3 chứng từ, 2 invariant và một ngoại lệ. Tạo danh mục nguồn tách luật, chuẩn trao đổi và vendor.

**Đợt rà kỹ thuật:** Rà với người hiểu quy trình ngành, kiểm quyền dữ liệu và tham chiếu trực tiếp trước khi xuất bản.

**Đề cương gốc:** [F07 — Các ngành ứng dụng mở rộng và phương pháp bổ sung ngành mới](../outline/f07-industry-long-tail.md).
