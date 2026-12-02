### Chọn nguyên liệu và đi một vòng ngắn

Dùng một clip 30–90 giây do bạn sở hữu, có tiếng nói tiếng Việt. Nếu bạn quay mới, hãy nói ba câu: mở đề, một chi tiết và một câu kết. Để khoảng lặng ngắn giữa các câu để dễ quan sát các điểm cắt. Chép clip thành `source\quay-thu.mp4` của project. Chọn job ID mới rồi dựng theo từng bước.

~~~powershell
$source = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\quay-thu.mp4'
$job = Join-Path $PWD 'ai-media-agents-book\lab\jobs\phong-van-01'
.\Run.cmd analyze $source --output $job
.\Run.cmd transcribe $job --language vi
~~~

Dừng ở bước nào lỗi và xem log, rồi mới chạy bước sau. `metadata.json` có thông số và SHA-256, `scenes.json` lưu biên cảnh, `frames.json` chỉ đường tới ảnh đại diện, `audio.wav` là âm mono 16 kHz khi nguồn có tiếng. Bộ phát hiện cảnh có thể xem chớp sáng hoặc lia nhanh là chuyển cảnh. Đối chiếu những vị trí quan trọng bằng cách mở video và hai frame quanh mốc. Chỉ có tối đa 24 frame đại diện trong luồng phân tích hiện tại. Một hành động giữa các frame vẫn có thể biến mất khỏi tóm tắt thị giác.

`transcribe` tạo `transcript.json`, thường kèm tệp hoặc log ASR tùy backend. Chọn ba cụm phải đúng như địa danh, tên người và số liệu. Nghe lại quanh từng mốc. Nếu âm nền lấn lời, dùng bản thu rõ hơn hoặc chỉnh transcript trong bản biên tập. Với clip có lời nhỏ, nghe kỹ vùng yên lặng để phát hiện đoạn ASR tự điền. Whisper là hệ nhận dạng tiếng nói đa ngôn ngữ. Khả năng có model tiếng Việt cần được kiểm trên giọng, nhạc nền và microphone cụ thể. [Whisper upstream](https://github.com/openai/whisper)

### Thêm ngữ cảnh thị giác và lập plan

ROCm ASR chuyển dịch vụ GPU, vì vậy khởi động LLM sau bước transcript. Với bài này dùng `moe` vì đã có projector trong cấu hình của workspace. `describe` cần server đang chạy. Nếu mục tiêu là phỏng vấn ít thay đổi hình, có thể bỏ `describe` và dùng transcript. `plan` dùng cả hai khi có sẵn.

~~~powershell
.\Run.cmd start --model moe
.\Run.cmd describe $job
.\Run.cmd plan $job --brief 'Chọn một đoạn kể chuyện trọn ý bằng tiếng Việt, giữ câu hoàn chỉnh, mở sớm bằng chi tiết đáng nhớ, tối đa 20 giây' --max-seconds 20
Get-Content -Raw (Join-Path $job 'plan.json')
~~~

LLM nhận văn bản có timestamp và mô tả frame được chia thành các nhóm nhỏ. Với đoạn dài, AIVE gom đề xuất theo nhóm rồi kiểm lại trên tập khoảng hợp lệ. `plan-requests` giữ các phản hồi, `plan-provenance.json` ghi model, brief và những nguồn đã dùng. Nếu `plan` không tìm đoạn dài hợp lý khi chỉ có mốc frame thưa, đặt in/out thủ công dựa trên video hoặc bổ sung nguồn có transcript. Nguồn chỉ có hình cần người dựng xác nhận cả hành động và nhịp cắt.

Ví dụ schema thực của AIVE, tính bằng giây nguồn. Chỉ chép các số dưới đây khi chúng nằm trong video của bạn.

~~~json
{
  "title": "Đường xuống bờ ao",
  "clips": [
    {"start": 2.4, "end": 6.9, "reason": "Mở đề trọn câu"},
    {"start": 12.1, "end": 19.3, "reason": "Chi tiết và câu kết"}
  ]
}
~~~

Hai đoạn có tổng 11,7 giây. Đoạn thứ hai bắt đầu ở giây 4,5 của bản dựng và lấy hình nguồn từ giây 12,1. Cắt sát tiếng phụ âm làm câu khó hiểu dù schema hợp lệ. Dùng khoảng đệm ngắn nếu cả câu và tổng thời lượng cho phép. Sau khi sửa tay, cộng lại thời lượng. Giới hạn `--max-seconds` được kiểm khi lập plan, còn render kiểm schema và biên nguồn. Lưu lại `plan.json` đã duyệt cùng người duyệt và ngày khi làm việc theo nhóm.

Khi thử pipeline trên teaser trong sách, model chọn 0,00–4,98 giây theo segment ASR. Mốc căn từ của take cho thấy tiếng cuối kéo tới khoảng 5,08 giây sau khi ghép. Điểm out được sửa lên 5,35 giây trước khi render. Tệp xuất đo 5,375 giây khi hình được lượng tử theo frame ở 24 FPS. Kiểm lại cả audio và phụ đề sau khi đổi điểm cắt. [Plan do model tạo](lab/jobs/teaser-book-20261202/plan-model.json) · [Plan đã sửa](lab/jobs/teaser-book-20261202/plan.json) · Bản cắt *(trong workspace gốc)*

### Render và bàn giao cho trình dựng

~~~powershell
.\Run.cmd render $job
.\Run.cmd export $job
$draft = Join-Path $job 'draft.mp4'
ffprobe -v error -show_entries 'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate' -of json $draft
~~~

Render mặc định dùng x264 CPU. Nếu cần thử AMF, cho ra tên mới với `--encoder amd --output (Join-Path $job 'draft-amd-v1.mp4')`. So chất lượng chữ nhỏ và chi tiết tóc, không chỉ nhìn tốc độ. AMF tăng tốc mã hóa H.264, còn tốc độ cả pipeline phụ thuộc decode, filter và ổ đĩa. Khi render lại cùng job với tên MP4 mới, `draft.srt` và timeline trong job có thể được tạo lại. Sao chép gói từng phiên bản trước khi sửa plan để giữ đúng cặp video và phụ đề.

Dùng `draft.mp4` để phát lại ngay. `timeline.mlt` có thể dùng như library clip trong Kdenlive theo tài liệu workspace. Với mục tiêu chỉnh từng điểm cắt, mở nguồn và dựng lại theo `plan.json` hoặc thử đường trao đổi timeline trên một bài ngắn. `timeline-fcp7.xml` được tạo trong bài thử CPU. Việc nhập file đó vào Resolve vẫn cần xác minh trên máy này, đặc biệt về relink, frame rate và điểm cắt.

**Bài tập.** So hai phiên bản giữ cùng tổng thời lượng. Một bản theo bản chọn của model. Một bản do bạn sắp lại. Cho người xem tóm tắt thông điệp bằng một câu, rồi ghi đoạn nào làm họ hiểu rõ hơn.
