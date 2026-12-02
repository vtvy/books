### Từ một video tới một series

Giữ một thư mục preset theo format. Ví dụ, dọc 15 giây cần khung 9:16, giọng bắt đầu ở giây 1 và nhạc fade cuối. Reply video phỏng vấn có dự trù hai cách mở và yêu cầu xác minh tên/số. Cập nhật preset khi có ba job thực chứng minh một quy tắc giúp tiết kiệm thời gian. Giữ vài job đại diện làm bài kiểm hồi quy khi đổi model hoặc workflow.

Một thư mục bàn giao ví dụ có thể gồm:

~~~text
prompt/
  brief.md
  image-brief.txt
review/
  review-v1.md
output/
  teaser-v1.mp4
  teaser-vi.srt
  cover-v1.png
  manifest.json
~~~

Với nhiều video, workflow có thể chạy kiểm file đầu vào trước, gom ASR thành một lượt, sau đó gom LLM lập plan hoặc chia nhóm sinh ComfyUI. Xếp mode GPU theo lượt. Ghi thời gian nạp, thời gian chạy và số bản được chọn. Khi một vùng công việc chậm, phân biệt chi phí chuyển model, chi phí suy luận và lượt người dựng chờ để đo đúng.

### Xử lý lỗi theo triệu chứng

- **Relative path báo thiếu dù file có thật.** In ra đường dẫn tuyệt đối rồi gọi `Run.cmd` từ gốc. Launcher đổi thư mục bên trong.
- **Model có mặt nhưng nạp lỗi.** Xác minh dung lượng, SHA-256 và yêu cầu workflow. Chạy một tác vụ nhỏ để cô lập vấn đề. Đường dẫn D: có thể trỏ qua junction sang P:.
- **ComfyUI không nhả job hoặc GPU đầy.** Mở queue và chờ job hiện có. Nếu sinh video, thử giảm kích thước trước khi tăng FPS hay số frame. Tách vision review ra khỏi batch sinh.
- **LLM chọn đoạn ngoài biên hoặc trích sai lời.** Kiểm transcript và `plan-requests`. Dựa trên timestamp đã xác minh và sửa tay trước khi render.
- **SRT lệch sau cắt.** Kiểm file phụ đề tương ứng đúng revision của draft. Tính lại theo mapping nguồn sang timeline, rồi nghe các cue sát điểm cắt.
- **MCP tool xuất hiện nhưng gọi lỗi.** Xem `available`, kiểm job nằm trong `lab/jobs` và tệp đúng tên. Chạy `mcp_check.py` để cô lập kết nối transport.
- **Đọc artifact quá lớn.** Chia nguồn thành video ngắn ở bước chuẩn bị, hoặc thay server đọc JSON toàn bộ bằng cơ sở dữ liệu có chỉ mục khi triển khai dài hạn.
- **Kdenlive/Resolve không nhận timeline như mong đợi.** Dùng MP4 sạch, SRT riêng và `plan.json` để dựng lại. Kiểm việc trao đổi timeline bằng một mẫu nhỏ trước khi phụ thuộc vào nó trong giao hàng.

### Lộ trình bốn buổi

1. **Buổi 1 · Dựng CPU.** Chạy smoke, đọc SHA và plan, đổi khoảng cắt trên job bài tập của bạn. Đầu ra là một bản nháp 3 giây bạn giải thích được bằng mốc nguồn.
2. **Buổi 2 · Tạo tài sản.** Chọn hai ảnh, một chuyển động và hai bản mix. Đầu ra là shot list và bộ asset duyệt có thông tin nguồn.
3. **Buổi 3 · Từ transcript tới phụ đề.** Dựng một đoạn từ clip tự quay. Đầu ra là draft, SRT đã nghe lại và plan giữ câu trọn ý.
4. **Buổi 4 · Kết nối và bàn giao.** Chạy MCP, cho agent đọc bối cảnh job, thực hiện một thay đổi được duyệt và giao teaser đủ file.

Khi kết thúc, thử giao toàn bộ thư mục cho một người khác. Nếu họ tìm thấy nguồn, chạy lại smoke, đọc được thứ tự shot và sửa một mốc mà không hỏi bạn, quy trình đã có đủ tài liệu để dùng lại.
