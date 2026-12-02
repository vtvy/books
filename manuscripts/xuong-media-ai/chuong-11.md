Bài này nối lại từng phần thành một tệp. Dùng ảnh master từ Chương 3 và shot I2V từ Chương 4. Dùng take thoại và nhạc 20 giây của Chương 5. Đọc lại brief rồi chọn tài sản theo thứ tự ưu tiên: nhận diện mèo, giọng đọc, nhịp chuyển động. Nếu cần làm nhanh trong một buổi, chọn ảnh đầu đã đạt và thử một lần I2V trước khi cân nhắc lượt thứ hai. Xem bản mẫu 15 giây *(trong workspace gốc)*

### Shot list và timeline

1. **00:00–00:04.** Ảnh chủ đạo. Bắt đầu giọng ở 00:01, giữ một giây đầu để người xem kịp đọc hình.
2. **00:04–00:06.** Đoạn chuyển động nhẹ. Lấy hai giây đầu nếu hợp điểm vào và ra. Người dựng có thể dịch shot sang vùng yên hơn sau khi xem cả đoạn.
3. **00:06–00:15.** Giữ frame cuối của đoạn chuyển động làm ảnh kết. Hoàn tất câu thoại theo take thực. Nhạc giảm dần ở 1,5 giây cuối. Để người xem có một nhịp thở sau lời kể.

Giữ frame cuối để cú chuyển sang ảnh tĩnh ăn theo trạng thái của mèo. Trong shot mẫu, đầu mèo hạ xuống và nghiêng sang trái khi kết. Nếu cắt trở lại ảnh đầu, người xem sẽ thấy đầu mèo bật lên ngay. Có thể thêm crossfade trong trình dựng nếu muốn về lại ảnh đầu có chủ ý. Nếu phần đầu I2V đổi bố cục rõ rệt, dùng tĩnh xuyên suốt và thử một pan/zoom nhẹ trong Kdenlive.

### Chọn đường dựng

**Dựng tay trong Kdenlive.** Tạo project 1080×1920, 24 FPS. Nhập ảnh, clip, thoại và nhạc. Đặt các đoạn hình trên track video theo shot list, giọng trên một track audio và nhạc trên track thứ hai, tắt tiếng gốc của motion nếu có. Đặt câu thoại ở giây 1, kéo gain nhạc tới lúc nghe rõ từ đầu đến cuối. Tạo fade và đánh dấu hết tại giây 15. Nhập SRT rồi sửa timestamp theo take thật. Xuất H.264/AAC và mở lại file từ thư mục output để kiểm.

