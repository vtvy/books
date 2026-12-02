# C04 — SRE, observability và phục hồi sự cố

## Bài toán mở đầu

Khách nhận timeout trong khi một số giao dịch vẫn commit. Tỉ lệ lỗi trung bình chưa đổi nhiều nhưng p99 tăng. Hãy tìm điểm chậm, chọn người chỉ huy sự cố và chứng minh khả năng khôi phục.

## Từ cách cũ đến cách hiện đại

Log rời giải được triệu chứng cục bộ. Telemetry liên kết các lớp theo request, còn SLO đặt mục tiêu theo hành trình người dùng. Runbook và diễn tập chuyển kế hoạch phục hồi thành hành vi có thể đo.

## C04.01 — Telemetry, alert và độ tin cậy

Dùng tín hiệu theo câu hỏi, rồi đặt cảnh báo theo tác động và tốc độ sử dụng ngân sách lỗi.

### C04.01.01 — Log, metric, trace, profile và correlation

Log ghi sự kiện, metric tổng hợp qua thời gian, trace nối spans của công việc, profile xem chi phí trong runtime. Trace chậm chỉ chọn nơi điều tra. Kiểm metric p95/p99 và lưu lượng để xem bao nhiêu request bị ảnh hưởng. Truyền correlation qua queue theo hợp đồng, đồng thời ghi trace ID theo quyền và tránh dữ liệu nhạy cảm.

[OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

### C04.01.02 — SLI/SLO/SLA, error budget và burn rate

SLI là phép đo, SLO là đích, SLA là thỏa thuận. Với mục tiêu 99,9% trong một triệu request phù hợp, 1.000 request có thể không đạt theo cách tính đã định nghĩa. Burn rate chỉ tốc độ dùng ngân sách so với mức cho phép. Cửa sổ ngắn nhạy với sự cố lớn còn cửa sổ dài phát hiện lỗi chậm. Chốt request nào được đưa vào mẫu và cách tính retry.

[OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

### C04.01.03 — Cardinality, sampling và dữ liệu nhạy cảm trong log

Cardinality cao xuất hiện khi metric dùng order ID hoặc customer ID làm label. Giữ dimension hữu hạn cho metric và đưa dữ liệu điều tra có quyền vào trace/log. Sampling giảm chi phí nhưng có thể mất sự cố hiếm. Chọn theo nhu cầu và test dữ liệu xuất đi. Xác định lúc che thông tin, quyền đọc và thời gian lưu.

[OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

## C04.02 — Incident, năng lực và disaster recovery

Ứng phó cần một timeline, hành động làm giảm tác động và kiểm tra trước khả năng phục hồi.

### C04.02.01 — On-call, incident command và postmortem

On-call xem tác động và kích hoạt phối hợp. Incident commander điều phối, bộ phận kỹ thuật xử lý và một người cập nhật. Timeline phân rõ quan sát, suy luận và hành động. Postmortem tìm điều kiện hệ thống khiến lỗi thành sự cố và phân công biện pháp có deadline và phép đo hiệu quả. Kịch bản giống nhau nên diễn tập trước.

[Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

### C04.02.02 — RTO, RPO, backup, restore và failover

RPO là mức mất dữ liệu mục tiêu; RTO là thời gian khôi phục mục tiêu. Backup chỉ có giá trị phục hồi khi dữ liệu và key còn đọc được. Restore trong môi trường cô lập, xác nhận mốc cuối có đúng bằng chứng. Failover chuyển sang nơi phục vụ khác và không tự sửa lỗi logic đã sao chép. Báo thời gian và chênh điểm dữ liệu đo được.

[Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

### C04.02.03 — Tail latency, saturation và capacity planning

Tail latency tăng bởi queue, phụ thuộc, lock hoặc tài nguyên sát trần. Dùng metric saturation, queue depth, phân vị và time correlation. Tải tăng dần đo công suất bền, tải nhọn đo buffer, khả năng loại tải và autoscaling. Capacity planning xét warm-up và tình huống mất một vùng để biết tải dồn có vượt khả năng còn lại.

[Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

## Một giờ đốt ngân sách lỗi nhanh gấp mười lần

SLO cho phép 0,1% request xấu. Trong một giờ có 20.000 request đủ điều kiện và 200 request xấu, tỷ lệ lỗi là 1%. Burn rate trong cửa sổ này là 1% / 0,1% = 10. Nếu ngân sách của cả kỳ là 1.000 request xấu thì riêng giờ này đã dùng 20%. Cả hai con số đều có ích: một số đo tốc độ, số còn lại cho thấy ngân sách tuyệt đối bị tiêu hao.

## Bài thực hành và tiêu chí kiểm chứng

Tính budget cho fixture một triệu request. Lập timeline lỗi từ một trace tới incident. Diễn tập từ backup có mốc dữ liệu biết trước, ghi số đo và điều kiện giảm tải.

**Đợt rà kỹ thuật:** Xác minh alert bằng replay dữ liệu, diễn tập restore và kiểm tra chính sách redaction.

**Đề cương gốc:** [C04 — SRE, observability và phục hồi sự cố](../outline/c04-reliability-observability.md).
