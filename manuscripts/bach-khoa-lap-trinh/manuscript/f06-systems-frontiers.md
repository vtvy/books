# F06 — Nền tảng tính toán chuyên dụng và mô hình triển khai mới

## Bài toán mở đầu

Một ứng dụng muốn chạy plugin từ nhiều nền và tìm nguyên nhân kernel nhận I/O chậm. Một thành phần khác có deadline thấp. Ba nhu cầu dùng ba cách tính, cô lập hoặc offload khác nhau.

## Từ cách cũ đến cách hiện đại

Binary trực tiếp dễ dùng với môi trường đã biết. Sandbox tăng tính khả chuyển, kernel telemetry đưa tín hiệu gần hệ thống, còn logic khả trình thay đổi phần thực hiện ở phần cứng. Mỗi lớp cần đối chiếu tài nguyên và biên quyền.

## F06.01 — Sandbox, kernel instrumentation và thiết kế phần cứng

Chọn cơ chế theo biên thực thi, phần cứng và điều kiện kiểm chứng.

### F06.01.01 — WebAssembly, WASI và plugin isolation

WebAssembly định nghĩa mô hình module và thực thi có ranh giới. WASI đưa các interface hệ thống phù hợp với host, tùy phiên bản. Khi plugin chỉ cần đọc một thư mục, khai báo capability cần và giới hạn CPU, memory, deadline. Xác định host nào hỗ trợ cùng spec. Sandbox có hiệu quả theo runtime, cấu hình và interface được phơi.

[WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [WASI](https://wasi.dev/)

### F06.01.02 — eBPF, verifier và telemetry kernel

eBPF cho phép thực thi chương trình được kiểm theo verifier và loại hook phù hợp. Dùng telemetry để đo thời gian hoặc đếm sự kiện. Chọn kích thước map, quyền attach và dữ liệu xuất phù hợp. Cảnh giác overhead nếu hook chạy rất thường. Diễn tập phòng thủ trong môi trường lab, không dựa vào tín hiệu đó để khẳng định mọi tầng không còn lỗi.

[Linux BPF Documentation](https://docs.kernel.org/bpf/)

### F06.01.03 — FPGA, HDL, ISA mở và acceleration

HDL mô tả mạch và FPGA cho cấu hình logic theo target. Pipeline phần cứng có thể tăng throughput sau khi dữ liệu vào đủ, đồng thời cần timing closure, giao tiếp và xác minh. ISA mở xác định giao diện lệnh, không tự định cách triển khai. So với xử lý song song phần mềm theo latency đầu tiên, throughput ổn định và chi phí tích hợp.

[AMD Vivado Design Flows](https://docs.amd.com/r/en-US/ug892-vivado-design-flows-overview) · [RISC-V Specifications](https://riscv.org/specifications/)

## Một bộ đếm mất sự kiện

Bộ thu chuyển 980 bản ghi ra khỏi vùng đệm trong lúc nguồn ghi nhận 1.000 sự kiện. Nếu hai bộ đếm cùng phạm vi thời gian, bắt đầu với vùng đệm rỗng và cuối kỳ còn 12 bản ghi, còn 8 sự kiện phải giải thích. So với bộ đếm rơi sự kiện, kiểm ranh giới thời gian rồi mới dùng số liệu để suy ra hành vi của hệ thống.

## Bài thực hành và tiêu chí kiểm chứng

Đặt quyền và ngân sách cho plugin, chọn hai metric kernel để chẩn đoán và tính độ trễ–throughput của một pipeline ba giai đoạn.

**Đợt rà kỹ thuật:** Kiểm khả năng theo phiên bản host/kernel; dùng mô phỏng hoặc board lab, ghi giới hạn đo.

**Đề cương gốc:** [F06 — Nền tảng tính toán chuyên dụng và mô hình triển khai mới](../outline/f06-systems-frontiers.md).
