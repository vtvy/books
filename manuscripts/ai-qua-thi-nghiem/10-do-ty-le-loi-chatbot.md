Chatbot đôi khi trả lời trôi chảy nhưng sai, thậm chí bịa ra nguồn không có thật. Hiện tượng này thường được gọi là ảo giác. Không thể biết một chatbot sai bao nhiêu nếu chỉ thử vài câu rồi nhận xét. Bài này đo tỷ lệ lỗi bằng một mẫu câu hỏi có đáp án kiểm được, tính khoảng tin cậy và tính cỡ mẫu cần thiết. [Ảo giác của AI, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence))

## Lập bộ câu hỏi kiểm

Một nhóm cần biết chatbot trả lời đúng đến đâu về quy định nghỉ phép của công ty. Nhóm soạn 50 câu hỏi mà đáp án có trong văn bản quy định, ghi đáp án trước, rồi hỏi chatbot từng câu. Một người đối chiếu từng câu trả lời với văn bản và chấm “đúng” hay “sai”, không chấm theo cảm giác câu văn hay hay dở. Kết quả là 7 câu sai trên 50, tỷ lệ lỗi 14%.

Bộ câu hỏi phải giống những câu người dùng thật sẽ hỏi. Nếu nhóm chỉ chọn câu dễ, tỷ lệ lỗi đo được sẽ thấp hơn thực tế. Không được sửa bộ câu hỏi sau khi đã thấy chatbot trả lời, vì như vậy giống nhìn tập kiểm tra ở T04.

## Khoảng tin cậy và cỡ mẫu

14% chỉ là ước lượng từ 50 câu. Khoảng tin cậy 95% theo công thức xấp xỉ chuẩn là p ± 1,96 × √(p(1 − p) / n). Với p = 0,14 và n = 50, sai số chuẩn là √(0,14 × 0,86 / 50) ≈ 0,049, nên khoảng là 14% ± 9,6%, tức khoảng 4,4% đến 23,6%. Với mẫu nhỏ, khoảng Wilson tin cậy hơn và cho khoảng 7,0% đến 26,2%. [Khoảng tin cậy cho tỷ lệ, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Binomial_proportion_confidence_interval)

Muốn biết tỷ lệ lỗi với sai số khoảng ±5%, cần n ≈ 1,96² × p(1 − p) / 0,05². Với p ≈ 0,14, n ≈ 185 câu. Nếu chưa biết p, dùng p = 0,5 cho trường hợp xấu nhất và được n ≈ 385. Cỡ mẫu tăng theo bình phương: muốn sai số giảm một nửa, cần gấp bốn lần số câu.

### Bài T10-E1 · Mẫu lớn hơn

Nhóm hỏi thêm cho đủ 200 câu, tổng cộng 28 câu sai. Tính tỷ lệ lỗi và khoảng tin cậy 95% theo công thức xấp xỉ chuẩn.

<details>
<summary>Lời giải T10-E1</summary>

p = 28 / 200 = 14%. Sai số chuẩn √(0,14 × 0,86 / 200) ≈ 0,0245. Khoảng là 14% ± 4,8%, tức khoảng 9,2% đến 18,8%. Cùng tỷ lệ lỗi, nhưng gấp bốn lần số câu thì khoảng hẹp đi một nửa.

</details>

### Bài T10-E2 · Hai phiên bản

Phiên bản mới sai 5 trên 50 câu, phiên bản cũ sai 7 trên 50 câu. Có thể kết luận phiên bản mới tốt hơn không?

<details>
<summary>Lời giải T10-E2</summary>

Chưa thể. 10% và 14% đều nằm gọn trong khoảng tin cậy rộng của nhau, và chênh nhau chỉ 2 câu. Cần một bộ câu hỏi lớn hơn, chạy cả hai phiên bản trên cùng các câu, rồi đếm những câu mà một bản đúng còn bản kia sai.

</details>

### Bài T10-E3 · Lỗi nào nặng hơn

Trong 7 câu sai, có 2 câu chatbot dẫn một điều khoản không có trong quy định. Vì sao nên đếm riêng loại lỗi này?

<details>
<summary>Lời giải T10-E3</summary>

Trả lời sai một con số còn có thể bị phát hiện khi người dùng đối chiếu. Dẫn một điều khoản không tồn tại khiến câu trả lời trông có căn cứ, nên người dùng dễ tin và khó phát hiện. Báo cáo nên tách tỷ lệ bịa nguồn khỏi tỷ lệ sai chung, và đặt ngưỡng chấp nhận riêng cho nó.

</details>
