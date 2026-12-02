# F04 — SaaS, enterprise onboarding và quá trình chuyển hệ thống

## Bài toán mở đầu

Khách enterprise cần SSO, nhập dữ liệu lớn và dùng gói riêng. Dịch vụ đã có tenant khác. Chương này xem quyền cách ly, tùy biến, ghi phí và cutover khi chuyển từ hệ cũ.

## Từ cách cũ đến cách hiện đại

Cài riêng mỗi khách dễ phân ranh, nhưng tốn vận hành. SaaS dùng chung cần tenant model, entitlement và chuyển đổi có kiểm soát. Một số khách có thể vẫn dành riêng tầng dữ liệu hoặc ring.

## F04.01 — Kiến trúc sản phẩm nhiều khách hàng

Onboarding là chuỗi trạng thái của tenant, dữ liệu, danh tính, quyền và cơ chế thanh toán.

### F04.01.01 — Tenant isolation, customization và deployment rings

Pool chia sẻ tài nguyên, silo dành riêng, hybrid phối hợp hai cách. Tenant isolation là yêu cầu chạy, không phải tên deployment. Kiểm từ identity tới truy vấn, cache và log. Tùy biến qua cấu hình có schema. Ring đưa thay đổi theo nhóm có thể quan sát, với chính sách dừng. Test bằng hai tenant dùng cùng mã cục bộ và cùng API.

[AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)

### F04.01.02 — Entitlement, metering và billing theo mức dùng

Entitlement quyết định chức năng, metering thu lượng, billing biến lượng thành khoản theo gói và kỳ. Giữ ID, event time và đơn vị. Nếu event trùng hoặc đến muộn, policy xác định hợp nhất hoặc điều chỉnh kỳ. Đối chiếu hóa đơn về dữ liệu đã công nhận, giữ độ trễ và nguồn version pricing.

[Stripe Billing](https://docs.stripe.com/billing) · [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)

### F04.01.03 — SSO, SCIM, import và lifecycle khách hàng

SSO cho phép dùng IdP theo contract; SCIM hỗ trợ quản lý vòng đời danh tính. Mapping nhóm cần version và cách xử lý khi tên đổi. Import dữ liệu có validation, báo lỗi, staging và chứng cứ retry. Khi nhân viên rời tổ chức, thu hồi quyền mới theo profile, xác định session cũ và audit. Thiết kế tenant offboarding gồm export và retention khi áp dụng.

[RFC 7644 SCIM](https://www.rfc-editor.org/rfc/rfc7644) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)

### F04.01.04 — Legacy coexistence, reconciliation, cutover và rollback

Coexistence cho hệ cũ và mới vận hành cùng lúc theo nguồn có thẩm quyền. Đối soát record, tổng và ngoại lệ; chốt cutoff và điều kiện chuyển theo tenant. Rollback xét dữ kiện đã ghi ở hệ mới, tránh mất thay đổi sau thời điểm chuyển. Chọn đồng bộ tạm, forward fix hoặc chuyển lại dựa trên contract và bài diễn tập.

[Azure Strangler Fig](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)

## Hai khách hàng cùng có hóa đơn số 42

Khách hàng A và B đều có hóa đơn 42. Một bộ nhớ đệm dùng riêng số hóa đơn làm khóa có thể trả dữ liệu của A cho B. Lấy định danh khách hàng từ ngữ cảnh phiên đã xác thực, kiểm quyền đọc và tạo khóa theo cặp (khách hàng, hóa đơn). Trong kiểm thử, nạp hóa đơn của A trước rồi đọc hóa đơn của B trong phiên riêng. Kết quả phải chứa đúng số tiền của B.

## Bài thực hành và tiêu chí kiểm chứng

Thiết kế onboarding hai tenant, import có record trùng, cấu hình IdP, log metering và mock cutover. Chứng minh quyền chéo bị chặn và xác định nguồn sau rollback.

**Đợt rà kỹ thuật:** Rà hợp đồng SCIM/SSO, chạy test phân quyền và đối soát trước khi dùng làm hướng dẫn triển khai.

**Đề cương gốc:** [F04 — SaaS, enterprise onboarding và quá trình chuyển hệ thống](../outline/f04-saas-enterprise-adoption.md).
