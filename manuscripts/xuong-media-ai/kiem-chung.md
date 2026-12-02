Ngày 02/12/2026 tại `P:\videos`, trên AMD Radeon RX 9060 XT 16 GB. Các thời gian dưới đây là một lượt trên máy này, ghi từ hồ sơ từng job.

## Xưởng và pipeline CPU

- `Run.cmd --help`, `doctor` và `projects` chạy thành công. `doctor` tìm được FFmpeg/FFprobe, Kdenlive và các tệp runtime/model được nêu trong sách.
- [Bài thử CPU](lab/smoke.ps1) sinh nguồn 6 giây, 640×360, 24 FPS. AIVE cắt hai đoạn theo plan tay. Bản dựng 3 giây có cả video và audio. Hai tệp timeline được xuất ra. Bản dựng 3 giây *(trong workspace gốc)* · [Plan tay](lab/jobs/smoke-book-20261202/plan.json)

## Tài sản tổng hợp và teaser

- FLUX.2 Klein 4B, 576×1024, seed 7, 4 steps. Khoảng 34 giây tính theo hồ sơ job. Kết quả có một mèo cam, cảnh màu nước và viền giấy sáng. Giữ viền cho bài mẫu. Hồ sơ ảnh *(trong workspace gốc)*
- Wan Fun Inpaint 1.3B, 432×768, seed 7, 33 frame, 20 steps. Khoảng 5 phút 26 giây tính theo hồ sơ job. FFprobe xác nhận MP4 H.264, 16 FPS, 2,0625 giây. Quan sát ba frame cho thấy đầu mèo hạ và nghiêng. Bản dựng giữ frame cuối của đoạn đã dùng để tránh nhảy tư thế. Hồ sơ motion *(trong workspace gốc)*
- ACE-Step 1.5 Turbo AIO sinh FLAC 20 giây với seed 7 và 8 steps. Khoảng 20 giây tính theo hồ sơ job. Bước enhance xuất WAV 48 kHz stereo, 20 giây. Hồ sơ nhạc *(trong workspace gốc)*
- OmniVoice tạo WAV tiếng Việt khoảng 4,24 giây. Worker ghi 13 mốc từ bằng Whisper turbo ROCm. `Run.cmd transcribe --language vi` trên bản teaser nhận được đúng lời với dấu câu khác và gộp trong một segment. Mốc từng từ *(trong workspace gốc)* · Transcript teaser *(trong workspace gốc)*
- [Script dựng](lab/assemble_teaser.py) đã chạy nhánh ảnh tĩnh, nhánh có motion và bản teaser với media thật của bài. Bản giao dài đúng 15 giây, H.264 1080×1920 ở 24 FPS, AAC 48 kHz stereo. FFmpeg giải mã hết tệp thành công. Loudness đo trên bản AAC là −20,28 LUFS và −4,10 dBTP. Đây là số đo của mix mẫu. Teaser *(trong workspace gốc)* · SRT *(trong workspace gốc)* · Manifest *(trong workspace gốc)*

## MCP và agent

- [Client kiểm thử](lab/mcp_check.py) kết nối với [server](lab/mcp_server.py) qua stdio bằng SDK 1.30.0. Đã kiểm phiên giao thức 2025-11-25, hai tool, resource, prompt, đọc dữ liệu có schema và từ chối ID `..`.
- [Agent local](lab/edit_agent.py) đọc transcript teaser qua MCP và dùng `Run.cmd chat` với `moe`. Agent đề xuất ứng viên 0–4,98 giây, trạng thái `needs_review`. Dựa trên mốc từ trong take, tiếng cuối có thể kéo tới khoảng 5,08 giây của bản teaser. Cần nới điểm out và nghe lại nếu dùng đề xuất này. [Đề xuất agent](lab/jobs/teaser-book-20261202/agent-proposal.json)
- Nhánh thiếu transcript cũng chạy được. Với nguồn smoke, agent lấy cảnh qua MCP và đề xuất 0–3 giây theo giới hạn đầu vào.
- Pipeline AIVE đã đi hết `analyze → transcribe → describe → plan → render → export` trên teaser. Plan gốc 0–4,98 giây được giữ lại. Plan dùng để render đặt điểm out 5,35 giây để chừa đệm sau lời. FFprobe đọc bản cắt 5,375 giây có H.264 và AAC. `draft.srt` tự sinh giữ mốc ASR của cue, còn SRT của teaser bàn giao dùng mốc căn từ. Vision *(trong workspace gốc)* · [Plan gốc](lab/jobs/teaser-book-20261202/plan-model.json) · [Plan đã sửa](lab/jobs/teaser-book-20261202/plan.json) · Bản cắt *(trong workspace gốc)*

## Phạm vi kiểm chứng

- Đã kiểm tệp bàn giao bằng probing, giải mã và mốc từ. Mức nhạc theo loa thiết bị, chất lượng giọng theo tai người nghe và quyền dùng giọng tham chiếu cần được duyệt khi phát hành.
- File FCP7 XML đã được tạo. Việc nhập vào DaVinci Resolve và relink trên máy này còn chờ kiểm tra.
- Các nhánh bổ sung như SDXL, RealVisXL, bàn giao trên từng nền tảng và host MCP khác là hướng dẫn dựa trên mã và tài liệu nêu trong sách. Lượt kiểm này tập trung vào các nhánh cần cho teaser và bài cắt từ transcript.
