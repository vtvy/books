# D01 — ERP, dữ liệu chủ và quy trình doanh nghiệp

## Bài toán mở đầu

Công ty có hai chi nhánh cùng mua giấy in. Kho Bắc nhận 60 hộp trong đơn mua 100 hộp, kho Nam dùng đơn vị thùng, còn hóa đơn của nhà cung cấp đòi thanh toán đủ 100 hộp. Nếu dùng một trạng thái “đã mua”, kế toán không biết phần nào đã nhận, kho không biết số lượng còn lại và người bán hàng không biết hàng nào có thể hứa cho khách. Ta sẽ theo dấu chứng từ, trạng thái và dữ liệu chủ qua các phân hệ.

## Từ cách cũ đến cách hiện đại

Các bảng tính riêng giúp từng phòng làm việc ngay, nhưng cùng mặt hàng có thể tồn tại nhiều mã và nhiều nghĩa. ERP tích hợp quy trình bằng các dữ liệu chủ và các tham chiếu có kiểm soát. Phần mềm có thể dùng chung một nền hoặc có các mô-đun tích hợp qua hợp đồng. Với cả hai cách, cần xác định ai sở hữu dữ liệu, quy tắc theo pháp nhân và trạng thái nào thuộc chứng từ nào. Tích hợp có giá trị khi số liệu có thể truy ngược đến nghiệp vụ, thay vì chỉ sao chép nhiều bản sang một màn hình.

## D01.01 — Cấu trúc doanh nghiệp và dữ liệu chủ

Trước khi ghi chứng từ, chuẩn hóa dữ liệu nhận diện và tìm nơi đặt quy tắc theo ngày hiệu lực. Cùng một đối tác có thể đổi địa chỉ hoặc đóng vai trò khác ở từng pháp nhân.

### D01.01.01 — Pháp nhân, chi nhánh, kỳ và tiền tệ

Pháp nhân là ranh giới tổ chức quan trọng cho nghĩa vụ tài chính trong mô hình của chương. Chi nhánh là chiều tổ chức hoặc vận hành, có thể thuộc cùng pháp nhân hoặc khác theo cách doanh nghiệp được tổ chức. Thiết kế giả định kho Bắc và Nam thuộc cùng công ty. Cùng một kho có thể có lịch làm việc riêng, trong khi kỳ và tiền tệ báo cáo thuộc sổ của công ty. Một giao dịch ngoại tệ cần lưu số gốc, đơn vị tiền, tỷ giá theo chính sách và số quy đổi, với nghĩa của từng mốc. Quyền đọc có thể theo chi nhánh, còn quyền khóa kỳ cần theo phạm vi sổ. Khi phát sinh điều chuyển giữa pháp nhân, xem như luồng khác tùy hợp đồng và chính sách.

[Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

### D01.01.02 — Customer, supplier, item, UoM và cutover

Hồ sơ customer và supplier có thể bắt nguồn từ cùng một party, nhưng trạng thái tín dụng của khách và điều khoản trả tiền cho nhà cung cấp thuộc các quan hệ khác nhau. Mã item đại diện hàng được quản lý. Đơn vị mua, bán và lưu kho có thể khác. Với quy ước 1 thùng bằng 12 hộp, ghi số nhập theo đơn vị nguồn và số quy đổi về đơn vị kho, kèm quy tắc làm tròn phù hợp. Khi cutover, tạo bảng ánh xạ mã cũ sang định danh mới, phân loại bản trùng, truy được nguồn và có cách xử lý hồ sơ chưa ghép. Tách quyết định gộp hồ sơ cần người duyệt khỏi việc import có thể lặp lại.

[Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

### D01.01.03 — Quyền theo vai trò, phê duyệt và audit trail

Người nhập nhà cung cấp có thể cần quyền đề xuất tài khoản nhận tiền. Người duyệt thay đổi tài khoản và người duyệt thanh toán có thể là vai trò khác theo quy trình kiểm soát. Ràng buộc phải kiểm cả hành động, đối tượng và phạm vi pháp nhân hoặc đơn vị. Audit trail nên ghi trước/sau, người đề xuất, người phê duyệt, thời điểm, lý do, chứng từ và bản quy tắc, cùng cách chỉnh sai mà vẫn giữ lịch sử. Che hoặc giới hạn trường nhạy cảm tùy vai trò. Tình huống cần kiểm tra là người vừa sửa tài khoản nhà cung cấp có thể tự duyệt hoặc trả tiền cho hồ sơ đó hay không.

[NIST RBAC](https://csrc.nist.gov/projects/role-based-access-control) · [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

## D01.02 — Procure-to-pay và order-to-cash

Procure-to-pay theo luồng mua và phải trả. Order-to-cash theo luồng bán và phải thu. Hai luồng gặp nhau ở kho, tài chính và dữ liệu chủ nhưng có chứng từ với mục tiêu riêng.

### D01.02.01 — Requisition, PO, nhận hàng và đối chiếu ba bên

Yêu cầu mua ghi nhu cầu, budget hoặc trung tâm chi phí. Purchase order gửi cam kết hoặc đề nghị mua theo điều khoản đã duyệt. Phiếu nhận ghi số lượng và tình trạng đã nhận. Hóa đơn ghi yêu cầu thanh toán của nhà cung cấp. Đối chiếu ba bên lấy đơn mua, nhận hàng và hóa đơn làm căn cứ. Nếu đơn 100, nhận 60 và hóa đơn 100, luồng mẫu ghi ngoại lệ 40, giữ hóa đơn chờ quyết định hoặc ghi phần đủ điều kiện theo chính sách. Lần nhận tiếp theo bổ sung chứng từ có định danh riêng. Chi phí vận chuyển có thể phân bổ theo lượng, trọng lượng hoặc giá trị. Phải giữ cách tính và nguồn nếu số liệu cần kiểm chứng.

[Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)

### D01.02.02 — Báo giá, đơn bán, giao hàng và công nợ

Báo giá có thời hạn và phiên bản. Đơn bán chốt snapshot giá, địa chỉ và điều khoản. Giao từng phần cập nhật số đã giao độc lập với số đặt và số đã lập hóa đơn. Hãy theo dõi một đơn 10 hàng. Kho giao 6, phần 4 còn lại được hai bên hủy và đơn không thể coi là giao đủ 10. Công nợ phát sinh theo chính sách ghi nhận của giao dịch. Thu tiền có thể gán cho một hoặc nhiều hóa đơn, hoặc giữ dưới dạng khoản nhận chưa phân bổ. Dùng mã chứng từ liên kết điều chỉnh thay cho ghi đè và giữ lý do hủy phần còn lại.

[Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)

### D01.02.03 — CRM, hợp đồng, SLA và dịch vụ sau bán

CRM theo lead và cơ hội đến lúc chốt hoặc thất bại. Hợp đồng có phiên bản, thời hạn và điều kiện phục vụ. Một ticket sau bán cần tham chiếu đúng sản phẩm, hợp đồng, quyền được hỗ trợ và phạm vi. SLA phải nói rõ mốc bắt đầu đo, điều kiện tạm dừng và hành động escalation. Ví dụ khách gửi ticket ngoài giờ, đồng hồ SLA trong bài mẫu bắt đầu ở giờ làm tiếp theo nếu hợp đồng dùng lịch hỗ trợ. Thu hồi quyền dịch vụ khi hết hợp đồng cần giữ những chứng từ lịch sử còn nghĩa vụ lưu.

[Odoo CRM](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/crm.rst) · [Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst)

## Từ đơn mua 100 hộp đến quyết định trả tiền

Đơn PO-01 duyệt 100 hộp với giá giả lập 20.000 đồng/hộp. Phiếu nhận ghi 60 hộp. Hóa đơn đòi 2.000.000 đồng. Theo chính sách mẫu chỉ duyệt phần đã nhận, 1.200.000 đồng đủ điều kiện và 800.000 đồng chờ xác minh. Khi nhận thêm 40 hộp, kho lập phiếu nhận thứ hai. Kế toán ghép hai phiếu với cùng hóa đơn. Nếu gửi lại phiếu thứ hai, đối soát theo mã phiếu phải giữ tổng đã nhận ở 100.

## Bài thực hành và tiêu chí kiểm chứng

Lập context map cho Purchase, Warehouse, Sales, Finance và CRM. Dựng ba chứng từ cho PO 100 hộp, nhận 60, hóa đơn 100. Đổi đơn vị kho sang thùng nhưng bảo toàn tổng bằng đơn vị gốc. Viết hai nhánh giải quyết phần 40 chưa nhận, mỗi nhánh có actor, quyền, trạng thái cuối và chứng từ. Với một nhà cung cấp xuất hiện dưới hai mã cũ, ghi phương án kiểm tra trùng và bộ nhận diện sau cutover.

**Đợt rà kỹ thuật:** Đối chiếu quy trình mẫu với tài liệu triển khai và chính sách giả định của doanh nghiệp. Nếu đưa ví dụ pháp lý, ghi riêng thẩm quyền và hiệu lực.

**Đề cương gốc:** [D01 — ERP, dữ liệu chủ và quy trình doanh nghiệp](../outline/d01-erp-foundations.md).
