# A03 — Biểu diễn dữ liệu và kiến trúc máy tính

- **Bàn giao khi viết:** Bản theo dấu byte và mô hình CPU–cache–RAM.
- **Mạch cũ → mới:** Cổng logic và xử lý tuần tự → pipeline, cache và nhiều lõi để giảm thời gian chờ.
- **Kiến thức nối sang:** [A01](a01-history-computing.md), [A02](a02-math-logic.md).

**Nguồn cấp chương.** [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

## A03.01 — Số, văn bản và thời gian

**Nguồn cấp mục.** [Goldberg — Floating-point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) · [Unicode Core Specification](https://www.unicode.org/versions/Unicode17.0.0/)

- **A03.01.01 Byte, two’s complement, endianness và overflow.** Giải mã cùng dãy byte theo hai cách và phân biệt biểu diễn với giá trị. [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)
- **A03.01.02 IEEE 754, fixed-point và sai số.** Giải thích rounding và khi nào decimal hoặc số nguyên theo đơn vị nhỏ thích hợp. [Goldberg — Floating-point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)
- **A03.01.03 Unicode, UTF-8, normalization và grapheme.** Theo dõi một chuỗi tiếng Việt qua nhập liệu, lưu trữ và so sánh. [Unicode Core Specification](https://www.unicode.org/versions/Unicode17.0.0/)
- **A03.01.04 Instant, múi giờ, lịch địa phương và DST.** Lưu lịch họp lặp theo giờ địa phương và tìm hai ca DST cần chính sách rõ. [IANA Time Zone Database](https://www.iana.org/time-zones) · [RFC 5545](https://www.rfc-editor.org/rfc/rfc5545)

## A03.02 — CPU, ISA và bộ nhớ

**Nguồn cấp mục.** [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

- **A03.02.01 Cổng logic, thanh ghi, ISA và assembly.** Đi từ phép cộng đến lệnh và trạng thái thanh ghi. [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)
- **A03.02.02 Pipeline, branch prediction và cache locality.** So sánh hai vòng lặp cùng số phép tính nhưng khác truy cập bộ nhớ. [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)
- **A03.02.03 Nhiều lõi, SIMD, GPU và DMA.** Chỉ ra nút thắt tính toán hoặc truyền dữ liệu trên bài xử lý mảng. [NVIDIA CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) · [Linux DMA API](https://docs.kernel.org/core-api/dma-api-howto.html)
