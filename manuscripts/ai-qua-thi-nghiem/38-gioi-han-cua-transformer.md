Phần cuối của sách đi từ những gì ngành chưa biết sang những giới hạn đã được chứng minh hoặc đo được. Bài đầu tiên hỏi: một transformer trả lời ngay, không viết bước trung gian, làm được những bài toán nào? Lý thuyết cho thấy có những bài toán đơn giản mà nó không làm được với mọi độ dài đầu vào, và chuỗi suy nghĩ ở T27 mở rộng đúng phần đó. Bài này cũng xem một giới hạn đo được trong thí nghiệm: lời nguyền đảo chiều. [Bài báo của Merrill và Sabharwal](https://arxiv.org/abs/2310.07923)

## Độ sâu tuần tự cố định

Trong transformer, mỗi lớp xử lý mọi vị trí cùng lúc. Một mô hình 96 lớp trả lời ngay chỉ có 96 bước tính nối tiếp nhau, dù đầu vào dài bao nhiêu. Nhiều bài toán lại cần số bước nối tiếp tăng theo độ dài đầu vào. Ví dụ: theo dõi xem ai cầm bóng sau 1.000 lượt chuyền, mỗi lượt phụ thuộc lượt trước. Các kết quả lý thuyết cho thấy, dưới những giả thuyết chuẩn của lý thuyết độ phức tạp tính toán, có những bài như kiểm tra hai đỉnh của đồ thị có nối với nhau không, hay mô phỏng một máy trạng thái hữu hạn, mà transformer trả lời ngay không giải được với mọi độ dài đầu vào.

Khi viết chuỗi suy nghĩ, mỗi token mới lại đi qua cả 96 lớp và đọc được các token trước đó. 1.000 token suy nghĩ cho tối đa 96.000 bước nối tiếp. Merrill và Sabharwal năm 2023 chứng minh rằng mức tăng phụ thuộc vào số token. Số bước tăng theo logarit của độ dài đầu vào chỉ giúp rất ít. Số bước tăng tuyến tính đủ để nhận biết mọi ngôn ngữ chính quy. Số bước đa thức, với một biến thể chuẩn hóa, cho đúng lớp bài toán giải được trong thời gian đa thức. Đây là kết quả về khả năng biểu diễn: một bộ trọng số như vậy tồn tại. Nó không bảo đảm rằng huấn luyện sẽ tìm ra bộ trọng số đó.

![Hai lưới 4 lớp. Bên trái, trả lời ngay: đường tính đi thẳng qua 4 lớp của cột cuối, độ sâu tuần tự 4. Bên phải, có chuỗi suy nghĩ: token sinh ở đỉnh mỗi cột trở thành đầu vào của cột kế tiếp, đường tính đi qua 6 cột, độ sâu 4 × 6 = 24.](hinh/t38-do-sau-tuan-tu.svg)

## Lời nguyền đảo chiều

Berglund và cộng sự năm 2023 tinh chỉnh mô hình trên những câu bịa như “Uriah Hawthorne là người soạn Abyssal Melodies”. Mô hình trả lời được câu “Uriah Hawthorne là ai?”, nhưng với câu “Ai soạn Abyssal Melodies?” thì xác suất của tên đúng không cao hơn một tên ngẫu nhiên. Với người nổi tiếng thật, GPT-4 trả lời đúng câu hỏi mẹ của một ngôi sao là ai 79% số lần, nhưng chỉ đúng 33% khi hỏi ngược con của người mẹ đó là ai. [Bài báo Reversal Curse](https://arxiv.org/abs/2309.12288)

Mô hình học dự đoán token tiếp theo theo một chiều, nên “A là B” trong dữ liệu không tự động dạy “B là A”. Nhưng khi câu “A là B” nằm ngay trong ngữ cảnh, mô hình suy ngược được. Đây là thêm một lý do để dùng RAG như ở T20: đưa sự thật vào ngữ cảnh thay vì trông vào trí nhớ trong trọng số.

### Bài T38-E1 · Chuyền bóng

Giả định đơn giản: mỗi lớp xử lý được tối đa một lượt chuyền. Một mô hình 48 lớp trả lời ngay theo dõi được tối đa bao nhiêu lượt? Nếu mỗi token suy nghĩ ghi lại người cầm bóng sau một lượt, cần bao nhiêu token cho 1.000 lượt, và độ sâu tuần tự tối đa là bao nhiêu?

<details>
<summary>Lời giải T38-E1</summary>

Trả lời ngay: tối đa 48 lượt. Có chuỗi suy nghĩ: khoảng 1.000 token, mỗi token một lượt. Độ sâu tuần tự tối đa là 48 × 1.000 = 48.000 bước. Chuỗi suy nghĩ đổi token lấy độ sâu: bài cần nhiều bước nối tiếp thì phải trả bằng nhiều token. Giả định một lớp một lượt chỉ để minh họa. Mô hình thật có thể làm nhiều hơn hoặc ít hơn mỗi lớp.

</details>

### Bài T38-E2 · Một mô hình đơn giản của lời nguyền

Một tập dữ liệu có 10.000 sự thật dạng “A là B”. Chỉ 30% trong đó cũng xuất hiện ở dạng ngược “B là A”. Giả sử mô hình trả lời đúng 90% những câu hỏi theo chiều nó đã thấy, và gần như 0% theo chiều chưa thấy. Ước lượng độ đúng khi hỏi xuôi và khi hỏi ngược.

<details>
<summary>Lời giải T38-E2</summary>

Hỏi xuôi: mọi sự thật đều có chiều xuôi, nên khoảng 90%. Hỏi ngược: 0,3 × 0,9 + 0,7 × 0 = 27%. Khoảng chênh giống kết quả 79% và 33% của GPT-4. Mô hình này đơn giản hóa nhiều, nhưng giải thích được vì sao sự thật nổi tiếng, vốn được viết theo cả hai chiều, ít bị ảnh hưởng hơn.

</details>

### Bài T38-E3 · Thiết kế một bot tra cứu

Một thư viện muốn bot trả lời cả “Sách X do ai viết?” và “Tác giả Y viết những sách nào?”. Dựa vào bài, đề xuất cách làm để tránh lời nguyền đảo chiều.

<details>
<summary>Lời giải T38-E3</summary>

Không trông vào trí nhớ trong trọng số. Lưu dữ liệu sách trong một cơ sở dữ liệu có chỉ mục theo cả tên sách lẫn tên tác giả, rồi tra cứu như một công cụ ở T21 hoặc đưa đoạn tìm được vào ngữ cảnh như RAG ở T20. Khi “Sách X do Y viết” nằm trong ngữ cảnh, mô hình trả lời được cả hai chiều. Nếu vẫn muốn tinh chỉnh, cần viết dữ liệu theo cả hai chiều.

</details>
