# F03 — Định dạng, serialization và khả năng tương tác

- **Bàn giao khi viết:** Một bộ fixture đọc và ghi qua hai ngôn ngữ có kiểm tra tương thích.
- **Mạch cũ → mới:** Đọc dữ liệu theo bố cục ngầm → chuẩn trao đổi, schema evolution và contract kiểm thử được.
- **Kiến thức nối sang:** [A03](a03-representations-hardware.md), [B04](b04-backend-api.md), [B08](b08-relational-data.md).

**Nguồn cấp chương.** [JSON Schema](https://json-schema.org/specification) · [Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/)

## F03.01 — Dữ liệu văn bản, nhị phân và artifact

**Nguồn cấp mục.** [RFC 8259 JSON](https://www.rfc-editor.org/rfc/rfc8259) · [Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/)

- **F03.01.01 CSV, JSON, XML, YAML và schema validation.** Thử escape, kiểu ngầm, thứ tự, BOM và tương thích đầu vào. [RFC 4180 CSV](https://www.rfc-editor.org/rfc/rfc4180) · [JSON Schema](https://json-schema.org/specification)
- **F03.01.02 Protobuf, Avro, CBOR và evolution.** Kiểm tra reader cũ đọc dữ liệu mới khi biến đổi field. [Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/) · [Apache Avro Specification](https://avro.apache.org/docs/current/specification/)
- **F03.01.03 Compression, checksum, canonicalization và streaming.** So mô hình đọc tuần tự với đọc ngẫu nhiên và kiểm tính toàn vẹn. [RFC 1952 Gzip](https://www.rfc-editor.org/rfc/rfc1952) · [RFC 8785 JSON Canonicalization](https://www.rfc-editor.org/rfc/rfc8785)
