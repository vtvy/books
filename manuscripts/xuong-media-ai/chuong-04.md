Mô hình video hiệu quả nhất trong bài này khi mỗi shot chỉ có một hành động. Ảnh tĩnh đã khóa màu, mèo và bố cục. Prompt chuyển động mô tả phần cần thay đổi, biên độ và máy quay. “Lau sậy lay nhẹ, mèo quay đầu chậm, camera cố định” cho phép xem từng chi tiết. Khi yêu cầu cùng lúc chạy, xoay máy, đổi ánh sáng và cắt cảnh, khó truy ngược nguyên nhân khi ảnh bị trôi.

~~~powershell
$project = 'buoi-chieu-ben-ao'
$base = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\cover-base.png'
.\Run.cmd video --project $project --input $base --prompt 'Locked camera. Reeds sway gently and the cat turns its head slowly. Keep the cat markings and framing.' --width 432 --height 768 --frames 33 --steps 20 --seed 7
~~~

Có `--input` sẽ chọn preset Wan Fun Inpaint 1.3B của workspace. Bỏ ảnh để dùng preset Wan2.1 T2V 1.3B. Tài liệu Wan gốc mô tả họ model, còn CLI và triển khai local xác định kích thước, checkpoint và tham số khả dụng. Preset chạy 16 FPS với frame `4n+1` trong khoảng 5–81. Theo quy ước đếm frame của video ở 16 FPS, 33 frame khoảng 2,0625 giây và 81 frame khoảng 5,0625 giây. Dùng FFprobe kiểm độ dài container khi đặt lên timeline. [Wan2.1 upstream](https://github.com/Wan-Video/Wan2.1) · [FFprobe](https://ffmpeg.org/ffprobe.html)

Nếu thử ở 432×768 gặp vấn đề, tạo một mẫu nhẹ hơn ở 288×512 và giữ 33 frame. Theo dõi thời gian nạp model, sampling và xử lý sau sampling. Trong lần chạy mẫu, job 432×768 mất khoảng 5 phút 26 giây, dù thanh 20 bước sampling hoàn tất sau khoảng 63 giây. Chờ tới khi hàng đợi xác nhận hoàn tất và có file. Mức độ chi tiết giảm khi giảm kích thước và phóng lên, vì vậy có thể dùng 288×512 để duyệt chuyển động trước. Kiểm frame đầu, giữa, cuối và xem ở tốc độ thường. Nếu mảng lông trôi giữa shot, giảm biên độ và dùng lại ảnh đầu. Nếu chuyển động vẫn lỗi sau hai lần, thay shot bằng ảnh tĩnh có chuyển động pan/zoom từ trình dựng.

### ComfyUI trong hệ thống lớn hơn

Khi tự tích hợp ComfyUI, chuẩn bị workflow dạng API và chọn trước những node được phép chỉnh, chẳng hạn text prompt, seed và tên tệp. `POST /prompt` nhận graph, kiểm tra và trả `prompt_id` khi vào hàng đợi. Có thể theo dõi qua WebSocket hoặc truy vấn `/history/{prompt_id}`. Tệp output chỉ được coi là hoàn tất sau khi history có kết quả phù hợp và tệp tồn tại. Khi timeout, hãy xem `/queue` và `/history` trước khi nộp lại. Trong workspace này, gọi `Run.cmd video` để đi qua preset, khóa GPU và định tuyến output hiện có. Dùng kiến thức API để hiểu trạng thái, đọc log và thiết kế adapter về sau. [ComfyUI Server API](https://docs.comfy.org/development/comfyui-server/comms_routes)

### Chọn cách làm theo shot

Dùng video quay thật khi phải thể hiện địa điểm, sản phẩm, con người hoặc hành động chính xác. Dùng T2V khi hình minh họa mới và không cần khớp ảnh gốc. Dùng I2V khi cần giữ cấu trúc từ ảnh đã duyệt. Dùng animatic ảnh tĩnh cho storyboard hoặc khi chuyển động AI làm mất nhất quán. Với 15 giây, một shot sinh khoảng 2 giây cạnh hai đoạn tĩnh đủ để học quy trình và giảm số lượt sinh.
