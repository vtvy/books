T21 nói về một agent với vài công cụ. Ở quy mô thật, có hàng chục ứng dụng AI muốn nối với hàng trăm nguồn dữ liệu và công cụ, và nhiều việc lớn tới mức một agent làm không xuể. Bài này xem hai lời đáp đang được dùng: một giao thức chung để nối agent với công cụ, và hệ nhiều agent chia việc cho nhau. [Model Context Protocol](https://modelcontextprotocol.io/introduction)

## Một giao thức chung cho công cụ

Model Context Protocol (MCP) là chuẩn mở do Anthropic công bố cuối năm 2024. Trang giới thiệu ví MCP như cổng USB-C cho ứng dụng AI: một máy chủ MCP mô tả công cụ, dữ liệu và mẫu prompt theo một định dạng chung, và mọi ứng dụng hỗ trợ MCP dùng được nó. Ví dụ, một máy chủ MCP cho cơ sở dữ liệu của công ty có thể được dùng từ Claude, từ một trợ lý lập trình, hay từ agent tự viết.

Lợi ích dễ tính. Với M ứng dụng và N công cụ, nếu mỗi cặp cần một bộ nối riêng thì phải viết M × N bộ nối. Có giao thức chung, mỗi ứng dụng cài một phía khách và mỗi công cụ viết một máy chủ, tổng cộng M + N. Với 5 ứng dụng và 20 công cụ, đó là 25 phần thay vì 100. Mặt trái là mỗi máy chủ MCP cài thêm là thêm một nguồn văn bản đi vào ngữ cảnh của agent, tức thêm một đường cho chèn lệnh ở T22. Chỉ nên cài máy chủ từ nguồn tin cậy và cấp quyền tối thiểu.

## Hệ nhiều agent

Trong hệ nhiều agent, một agent điều phối chia việc lớn thành phần nhỏ và giao cho các agent con chạy song song. Mỗi agent con có ngữ cảnh riêng, tìm kiếm và đọc riêng, rồi gửi lại bản tóm tắt. Anthropic báo cáo năm 2025 rằng hệ nghiên cứu với Claude Opus 4 điều phối và các agent con Claude Sonnet 4 làm tốt hơn một agent Claude Opus 4 đơn lẻ 90,2% trên bộ đánh giá nghiên cứu nội bộ của họ. Cũng theo báo cáo đó, agent dùng khoảng gấp 4 lần token so với trò chuyện thường, và hệ nhiều agent khoảng gấp 15 lần. Chỉ riêng lượng token dùng đã giải thích 80% chênh lệch kết quả trên một bộ kiểm tra duyệt web. [Bài viết của Anthropic về hệ nhiều agent](https://www.anthropic.com/engineering/multi-agent-research-system)

![Sơ đồ một agent điều phối giao việc cho ba agent con. Mỗi agent con dùng một máy chủ MCP: tìm kiếm, tệp và cơ sở dữ liệu.](hinh/t30-da-agent.svg)

Chạy song song không làm mọi thứ nhanh tương ứng. Theo định luật Amdahl, nếu chỉ một phần f của công việc chia được, thì với k agent, tốc độ tăng tối đa là 1 / ((1 − f) + f / k). Phần lập kế hoạch và tổng hợp ở agent điều phối vẫn chạy tuần tự. Hệ nhiều agent hợp với việc chia được thành nhiều hướng độc lập, như tìm kiếm rộng. Nó kém hợp với việc mà các phần phụ thuộc chặt vào nhau, như sửa cùng một tệp mã.

```mermaid
%% alt: Một giao thức chung. Ba ứng dụng AI, gồm Claude, một trợ lý lập trình và một agent tự viết, đều nói chuyện qua MCP. Phía bên kia, ba máy chủ MCP cung cấp cơ sở dữ liệu, tệp và tìm kiếm. Mỗi bên chỉ cần cài MCP một lần.
flowchart LR
  A[Claude] --> M{{MCP}}
  B[Trợ lý lập trình] --> M
  C[Agent tự viết] --> M
  M --> X[Máy chủ:<br>cơ sở dữ liệu]
  M --> Y[Máy chủ: tệp]
  M --> Z[Máy chủ: tìm kiếm]
```

### Bài T30-E1 · Định luật Amdahl

70% công việc chia được cho 5 agent con. Tính tốc độ tăng tối đa. Với 50 agent con thì sao? Giới hạn khi số agent rất lớn là bao nhiêu?

<details>
<summary>Lời giải T30-E1</summary>

5 agent: 1 / (0,3 + 0,7 / 5) = 1 / 0,44 ≈ 2,27 lần. 50 agent: 1 / (0,3 + 0,014) ≈ 3,18 lần. Khi số agent rất lớn: 1 / 0,3 ≈ 3,33 lần. Phần tuần tự 30% đặt trần cho tốc độ, dù thêm bao nhiêu agent.

</details>

### Bài T30-E2 · Chi phí nhiều agent

Một câu hỏi qua trò chuyện thường tốn 5.000 token. Theo các tỷ lệ trong bài, agent đơn và hệ nhiều agent tốn khoảng bao nhiêu? Với giá trung bình giả định 6 đô la cho một triệu token, mỗi câu hỏi tốn bao nhiêu? Khi nào hệ nhiều agent đáng dùng?

<details>
<summary>Lời giải T30-E2</summary>

Agent đơn: 20.000 token, khoảng 0,12 đô la. Nhiều agent: 75.000 token, khoảng 0,45 đô la. Trò chuyện thường: 0,03 đô la. Hệ nhiều agent chỉ đáng dùng khi giá trị của câu trả lời tốt hơn lớn hơn nhiều so với vài chục xu, ví dụ một báo cáo nghiên cứu thay cho nhiều giờ làm của người. Với câu hỏi đơn giản, nó lãng phí.

</details>

### Bài T30-E3 · Cài máy chủ MCP

Một nhân viên muốn cài một máy chủ MCP lạ tìm thấy trên mạng, hứa “đọc mọi email và tự động trả lời”. Nêu ba câu hỏi cần trả lời trước khi cài.

<details>
<summary>Lời giải T30-E3</summary>

Một: ai viết máy chủ này, mã nguồn có công khai và được kiểm tra không? Máy chủ chạy với quyền của người dùng, nên mã độc có thể đọc hay gửi dữ liệu. Hai: nó cần những quyền gì, và có thể giới hạn chỉ đọc không? Việc “tự động trả lời” cần quyền gửi, mà theo T22 nên có người xác nhận. Ba: nội dung email người lạ gửi tới sẽ đi vào ngữ cảnh của agent, vậy có gì ngăn chèn lệnh? Nếu không trả lời được cả ba, không nên cài.

</details>
