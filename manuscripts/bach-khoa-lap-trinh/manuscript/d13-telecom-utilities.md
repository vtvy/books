# D13 — Viễn thông, dịch vụ tiện ích và hạ tầng đô thị

## Bài toán mở đầu

Khách đổi gói mạng giữa kỳ, một sự kiện usage đến muộn và thiết bị điện bên khác bị mất số đo. Cả hai dịch vụ phải giải thích được số tiền và phản ứng với sự cố bằng dữ liệu nguồn.

## Từ cách cũ đến cách hiện đại

Tính cước lô giảm chi phí nhập tay nhưng kết quả đến chậm. Telemetry, mediation và rating cho phép nhận dữ kiện liên tục. Quản trị ngữ cảnh và phiên bản giá giúp đối soát khi dữ kiện đến sai thứ tự.

## D13.01 — Telecom BSS/OSS và vòng đời subscriber

Phân biệt thứ khách mua, dịch vụ được cấp và tài nguyên mạng thực tế.

### D13.01.01 — Product catalog, activation, SIM/eSIM và inventory

Product catalog mô tả gói và điều kiện. Order ghi yêu cầu. Activation tạo dịch vụ và ánh xạ SIM/eSIM hoặc tài nguyên mạng theo phạm vi. Một order thành công ở kênh chưa chắc mạng đã cấp. Resource inventory ghi phân bổ thực tế; khi đổi SIM, cập nhật vòng đời và quyền riêng, giữ nguồn từng thao tác.

[TM Forum Open APIs](https://www.tmforum.org/oda/open-apis/) · [3GPP Specifications](https://www.3gpp.org/specifications-technologies)

### D13.01.02 — Mediation, usage rating, charging và service assurance

Mediation thu, chuẩn hóa và dedup usage. Rating áp phiên bản tariff. Charging hoặc billing ghi tác động trả trước hay lập hóa đơn theo quy trình. Nếu record cuối tháng đến vào tháng sau, chính sách có thể điều chỉnh kỳ theo event time hoặc xử lý khác. Giữ bản ghi nguồn, quy tắc và lý do correction. Service assurance theo chất lượng, ticket và trạng thái mạng.

[TM Forum Open APIs](https://www.tmforum.org/oda/open-apis/) · [3GPP Specifications](https://www.3gpp.org/specifications-technologies)

## D13.02 — Smart meter, utility billing và smart city

Đo tiện ích theo khoảng và phát hiện sự cố theo dữ kiện tại từng điểm.

### D13.02.01 — Meter, tariff, interval usage và ước lượng

Meter gửi số đo hoặc chỉ số tích lũy theo interval. Khi mất dữ liệu, giá trị ước tính cần cờ nguồn, thuật toán và phiên bản. Biểu giá có thể khác mùa, giờ hoặc mức sử dụng. Dữ kiện thay thế cần lịch sử và điều chỉnh hóa đơn nếu áp dụng. Chốt timezone, clock skew, reset công tơ và cách tính khác nếu đoạn qua mốc biểu giá.

[Green Button Alliance](https://www.greenbuttonalliance.org/) · [OGC SensorThings](https://www.ogc.org/standard/sensorthings/)

### D13.02.02 — Outage, dispatch, asset và chuỗi sự kiện đô thị

Khi nhiều cảm biến báo mất, tổng hợp outage theo phạm vi và độ tin cậy. Dispatch gửi công việc với vị trí, asset và ưu tiên. Thiết bị hoạt động lại có thể phát nhiều sự kiện; link vào incident và ghi bằng chứng kết thúc theo quy trình. Tách dữ liệu công bố của thành phố khỏi chi tiết định vị hoặc vai trò nội bộ.

[Green Button Alliance](https://www.greenbuttonalliance.org/) · [OGC SensorThings](https://www.ogc.org/standard/sensorthings/)

## Chọn biểu giá theo thời điểm dùng

Gói giả lập đổi từ 2 lên 3 đơn vị cước mỗi phút lúc 00:00. Record R1 mô tả 4 phút sử dụng hoàn toàn trước mốc đổi nhưng đến lúc 00:05. Theo hợp đồng tính theo thời điểm sử dụng, số cước là 8. Dùng thời điểm nhận sẽ tính 12. Lưu cả hai mốc và ID R1 để có thể giải thích độ trễ, chạy lại phép tính và bỏ tác động của lần gửi trùng.

## Bài thực hành và tiêu chí kiểm chứng

Lập fixture usage lặp, đến muộn và tariff đổi giữa kỳ. Dựng trace từ anomaly meter tới outage và phiếu xử lý.

**Đợt rà kỹ thuật:** Đối chiếu profile telecom/utility được chọn. Test hiệu lực, billing correction và quyền trong telemetry.

**Đề cương gốc:** [D13 — Viễn thông, dịch vụ tiện ích và hạ tầng đô thị](../outline/d13-telecom-utilities.md).
