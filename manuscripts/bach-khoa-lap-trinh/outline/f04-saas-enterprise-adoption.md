# F04 — SaaS, enterprise onboarding và quá trình chuyển hệ thống

- **Bàn giao khi viết:** Một kế hoạch triển khai có tenant model và kiểm tra cutover.
- **Mạch cũ → mới:** Một bản cài cho mỗi khách → SaaS dùng chung có quyền, cấu hình và hợp đồng vận hành.
- **Kiến thức nối sang:** [B02](b02-design-maintainability.md), [C03](c03-cloud-containers.md), [C06](c06-defense-privacy.md), [D01](d01-erp-foundations.md).

**Nguồn cấp chương.** [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html) · [RFC 7644 SCIM](https://www.rfc-editor.org/rfc/rfc7644)

## F04.01 — Kiến trúc sản phẩm nhiều khách hàng

**Nguồn cấp mục.** [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)

- **F04.01.01 Tenant isolation, customization và deployment rings.** Chọn mô hình pool/silo và kiểm chứng một truy cập chéo được chặn. [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)
- **F04.01.02 Entitlement, metering và billing theo mức dùng.** Đối chiếu sự kiện tính phí với gói và số liệu đã xử lý. [Stripe Billing](https://docs.stripe.com/billing) · [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)
- **F04.01.03 SSO, SCIM, import và lifecycle khách hàng.** Thiết kế onboarding và thu hồi quyền theo thay đổi nhân sự. [RFC 7644 SCIM](https://www.rfc-editor.org/rfc/rfc7644) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)
- **F04.01.04 Legacy coexistence, reconciliation, cutover và rollback.** Định nghĩa phép đối soát và điều kiện chuyển hệ theo từng tenant. [Azure Strangler Fig](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)
