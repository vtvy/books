# D01 — ERP, dữ liệu chủ và quy trình doanh nghiệp

- **Bàn giao khi viết:** Context map ERP và trace từ yêu cầu mua đến thanh toán.
- **Mạch cũ → mới:** Sổ và bảng tính rời → ERP dùng chung dữ liệu chủ → tích hợp theo contract và quyền.
- **Kiến thức nối sang:** [B02](b02-design-maintainability.md), [B04](b04-backend-api.md), [B08](b08-relational-data.md).

**Nguồn cấp chương.** [SAP What Is ERP](https://www.sap.com/resources/what-is-erp) · [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

## D01.01 — Cấu trúc doanh nghiệp và dữ liệu chủ

**Nguồn cấp mục.** [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

- **D01.01.01 Pháp nhân, chi nhánh, kỳ và tiền tệ.** Đặt dữ liệu dùng chung và quy tắc riêng của từng công ty. [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)
- **D01.01.02 Customer, supplier, item, UoM và cutover.** Đặt chính sách dedup, quy đổi đơn vị và nhận diện nguồn. [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)
- **D01.01.03 Quyền theo vai trò, phê duyệt và audit trail.** Trace thay đổi dữ liệu chủ qua phân tách nhiệm vụ. [NIST RBAC](https://csrc.nist.gov/projects/role-based-access-control) · [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

## D01.02 — Procure-to-pay và order-to-cash

**Nguồn cấp mục.** [Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)

- **D01.02.01 Requisition, PO, nhận hàng và đối chiếu ba bên.** Xử lý nhận một phần, hóa đơn chênh và phân bổ chi phí. [Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)
- **D01.02.02 Báo giá, đơn bán, giao hàng và công nợ.** Trace đơn tách nhiều lô, hủy phần còn lại và ghi nhận thu tiền. [Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)
- **D01.02.03 CRM, hợp đồng, SLA và dịch vụ sau bán.** Nối lead, opportunity, contract, ticket và escalation. [Odoo CRM](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/crm.rst) · [Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst)
