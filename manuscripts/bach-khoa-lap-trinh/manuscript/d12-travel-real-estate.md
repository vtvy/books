# D12 — Du lịch, khách sạn, sự kiện và bất động sản

## Bài toán mở đầu

Khách giữ phòng lúc 10:00 nhưng hoàn tất sau thời hạn. Một kênh còn bán phòng đó và gửi booking muộn. Tương tự, giá vé có thể đổi giữa tạo offer và xác nhận order. Chương này làm rõ quyền hứa chỗ, thời điểm và điều kiện trả lại.

## Từ cách cũ đến cách hiện đại

Lịch giấy qua đại lý đồng bộ chậm. Inventory theo thời gian và channel manager giảm lệch, nhưng vẫn phải dùng hold, reconciliation và chính sách cancellation. Với bất động sản, hồ sơ còn tồn tại qua xây dựng, bàn giao và bảo trì.

## D12.01 — Travel, hospitality và ticketing

Một booking có trạng thái riêng với hàng tồn theo thời điểm, hợp đồng và thanh toán.

### D12.01.01 — Availability, hold, pricing, booking và cancellation

Availability là khả năng bán theo ngày, loại và chính sách. Hold giữ chỗ trong khoảng có TTL. Booking xác nhận theo dữ kiện đã chốt, cancellation có thời điểm và hậu quả. Hai giao dịch cùng giữ chỗ cuối phải có chỗ kiểm và cập nhật nguyên tử trong phạm vi authoritative. Hết hạn khi thanh toán đã xử lý cần nhánh xác minh hoặc bù, không suy trực tiếp thành mất tiền.

[OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

### D12.01.02 — PMS, channel manager, room inventory và overbooking

PMS quản trị phòng, lưu trú và trạng thái phục vụ. Channel manager phân phối availability và giá. Phân biệt số phòng vật lý, phòng đang bảo trì, quota theo kênh và số được phép oversell. Nếu một kênh chậm đồng bộ, triage theo chính sách ưu tiên thay vì ghi đè mọi nguồn. Đối chiếu định danh kênh và thay đổi qua thời điểm.

[OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

### D12.01.03 — Flight offers, orders, ticketing và check-in

Offer mô tả phương án và giá với thời hạn. Order ghi cam kết theo điều kiện đã xác nhận. Ticketing, nếu cơ chế dùng vé, xử lý chứng từ vận chuyển. Check-in diễn ra gần thời điểm dịch vụ và có dữ liệu riêng. Khi offer hết hạn, lấy lại dữ liệu và báo khách về điều kiện thay đổi; không áp giá mới vào yêu cầu cũ như đã được duyệt.

[OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

## D12.02 — PropTech, xây dựng và dịch vụ tòa nhà

Quản lý tòa nhà nối hồ sơ thương mại với asset và dữ liệu kỹ thuật.

### D12.02.01 — Listing, lease, occupancy và property management

Listing công bố thông tin tài sản, lease ghi quan hệ thuê theo thời hiệu. Occupancy chỉ ra tình trạng sử dụng có thể khác cả hai. Khi tái đăng, dùng snapshot mô tả mới, không làm mất điều khoản đã ký. Quản lý property cần điều phối tiền, khiếu nại và quyền ra vào theo hợp đồng và local rules.

[buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [RESO Data Dictionary](https://www.reso.org/data-dictionary/)

### D12.02.02 — BIM, bản giao tài sản và facility maintenance

BIM chứa đối tượng thiết kế và thuộc tính có liên kết. Bàn giao sản phẩm thật cần asset ID và dữ liệu phù hợp, có thể dùng IFC theo luồng tương thích. Gắn asset với công việc bảo trì, lịch, phụ tùng và lịch sử thay thế. Một máy mới cùng vị trí có thể là asset mới chứ không phải đổi tên asset cũ. Ghi provenance ở bàn giao.

[buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [RESO Data Dictionary](https://www.reso.org/data-dictionary/)

## Giữ phòng đến đúng 10:15

Hệ thống giữ phòng cuối cho A trong khoảng [10:00, 10:15). Giả sử mốc đánh giá là đồng hồ của dịch vụ giữ chỗ. B xin giữ lúc 10:14:59 thì bị từ chối. Lúc 10:15:00, hold cũ hết hiệu lực nếu A chưa xác nhận. Nếu nhà cung cấp thanh toán báo đã thu của A sau khi B giữ thành công, mở luồng đối soát A trước khi giao phòng. Khóa ghi nhận phòng và tham chiếu thu tiền có nhiệm vụ riêng.

## Bài thực hành và tiêu chí kiểm chứng

Trace hai booking giành phòng cuối và một offer bay hết hạn. Lập ánh xạ IFC–asset–work order cho một thiết bị.

**Đợt rà kỹ thuật:** Rà với API version và chính sách nhà cung cấp mẫu. Kiểm cutoff, zone, refund và trạng thái hold.

**Đề cương gốc:** [D12 — Du lịch, khách sạn, sự kiện và bất động sản](../outline/d12-travel-real-estate.md).
