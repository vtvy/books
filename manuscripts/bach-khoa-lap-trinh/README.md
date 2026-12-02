# Bách khoa lập trình — Đề cương biên soạn

Đề cương tham chiếu tiếng Việt dành cho người học và nhóm tác giả. Có thể đọc tuần tự để xây nền hoặc tra theo ngành và vấn đề. Mỗi chương nêu sản phẩm tác giả cần bàn giao, mạch phát triển cũ → mới, chương liên quan, rồi chia thành mục và tiểu mục có hướng triển khai riêng.

**Phạm vi bản đầu:** 62 chương, 113 mục và 334 tiểu mục. Mỗi phần, chương, mục và tiểu mục đi kèm 1–2 liên kết tham khảo. Phạm vi mở rộng theo [quy chuẩn biên soạn](bien-soan.md), để chuyên ngành và công nghệ mới có thể được thêm bằng mã riêng.

[ACM/IEEE-CS/AAAI — CS2023](https://csed.acm.org/knowledge-areas/) · [IEEE Computer Society — SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## Đọc sách

[Bản đọc đầy đủ gồm 62 chương và hai phụ lục](bach-khoa-lap-trinh.md) · [Biên bản kiểm tra bản đọc](ban-doc.md)

## Mục lục

- [A — Nền tảng tính toán](parts/a.md)
- [B — Xây dựng phần mềm ứng dụng](parts/b.md)
- [C — Hạ tầng, hệ phân tán, bảo mật và dữ liệu](parts/c.md)
- [D — Nghiệp vụ và các ngành ứng dụng](parts/d.md)
- [E — Nền tảng chuyên biệt và trách nhiệm nghề nghiệp](parts/e.md)
- [F — Chuyên khảo và tra cứu mở rộng](parts/f.md)

## Tra cứu và biên soạn

- [Đợt 2 và các chương bản thô](dot-2.md)
- [Phụ lục phạm vi, ranh giới và thuật ngữ](phu-luc-tra-cuu.md)
- [Phụ lục tình huống xuyên chương](phu-luc-tinh-huong.md)
- [Quy chuẩn, mẫu chương và cách giao viết song song](bien-soan.md)
- [Kết quả rà soát đề cương và nguồn](ra-soat.md)
- [Manifest theo thứ tự ghép](manifest.json)

```mermaid
flowchart LR
    A["A · Nền tảng"] --> B["B · Phần mềm ứng dụng"]
    B --> C["C · Hạ tầng, bảo mật và dữ liệu"]
    B --> D["D · Nghiệp vụ"]
    C --> D
    A --> E["E · Nền tảng chuyên biệt"]
    B --> E
    C --> F["F · Chuyên khảo"]
    D --> F
    E --> F
```

Một số lối đọc nhanh:

- **Full-stack:** A06 → A07 → A05 → B02 → B08 → B04 → B05 hoặc B06 → C02 → C04.
- **Nghiệp vụ ERP:** B02 → D01 → D02, D03, D04, D05 hoặc D06 theo phân hệ.
- **Fintech và ngân hàng:** D02 → D07 → D08 → D09, đối chiếu invariant với C01 và quyền với C05.
- **Hạ tầng, dữ liệu và AI:** A04 → A05 → C01 → C03 → C04 → C07 → C08 → C09.
