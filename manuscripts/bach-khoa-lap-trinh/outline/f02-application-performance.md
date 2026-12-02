# F02 — Debugging, profiling và tối ưu đầu cuối

- **Bàn giao khi viết:** Một báo cáo có baseline, flame graph và kết quả tái đo.
- **Mạch cũ → mới:** Đo tổng thời gian và đoán nguyên nhân → quan sát từng lớp, cô lập giả thuyết và đo lại.
- **Kiến thức nối sang:** [A10](a10-concurrency-parallel.md), [B05](b05-web-frontend.md), [B06](b06-mobile.md), [B08](b08-relational-data.md), [C04](c04-reliability-observability.md).

**Nguồn cấp chương.** [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [Brendan Gregg — USE Method](https://www.brendangregg.com/usemethod.html)

## F02.01 — Chẩn đoán và thí nghiệm có kiểm soát

**Nguồn cấp mục.** [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [Brendan Gregg — USE Method](https://www.brendangregg.com/usemethod.html)

- **F02.01.01 Reproduction, bisect và debugger.** Thu nhỏ một lỗi chức năng và tìm commit đưa lỗi vào. [Git Bisect](https://git-scm.com/docs/git-bisect) · [GDB Manual](https://sourceware.org/gdb/current/onlinedocs/gdb.html/)
- **F02.01.02 Benchmark, warm-up, phân vị và coordinated omission.** Xây phép đo latency có kiểm tra tải phát thực tế. [HdrHistogram](https://github.com/HdrHistogram/HdrHistogram) · [OpenJDK JMH](https://openjdk.org/projects/code-tools/jmh/)
- **F02.01.03 CPU profile, flame graph, GC và memory leak.** Tách CPU-bound, lock-bound và giữ tham chiếu. [Brendan Gregg — Flame Graphs](https://www.brendangregg.com/flamegraphs.html) · [Go Diagnostics](https://go.dev/doc/diagnostics)
- **F02.01.04 Web/mobile jank, DB plan và end-to-end trace.** Phân chia ngân sách cho input, render, mạng và truy vấn. [Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/) · [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/)
