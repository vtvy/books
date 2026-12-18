T35 xét nhiễm dữ liệu và bộ đánh giá bão hòa. AI Index 2026 nêu thêm hai vấn đề: chính các câu hỏi trong bộ đánh giá có thể sai, và thứ hạng trên bảng xếp hạng có thể phản ánh việc thích nghi với nền tảng hơn là năng lực thật. Bài này tính tay vì sao chọn bản tốt nhất trong nhiều phiên bản làm điểm cao lên, và đọc đúng con số “tới 42%” mà báo cáo đưa ra. [AI Index 2026, Stanford HAI](https://hai.stanford.edu/ai-index/2026-ai-index-report)

## Câu hỏi sai trong bộ đánh giá

Truong và cộng sự năm 2025 dùng thống kê trên cách các mô hình trả lời từng câu để đánh dấu những câu đáng ngờ, rồi nhờ chuyên gia xem lại. Trên chín bộ đánh giá phổ biến, cách này đạt độ chuẩn tới 84%. AI Index 2026 báo tỷ lệ câu không hợp lệ từ 2% trên MMLU Math tới 42% trên GSM8K. Cần đọc kỹ: con số trong biểu đồ là độ chuẩn trên 50 câu bị đánh dấu đầu tiên, tức trong 50 câu phương pháp nghi ngờ nhất, có bao nhiêu phần trăm được chuyên gia xác nhận là sai. Nó không có nghĩa 42% toàn bộ GSM8K bị sai. [Bài báo Fantastic Bugs and Where to Find Them in AI Benchmarks](https://arxiv.org/abs/2511.16842)

## Ảo giác của bảng xếp hạng

Singh và cộng sự năm 2025 xem xét Chatbot Arena, bảng xếp hạng dựa trên người dùng so cặp câu trả lời theo mô hình Bradley–Terry ở T18. Họ thấy một số nhà phát triển thử riêng nhiều phiên bản trước khi công bố, rồi chỉ giữ điểm của bản tốt nhất. Trường hợp cực đoan là 27 phiên bản riêng của Meta trước khi ra Llama 4. Dữ liệu cũng không đều: Google và OpenAI ước tính nhận 19,2% và 20,4% toàn bộ dữ liệu của Arena, trong khi 83 mô hình mở trọng số cộng lại chỉ nhận 29,7%. Thêm dữ liệu Arena có thể làm tăng hiệu năng tương đối tới 112% trên chính phân phối của Arena. [Bài báo The Leaderboard Illusion](https://arxiv.org/abs/2504.20879)

Vì sao chọn bản tốt nhất làm điểm cao lên? Điểm đo được của mỗi phiên bản bằng năng lực thật cộng nhiễu. Dù mọi phiên bản giỏi như nhau, bản có nhiễu may mắn nhất sẽ có điểm cao nhất. Đây là cùng hiện tượng với Goodhart ở T36: khi một con số trở thành mục tiêu để chọn, nó bị đẩy lên quá năng lực thật.

![Đường điểm cao nhất kỳ vọng theo số phiên bản N từ 1 đến 30, tính bằng độ lệch chuẩn của nhiễu: 0 với 1 phiên bản, 0,56 với 2, 1,16 với 5, 1,54 với 10 và 2,00 với 27 phiên bản.](hinh/t58-diem-cao-nhat.svg)

### Bài T58-E1 · 27 phiên bản

27 phiên bản có cùng năng lực thật. Điểm đo được dao động với độ lệch chuẩn 5 điểm. Dùng hình để ước lượng bản tốt nhất cao hơn năng lực thật bao nhiêu điểm. Nếu chỉ thử 2 phiên bản thì sao?

<details>
<summary>Lời giải T58-E1</summary>

Với 27 phiên bản, điểm cao nhất kỳ vọng cao hơn khoảng 2,00 độ lệch chuẩn, tức 2 × 5 = 10 điểm. Với 2 phiên bản, khoảng 0,56 × 5 ≈ 2,8 điểm. Không ai gian lận, nhưng việc chọn bản tốt nhất rồi chỉ công bố bản đó đủ làm điểm cao hơn năng lực thật. Cách sửa là công bố mọi phiên bản đã thử, hoặc đo lại bản được chọn trên dữ liệu mới.

</details>

### Bài T58-E2 · Dữ liệu không đều

Tính tổng phần dữ liệu Arena của Google và OpenAI. Mỗi mô hình mở trọng số nhận trung bình bao nhiêu? Một nhà phát triển lớn nhận gấp bao nhiêu lần một mô hình mở trung bình?

<details>
<summary>Lời giải T58-E2</summary>

Google và OpenAI: 19,2 + 20,4 = 39,6%. Mỗi mô hình mở trung bình: 29,7 / 83 ≈ 0,36%. Google nhận khoảng 19,2 / 0,36 ≈ 54 lần, OpenAI khoảng 20,4 / 0,36 ≈ 57 lần. Ai có nhiều dữ liệu của bảng xếp hạng hơn thì có thể tinh chỉnh cho hợp với bảng đó hơn.

</details>

### Bài T58-E3 · Đọc đúng con số 42%

Trên GSM8K, trong 50 câu bị phương pháp đánh dấu, 42% được chuyên gia xác nhận là sai. Có bao nhiêu câu? Vì sao không thể kết luận 42% bộ GSM8K bị sai? Nếu 3% số câu của một bộ đánh giá không thể trả lời đúng, điểm tối đa thật sự là bao nhiêu, và điều này ảnh hưởng gì khi mọi mô hình đều gần 97%?

<details>
<summary>Lời giải T58-E3</summary>

0,42 × 50 = 21 câu. Phương pháp chọn ra 50 câu đáng ngờ nhất, nên tỷ lệ sai trong nhóm này cao hơn nhiều so với cả bộ. Muốn biết tỷ lệ của cả bộ, phải kiểm một mẫu ngẫu nhiên như ở T10. Nếu 3% câu không thể trả lời đúng, điểm tối đa thật sự là 97%. Khi các mô hình đều gần 97%, khác biệt còn lại chủ yếu là nhiễu và câu sai, như hiện tượng bão hòa ở T35.

</details>
