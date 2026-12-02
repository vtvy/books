# F03 — Định dạng, serialization và khả năng tương tác

## Bài toán mở đầu

Một đối tác gửi tệp CSV có dấu phẩy trong tên, một ứng dụng cũ đọc payload khác version, và hai hệ tính checksum khác dù dữ liệu nhìn giống nhau. Ta sẽ biến định dạng thành contract có fixture.

## Từ cách cũ đến cách hiện đại

Bố cục ngầm dễ bắt đầu nhưng gây sai khi bên gửi và bên nhận đổi độc lập. Schema, mã hóa có đặc tả và canonicalization đặt quy tắc có thể kiểm thử.

## F03.01 — Dữ liệu văn bản, nhị phân và artifact

Đặt cú pháp, ngữ nghĩa và cách evolution riêng. Chọn truyền dòng hay truy cập ngẫu nhiên theo workload.

### F03.01.01 — CSV, JSON, XML, YAML và schema validation

CSV dùng quy ước delimiter, quoting, dòng và encoding theo hợp đồng. JSON có kiểu và cấu trúc nhưng vẫn cần schema. XML có cấu trúc và namespace. YAML có quy tắc style và type theo version/loader. Test dấu phân cách trong chuỗi, dòng mới, trường trống, BOM và kiểu ngầm. Chốt cách xử lý tên field trùng hoặc dữ liệu thừa theo định dạng.

[RFC 4180 CSV](https://www.rfc-editor.org/rfc/rfc4180) · [JSON Schema](https://json-schema.org/specification)

### F03.01.02 — Protobuf, Avro, CBOR và evolution

Protobuf giữ field number và quy tắc tương thích của wire. Avro có writer schema và reader schema với cơ chế resolution. CBOR là biểu diễn nhị phân cho dữ liệu có cấu trúc, với profile riêng khi cần canonical. Dựng cặp schema cũ/mới thêm field và thử đọc hai chiều. Không đổi nghĩa hoặc tái dùng mã field cũ mà bỏ qua reader hiện có.

[Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/) · [Apache Avro Specification](https://avro.apache.org/docs/current/specification/)

### F03.01.03 — Compression, checksum, canonicalization và streaming

Nén giảm byte nhưng tăng CPU và ảnh hưởng truy cập ngẫu nhiên theo cấu trúc khối. Checksum kiểm lỗi hoặc tính toàn vẹn theo cơ chế và giả định. Canonicalization tạo biểu diễn quyết định khi cần ký hoặc so byte. Streaming đọc theo block hoặc record và yêu cầu giới hạn tài nguyên. Tách validate schema với xác minh nguồn và quyền đọc.

[RFC 1952 Gzip](https://www.rfc-editor.org/rfc/rfc1952) · [RFC 8785 JSON Canonicalization](https://www.rfc-editor.org/rfc/rfc8785)

## Một mã nhân viên mất hai số 0

Nguồn xuất mã nhân viên `00127`. Nếu bên nhận ép mã sang số nguyên rồi ghi lại dưới dạng chuỗi, kết quả thành `127`. Hai giá trị có thể dẫn tới hai hồ sơ khác nhau. Đặc tả trường là chuỗi, giữ nguyên độ dài nếu nghiệp vụ yêu cầu và thêm ca đọc → ghi → đọc với giá trị kỳ vọng `00127`. Áp dụng cùng ca kiểm tra cho cả CSV lẫn JSON.

## Bài thực hành và tiêu chí kiểm chứng

Tạo fixture có Unicode, dấu phẩy, dòng mới và field mới. Viết hai reader rồi so kết quả. Đo đọc tuần tự và một phần dữ liệu. Xác minh cùng canonical bytes trước khi so checksum.

**Đợt rà kỹ thuật:** Chạy các reader đúng phiên bản. Đối chiếu profile định dạng và ghi rule cho BOM, timestamp và số.

**Đề cương gốc:** [F03 — Định dạng, serialization và khả năng tương tác](../outline/f03-interoperability-formats.md).
