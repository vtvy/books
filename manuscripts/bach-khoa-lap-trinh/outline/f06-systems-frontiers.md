# F06 — Nền tảng tính toán chuyên dụng và mô hình triển khai mới

- **Bàn giao khi viết:** Bản so sánh cách ly, portability và ràng buộc phần cứng.
- **Mạch cũ → mới:** Mã chạy trực tiếp trên hệ điều hành → sandbox khả chuyển, offload và logic khả trình.
- **Kiến thức nối sang:** [A03](a03-representations-hardware.md), [A04](a04-os-storage.md), [A09](a09-languages-compilers.md), [A10](a10-concurrency-parallel.md), [C03](c03-cloud-containers.md).

**Nguồn cấp chương.** [WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [RISC-V Specifications](https://riscv.org/specifications/)

## F06.01 — Sandbox, kernel instrumentation và thiết kế phần cứng

**Nguồn cấp mục.** [WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [RISC-V Specifications](https://riscv.org/specifications/)

- **F06.01.01 WebAssembly, WASI và plugin isolation.** Định nghĩa quyền nhập xuất cho plugin cần chạy ở nhiều host. [WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [WASI](https://wasi.dev/)
- **F06.01.02 eBPF, verifier và telemetry kernel.** Định nghĩa chỉ số cần thu và biên tài nguyên khi quan sát. [Linux BPF Documentation](https://docs.kernel.org/bpf/)
- **F06.01.03 FPGA, HDL, ISA mở và acceleration.** So pipelining phần cứng với song song phần mềm trong một phép tính có giới hạn độ trễ. [AMD Vivado Design Flows](https://docs.amd.com/r/en-US/ug892-vivado-design-flows-overview) · [RISC-V Specifications](https://riscv.org/specifications/)
