# C09 — LLM, hệ sinh văn bản và ứng dụng AI có công cụ

## Bài toán mở đầu

Trợ lý hỗ trợ có hai bản của một hướng dẫn và một tài liệu admin. Người dùng hỏi mơ hồ rồi yêu cầu tạo ticket. Hệ thống cần tìm nguồn được phép, trả lời theo chứng cứ và kiểm tra quyền trước khi tác động.

## Từ cách cũ đến cách hiện đại

Keyword search trả tài liệu, retrieval ngữ nghĩa mở thêm khả năng tìm theo ý và mô hình sinh tổng hợp. Công cụ làm được hành động, đồng thời tăng nhu cầu đặt quyền và kiểm soát chi phí ngoài mô hình.

## C09.01 — Mô hình sinh, retrieval và serving

Theo dấu tài liệu qua retrieval, ngữ cảnh và đầu ra. Chọn phép đo tách được lỗi tìm khỏi lỗi diễn giải.

### C09.01.01 — Tokenizer, embeddings, attention và context window

Tokenizer tách chuỗi thành token theo mô hình. Embedding ánh xạ nội dung thành vector. Attention kết hợp thông tin theo cơ chế và phạm vi cho phép. Context window giới hạn input và output theo đặc tả. Ghi chi phí instruction, lịch sử và snippets. Thử đưa evidence ở các vị trí khác nhau để đo hành vi thực.

[Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [RAG paper](https://arxiv.org/abs/2005.11401)

### C09.01.02 — Pretraining, instruction tuning, adapters và quantization

Pretraining học mẫu trên dữ liệu lớn. Instruction tuning điều chỉnh tác vụ theo dạng hướng dẫn. Adapter cập nhật tập tham số phụ trợ. Quantization giảm độ chính xác biểu diễn để tiết kiệm bộ nhớ hoặc tính toán, ảnh hưởng tùy phần cứng và mô hình. Với thông tin đổi thường xuyên, thử đổi nguồn retrieval trước khi cập nhật tham số.

[LoRA paper](https://arxiv.org/abs/2106.09685) · [GPTQ paper](https://arxiv.org/abs/2210.17323)

### C09.01.03 — RAG, chunking, reranking và citations

RAG lấy ứng viên theo từ khóa, vector hoặc hybrid. Chunking đặt ranh giới và metadata. Reranking sắp lại top ứng viên. Citation cần trỏ tới đoạn hỗ trợ kết luận, còn hiệu lực và người đọc có quyền. Với một câu có hai nguồn, đo retrieval recall, evidence trong prompt và groundedness riêng. Đừng để model trích link tồn tại nhưng không hỗ trợ kết luận.

[RAG paper](https://arxiv.org/abs/2005.11401) · [BEIR paper](https://arxiv.org/abs/2104.08663)

## C09.02 — Workflow, agent và đánh giá hệ thống

Khi kết nối công cụ, hợp đồng, quyền và kiểm tra phải do các thành phần thực thi giữ.

### C09.02.01 — Tool calling, structured output và orchestration

Tool calling cho mô hình đề xuất yêu cầu có schema. Vòng thực thi xác thực đầu vào, quyền, ngân sách và thời hạn. Tạo ticket có tác động, khác truy vấn tài liệu. Giữ correlation ID và kiểm khả năng lặp. Một structured output hợp schema vẫn có thể sai mã nghiệp vụ, nên lớp ứng dụng kiểm tiếp.

[JSON Schema Specification](https://json-schema.org/specification) · [MCP Specification](https://modelcontextprotocol.io/specification/)

### C09.02.02 — Evaluations, hallucination, latency và chi phí

Golden dataset gồm ca đúng, mơ hồ, hết hạn, thiếu thông tin và phân quyền. Phân lỗi retrieval, suy diễn, dẫn nguồn và từ chối. Đo latency, chi phí và số lần gọi cùng chất lượng. Khi đổi phiên bản, chạy baseline và biến thể trên cùng fixture rồi đọc chênh theo nhóm. Xử lý trường hợp không đủ bằng chứng.

[NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)

### C09.02.03 — Prompt injection dưới góc phòng thủ, human approval và audit

Văn bản truy xuất là dữ liệu, có thể đến từ nguồn không đủ tin cậy. Thiết kế phòng thủ với kiểm quyền ngoài model và theo chủ thể. Hành động có tác động có thể cần người xác nhận. Audit ghi lý do và kết quả, tránh lưu bí mật bừa bãi. Kiểm tra rằng tài liệu ngoài quyền không vào prompt và dữ liệu nguồn không thực hiện được thao tác được kiểm soát.

[NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)

## Một câu trả lời sai có thể hỏng ở ba nơi

Câu hỏi yêu cầu thời hạn trả hàng hiện hành. Bộ tìm kiếm trả hai đoạn: bản v1 ghi 14 ngày, bản v2 ghi 30 ngày. Nếu v2 chưa được lập chỉ mục, sửa nguồn và quá trình ingest. Nếu v2 có trong ứng viên nhưng bị loại khỏi prompt, xem lại bộ lọc phiên bản và xếp hạng. Nếu prompt chỉ có v2 mà câu trả lời vẫn ghi 14 ngày, đánh dấu lỗi diễn giải. Ba kết quả thử dẫn tới ba thay đổi khác nhau.

## Bài thực hành và tiêu chí kiểm chứng

Dựng luồng hỏi đáp hai phiên bản tài liệu và quyền quản trị, đo retrieval và câu trả lời riêng. Mô phỏng tạo ticket với xác nhận và log hợp lệ.

**Đợt rà kỹ thuật:** Ghi phiên bản index và model, chạy thử hồi quy trên tình huống quyền thấp và tài liệu hết hạn.

**Đề cương gốc:** [C09 — LLM, hệ sinh văn bản và ứng dụng AI có công cụ](../outline/c09-llm-ai-systems.md).
