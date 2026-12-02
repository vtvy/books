## A. Dấu vết nguồn theo lớp

- **Lệnh và cấu hình local.** Đối chiếu README workspace *(trong workspace gốc)*, AIVE README *(trong workspace gốc)*, media-services README *(trong workspace gốc)*, ghi chú khóa học *(trong workspace gốc)*, launcher Run.cmd *(trong workspace gốc)*, CLI *(trong workspace gốc)*, logic pipeline *(trong workspace gốc)* và workspace.toml *(trong workspace gốc)*. Khi ví dụ README cũ và mã chạy khác nhau, sách dùng tham số từ CLI hiện hành và đường dẫn tuyệt đối qua launcher.
- **MCP.** Đặc tả mới để định hướng, đặc tả phiên lab để hiểu kết quả thử, SDK v1 cho code. [Đặc tả 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) · [Đặc tả 2025-11-25](https://modelcontextprotocol.io/specification/2025-11-25) · [SDK v1](https://py.sdk.modelcontextprotocol.io/v1/) · [Lịch sử phát hành](https://github.com/modelcontextprotocol/python-sdk/releases).
- **Media generation.** Dùng API routes để hiểu hàng đợi và model project để xác định phạm vi hỗ trợ. Các kích thước, FPS và preset trên máy lấy từ AIVE. [ComfyUI Server API](https://docs.comfy.org/development/comfyui-server/comms_routes) · [FLUX.2 Klein](https://docs.comfy.org/tutorials/flux/flux-2-klein) · [Wan2.1](https://github.com/Wan-Video/Wan2.1) · [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5) · [OmniVoice](https://github.com/k2-fsa/OmniVoice).
- **ASR, xử lý và bàn giao.** Kho chính thức hoặc tài liệu công cụ về ASR, filter, probing và subtitle. [Whisper](https://github.com/openai/whisper) · [faster-whisper](https://github.com/SYSTRAN/faster-whisper) · [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html) · [FFprobe](https://ffmpeg.org/ffprobe.html) · [Kdenlive Subtitles](https://docs.kdenlive.org/en/effects_and_filters/subtitles.html) · [WebVTT](https://www.w3.org/TR/webvtt1/).

## B. Kiểm chứng trên P:\videos

- Chạy `Run.cmd --help`, `doctor`, `projects` và đối chiếu tham số trong mã nguồn. Lệnh cũ trong các README được đổi sang launcher gốc.
- Chạy smoke với ID `smoke-book-20261202`. Clip nguồn 6 giây, bản nháp 3 giây có audio và video. Tệp `timeline.mlt` và `timeline-fcp7.xml` được tạo.
- Client MCP chạy với SDK 1.30.0. Đã kiểm handshake 2025-11-25, hai tool, resource, prompt, overview, phân trang scene và từ chối ID ngoài định dạng.
- Tình trạng các bài sinh media và bản teaser được ghi trong [nhật ký chạy mẫu](kiem-chung.md). Việc nhập FCP7 XML vào Resolve chưa được kiểm.

## C. Thuật ngữ nhanh

- **ASR** nhận dạng lời nói và tạo transcript có thời gian.
- **TTS** tổng hợp giọng đọc từ chữ.
- **LLM** xử lý văn bản để lập kế hoạch và giải thích. **VLM** nhận thêm ảnh hoặc dữ liệu thị giác tùy model.
- **I2V và T2V** tạo chuyển động từ ảnh tham chiếu hoặc văn bản.
- **FPS** là số frame mỗi giây. Clip 33 frame ở 16 FPS chiếm xấp xỉ 2,06 giây.
- **Timebase** mô tả hệ đơn vị thời gian. Các trường `start` và `end` của AIVE trong sách dùng giây nguồn, còn time base của stream FFprobe có thể là một phân số theo tick.
- **Codec và container** lần lượt là cách mã hóa track và định dạng đóng gói. Một tệp MP4 có thể chứa H.264 và AAC.
- **Provenance** là hồ sơ nguồn gốc và cách tạo tài sản, từ phiên bản model hoặc video gốc tới thông số và lần chỉnh sửa.
