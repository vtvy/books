# D05 — Warehouse, tồn kho và logistics

- **Bàn giao khi viết:** Mô hình WMS/TMS và trace lot từ nhận, di chuyển, xuất đến thu hồi.
- **Mạch cũ → mới:** Đếm và báo cáo theo ca → quét mã và tồn theo vị trí → sự kiện truy xuất xuyên chuỗi.
- **Kiến thức nối sang:** [B08](b08-relational-data.md), [D01](d01-erp-foundations.md), [D04](d04-commerce-retail.md).

**Nguồn cấp chương.** [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/) · [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview)

## D05.01 — WMS, inventory ledger và truy xuất

**Nguồn cấp mục.** [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

- **D05.01.01 Warehouse, zone, bin, barcode, lot và serial.** Tách tồn vật lý, lượng cam kết và lượng bán được. [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)
- **D05.01.02 Receiving, QC, putaway, pick/pack/ship và FEFO.** Trace hàng có hạn sử dụng qua quarantine và phân bổ. [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)
- **D05.01.03 Cycle count, transfer, adjustment, returns và recall.** Lần ngược movement và giữ dấu vết cho kiểm kê lệch. [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## D05.02 — Supply chain, carrier và giao nhận

**Nguồn cấp mục.** [ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

- **D05.02.01 Demand/supply planning, lead time và safety stock.** Tách tín hiệu nhu cầu thật khỏi điều chỉnh dự báo. [ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)
- **D05.02.02 ASN, carrier routing, cross-dock và proof of delivery.** Vẽ trách nhiệm giữa kho, vận chuyển và người nhận. [ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)
- **D05.02.03 Last-mile, reverse logistics và exception management.** Định nghĩa sự kiện giao thất bại và xử lý trả lại có đối soát. [ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)
