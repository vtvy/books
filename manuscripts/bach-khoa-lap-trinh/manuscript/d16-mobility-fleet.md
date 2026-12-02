# D16 — Mobility, quản lý đội xe và giao thông công cộng

## Bài toán mở đầu

Xe hiện tại tới trễ mười phút, chuyến kế tiếp theo lịch vẫn công bố bình thường, còn đội điều phối muốn đổi tuyến để kịp giờ phục vụ. Người dùng cần dữ liệu dự kiến và ước lượng thực tế có mốc.

## Từ cách cũ đến cách hiện đại

Lịch tĩnh lên kế hoạch. Dòng telemetry bổ sung dự đoán, và tối ưu dùng các ràng buộc đội xe. Mỗi lớp cần ID chung, mức mới của dữ liệu và trách nhiệm.

## D16.01 — Lập kế hoạch, telemetry và điều phối

Giữ lịch dự kiến và realtime riêng, kiểm freshness trước khi công bố hoặc điều phối.

### D16.01.01 — Route, stop, trip, lịch và thông báo thay đổi

Route là tuyến, stop là điểm và trip là lần vận hành cụ thể theo lịch. Cập nhật realtime liên kết đúng trip và có timestamp. Một báo chậm đến sau khi chuyến đã qua có thể không còn giá trị. Giữ lịch gốc làm baseline và hiển thị thời điểm cập nhật; nếu không có realtime, nêu rõ đang dựa vào lịch.

[GTFS Documentation](https://gtfs.org/documentation/overview/)

### D16.01.02 — Shared mobility, availability và định vị tài sản

Shared mobility cung cấp thông tin như phương tiện hoặc chỗ có thể dùng. Feed công khai cần trường phù hợp và độ mới. Dữ liệu nội bộ có vị trí chi tiết, bảo trì và bằng chứng vận hành cần phạm vi quyền riêng. Một xe báo ở trạm nhưng đang bảo trì có thể thuộc lượng vật lý mà không thuộc lượng công bố có sẵn.

[MobilityData GBFS](https://gbfs.org/)

### D16.01.03 — Vehicle routing, time window và fleet dispatch

Vehicle routing tối ưu theo số xe, thời gian, tải và time windows. Đi đường ít km hơn có thể vi phạm giờ phục vụ. Ghi mục tiêu và constraint cứng, penalty mềm và cách tính thời gian. So kịch bản xe hỏng hoặc điểm khách đổi giờ, đánh giá lượng công việc chưa phục vụ và công bằng phân bổ.

[Google OR-Tools Vehicle Routing](https://developers.google.com/optimization/routing)

## Một tuyến ngắn nhưng trễ hẹn

Xe rời kho lúc 08:00. Tuyến qua A rồi B mất 10 phút đến A, phục vụ A 20 phút và đi tiếp 10 phút đến B. B chỉ nhận trước 08:30, nên tới 08:40 đã trễ. Tuyến qua B trước mất 18 phút và đáp ứng cửa sổ. Nếu A nhận suốt buổi sáng và lượt còn lại đủ thời gian, phương án thứ hai khả thi. Kiểm điều kiện cứng trước khi so quãng đường.

## Bài thực hành và tiêu chí kiểm chứng

Lập một lịch, một bản cập nhật trễ và ba điểm có cửa sổ thời gian. So phương án ít km với phương án đúng giờ.

**Đợt rà kỹ thuật:** Kiểm bộ dữ liệu mẫu theo GTFS hoặc GBFS đã chọn, đo trường hợp trễ và nguồn vị trí.

**Đề cương gốc:** [D16 — Mobility, quản lý đội xe và giao thông công cộng](../outline/d16-mobility-fleet.md).
