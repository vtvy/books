## Lời mở đầu

Một người dựng video có thể mất cả buổi để xác định câu nào đáng giữ, dò lại mốc thời gian, sửa phụ đề và tìm một ảnh đủ tốt làm thumbnail. AI giúp ở nhiều chỗ trong buổi làm việc đó. Whisper đưa lời nói ra văn bản. Mô hình thị giác mô tả các khung hình đại diện. LLM đề xuất thứ tự đoạn cắt. ComfyUI sinh ảnh hoặc chuyển động. FFmpeg biến các mốc đã duyệt thành tệp xem được. Một agent có thể điều phối những công cụ ấy và trình bày kết quả để người dựng quyết định.

Cuốn sách dành cho người làm nội dung, biên tập viên và người xây quy trình cho nhóm nhỏ. Bạn cần biết mở PowerShell, đổi đường dẫn tệp và đọc JSON ở mức cơ bản. Mã Python xuất hiện từ phần MCP, nơi một client mẫu chạy được mà không cần LLM. Nếu chủ yếu cần dựng video, hãy làm Chương 2, 6 và 7 trước. Nếu cần xây hệ thống, hãy chạy bài thử CPU rồi nối MCP ở Chương 9–10.

Dự án xuyên suốt là *Một buổi chiều bên ao*, một teaser dọc 15 giây bằng tiếng Việt. Bài cuối dùng ảnh chủ đạo, một đoạn chuyển động ngắn, một câu giọng đọc, nhạc nền và phụ đề. Một nhánh thực hành khác dùng video quay sẵn để tập dựng theo transcript. Mỗi nhánh kết thúc bằng tệp có thể mở, kiểm tra và bàn giao.

Sách lấy `P:\videos` làm môi trường cụ thể. Các preset, model, số frame và cổng được ghi theo workspace này. Nguồn công khai dùng để đối chiếu khái niệm và API. Kết quả chạy được ghi riêng ở phụ lục kiểm chứng.

Các tệp lab có thể tải từ liên kết trong chương. Ví dụ gọi AIVE cần workspace Windows được mô tả trong sách. Tài liệu dẫn đến bản dựng, tài sản và cấu hình nội bộ ghi chú vị trí trong workspace gốc.
