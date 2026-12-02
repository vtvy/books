# F02 — Debugging, profiling và tối ưu đầu cuối

## Bài toán mở đầu

Trang xử lý đơn bị chậm sau một lần deploy. Một nhóm cho rằng DB, nhóm khác cho rằng frontend. Chương này xây baseline, cô lập một giả thuyết và đo lại để biết sửa ở đâu.

## Từ cách cũ đến cách hiện đại

Đo tổng thời gian cho một triệu chứng, nhưng tối ưu theo phỏng đoán có thể chỉ dời chi phí. Debugger, benchmark và trace giúp chia theo lớp và lặp phép đo.

## F02.01 — Chẩn đoán và thí nghiệm có kiểm soát

Chọn câu hỏi, công cụ và đoạn dữ liệu đại diện. Đo lại với điều kiện nhất quán.

### F02.01.01 — Reproduction, bisect và debugger

Reproduction tối thiểu giữ kích thước, trạng thái và bước gây lỗi. Git bisect tìm commit theo một predicate có thể chạy lại. Debugger kiểm call stack, biến và breakpoint, nhưng có thể đổi timing trong lỗi đồng thời. Ghi ca không ổn định thay vì gán pass/fail tùy lần. Nếu commit không chạy, dùng hành vi skip có phân tích.

[Git Bisect](https://git-scm.com/docs/git-bisect) · [GDB Manual](https://sourceware.org/gdb/current/onlinedocs/gdb.html/)

### F02.01.02 — Benchmark, warm-up, phân vị và coordinated omission

Benchmark ghi tải phát, tải nhận, warm-up, thời gian lấy mẫu và phân vị. Coordinated omission có thể xảy ra khi công cụ chờ response trước khi phát việc kế tiếp, nên đo ít request trong đúng lúc dịch vụ chậm. So với mô hình arrival phù hợp. Cần đo cùng trạng thái cache và xem p50, p95, p99 thay vì đọc trung bình.

[HdrHistogram](https://github.com/HdrHistogram/HdrHistogram) · [OpenJDK JMH](https://openjdk.org/projects/code-tools/jmh/)

### F02.01.03 — CPU profile, flame graph, GC và memory leak

CPU profile chỉ ra phần chạy CPU. Off-CPU hoặc lock profile cho phần đợi. Flame graph trực quan hóa stack theo mẫu và chiều rộng phản ánh tỷ trọng, không phải trình tự. GC có thể tạo pause hoặc tốn CPU. Heap profile kiểm giữ tham chiếu và phân bố theo tuổi. So tăng ổn định sau warm-up với rò tăng không giới hạn.

[Brendan Gregg — Flame Graphs](https://www.brendangregg.com/flamegraphs.html) · [Go Diagnostics](https://go.dev/doc/diagnostics)

### F02.01.04 — Web/mobile jank, DB plan và end-to-end trace

Jank có thể do input, main thread, layout, render hoặc ảnh. DB plan mô tả query và tài nguyên. End-to-end trace liên kết các pha qua deadline, latency và các nhánh song song. Tách span chồng nhau khi cộng, chọn budget từ người dùng đến truy vấn. Thử đổi một bottleneck, rồi đo cả tail và mức sử dụng tài nguyên.

[Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/) · [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/)

## Đọc phân vị khi một yêu cầu bị treo

Sắp 100 thời gian phản hồi theo thứ tự tăng dần. Với 99 lần ở 10 ms và một lần ở 2.010 ms, trung bình là 30 ms. Theo cách lấy hạng gần nhất, p99 vẫn là 10 ms. Nếu hợp đồng yêu cầu mọi lượt hoàn thành dưới một giây, lượt cuối đã vi phạm. Khi báo cáo hãy kèm số mẫu, cách tính phân vị, số timeout và cửa sổ đo.

## Bài thực hành và tiêu chí kiểm chứng

Dựng baseline và phép thử cho một trang hoặc API. Thu trace, CPU profile và execution plan phù hợp. Đưa ra kết luận được hỗ trợ bởi hai tín hiệu và chạy lại sau thay đổi.

**Đợt rà kỹ thuật:** Kiểm công cụ phát tải, điều kiện warm-up, thiết bị và phương pháp giữ version trước khi so số.

**Đề cương gốc:** [F02 — Debugging, profiling và tối ưu đầu cuối](../outline/f02-application-performance.md).
