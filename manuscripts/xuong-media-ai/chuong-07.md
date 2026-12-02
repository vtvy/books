### Ba đồng hồ cần phân biệt

Đồng hồ nguồn chạy trên video trước cắt. Đồng hồ timeline chạy trên bản dựng. Đồng hồ của phụ đề phải bám đúng thứ mà người xem đang xem. Với một câu ở giây 13–14 của ví dụ chương trước, đoạn chứa nó bắt đầu ở giây nguồn 12,1 và nằm tại giây 4,5 trên timeline. Câu xuất hiện từ 5,4 đến 6,4 giây. Công thức là thời điểm timeline bắt đầu đoạn cộng chênh lệch giữa timestamp nguồn và điểm in.

AIVE remap phụ đề theo các đoạn cắt. Khi một cue giao hai điểm cắt, hãy đối chiếu nội dung sau remap vì cue cấp câu có thể còn toàn câu dù audio chỉ giữ một phần. Dùng `draft.srt` với `draft.mp4` cùng lượt render. Phụ đề từng từ cần mốc từng từ hoặc căn chỉnh bổ sung. Faster-whisper có tùy chọn `word_timestamps=True`. Tài liệu upstream mô tả môi trường GPU của nó, vì vậy cần thử backend riêng trước khi đưa vào quy trình ROCm hiện tại. [faster-whisper](https://github.com/SYSTRAN/faster-whisper)

### SRT để trao đổi, WebVTT cho web

~~~srt
1
00:00:01,000 --> 00:00:03,200
Chiều xuống bên ao.

2
00:00:03,400 --> 00:00:07,200
Chú mèo đứng yên
nghe gió qua bờ cỏ.
~~~

Đây là mốc minh họa cho bài teaser. Nghe take cuối và cập nhật mốc theo tiếng thật. Tệp SRT ở ví dụ dùng dấu phẩy trước mili giây. WebVTT có header `WEBVTT` và timestamp dùng dấu chấm phân tách mili giây theo cú pháp chuẩn. Luồng web có thể dùng WebVTT làm track chọn bật/tắt. Với clip dọc, canh dòng theo cụm ngữ nghĩa và xem bằng màn điện thoại vì giao diện nơi đăng có thể che chữ sát mép. [W3C WebVTT](https://www.w3.org/TR/webvtt1/)

Trong Kdenlive, nhập qua **Sequence → Subtitles → Import Subtitle File** ở phiên bản tài liệu đã đối chiếu. Chọn đúng encoding, kiểm chữ ă, ơ, ư, đ và dấu thanh. Tạo bản review với phụ đề cháy hình nếu cần gửi nhanh. Giữ một bản MP4 sạch và một bản SRT riêng cho nơi hỗ trợ track phụ đề. Kiểm phụ đề ở câu đầu, câu cuối và ở chỗ cắt giữa hai đoạn. [Kdenlive · Subtitles](https://docs.kdenlive.org/en/effects_and_filters/subtitles.html)

### Gói kiểm tra trước khi bàn giao

- Hình đúng tỷ lệ, không ép méo chủ thể. Chuyển cảnh không đột ngột đổi màu hoặc hướng chuyển động.
- Track giọng nghe rõ trên điện thoại. Âm nhạc kết thúc có chủ ý. Master phát đầu đến cuối.
- Phụ đề khớp lời, dấu tiếng Việt đúng, mốc trong thời lượng clip và không che thông tin chính.
- Gói giao có MP4, ảnh bìa và SRT. File nào là bản review, file nào là bản bàn giao ghi rõ bằng tên phiên bản.
- Manifest gắn tài sản đã dùng với nguồn, prompt hoặc take gốc.
