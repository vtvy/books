# D15 — Xây dựng, dịch vụ hiện trường và bảo trì tài sản

## Bài toán mở đầu

Dự án bàn giao thiết bị theo bản vẽ v3, nhưng kỹ thuật hiện trường gặp thiết bị thay thế và khách đổi lịch. Hệ phải nối thiết kế, nghiệm thu, phiếu việc và hồ sơ tài sản qua các thay đổi.

## Từ cách cũ đến cách hiện đại

Phiếu giấy hoạt động khi ít đội. BIM, mobile và asset registry đưa nhiều bên lên cùng một trace. Mỗi bản ghi vẫn cần ranh giới chỉnh sửa và người quyết định.

## D15.01 — Dự án, bàn giao và công việc tại hiện trường

Work breakdown phân việc, hồ sơ bàn giao và bảo trì giữ biến động sau khi công trình hoạt động.

### D15.01.01 — Work breakdown, tiến độ, change order và nghiệm thu

Work breakdown chia dự án thành hạng mục có trách nhiệm, tiến độ và sản phẩm bàn giao. Change order ghi điều chỉnh phạm vi, giá và lịch theo thủ tục. Nghiệm thu ghi phần thỏa tiêu chí và bằng chứng, có thể một phần. Gắn tài liệu thiết kế theo phiên bản và ngày phê duyệt. Tiến độ đã báo không tự chứng minh khối lượng đã nghiệm thu.

[buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

### D15.01.02 — Dispatch, danh mục kỹ năng, lịch hẹn và SLA

Dispatch chọn kỹ thuật viên theo kỹ năng, vị trí, vật tư và lịch. Lịch hẹn có cửa sổ, nguồn xác nhận và thời điểm đổi. Nếu thiếu phụ tùng, chuyển trạng thái chờ và chọn thông báo, dời việc hoặc cử người phù hợp theo policy. SLA định nghĩa giờ tính, dừng, ưu tiên và escalation, ghi timeline để khách và nhóm nhìn cùng dữ kiện.

[Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

### D15.01.03 — Asset registry, work order, preventive maintenance và phụ tùng

Asset registry giữ ID cho thiết bị, vị trí và hồ sơ lắp. Work order ghi công việc, vật tư sử dụng và kết quả. Preventive maintenance đặt lịch hoặc điều kiện theo thông số. Phiếu offline có ID, version và cách đồng bộ xung đột. Khi thiết bị thay, giữ asset cũ và nối quan hệ thay thế để bảo toàn lịch sử và phân tích hao mòn.

[Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

## Hai phiếu cùng nhắc đến một vị trí lắp

Bơm P1 được thay bằng bơm P2 tại cùng vị trí L. Kỹ thuật viên offline đang giữ phiếu bảo trì P1, trong khi người điều phối đã tạo lịch mới cho P2. Khi đồng bộ, gắn báo cáo cũ vào P1 và cảnh báo xung đột nếu hành động định cập nhật thiết bị đang sử dụng. Nếu chỉ khóa theo vị trí L, giờ vận hành hoặc lịch sử sửa của bơm cũ có thể bị nhập nhầm vào bơm mới.

## Bài thực hành và tiêu chí kiểm chứng

Trace yêu cầu đổi thiết kế đến nghiệm thu và một phiếu bảo trì offline. Mô phỏng thiếu phụ tùng và hai người chỉnh cùng một phiếu.

**Đợt rà kỹ thuật:** Đối chiếu thông tin bắt buộc với mẫu dự án và tài liệu hiện trường.

**Đề cương gốc:** [D15 — Xây dựng, dịch vụ hiện trường và bảo trì tài sản](../outline/d15-construction-field-service.md).
