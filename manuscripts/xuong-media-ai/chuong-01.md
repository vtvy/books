### Brief đủ rõ để giao việc

Hãy bắt đầu bằng một người xem và một hành động hoặc cảm xúc. Với teaser *Một buổi chiều bên ao*, người xem lướt trên điện thoại và có 15 giây. Họ cần thấy một chú mèo bên ao và cảm nhận nhịp chiều chậm. Tạo tác chuyển giao gồm video dọc, ảnh đại diện, phụ đề tách rời và hồ sơ nguồn. Khi brief viết “phim đẹp, cảm xúc”, agent có thể sinh nhiều tài sản nhưng thiếu căn cứ chọn bản nào.

Bản brief dưới đây là mẫu nội bộ. `max_motion_variants` là giới hạn do người làm bài chọn. Số lượt tạo thử ảnh và số lượt video có thể khác nhau vì chi phí thời gian khác nhau.

~~~json
{
  "project_id": "buoi-chieu-ben-ao",
  "audience": "Người xem tiếng Việt trên điện thoại",
  "message": "Một khoảnh khắc bình yên bên ao làng",
  "delivery": {
    "duration_seconds": 15,
    "width": 1080,
    "height": 1920,
    "fps": 24,
    "files": ["teaser-v1.mp4", "cover-v1.png", "teaser-vi.srt"]
  },
  "must_keep": ["Một mèo cam", "Màu chiều ấm", "Giọng đọc nghe rõ"],
  "max_image_variants": 3,
  "max_motion_variants": 2
}
~~~

Chuyển mỗi mục thành tiêu chí nhìn hoặc nghe được. “Một mèo cam” nghĩa là xem các shot để đếm chủ thể, so màu lông giữa đầu và cuối. “Giọng đọc nghe rõ” nghĩa là bật bản xuất trên loa điện thoại, để người chưa đọc kịch bản chép lại câu. “15 giây” kiểm bằng FFprobe và timeline. Một bản nháp có thể đạt phần kỹ thuật và vẫn phải sửa vì câu thoại vào quá muộn hoặc ảnh bìa khó đọc.

### Giao quyết định theo loại công việc

Một workflow cố định làm tốt việc lặp lại. Ví dụ, dùng cùng preset để tạo bản xem 540×960 của từng clip. Agent hữu ích khi có lựa chọn phụ thuộc ngữ cảnh. Ví dụ, xem hai đoạn transcript và giải thích đoạn nào tự đứng được khi tách khỏi phỏng vấn. Phần mềm dựng và bộ mã hóa đảm nhiệm các phép biến đổi xác định.

~~~text
Brief → shot list / đề xuất dựng → người dựng duyệt
                                     ↓
Nguồn thu hoặc sinh cục bộ → kiểm tra tài sản → ghép timeline
                                                       ↓
                                      bản nháp → duyệt → bàn giao
~~~

Một model có thể viết brief, so ảnh và đọc lại timeline trong ba lượt riêng. Mỗi lượt cần đầu vào và vai trò rõ. Lượt biên tập chỉ đề xuất, lượt kiểm tra chỉ chỉ ra lỗi và mốc bằng chứng. Nếu một lần gọi LLM đã tạo được đề xuất tốt và người dựng sửa nhanh, quy trình một lượt đã đủ.

**Bài tập.** Viết brief cho một video bạn thực sự muốn làm. Đặt trước ba lỗi khiến bạn loại một bản nháp. Nếu câu trả lời phụ thuộc thị hiếu, hãy thêm ví dụ đạt và chưa đạt.