**Dựng theo mẫu FFmpeg.** [assemble_teaser.py](lab/assemble_teaser.py) tạo 15 giây, 1080×1920 ở 24 FPS, với ảnh tĩnh và clip chuyển động tùy chọn. Script crop giữa để vừa dọc, chuyển ảnh và clip về cùng kích thước và FPS, giữ frame cuối bằng `tpad`, lấy thoại từ giây 1, hạ nhạc theo `--music-db` và thêm fade. Tạo bản mới khi chỉnh tham số. Bản mix có limiter để kiểm đỉnh PCM, đo lại true peak sau mã hóa AAC. [FFmpeg Filters](https://ffmpeg.org/ffmpeg-filters.html)

Đặt đúng tệp vào `source` của project hoặc đổi các đường dẫn bên dưới theo output thực. Ví dụ giả định bạn chọn một PNG, một MP4 motion ít nhất 2 giây, một WAV giọng dài tối đa 12 giây và một WAV nhạc dài ít nhất 15 giây. Sau khi chọn tài sản, copy các bản hợp lệ với tên ví dụ. File giọng hoặc nhạc có thể dùng đuôi khác nếu FFprobe đọc được. Chỉ sửa đường dẫn để trỏ đến tệp có thật.

~~~powershell
$projectFolder = Join-Path $PWD 'projects\buoi-chieu-ben-ao'
$assets = Join-Path $projectFolder 'source'
$deliver = Join-Path $projectFolder 'output'
$assemble = @{
    cover = Join-Path $assets 'cover-base.png'
    motion = Join-Path $assets 'motion-v1.mp4'
    voice = Join-Path $assets 'voice-v1.wav'
    music = Join-Path $assets 'music-normalized.wav'
    output = Join-Path $deliver 'teaser-v1.mp4'
}
python .\ai-media-agents-book\lab\assemble_teaser.py --cover $assemble.cover --motion $assemble.motion --voice $assemble.voice --music $assemble.music --output $assemble.output
~~~

Bỏ cặp tham số `--motion $assemble.motion` để dựng bản ảnh tĩnh. Thêm `--music-db -18` để hạ nhạc thêm 4 dB so với mặc định. Script tạo MP4 sạch. Vì bản mẫu đã có `teaser-v1.mp4`, chọn tên `teaser-v2.mp4` nếu dựng lại trong cùng project. Khi cần phụ đề cháy hình, nhập MP4 sạch và SRT vào Kdenlive để chỉnh font và vị trí trước khi xuất.

OmniVoice trong workspace kèm `p0.words.json` do bước alignment tạo ra. Với take này, câu đầu bắt đầu ở 0,28 giây trong tệp thoại. Ghép thoại tại giây 1 cho mốc phụ đề 1,28 giây. Whisper chạy riêng trên toàn bản xuất nhận đúng câu nhưng gộp một đoạn từ 0,00 đến 4,98 giây. Bản SRT dùng mốc từ take và có khoảng đọc ngắn sau tiếng cuối. Đây là ví dụ cần kiểm nguồn nào có mốc phù hợp với mục đích. SRT của bài mẫu *(trong workspace gốc)* · Mốc chữ của take *(trong workspace gốc)*

### Xem và kiểm bản thật

~~~powershell
$teaser = Join-Path $deliver 'teaser-v1.mp4'
ffprobe -v error -show_entries 'format=duration:stream=codec_type,codec_name,width,height,avg_frame_rate,sample_rate' -of json $teaser
ffmpeg -hide_banner -i $teaser -vn -af 'loudnorm=I=-18:TP=-1.5:LRA=7:print_format=json' -f null NUL
~~~

Bản script cần có một video H.264 1080×1920 ở 24 FPS, một audio AAC và thời lượng đo quanh 15 giây. Xem ở 00:00, 00:04, 00:06 và ngay trước hết. Nếu màu mèo thay đổi khi cắt về ảnh, chọn lại mốc hoặc sửa shot. Nghe câu “nghe gió qua bờ cỏ” trên loa điện thoại để kiểm rõ vần cuối. Nếu người nghe phải đọc SRT mới hiểu, giảm nhạc trong câu và thử lại. Mục tiêu −18 LUFS ở đây là điểm đo nội bộ. Đọc lại thông số bàn giao khi làm cho một kênh cụ thể.

### Hồ sơ tài sản và bàn giao

Gói tối thiểu gồm `teaser-v1.mp4`, `teaser-vi.srt`, `cover-v1.png` và `manifest.json`. Khi dự án cần tái lập, thêm bản nguồn hoặc liên kết danh mục nội bộ cho từng tài sản, kèm hash. Ví dụ một mục ghi ảnh master để có thể đối chiếu:

~~~json
{
  "id": "cover-v1",
  "kind": "generated_still",
  "file": "cover-v1.png",
  "model_key": "flux-klein",
  "seed": 7,
  "width": 576,
  "height": 1024,
  "prompt_ref": "image-brief.txt",
  "workflow_ref": "assets/images/JOB-ID/workflow.json",
  "review_notes": "Kiểm màu lông, bố cục dọc và dấu chữ phủ"
}
~~~

Các tên workflow trong mẫu là minh họa. Dùng tên chính xác mà AIVE ghi ra. Khi dùng source quay, nhạc ngoài, ảnh tham chiếu hoặc voice preset, ghi nguồn và căn cứ dùng của từng thành phần. Để phát hành, đọc điều khoản của trọng số và tài sản cụ thể đang dùng. Khả năng chạy một model trên máy và quyền dùng đầu ra là hai vấn đề cần kiểm theo từng nguồn. Manifest của bài mẫu *(trong workspace gốc)*
