Mở PowerShell ở `P:\videos`. Mọi lệnh AIVE trong sách chạy qua `Run.cmd`. Launcher chuyển thư mục làm việc nội bộ sang `ai-video-editor`, vì vậy truyền đường dẫn tuyệt đối cho tệp và job. `Join-Path $PWD ...` tạo đường dẫn từ gốc khi bạn đứng đúng thư mục. Đặt mỗi thử nghiệm trong folder riêng để giữ nguồn và dễ quay lại.

~~~powershell
Set-Location P:\videos
.\Run.cmd --help
.\Run.cmd doctor
.\Run.cmd projects
~~~

Ngày 02/12/2026, `doctor` thấy FFmpeg, FFprobe, Kdenlive 26.08.3 và thiết bị AMD RX 9060 XT với khoảng 16 GB VRAM. Probe thấy file cho `9b`, `27b`, `moe`, Whisper ROCm, FLUX Klein, Wan, ACE-Step và các model ảnh khác. Lúc kiểm tra, ComfyUI ở 8189 đang tắt. Với model mới tải, so dung lượng và SHA-256 với bản phát hành đáng tin cậy trước khi thử nạp. `doctor` kiểm sự hiện diện của tệp.

Cấu hình gốc là `workspace.toml`. Cổng local của ComfyUI là 8189, LLM là 8766. Workspace stories dùng 8188 và 8765. Khi cần biết ComfyUI có sẵn sàng nhận job, xem `.\Run.cmd comfy status`. Nếu dịch vụ đang chạy, mở `http://127.0.0.1:8189/queue` để xem job trước khi dùng một lệnh có khả năng chuyển dịch vụ. Giữ cả stories trong lịch sử dụng GPU. Các custom node của ComfyUI tắt ở workspace này, vì vậy một workflow tải từ mạng cần kiểm tra node và model trước khi dùng.

`9b` là điểm xuất phát cho bản thử. `moe` có projector để dùng ảnh và đã có số đo riêng trong ghi chú workspace. `27b` cũng có file projector, đồng thời số đo cũ cho thấy nạp và sinh chậm hơn trên máy này. Đo lại theo việc cụ thể. Với transcript, tiêu chí có thể là giữ mốc và số câu trọn ý. Với vision, dùng ba frame có chi tiết bạn đã biết. Bản quantization, context, VRAM và thời gian nạp tác động lên kết quả. Ở máy khác, bắt đầu bằng một mẫu nhỏ. [llama.cpp](https://github.com/ggml-org/llama.cpp)

### Bài thử CPU có sẵn

Bài thử sinh clip 640×360, 24 FPS, 6 giây với âm thử. Hai đoạn `0,5–2,0` và `3,0–4,5` tạo bản dựng 3 giây. Script chạy analyze, ghi plan thủ công, render, export và kiểm tra hai stream cùng hai tệp timeline. Dùng ID mới khi chạy lại.

~~~powershell
.\ai-media-agents-book\lab\smoke.ps1 -JobId smoke-cua-minh
~~~

Mở `ai-media-agents-book\lab\jobs\smoke-cua-minh\draft.mp4` và xem hai điểm cắt. Bài này cô lập lỗi đường dẫn, FFmpeg và schema trước khi bạn đưa ASR, LLM hay model sinh ảnh vào. Nếu dùng PowerShell 7, `Set-Content -Encoding utf8` ghi UTF-8 phù hợp với loader của AIVE. Trong Windows PowerShell 5.1, khi tự tạo JSON hãy lưu UTF-8 không BOM bằng trình soạn thảo. Script lab tự dùng bộ ghi UTF-8 không BOM.

### Bố trí tệp của dự án xuyên suốt

~~~powershell
.\Run.cmd projects
# Chạy dòng dưới khi ID chưa xuất hiện trong danh sách.
.\Run.cmd project-new buoi-chieu-ben-ao --name 'Một buổi chiều bên ao'
~~~

Project có `source`, `assets`, `cache` và `output`. Giữ video gốc, ảnh tham chiếu và ghi chú quyền sử dụng trong `source`. AIVE lưu biến thể và thông tin sinh thành từng job trong `assets`. Chép tài sản đã duyệt bằng tên dễ nhận vào một folder làm việc riêng. Đặt bản bàn giao có phiên bản trong `output`. Nếu đổi override input/output trong `workspace.toml`, đọc lại manifest và log trước khi áp dụng các đường dẫn mẫu.
