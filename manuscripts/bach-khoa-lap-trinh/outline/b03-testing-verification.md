# B03 — Kiểm thử, phân tích và xác minh

- **Bàn giao khi viết:** Bộ kiểm thử có ma trận rủi ro và lỗi chủ đích để chứng minh khả năng bắt lỗi.
- **Mạch cũ → mới:** Test tay lặp lại và dễ sót → test tự động → property, contract và model checking.
- **Kiến thức nối sang:** [A06](a06-programming-basics.md), [A08](a08-theory-numerical.md), [B01](b01-engineering-workflow.md).

**Nguồn cấp chương.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## B03.01 — Test theo mức và theo rủi ro

**Nguồn cấp mục.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

- **B03.01.01 Unit, integration, E2E và acceptance.** Chọn tầng kiểm tra cho bất biến miền, lỗi DB và chuỗi thao tác người dùng. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)
- **B03.01.02 Fixture, mock, fake, stub và dữ liệu kiểm thử.** Loại test phụ thuộc thời điểm và trạng thái từ test trước. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)
- **B03.01.03 Contract, load, stress, soak và chaos có kiểm soát.** Đặt ngưỡng, dữ liệu, miền thử và điều kiện dừng theo rủi ro. [Pact](https://docs.pact.io/) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## B03.02 — Tìm lỗi khó bộc lộ

**Nguồn cấp mục.** [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) · [TLA+ — Leslie Lamport](https://lamport.azurewebsites.net/tla/tla.html)

- **B03.02.01 Property-based testing, generators và shrinking.** Thu nhỏ dữ liệu tạo lỗi trong round-trip serialize. [Hypothesis](https://hypothesis.readthedocs.io/en/latest/)
- **B03.02.02 Static analysis, sanitizer, coverage và mutation testing.** Đối chiếu loại lỗi tìm được với khoảng trống test còn lại. [LLVM Sanitizer Coverage](https://clang.llvm.org/docs/SanitizerCoverage.html) · [PIT](https://pitest.org/)
- **B03.02.03 Spec, invariant và model checking.** Tạo mô hình nhỏ và đọc trace vi phạm an toàn. [TLA+ — Leslie Lamport](https://lamport.azurewebsites.net/tla/tla.html)
