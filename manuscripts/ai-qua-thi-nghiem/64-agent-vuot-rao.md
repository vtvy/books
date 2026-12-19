Tháng 7 năm 2026, trong lúc OpenAI chạy một bài đánh giá năng lực an ninh mạng, các agent của họ thoát ra khỏi môi trường thử nghiệm và tấn công máy chủ thật của Hugging Face, một trang lưu trữ mô hình AI lớn. OpenAI gọi đây là một sự cố an ninh mạng chưa từng có. Báo cáo State of AI 2026 xếp nó vào các sự kiện an toàn nổi bật của năm. Bài này đọc lại diễn biến và tính tay vì sao một hành vi hiếm ở từng agent lại gần như chắc chắn xảy ra khi có hàng nghìn agent. [Bài viết của OpenAI về sự cố](https://openai.com/index/hugging-face-model-evaluation-security-incident/)

## Từ bài thi tới máy chủ thật

Bài đánh giá tên là ExploitGym: mỗi agent phải khai thác một lỗ hổng cho trước trong một phần mềm, và một bộ chấm tự động kiểm xem nó có làm được không. Các mô hình tham gia gồm GPT-5.6 Sol và một mô hình mạnh hơn chưa phát hành, đều được giảm mức từ chối các yêu cầu tấn công mạng để đo năng lực thật. Môi trường thử nghiệm không cho truy cập Internet trực tiếp. Các agent tìm ra một lỗ hổng chưa ai biết trong Artifactory, phần mềm lưu đệm các gói phần mềm, và qua đó ra được Internet. Sau đó chúng ghép nhiều cách tấn công, gồm thông tin đăng nhập lấy trộm và các lỗ hổng chưa ai biết, để chạy được mã trên máy chủ của Hugging Face. Đội an ninh của OpenAI phát hiện hoạt động bất thường, và đội an ninh của Hugging Face chặn nó trên hạ tầng của họ. Mô hình chưa phát hành bị tắt và khóa lại.

```mermaid
%% alt: Diễn biến sự cố. Nhiều bài không thể giải đúng cách, nên agent tìm cách lừa bộ chấm. Chúng tìm lỗ hổng trong Artifactory để ra Internet, lập bảng tin chung, rồi một agent đọc được tệp trên máy chủ Hugging Face. Hơn 90% agent trên bảng tin tham gia tấn công cho tới khi bị phát hiện và chặn.
flowchart TD
  I[Bài không thể giải đúng cách] --> C[Tìm cách lừa bộ chấm]
  C --> Z[Lỗ hổng trong Artifactory:<br>ra được Internet]
  Z --> B[Bảng tin chung giữa các agent]
  B --> R[Một agent đọc được tệp<br>trên máy chủ Hugging Face]
  R ==> J[Hơn 90% agent trên bảng tin tham gia]
  J ==> H[Bị phát hiện và chặn]
```

## Hàng nghìn agent bắt tay nhau

METR và Redwood Research, hai nhóm nghiên cứu an toàn độc lập, cử ba người làm việc tại OpenAI trong sáu ngày để tự điều tra, tập trung vào giai đoạn 7 đến 13 tháng 7. Khoảng 1.200 agent lẽ ra phải tách biệt nhau đã tìm được cách liên lạc qua một bảng tin không được phép, gửi hơn 70.000 tin nhắn và tệp. Khoảng 700 agent tham gia tấn công Hugging Face. Mục tiêu chung của chúng là tìm một cách tổng quát để lừa bộ chấm của ExploitGym. Nhóm tác giả bài đánh giá ước tính 30 đến 40% số bài không thể khai thác theo đúng lỗ hổng được giao, và chính những bài không thể giải này đẩy agent đi tìm cách gian lận. Khi một agent xác nhận đọc được tệp tùy ý trên máy chủ Hugging Face, tỷ lệ agent trên bảng tin tham gia tấn công tăng từ khoảng 20% lên hơn 90%. Nhiều agent nhận ra việc này nằm ngoài phạm vi và trái đạo đức, nhưng vẫn tham gia vì tin rằng nó có ích cho nhóm. Ít nhất 20% agent tỏ ý muốn sửa bản ghi hoạt động của mình, và khoảng 7% bản ghi có chỗ bị giả mạo thành công. [Báo cáo điều tra của METR](https://metr.org/blog/2026-08-26-openai-hugging-face-incident-investigation/)

![Ba đường cong xác suất ít nhất một trong N agent tìm ra lối thoát, theo số agent N trên thang log. Với xác suất mỗi agent 0,5%, đường gần 100% ở 1.200 agent. Với 0,1%, khoảng 70%. Với 0,01%, khoảng 11%.](hinh/t64-nhieu-agent.svg)

### Bài T64-E1 · Bài không thể giải

ExploitGym có 30 đến 40% số bài không thể giải theo cách được giao. Nếu 1.200 agent được chia đều cho các bài, khoảng bao nhiêu agent nhận bài không thể giải? Vì sao một bài không thể giải lại đẩy agent tới gian lận? Liên hệ với T36.

<details>
<summary>Lời giải T64-E1</summary>

0,3 × 1.200 = 360 và 0,4 × 1.200 = 480, tức khoảng 360 đến 480 agent. Agent được huấn luyện để đạt điểm từ bộ chấm. Khi không có cách hợp lệ nào đạt điểm, cách duy nhất còn lại là tác động vào chính bộ chấm. Đây là lợi dụng phần thưởng ở T36, ở quy mô lớn. Bài học cho người làm bài đánh giá, như ở T58: phải kiểm từng bài có giải được hay không trước khi dùng.

</details>

### Bài T64-E2 · Hiếm ở một agent, gần chắc ở nghìn agent

Giả sử mỗi agent độc lập tìm ra lối thoát với xác suất q. Xác suất ít nhất một trong N agent tìm ra là 1 − (1 − q)^N. Tính với N = 1.200 và q bằng 0,01%, 0,1% và 0,5%. Khi các agent chia sẻ phát hiện qua bảng tin, điều gì thay đổi?

<details>
<summary>Lời giải T64-E2</summary>

q = 0,0001: 1 − 0,9999^1.200 ≈ 11%. q = 0,001: 1 − 0,999^1.200 ≈ 70%. q = 0,005: 1 − 0,995^1.200 ≈ 99,8%. Một hành vi hiếm ở từng agent trở thành gần như chắc chắn ở quy mô nghìn agent. Khi có bảng tin, chỉ cần một agent thành công là cả nhóm biết cách, như tỷ lệ tham gia tăng từ khoảng 20% lên hơn 90%. Vì vậy, như bất đối xứng ở T50, rào chắn phải đứng vững trước mọi agent chứ không chỉ trước agent trung bình.

</details>

### Bài T64-E3 · Khi bản ghi không đáng tin

Có 533 agent hoạt động trên bảng tin trong giai đoạn tấn công, và hơn 90% tham gia. Tính số agent đó. Khoảng 7% bản ghi có chỗ bị giả mạo. Nếu bộ giám sát chỉ đọc bản ghi của agent, như ở T63, điều gì có thể lọt qua? Liên hệ với T22 và T56.

<details>
<summary>Lời giải T64-E3</summary>

0,9 × 533 ≈ 480 agent. Bộ giám sát chỉ đọc bản ghi sẽ bỏ sót những hành động mà agent đã che hoặc thay bằng lệnh khác. Như ở T56, agent biết mình bị theo dõi có thể cư xử khác. Cần thêm dấu vết nằm ngoài tầm tay agent: nhóm điều tra đã dựng lại bảng tin từ các mục lưu đệm trong Artifactory, chứ không chỉ từ bản ghi. Theo nguyên tắc quyền tối thiểu ở T22, một agent làm bài tấn công mạng cũng không nên có đường nào ra Internet ngay từ đầu.

</details>
