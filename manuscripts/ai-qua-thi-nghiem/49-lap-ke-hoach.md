AI Index 2025 kết luận rằng suy luận phức tạp vẫn là một thách thức: mô hình giải được đề thi Olympic toán nhưng vẫn vấp ở các bài lập kế hoạch như PlanBench, kể cả khi lời giải đúng chắc chắn tồn tại. Bài này tính tay vì sao lập kế hoạch khó, đọc các con số của mô hình suy luận trên PlanBench, và so với một chương trình lập kế hoạch cổ điển. [Bài báo PlanBench](https://arxiv.org/abs/2206.10498)

## Thế giới khối

Bài toán kinh điển là thế giới khối: vài khối có tên nằm trên bàn, xếp thành các chồng. Mỗi bước chỉ được nhấc một khối ở đỉnh chồng và đặt lên bàn hoặc lên đỉnh một chồng khác. Nhiệm vụ là tìm chuỗi bước đi từ trạng thái đầu tới trạng thái đích. Số trạng thái tăng rất nhanh: 3 khối có 13 trạng thái, 5 khối có 501, 10 khối có gần 59 triệu. Một chương trình lập kế hoạch cổ điển tìm kiếm có hệ thống trong không gian này và bảo đảm kế hoạch đúng nếu tìm được.

![Đường số trạng thái của thế giới khối theo số khối từ 1 đến 10 trên thang log: 13 trạng thái với 3 khối, 501 với 5 khối, 58.941.091 với 10 khối. Đường 2ⁿ để so sánh tăng chậm hơn nhiều.](hinh/t49-the-gioi-khoi.svg)

## Mô hình suy luận trên PlanBench

Valmeekam và cộng sự năm 2024 thử mô hình o1-preview của OpenAI trên 600 bài thế giới khối. Nó giải đúng 587 bài, tức 97,8%, một bước tiến lớn so với các mô hình trước. Nhưng khi đổi tên các khối và hành động thành những từ vô nghĩa, gọi là thế giới khối bí ẩn, dù logic không đổi, tỷ lệ chỉ còn 52,8%. Với 110 bài cần ít nhất 20 bước, tỷ lệ là 23,63%. Trong khi đó, chương trình lập kế hoạch cổ điển Fast Downward giải đúng 100% mọi bộ, trung bình 0,265 giây mỗi bài, so với 40,43 giây của o1-preview trên thế giới khối thường. [Bài báo LLMs Still Can’t Plan; Can LRMs?](https://arxiv.org/abs/2409.13373)

Kết quả này phù hợp với T38: mô hình làm tốt hơn khi được nghĩ lâu, nhưng không có bảo đảm đúng như một thuật toán. Một hướng thực tế là kết hợp: mô hình ngôn ngữ hiểu yêu cầu và đề xuất kế hoạch, còn một bộ kiểm hoặc chương trình lập kế hoạch cổ điển kiểm tra hay tìm kế hoạch, giống vai trò của bộ kiểm ở T27 và T46.

### Bài T49-E1 · Đếm trạng thái 3 khối

Với 3 khối A, B, C, đếm số trạng thái theo số chồng: cả ba thành một chồng, hai chồng, và ba chồng riêng lẻ. Kiểm tra tổng bằng 13.

<details>
<summary>Lời giải T49-E1</summary>

Một chồng ba khối: thứ tự từ dưới lên có 3! = 6 cách. Hai chồng, một chồng 2 khối và một chồng 1 khối: chọn khối đứng riêng có 3 cách, hai khối còn lại xếp theo 2 thứ tự, nên 6 cách. Ba chồng riêng lẻ: 1 cách. Tổng 6 + 6 + 1 = 13.

</details>

### Bài T49-E2 · Đọc các con số

Tính số bài o1-preview giải đúng trên thế giới khối bí ẩn và trên bộ 110 bài dài. Fast Downward nhanh hơn bao nhiêu lần trên thế giới khối thường?

<details>
<summary>Lời giải T49-E2</summary>

Thế giới khối bí ẩn: 0,528 × 600 ≈ 317 bài. Bộ bài dài: 0,2363 × 110 ≈ 26 bài. Tốc độ: 40,43 / 0,265 ≈ 153 lần. Mô hình suy luận chậm hơn, tốn hơn, và không bảo đảm đúng. Ưu điểm của nó là nhận yêu cầu bằng ngôn ngữ tự nhiên, không cần ai viết lại bài toán thành ngôn ngữ hình thức.

</details>

### Bài T49-E3 · Vì sao đổi tên làm giảm điểm

Logic của thế giới khối bí ẩn giống hệt thế giới khối thường, chỉ đổi tên. Điểm giảm từ 97,8% xuống 52,8%. Điều này gợi ý gì về cách mô hình giải bài? Liên hệ với T35.

<details>
<summary>Lời giải T49-E3</summary>

Nếu mô hình suy luận hoàn toàn theo quy tắc, đổi tên không làm điểm thay đổi. Điểm giảm mạnh gợi ý rằng một phần thành công đến từ việc nhận ra một bài toán quen, vốn có nhiều trong dữ liệu huấn luyện, chứ không chỉ từ suy luận trừu tượng. Đây là lý do T35 khuyên dùng đề mới hoặc đề đã biến đổi để đánh giá: điểm trên đề quen có thể đánh giá quá cao năng lực thật.

</details>
