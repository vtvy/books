# B02 — Thiết kế mã, mô hình miền và bảo trì

- **Bàn giao khi viết:** Hai thiết kế cùng nghiệp vụ, có quyết định trade-off và kế hoạch refactor.
- **Mạch cũ → mới:** Sửa chung một khối mã tạo hiệu ứng dây chuyền → phân tách theo trách nhiệm và ranh giới thay đổi.
- **Kiến thức nối sang:** [A06](a06-programming-basics.md), [B01](b01-engineering-workflow.md).

**Nguồn cấp chương.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/)

## B02.01 — Modularity và thay đổi an toàn

**Nguồn cấp mục.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)

- **B02.01.01 Cohesion, coupling, information hiding và dependency inversion.** Chỉ ra thứ thay đổi cùng nhau và tách cổng I/O phù hợp. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)
- **B02.01.02 SOLID, composition và design patterns.** Làm rõ khi Strategy hoặc Adapter giảm phụ thuộc và khi lớp thêm chỉ gây phức tạp. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)
- **B02.01.03 Refactoring, legacy seam và nợ kỹ thuật.** Đặt characterization test rồi thay cấu trúc theo lát nhỏ. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)

## B02.02 — Domain-driven design và workflow

**Nguồn cấp mục.** [Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

- **B02.02.01 Ubiquitous language, context map và bounded context.** Phân định hai nghĩa của từ “đơn” giữa bán hàng và kế toán. [Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/)
- **B02.02.02 Entity, value object, aggregate và domain event.** Đặt invariant vào đúng ranh giới ghi và phân biệt sự kiện miền với thông điệp tích hợp. [Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/)
- **B02.02.03 State machine, BPMN và thời gian hiệu lực.** Mô hình hóa phê duyệt có hủy, ủy quyền và xử lý quá hạn. [OMG BPMN](https://www.omg.org/spec/BPMN/)
