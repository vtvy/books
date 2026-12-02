# D14 — Nông nghiệp, năng lượng, bảo tồn và các ngành chuyên biệt

## Bài toán mở đầu

Một lô thực phẩm mất dữ liệu nhiệt độ trong lúc vận chuyển. Cùng nhóm phân tích nhận ảnh viễn thám với vùng phủ rộng nhưng ít mốc thời gian. Ta cần định danh nguồn, tọa độ, thời gian và mức bất định trước khi quyết định.

## Từ cách cũ đến cách hiện đại

Nhật ký cục bộ giữ dữ kiện theo đơn vị. Cảm biến và ảnh mở rộng phủ nhưng tạo dữ liệu thiếu và khác chuẩn. Mô hình không gian, sự kiện truy xuất và trao đổi có quyền cho phép đối tác phối hợp mà giữ provenance.

## D14.01 — AgriTech, FoodTech và năng lượng

Dùng dữ liệu theo điều kiện môi trường và giới hạn quan sát. Doanh nghiệp cần biết khi nào dữ liệu đủ để quyết định.

### D14.01.01 — Precision agriculture, lab sample và nhật ký canh tác

Nhật ký canh tác giữ thửa, thời gian, hoạt động, phương pháp và người ghi. Mẫu kiểm hoặc đo tại hiện trường có vị trí, thiết bị và chất lượng. Bản đồ quan sát không tự là quyết định. Nếu hai cảm biến báo khác, kiểm hiệu chuẩn, độ sâu, thời gian và vùng đại diện, rồi ghi nguồn và lý do chọn dữ liệu dùng.

[OGC SensorThings](https://www.ogc.org/standard/sensorthings/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

### D14.01.02 — Food safety, cold chain và truy xuất sản phẩm

Cold chain theo lot, thiết bị, vị trí, actor và mốc bàn giao. Mất telemetry là chưa biết, không xác nhận vẫn đạt điều kiện. Khoanh phạm vi truy xuất bằng lot và lô vận chuyển rồi chuyển người chịu trách nhiệm đánh giá. Log lưu đoạn thiếu, điều kiện giả định và chứng cứ bổ sung. Thu hồi xét lot nguồn và hàng đã tách hoặc ghép.

[OGC SensorThings](https://www.ogc.org/standard/sensorthings/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

### D14.01.03 — Lưới điện, renewables, forecast và dispatch

Dự báo năng lượng tái tạo phụ thuộc thời tiết và trạng thái tài sản. Dispatch chọn lịch theo công suất, nhu cầu và giới hạn đã mô hình. Đối chiếu kế hoạch với số thực tế và ghi cùng thời điểm. Tách sai dự báo khỏi công suất không khả dụng hoặc telemetry lỗi. Ví dụ sách dùng dữ liệu tổng hợp và mô hình quyết định giả lập.

[U.S. EIA Open Data](https://www.eia.gov/opendata/) · [OpenADR Specifications](https://www.openadr.org/specification)

## D14.02 — ClimateTech, bảo tồn và humanitarian data

Dữ liệu vùng lớn hoặc nhạy cảm cần kiểm độ phủ, quyền và mức tổng hợp trước khi công bố.

### D14.02.01 — Remote sensing, quan sát môi trường và địa lý rủi ro

Ảnh remote sensing có CRS, footprint, độ phân giải, thời điểm và chất lượng. Một lớp phủ rộng nhưng ít ảnh dùng được có thể không đủ quan sát biến động ngắn. So cửa sổ thời gian và phạm vi trước khi ghép. Metadata cho phép người khác đọc đúng, nhất là khi dữ liệu kết hợp nhiều cảm biến và ngày.

[STAC](https://stacspec.org/) · [OGC API — Features](https://ogcapi.ogc.org/features/)

### D14.02.02 — Humanitarian registry, tổng hợp và quyền truy cập

Registry hỗ trợ điều phối nhân đạo có mục tiêu, phạm vi thu thập và quyền. Dữ liệu thiếu có thể do nơi không có khảo sát, không nên suy thành không có nhu cầu. Tổng hợp theo vùng và mốc để chia sẻ trong mức cho phép, xem nguy cơ nhận diện nhóm nhỏ. Giữ nguồn, ngày và giới hạn độ tin cậy trong bản công bố.

[OCHA — hướng dẫn trách nhiệm dữ liệu](https://centre.humdata.org/data-responsibility/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

## Khoảng trống giữa hai số đo

Thiết bị trong lô L3 báo 4°C lúc 09:00 và 4°C lúc 10:00. Gateway mất kết nối trong khoảng giữa. Hai điểm đầu cuối chưa đủ để kết luận nhiệt độ luôn bằng 4°C trong một giờ. Ghi đoạn thiếu dữ liệu và xác định những kiện đã đi cùng thiết bị trong đoạn đó. Khi thiết bị đồng bộ dữ liệu lưu cục bộ, đối chiếu thời điểm đo và lịch thay cảm biến trước khi cập nhật hồ sơ lô.

## Bài thực hành và tiêu chí kiểm chứng

Gắn một lô vào hai vị trí và ba phép đo; chỉ ra khoảng không đủ bằng chứng. So hai ảnh theo coverage và thời điểm. Tạo bản công bố vùng đã tổng hợp.

**Đợt rà kỹ thuật:** Kiểm phạm vi chuẩn, tính tái lập dữ liệu không gian và quyền khi chia sẻ dữ liệu.

**Đề cương gốc:** [D14 — Nông nghiệp, năng lượng, bảo tồn và các ngành chuyên biệt](../outline/d14-industry-sector-map.md).
