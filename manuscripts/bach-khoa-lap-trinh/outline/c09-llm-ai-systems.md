# C09 — LLM, hệ sinh văn bản và ứng dụng AI có công cụ

- **Bàn giao khi viết:** Một hệ hỏi đáp có bộ đánh giá, ngân sách và cơ chế phê duyệt hành động.
- **Mạch cũ → mới:** Tìm tài liệu theo từ khóa → retrieval ngữ nghĩa và generation → workflow có công cụ, log và kiểm soát quyền.
- **Kiến thức nối sang:** [B09](b09-specialized-stores.md), [C05](c05-application-security.md), [C08](c08-ml-engineering.md).

**Nguồn cấp chương.** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)

## C09.01 — Mô hình sinh, retrieval và serving

**Nguồn cấp mục.** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [RAG paper](https://arxiv.org/abs/2005.11401)

- **C09.01.01 Tokenizer, embeddings, attention và context window.** Theo dõi kích thước ngữ cảnh và phần thông tin bị bỏ qua. [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [RAG paper](https://arxiv.org/abs/2005.11401)
- **C09.01.02 Pretraining, instruction tuning, adapters và quantization.** So cập nhật khả năng với giảm chi phí inference. [LoRA paper](https://arxiv.org/abs/2106.09685) · [GPTQ paper](https://arxiv.org/abs/2210.17323)
- **C09.01.03 RAG, chunking, reranking và citations.** Đánh giá riêng retrieval failure và lỗi diễn giải. [RAG paper](https://arxiv.org/abs/2005.11401) · [BEIR paper](https://arxiv.org/abs/2104.08663)

## C09.02 — Workflow, agent và đánh giá hệ thống

**Nguồn cấp mục.** [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)

- **C09.02.01 Tool calling, structured output và orchestration.** Giới hạn schema nhập và quyền cho mỗi công cụ. [JSON Schema Specification](https://json-schema.org/specification) · [MCP Specification](https://modelcontextprotocol.io/specification/)
- **C09.02.02 Evaluations, hallucination, latency và chi phí.** Tạo golden dataset và phép đo hồi quy trước khi đổi prompt hoặc model. [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)
- **C09.02.03 Prompt injection dưới góc phòng thủ, human approval và audit.** Ngăn nội dung truy xuất điều khiển quyền, kiểm tra hành động có tác động. [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)
