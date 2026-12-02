# D05 — Warehouse, tồn kho và logistics

## Bài toán mở đầu

Kho nhận một lô có 100 hộp, 20 chờ kiểm định, 15 đã giữ cho đơn, và một phần chuẩn bị chuyển kho. Quản lý hỏi lượng thực tế đang ở kho, lượng có thể bán, và khách nào nhận một hộp thuộc lô cần thu hồi. Mỗi câu hỏi dùng các trạng thái và dữ kiện khác nhau.

## Từ cách cũ đến cách hiện đại

Kiểm đếm cuối ca có thể đủ khi một người thay đổi tồn. Khi nhiều đơn dùng cùng lượng hàng, cập nhật vào một cột tổng làm mất thông tin vị trí, thời điểm và nguồn. WMS ghi movement và trạng thái có thể đối soát. Khi cần truy xuất xuyên đối tác, chuẩn chia sẻ sự kiện giúp hiểu cùng một sự chuyển động qua nhiều hệ thống.

## D05.01 — WMS, inventory ledger và truy xuất

WMS theo vật lý và điều kiện sử dụng của vật tư. Inventory ledger mô tả thay đổi và giữ dấu vết của điều chỉnh.

### D05.01.01 — Warehouse, zone, bin, barcode, lot và serial

Warehouse bao gồm khu vực, zone và bin. SKU cho biết loại vật phẩm; lot nhận diện nhóm có lịch sử chung, serial nhận diện một đơn vị. Barcode là cách mã hóa thông tin, nên rõ mã mang ID sản phẩm, lot, serial hay địa điểm. Tồn vật lý là thứ đang ở phạm vi xét. Với fixture 100 hộp, 20 cách ly và 15 giữ cho đơn trong nhóm đủ điều kiện, còn 65 có thể cấp mới nếu không có ràng buộc khác. Hàng đang vận chuyển có thể nằm ở vị trí logic riêng. Một báo cáo luôn cần scope, thời điểm và công thức.

[Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.01.02 — Receiving, QC, putaway, pick/pack/ship và FEFO

Khi nhận, đối chiếu PO hoặc ASN, số lượng, lot, hạn và tình trạng. QC có thể đưa lô vào quarantine cho đến quyết định. Putaway chuyển hàng sang bin có điều kiện phù hợp. Khi cấp, FEFO chọn hạn hết sớm nhất trong số hàng đủ điều kiện theo chính sách. Hàng cách ly hoặc không đáp ứng số ngày sử dụng còn lại không được phân bổ dù hạn sớm. Pick tách khỏi pack và ship để dễ giải thích một thùng đang ở khu đóng gói nhưng chưa bàn giao. Ghi định danh người hoặc tác vụ và dấu hiệu thiết bị ở các điểm cần.

[Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.01.03 — Cycle count, transfer, adjustment, returns và recall

Cycle count chụp tình trạng tại thời điểm hoặc đặt quy tắc xử lý movement đồng thời. Nếu sổ ghi 12 nhưng kiểm 11, điều chỉnh cần lý do, người duyệt và bằng chứng, đồng thời giữ số cũ. Transfer có xuất, in-transit và nhận, có thể phát sinh chênh. Return cần kiểm lot và chất lượng trước khi đưa hàng lại tồn bán. Để recall, truy ngược nguồn nhận và truy xuôi nơi đã ship, đồng thời ghi phạm vi thiếu dữ liệu. Một sự kiện điều chỉnh có thể tác động số lượng nhưng vẫn cần bảo toàn lịch sử truy xuất.

[Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## D05.02 — Supply chain, carrier và giao nhận

Logistics nối kho với vận chuyển, khách và đối tác. Handoff cần dữ liệu đủ xác nhận bàn giao và xử lý ngoại lệ.

### D05.02.01 — Demand/supply planning, lead time và safety stock

Forecast ước tính nhu cầu từ quá khứ và điều kiện tương lai. Đơn đặt là tín hiệu khác với dự báo. Lead time đo khoảng cần để nguồn cung đến và sẵn sàng. Safety stock hấp thụ biến động theo mức dịch vụ và chi phí giữ. Nếu nhu cầu trung bình 10/ngày, lead time 5 ngày và buffer cố định 20 trong bài tập, điểm đặt thêm giả lập là 70. Dữ liệu thực tế cần kiểm tra stockout làm mất tín hiệu, độ lệch dự báo, mùa vụ và thời gian nhận sau kiểm định.

[ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.02.02 — ASN, carrier routing, cross-dock và proof of delivery

ASN cung cấp dự kiến chứa gì và khi nào tới, để kho chuẩn bị cửa nhận và kiểm. Carrier routing dựa trên tải, vị trí, thời gian cam kết và ràng buộc phương tiện. Cross-dock chuyển hàng từ nhận sang bàn giao khác với ít hoặc không có lưu tại bin, nhưng vẫn cần xác nhận nguồn và đích. Proof of delivery là bằng chứng giao theo phạm vi hợp đồng, có thể thiếu hoặc tranh chấp. Khi dữ liệu scan và báo cáo carrier khác nhau, giữ quan sát theo nguồn và dùng quy trình xử lý thay vì ghi đè trực tiếp.

[ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.02.03 — Last-mile, reverse logistics và exception management

Last-mile nối vận chuyển với người nhận cuối, nơi có nhiều trạng thái thực tế như địa chỉ sai, khách vắng hoặc kiện hỏng. Tạo sự kiện thất bại có mốc, nguyên nhân và hành động kế tiếp. Reverse logistics theo dõi hàng đi ngược, người chịu trách nhiệm, kiểm định và số tồn sau kiểm. Nếu carrier gửi trạng thái giao hai lần, inventory movement hoặc đơn hoàn phải chống tác động lặp. Tách thông báo cho khách khỏi sự kiện nội bộ, có quy tắc đồng bộ khi trạng thái đến muộn.

[ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## Đối soát ba con số trên cùng một kệ

Nhận 100 hộp, giữ 20 hộp chờ kiểm định và dành 15 hộp đạt chuẩn cho đơn A. Tồn khả dụng là 65. Khi giao 10 hộp cho A, tồn vật lý còn 90, lượng dành cho A còn 5 và lượng khả dụng vẫn là 65. Khách trả lại 2 hộp cần kiểm định. Tồn vật lý lên 92, nhóm chờ kiểm lên 22, khả dụng vẫn 65. Dấu vết trả hàng giải thích vì sao số đếm trên kệ tăng mà màn hình bán hàng chưa tăng.

**Bảng D05-1. Số hộp sau từng nghiệp vụ.** Mỗi hộp chỉ thuộc một trong ba nhóm khả dụng, giữ cho đơn hoặc chờ kiểm.

| Sau nghiệp vụ | Vật lý | Chờ kiểm | Giữ cho A | Khả dụng |
| --- | ---: | ---: | ---: | ---: |
| Nhận lô và cách ly 20 | 100 | 20 | 0 | 80 |
| Giữ 15 cho A | 100 | 20 | 15 | 65 |
| Giao 10 từ phần đã giữ | 90 | 20 | 5 | 65 |
| Nhận lại 2 vào nhóm chờ kiểm | 92 | 22 | 5 | 65 |

## Bài thực hành và tiêu chí kiểm chứng

Vẽ ledger cho nhận 100, cách ly 20, đặt giữ 15, giao 10 và trả lại 2 trong nhóm đã giao. Trình bày lượng vật lý, khả dụng và các trạng thái tại từng mốc. Dựng một ca transfer thiếu hàng và một ca recall truy được khách, kho và phiếu nguồn.

**Đợt rà kỹ thuật:** Đối chiếu event truy xuất với EPCIS, xác nhận định nghĩa tồn và case FEFO theo chính sách giả lập. Chạy kiểm thử đồng thời của giữ kho trước khi dùng làm kết luận.

**Đề cương gốc:** [D05 — Warehouse, tồn kho và logistics](../outline/d05-warehouse-supply-chain.md).
