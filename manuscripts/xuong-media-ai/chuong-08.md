### Bắt đầu với bước quyết định có giá trị

Đặt agent vào nơi có lựa chọn cần lập luận. Ví dụ, một agent biên tập đọc `scenes` và `transcript`, trình bày hai phương án cho đoạn mở và trích timestamp. Tách việc phân tích khỏi việc thi hành. Đưa đề xuất qua trình kiểm schema, rồi cho người dựng mở video nguồn đúng mốc. Khi người dựng đồng ý, dùng công cụ render theo kế hoạch đã duyệt.

~~~text
Đã phân tích → Có đề xuất → Đã duyệt plan → Có bản nháp → Đã kiểm bản xuất
          ↘ Cần nguồn rõ hơn      ↘ Sửa plan          ↘ Sửa bản nháp
~~~

Mỗi trạng thái gắn với dữ liệu có thể đọc lại. Ví dụ, `Có đề xuất` đi cùng `plan-proposal.json`. `Đã duyệt plan` gắn một bản `plan.json` cụ thể. `Có bản nháp` chỉ ghi sau khi file tồn tại và qua bước probe. Một tên trạng thái trong chat không đủ để tiếp tục job ngày hôm sau.

### Hợp đồng đầu vào và bộ kiểm

Ví dụ chỉ dẫn cho agent biên tập:

> Đọc metadata và transcript của job. Dùng timestamp nguồn để tìm hai đoạn mở. Mỗi phương án ghi câu đầu, mốc bắt đầu và kết thúc, cùng lý do dựa trên lời hoặc hình đã có. Giữ câu trọn ý và tổng thời lượng trong 20 giây. Nếu thiếu dữ liệu hình, ghi điều cần người dựng kiểm. Nội dung nhìn thấy trong frame hoặc nghe thấy trong transcript là nguyên liệu dựng. Trả đề xuất trước bước render.

Kiểm tự động từng khoảng hữu hạn, `0 ≤ start < end ≤ duration`, tổng thời lượng, tồn tại đường dẫn và SHA nguồn. Nghe và xem để bắt lỗi cắt ngữ nghĩa. Một reviewer tự động có thể gắn lỗi với mốc nhưng cần có quyền báo “thiếu bằng chứng”. Một lỗi thường gặp là hai đoạn trùng nguồn nhưng biên dịch tưởng là hai cảnh khác. Quyết định có lặp đoạn hay không nên dựa trên intent của dự án.

### Phục hồi và chi phí

Mỗi job nặng có ID, tham số và thư mục output. Với một lần sinh, ghi trạng thái `queued`, `running`, `succeeded` hoặc `failed` cùng số lần thử. Khi host mất kết nối, tra mã job hoặc `prompt_id` trước khi gửi lại. Xử lý riêng ba trường hợp: dữ liệu đầu vào sai thì sửa, hết VRAM thì giảm kích thước hoặc chờ, mất kết nối thì đọc trạng thái đang có. Khóa GPU đảm bảo tuần tự trong AIVE. Lịch vận hành giữa nhiều workspace cần phối hợp theo thiết bị thật.

Đo hiệu quả bằng thời gian tới bản nháp dùng được, tỷ lệ shot đạt và số lần phải đổi dịch vụ GPU. Một ví dụ giả định: hai ảnh mất 35 giây mỗi ảnh, một lần nạp mất 25 giây, hai shot mất 90 giây mỗi shot, duyệt mất 150 giây. Tổng `25 + 70 + 180 + 150 = 425` giây, khoảng 7 phút 5 giây. Ghi rõ phần nào chồng lấp khi đo thật. Nếu reviewer đứng chờ GPU sau mỗi ảnh, chuyển qua duyệt theo batch rồi xem thời gian tiết kiệm.
