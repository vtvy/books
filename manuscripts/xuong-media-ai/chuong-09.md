MCP chuẩn hóa việc host kết nối với nguồn dữ liệu và công cụ. Host là ứng dụng quản lý phiên và quyết định đưa dữ liệu nào vào ngữ cảnh model. Client trong host nói chuyện với server. Server công bố khả năng qua giao thức. Trong lab này, server đọc metadata và transcript trên đĩa. AIVE và ComfyUI tiếp tục làm công việc render hoặc sinh. [Đặc tả MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)

~~~text
Agent host / client thử nghiệm
        │  MCP qua stdio
        ▼
Server aive-book ── đọc metadata, scenes, transcript, plan
                              ▲
                        Run.cmd tạo job
                              │
                      AIVE / FFmpeg / AI local
~~~

- **Tools** phù hợp với thao tác có tham số như lấy tám dòng transcript theo job. Host có thể gọi tool trong ngữ cảnh hội thoại. Schema giúp kiểm tra tên, kiểu và phạm vi tham số.
- **Resources** giúp cung cấp ngữ cảnh theo URI. Lab có `aive://book/guide` để mô tả đơn vị timestamp và định dạng.
- **Prompts** gói mẫu tương tác tái dùng. Lab công bố `review_opening`, nhận ID job và gợi ý quy trình kiểm đoạn mở. Host hỗ trợ prompt có thể cho người dùng chủ động chọn mẫu này. [MCP Prompts](https://modelcontextprotocol.io/specification/2025-11-25/server/prompts)

Mức hỗ trợ từng khả năng tùy client. Bài lab dùng đường tương thích đã chạy với Python SDK 1.30.0 và phiên giao thức 2025-11-25. Tài liệu upstream cũng mô tả nhánh SDK 2.x và giao thức 2026-07-28. Khi chuyển phiên bản, dùng hướng dẫn tương ứng và chạy lại kiểm thử kết nối, danh sách tool và schema. [MCP Tools](https://modelcontextprotocol.io/specification/2025-11-25/server/tools) · [MCP Resources](https://modelcontextprotocol.io/specification/2025-11-25/server/resources) · [Python SDK v1](https://py.sdk.modelcontextprotocol.io/v1/) · [Các bản phát hành SDK](https://github.com/modelcontextprotocol/python-sdk/releases)

### Chọn transport theo môi trường

Dùng `stdio` khi host và server ở cùng máy. Client khởi chạy tiến trình và truyền thông điệp qua stdin/stdout. Ghi log vào stderr để stdout giữ luồng giao thức. Khi dùng một server để nhiều client kết nối qua mạng, Streamable HTTP là hướng khác cần cấu hình xác thực, quyền truy cập và cách phục hồi phiên tương ứng. Bài này giữ toàn bộ job trên đĩa local. [MCP Transports](https://modelcontextprotocol.io/specification/2025-11-25/basic/transports)

Hãy kiểm chỗ model chạy. Một MCP server local vẫn có thể đưa transcript vào một host gửi ngữ cảnh qua dịch vụ từ xa. Quy trình của workspace yêu cầu dùng client kiểm thử local hoặc host với model local và xử lý dữ liệu cục bộ. Giữ text trả về ngắn, cung cấp theo phân trang và chỉ trả ID job khi đủ dùng. Khung hình và audio lớn đi theo đường dẫn nội bộ hoặc xem trực tiếp bằng trình duyệt file, tùy cách tích hợp.
