# D17 — Dịch vụ khách hàng, quản trị nội dung và tự động hóa marketing

## Bài toán mở đầu

Khách gửi yêu cầu lúc cuối tuần, người trực gắn bài hướng dẫn đang nháp, còn hệ marketing chuẩn bị gửi chiến dịch cho khách vừa hủy đăng ký. Ba luồng cần chốt state và bằng chứng ở thời điểm quyết định.

## Từ cách cũ đến cách hiện đại

Hộp thư và trang nội dung tĩnh ít bước, nhưng quyền, phân công và lịch sử dễ bị nhầm. Ticket, CMS và marketing automation giữ vòng đời và ghi để kiểm dữ liệu theo thời gian.

## D17.01 — Support, content lifecycle và marketing operations

Tách ticket, nội dung và thông điệp gửi. Dùng phiên bản và consent có thẩm quyền để điều phối.

### D17.01.01 — Ticket, triage, SLA, escalation và knowledge base

Ticket ghi sự việc, bằng chứng, trạng thái, owner và ưu tiên. Triage xét tác động. SLA nêu mốc bắt đầu, lịch và trạng thái tạm dừng, như chờ khách nếu hợp đồng cho phép. Escalation xác định người nhận và hành động. Knowledge base cần bài hiện hành, từ khóa và chủ sở hữu để áp đúng trường hợp.

[Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst)

### D17.01.02 — CMS/DAM, revision, preview, approval và publish

CMS quản lý cấu trúc và revision. DAM quản lý tệp, quyền, metadata và biến thể. Preview hiển thị bản được chọn, cần giới hạn truy cập. Approval duyệt phiên bản cụ thể, publish đổi bản phục vụ. Khi sửa nháp sau duyệt, không tự public bản mới. Cache invalidation và rollback giữ khả năng đưa lại bản hợp lệ có dấu vết.

[Drupal User Guide](https://www.drupal.org/docs/user_guide/en/index.html)

### D17.01.03 — Segment, workflow campaign, unsubscribe và attribution

Segment là tập khách theo điều kiện tại lúc chọn. Workflow tính bước follow-up. Trước lúc gửi, kiểm lại consent hoặc suppression theo quy tắc và kênh. Unsubscribe cần có hiệu lực theo phạm vi áp dụng và audit. Attribution đặt mốc, cửa sổ và quyền dữ liệu; số chuyển đổi theo mô hình gán nguồn có thể khác số thực nếu thiếu nhận diện.

[Odoo Marketing Automation](https://github.com/odoo/documentation/blob/19.0/content/applications/marketing/marketing_automation.rst) · [RFC 8058](https://www.rfc-editor.org/rfc/rfc8058)

## Khách rời danh sách sau khi chiến dịch đã xếp hàng

09:00 chiến dịch chọn 500 địa chỉ đủ điều kiện. 09:10 có 7 người hủy đăng ký. Nếu chưa phát thư, 09:15 hệ kiểm suppression mới nhất trước khi gửi. Giả sử không có thay đổi nào khác, tối đa 493 địa chỉ còn đủ điều kiện. Ghi số được chọn, số bị loại và số gửi thành công thành ba chỉ số; lỗi giao thư có thể khiến số cuối còn nhỏ hơn 493.

## Bài thực hành và tiêu chí kiểm chứng

Trace SLA qua cuối tuần và thời gian chờ khách; thử hai revision khi publish; xác nhận khách unsubscribe sau lúc vào segment bị loại trước khi gửi.

**Đợt rà kỹ thuật:** Đối chiếu chính sách consent, khung pháp lý và cache theo cấu hình. Dùng dữ liệu mẫu.

**Đề cương gốc:** [D17 — Dịch vụ khách hàng, quản trị nội dung và tự động hóa marketing](../outline/d17-support-content-business.md).
