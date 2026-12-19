T53 và T57 xét bài thi Olympic, nơi đáp án đã có người biết. Năm 2026, AI bắt đầu giải những bài toán mà chưa ai giải được. Tạp chí Quanta gọi một kết quả tháng 5 năm 2026 là chứng minh đầu tiên có ý nghĩa lịch sử do một mô hình AI tạo ra. Bài này tính tay bài toán đó và đọc một thí nghiệm thử giải hàng trăm bài toán mở bằng chứng minh hình thức. [Bài viết của Quanta Magazine](https://www.quantamagazine.org/how-ai-tore-through-a-mathematical-community-20260803/)

## Bài toán khoảng cách đơn vị

Đặt n điểm trên mặt phẳng. Nhiều nhất bao nhiêu cặp điểm cách nhau đúng 1? Erdős đặt câu hỏi này năm 1946. Các cách xếp dựa trên lưới vuông chỉ cho số cặp tăng nhanh hơn n một chút, và Erdős phỏng đoán không thể làm tốt hơn đáng kể: số cặp tối đa là n^(1+o(1)), trong đó o(1) tiến về 0 khi n tăng. Cận trên tốt nhất, O(n^(4/3)), có từ năm 1984 và gần như không đổi từ đó. [Bài viết của OpenAI về bài toán khoảng cách đơn vị](https://openai.com/index/model-disproves-discrete-geometry-conjecture/)

Ngày 20 tháng 5 năm 2026, OpenAI công bố một mô hình của họ đã bác bỏ phỏng đoán này. Với vô số giá trị n, chứng minh dựng được n điểm có ít nhất n^(1+δ) cặp cách nhau 1, với một số mũ cố định δ > 0. Chứng minh gốc không cho δ cụ thể, nhưng một cải tiến sắp công bố của nhà toán học Will Sawin cho δ = 0,014. Ý tưởng then chốt đến từ lý thuyết số đại số, một nhánh toán học chưa ai áp dụng thành công cho bài này. Theo Quanta, Tim Gowers nói nếu một người viết bài này gửi tạp chí Annals of Mathematics, ông sẽ đề nghị nhận đăng không do dự. Trong vài tuần, các nhà toán học đã cải tiến thêm kết quả.

![Hai đường số cặp chia cho n theo số điểm n trên thang log. Cận trên n^(1/3) tăng tới 10.000 ở n = 10¹². Cận dưới mới n^0,014 chỉ tăng chậm: 1,21 ở n = 10⁶ và 1,47 ở n = 10¹².](hinh/t62-khoang-cach-don-vi.svg)

## Giải bài toán mở hàng loạt bằng Lean

Tsoukalas và cộng sự năm 2026 thử một cách khác: cho agent viết chứng minh trong Lean, như AlphaProof ở T53, rồi để trình kiểm Lean xác nhận. Agent mạnh nhất tự giải được 9 trong 353 bài toán mở của Erdős, mỗi bài tốn vài trăm đô la, và chứng minh được 44 trong 492 phỏng đoán trong bách khoa dãy số nguyên OEIS. Một agent đơn giản chỉ xen kẽ giữa mô hình ngôn ngữ sinh chứng minh và Lean kiểm tra cũng giải lại được các bài Erdős đó, nhưng tốn hơn ở các bài khó nhất. Vì mọi chứng minh đều qua Lean, không cần lo chuyện bộ chấm tự động chấp nhận nhầm như ở T57. [Bài báo Advancing Mathematics Research with AI-Driven Formal Proof Search](https://arxiv.org/abs/2605.22763)

### Bài T62-E1 · Đếm trên lưới

Đặt k × k điểm trên lưới vuông cạnh 1. Đếm số cặp cách nhau đúng 1 theo chiều ngang và chiều dọc. Với k = 3, có bao nhiêu cặp? Với n = k² điểm, số cặp xấp xỉ bao nhiêu lần n?

<details>
<summary>Lời giải T62-E1</summary>

Mỗi hàng có k − 1 cặp liền nhau, k hàng cho k(k − 1). Chiều dọc cũng vậy. Tổng 2k(k − 1). Với k = 3: 2 × 3 × 2 = 12 cặp trên 9 điểm. Với n = k², số cặp 2k² − 2k ≈ 2n. Lưới cạnh 1 chỉ cho số cặp tỷ lệ với n. Erdős dùng lưới thu nhỏ khéo léo, để nhiều cặp có cùng một khoảng cách, mới được nhanh hơn n một chút.

</details>

### Bài T62-E2 · Số mũ nhỏ, ý nghĩa lớn

Với n = 10⁶ và n = 10¹², tính n^0,014 và n^(1/3). Cận dưới mới hơn đường n bao nhiêu phần trăm ở mỗi n? Vì sao một số mũ nhỏ như vậy vẫn đủ bác bỏ phỏng đoán?

<details>
<summary>Lời giải T62-E2</summary>

n = 10⁶: n^0,014 = 10^0,084 ≈ 1,21 và n^(1/3) = 100. n = 10¹²: n^0,014 = 10^0,168 ≈ 1,47 và n^(1/3) = 10.000. Cận dưới mới hơn đường n khoảng 21% và 47%. Phỏng đoán nói phần vượt n tăng chậm hơn mọi lũy thừa n^δ. Một δ cố định lớn hơn 0, dù nhỏ, cho thấy điều đó sai khi n đủ lớn. Câu hỏi về số mũ thật, ở đâu đó giữa 0,014 và 1/3, vẫn còn mở.

</details>

### Bài T62-E3 · Tỷ lệ thành công và chi phí

Tính tỷ lệ bài toán mở của Erdős và tỷ lệ phỏng đoán OEIS mà agent giải được. Nếu mỗi bài thử tốn khoảng 300 đô la, thử cả 353 bài Erdős tốn bao nhiêu? Vì sao một tỷ lệ thấp như vậy vẫn có ý nghĩa?

<details>
<summary>Lời giải T62-E3</summary>

9 / 353 ≈ 2,5% và 44 / 492 ≈ 8,9%. Thử cả 353 bài: 353 × 300 ≈ 106.000 đô la. Tỷ lệ thấp, nhưng đây là những bài các nhà toán học chưa giải được, có bài đã mở hàng chục năm. Mỗi lời giải đều được Lean xác nhận, nên không có lời giải sai lẫn vào. Như ở T27, khi có bộ kiểm chắc chắn, thử nhiều lần với tỷ lệ thành công thấp vẫn cho kết quả đáng tin.

</details>
