# E06 — Tích hợp doanh nghiệp, low-code và tự động hóa nghiệp vụ

## Bài toán mở đầu

Đối tác gửi một tệp đặt hàng trễ và gửi lại theo mã khác. Quy trình RPA còn gặp màn hình đổi nút. Hệ phải xác định input nào đã nhận, bước nào có thể lặp và khi nào cần người quyết định.

## Từ cách cũ đến cách hiện đại

Import file và macro tăng tốc ngay nhưng phụ thuộc định dạng và giao diện. EDI và contract cải thiện tương tác. ESB, iPaaS hoặc workflow đưa mapping, quyền và ngoại lệ vào quản trị rõ hơn.

## E06.01 — Trao đổi dữ liệu và điều phối quy trình

Xác định ranh giới nơi dữ liệu đổi nghĩa. Lưu dấu lần nhận và chính sách xử lý phần việc chưa hoàn tất.

### E06.01.01 — File batch, EDI, canonical model và mapping

File batch cần quy ước tên, mốc, encoding, mã lô và checksum nếu phù hợp. EDI đặt cấu trúc thông điệp theo standard và profile đối tác. Canonical model giúp nhiều nguồn gặp nhau, nhưng mapping phải bảo toàn đơn vị và dữ liệu bắt buộc. Tệp thiếu cần alert, trễ cần policy, gửi lại cần key nghiệp vụ hoặc bảng vi phạm. Giữ dữ liệu lỗi để sửa có kiểm duyệt.

[UNECE UN/EDIFACT](https://service.unece.org/trade/untdid/texts/d426_d.htm) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

### E06.01.02 — ESB, iPaaS, choreography và orchestration

ESB và iPaaS cung cấp tích hợp hoặc điều phối theo nền tảng. Choreography để thành phần phản ứng với event, orchestration đặt luồng điều phối ở một nơi. Chọn nơi retry phải biết lỗi đã tác động chưa, audit cảnh báo và liên kết mã. Khi không thể hoàn nguyên kỹ thuật, dùng hành động bù nghiệp vụ có quyền và chứng từ. Đừng giấu logic chủ đạo trong quá nhiều connector.

[Azure Architecture Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

### E06.01.03 — Low-code, RPA, workflow có người và quản trị connector

Low-code hỗ trợ dựng workflow, RPA thao tác UI khi hệ khác không có interface phù hợp. UI đổi có thể làm bot dừng hoặc chọn sai. Kiểm state trước khi thao tác, lưu bằng chứng và chuyển người xử lý khi không chắc chắn. Connector dùng quyền tối thiểu và có lịch rotation. Workflow có người cần ca chờ, ủy quyền, hạn xử lý và lịch sử.

[Microsoft Power Platform CoE](https://learn.microsoft.com/en-us/power-platform/guidance/coe/starter-kit) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

## Một tệp mới chứa đơn cũ

Tệp B2 đến sau B1, có checksum khác vì đối tác thêm một dòng. B1 chứa đơn O1 và O2, B2 chứa O2 và O3. Chống trùng theo checksum sẽ nhận cả hai tệp. Ở bước ghi nghiệp vụ, khóa theo đối tác và mã đơn cho phép nhận mới O3 và đối chiếu O2. Nếu O2 có số lượng khác, đưa sang luồng sửa đổi theo hợp đồng thay vì bỏ qua mọi bản ghi trùng mã.

## Bài thực hành và tiêu chí kiểm chứng

Viết hợp đồng tệp đặt hàng có ca trễ, đổi mã và gửi lặp. So choreography và orchestration cho cùng workflow rồi mô phỏng lỗi connector sau rotation.

**Đợt rà kỹ thuật:** Mở lại chuẩn EDI và profile đối tác trước khi trích quy tắc cụ thể, chạy lab trong môi trường kiểm soát.

**Đề cương gốc:** [E06 — Tích hợp doanh nghiệp, low-code và tự động hóa nghiệp vụ](../outline/e06-enterprise-integration.md).
