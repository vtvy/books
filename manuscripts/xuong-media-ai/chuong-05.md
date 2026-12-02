Tách giọng, nhạc và âm môi trường thành track riêng. Mỗi track làm một việc. Giọng đưa thông điệp. Nhạc đặt nhịp. Một chút âm môi trường có thể làm hình thuyết phục hơn. Với teaser, bắt đầu bằng giọng và nhạc, chỉ thêm lớp thứ ba nếu giúp kể chuyện.

~~~powershell
$project = 'buoi-chieu-ben-ao'
.\Run.cmd music --project $project --prompt 'Quiet acoustic instrumental, sparse bamboo flute, soft plucked strings, slow evening mood, no vocals, gentle ending' --seconds 20 --seed 7
.\Run.cmd speech --project $project --text 'Chiều xuống bên ao. Chú mèo đứng yên nghe gió qua bờ cỏ.' --voice thai-son
~~~

ACE-Step 1.5 là model nhạc trong preset hiện có, dùng checkpoint Turbo AIO. `--lyrics` nhận lời đưa vào, còn bài này dùng instrumental để nhường chỗ cho giọng đọc. Nghe từ đầu đến cuối để kiểm tiếng ngân giống lời hát, điểm kết gắt và đoạn nhạc làm mờ phụ âm. OmniVoice là hệ TTS, còn `thai-son` là preset workspace. Khi dùng giọng tham chiếu của người thật, chỉ đưa vào dự án nếu bạn có quyền phù hợp và giữ thông tin chấp thuận cùng hồ sơ tài sản. Nếu câu tiếng Việt vấp, thử viết số thành chữ, đặt dấu ngắt, tách câu rồi nghe lại từng bản. [ACE-Step 1.5](https://github.com/ACE-Music/ACE-Step-1.5) · [ACE-Step trong ComfyUI](https://docs.comfy.org/tutorials/audio/ace-step/ace-step-v1-5) · [OmniVoice](https://github.com/k2-fsa/OmniVoice)

### Đưa âm thanh về một điểm xuất phát

~~~powershell
$sourceMusic = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\music-base.flac'
$cleanMusic = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\music-normalized.wav'
.\Run.cmd enhance-audio --input $sourceMusic --output $cleanMusic
~~~

Copy file nhạc được chọn vào `music-base.flac` nếu đầu ra thực sự là FLAC. Nếu nguồn là WAV hay MP3, dùng đúng tên tệp và đuôi thật. Preset enhancement trong workspace dùng DSP CPU, loudness normalization hai lượt hướng tới −18 LUFS và −1,5 dBTP, có fade ngắn và xuất WAV 48 kHz PCM 24 bit. Mục tiêu của riêng track là một điểm bắt đầu. Sau khi trộn, đo cả bản xuất. LUFS đo độ lớn cảm nhận theo phương pháp chuẩn hóa, dBTP là đỉnh thực ước lượng. Tích hợp quá ngắn, yên lặng hoặc chênh lệch động lớn có thể khiến số đo cần đọc cùng tai nghe.

~~~powershell
ffmpeg -hide_banner -i $cleanMusic -af 'loudnorm=I=-18:TP=-1.5:LRA=7:print_format=json' -f null NUL
~~~

Đọc `input_i` và `input_tp` để xem mức đầu vào của phép đo. `loudnorm` có thể chạy một lượt để thăm dò. Khi chuẩn hóa có chủ đích theo hai lượt, lấy các giá trị measured từ lượt một để thiết lập lượt hai, hoặc dùng preset AIVE. Nếu giọng lẫn vào nhạc, hạ gain track nhạc ở đoạn nói. Cho nhạc lên lại từ từ sau câu thoại. Bắt đầu thử giảm 10–15 dB so với mức nhạc cảm thấy dễ nghe khi đứng một mình, rồi chỉnh bằng tai. Kiểm true peak và lỗi clipping sau xuất. [FFmpeg Filters · loudnorm](https://ffmpeg.org/ffmpeg-filters.html#loudnorm)

**Bài tập.** Xuất hai bản 15 giây với nhạc ở hai mức. Cho một người nghe trên loa điện thoại rồi hỏi họ nghe được từng câu nào. Chọn bản theo độ rõ của tiếng Việt và cảm giác nhịp, ghi lại thiết lập đã dùng.
