### Từ shot brief tới ảnh master

Ảnh tĩnh có thể làm bìa, storyboard và frame tham chiếu cho video. Chọn một bố cục gốc, sau đó giữ các điểm nhận diện khi sửa. Bài này dùng mèo cam có ngực trắng nhỏ, bờ ao ở nửa dưới và ánh chiều phía trái. Với video dọc, hãy chừa khoảng trống phía trên và dưới để đặt chữ sau khi xem trên điện thoại. Lập danh sách các chi tiết cần khóa từ ảnh đã duyệt. Một seed hỗ trợ so sánh trong cùng cấu hình. Muốn tái lập cần ghi cả model, workflow, độ phân giải, steps và môi trường chạy.

~~~powershell
$project = 'buoi-chieu-ben-ao'
$imagePrompt = 'Vertical watercolor frame, one orange cat with a small white chest patch on a village pond bank, warm golden light from the left, dark reeds, peaceful, open space above the cat, no text'
.\Run.cmd image --project $project --model flux-klein --prompt $imagePrompt --width 576 --height 1024 --seed 7
.\Run.cmd image --project $project --model flux-klein --prompt $imagePrompt --width 576 --height 1024 --seed 18
~~~

Hai lệnh giữ prompt và đổi seed. Loại ảnh có dấu hiệu sai rõ như hai mèo, mất mảng lông trắng, chủ thể sát mép hoặc chữ ngẫu nhiên chen vào cảnh. Tới lượt thứ ba chỉ đổi biến có giả thuyết rõ. Ví dụ, thêm “cat occupying the middle-third of the frame” nếu mèo quá nhỏ. `flux-klein` là khóa preset hiện có, trỏ tới trọng số FLUX.2 Klein 4B trong triển khai ComfyUI. Tài liệu ComfyUI mô tả luồng tạo và chỉnh ảnh. Model card của Black Forest Labs ghi Apache 2.0 cho bản 4B này. Khi đổi biến thể, đối chiếu lại đúng model card và bản tải. [FLUX.2 Klein trong ComfyUI](https://docs.comfy.org/tutorials/flux/flux-2-klein) · [Model card FLUX.2 Klein 4B](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)

Để giữ bố cục nhưng đổi nền, đưa đúng ảnh đã duyệt vào `edit-image`. Thay `cover-base.png` bằng tệp bạn đã chép từ output CLI. Với SDXL-family, CLI có `--negative` và `--strength` để cấu hình img2img. FLUX distilled nhận chỉ dẫn chính, với ảnh tham chiếu ở luồng edit.

~~~powershell
$base = Join-Path $PWD 'projects\buoi-chieu-ben-ao\source\cover-base.png'
.\Run.cmd edit-image --project $project --model flux-klein --input $base --prompt 'Keep the exact cat markings and position. Change only the sky to soft lavender dusk.' --width 576 --height 1024
.\Run.cmd review-image --input $base --brief 'One orange cat with white chest, room above subject, no accidental text'
~~~

Review local có thể đòi chuyển từ ComfyUI sang LLM. Hoàn tất batch ảnh và kiểm tra queue trước. Lưu nhận xét máy làm gợi ý, rồi mở ảnh ở 100% nhìn mắt, tai, chân, mép bóng và nền. Thu ảnh xuống cỡ icon để kiểm bố cục. Nếu sửa một vùng làm mèo đổi màu hoặc đổi dáng, ghi chú vùng mới và quay về bản master để thử lại.

### Bìa dọc và thumbnail ngang

Giữ bản bìa dọc cho teaser. Đối với thumbnail ngang, dùng backdrop có chủ thể bên phải và khoảng trống ở trái. CLI `thumbnail` ghép tiêu đề tiếng Việt sau bước sinh nền. Bản 1280×720 cần kiểm font và dấu bằng mắt.

~~~powershell
.\Run.cmd thumbnail --project $project --model flux-klein --prompt 'Wide watercolor, orange cat at right beside a pond, dark open sky at left for a title, no writing' --title 'CHIỀU BÊN AO'
~~~

**Bài tập.** Chọn hai ảnh từ cùng brief, viết lý do cho điểm bố cục và tính nhất quán. Ghép tiêu đề, xuất bản dọc và bản ngang. Nếu chữ mất dấu, sửa bước ghép chữ hoặc font trong trình biên tập. Nếu còn chữ giả trong ảnh nền, sửa ảnh trước khi ghép.
