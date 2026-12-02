# D06 — Manufacturing, MES, chất lượng và quản lý tài sản

## Bài toán mở đầu

Nhà máy đang chạy lệnh M01, nhưng kỹ sư phát hành BOM mới và công nhân báo một lô đầu vào bị lỗi. Chương này theo dấu từ kế hoạch vật tư đến lệnh thực tế và truy xuất chất lượng.

## Từ cách cũ đến cách hiện đại

Bảng định mức và lịch thủ công giữ được việc ở một dây chuyền nhỏ. MRP quy chiếu nhu cầu với vật tư và thời gian. MES ghi thực tế tại xưởng, tạo khả năng so sai lệch và truy nguồn với ERP.

## D06.01 — Hoạch định và thực thi sản xuất

Mỗi cấp hoạch định và thực thi giữ phiên bản, số lượng và dấu vết riêng. Đối chiếu các cấp bằng lệnh và mã lô.

### D06.01.01 — BOM, routing, work center, MRP và capacity

BOM liệt kê thành phần và định mức, routing liệt kê chuỗi thao tác, work center biểu diễn nơi và năng lực xử lý. MRP phân rã nhu cầu qua BOM, xét tồn, đơn mua và lead time. Capacity planning kiểm chỗ làm, người và thời gian. Khi BOM phiên bản 2 được phát hành, giữ phiên bản 1 cho những lệnh đã cam kết theo chính sách, hoặc tạo quyết định đổi có kiểm tác động. Nếu mọi lệnh luôn đọc BOM mới nhất thì không còn giải thích được vật liệu đã cấp hôm qua.

[ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [Odoo Manufacturing](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/manufacturing.rst)

### D06.01.02 — Work order, WIP, consumption, scrap và costing

Work order ghi việc phải làm, trạng thái và số thực tế. WIP là khối lượng hoặc giá trị giữa các công đoạn theo mô hình. Nếu kế hoạch 10 kg, cấp 11, thành phẩm dùng 9 và scrap 2, ghi consumption và scrap theo loại, nguồn và ca. Costing so mức chuẩn, lượng lao động hoặc overhead với dữ kiện thực tế theo quy tắc. Lúc điều chỉnh cần giữ số đã báo và deltas để phát hiện nguyên nhân.

[ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [Odoo Manufacturing](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/manufacturing.rst)

### D06.01.03 — QC, CAPA, maintenance, OEE và genealogy

QC lưu mẫu kiểm và quyết định cách ly. CAPA quản lý sửa nguyên nhân và ngăn lặp theo quy trình. Maintenance ghi lịch và sự cố; OEE thường phân tích availability, performance và quality với công thức, lịch và giả định đã đặt. Genealogy nối lot thành phần, công đoạn và lô sản phẩm. Khi lỗi, khoanh vùng theo movement và lệnh, rồi xác nhận trường hợp không đủ dữ liệu thay vì suy đoán sản phẩm bị ảnh hưởng.

[ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## Đổi định mức khi lệnh sản xuất đang chạy

M01 được phát hành để sản xuất 10 sản phẩm, dùng BOM v1 cần 2 kg nguyên liệu mỗi sản phẩm. V2 giảm xuống 1,8 kg. Nếu M01 vẫn theo v1 và thực dùng 21 kg, chênh lệch so với kế hoạch đã duyệt là +1 kg. Lấy v2 để hồi tính sẽ báo sai thành +3 kg. Ghi phiên bản trên lệnh cho phép kiểm vì sao hai báo cáo cho hai số, rồi xác định có quyết định thay đổi lệnh hay chưa.

## Bài thực hành và tiêu chí kiểm chứng

Dựng lệnh dùng BOM v1, phát hành v2, nhập sự kiện scrap và tìm đầu ra từ một lot lỗi. Báo planned, actual và variance.

**Đợt rà kỹ thuật:** Đối chiếu phạm vi tích hợp ERP/MES và định nghĩa OEE của nhà máy giả lập.

**Đề cương gốc:** [D06 — Manufacturing, MES, chất lượng và quản lý tài sản](../outline/d06-manufacturing.md).
