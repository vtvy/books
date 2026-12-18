Một mô hình ngôn ngữ lớn làm một việc lặp đi lặp lại: nhìn đoạn chữ đã có và cho xác suất của từng đơn vị chữ có thể đứng tiếp theo. Trước khi có mạng nơ-ron, người ta làm việc ấy bằng cách đếm. Bài này dựng một mô hình bigram từ bốn câu ngắn, tính xác suất của một câu và xử lý cặp từ chưa từng gặp. [Mô hình n-gram, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Word_n-gram_language_model)

## Đếm cặp từ

Kho văn bản gồm bốn câu: “mèo ăn cá”, “mèo ăn cơm”, “chó ăn cơm”, “mèo ngủ”. Đánh dấu đầu câu bằng ⟨đầu⟩. Mô hình bigram ước lượng xác suất từ tiếp theo chỉ dựa vào một từ đứng trước: P(từ | từ trước) = số lần cặp xuất hiện / số lần từ trước xuất hiện.

Sau ⟨đầu⟩ có “mèo” 3 lần, “chó” 1 lần, nên P(mèo | ⟨đầu⟩) = 3/4. Sau “mèo” có “ăn” 2 lần, “ngủ” 1 lần, nên P(ăn | mèo) = 2/3. Sau “ăn” có “cá” 1 lần, “cơm” 2 lần, nên P(cơm | ăn) = 2/3. Xác suất của câu “mèo ăn cơm” là tích 3/4 × 2/3 × 2/3 = 1/3. Đọc ngược lại, đây cũng là cách sinh văn bản: bốc từ đầu theo xác suất, rồi bốc từ tiếp theo, cứ thế.

## Cặp chưa gặp và đơn vị chữ

Câu “chó ngủ” rất bình thường, nhưng cặp “chó ngủ” chưa từng xuất hiện, nên mô hình cho xác suất 0. Một cách sửa đơn giản là làm trơn cộng một: cộng 1 vào mọi số đếm cặp, và cộng số từ vựng V vào mẫu. Kho trên có 6 từ: mèo, ăn, cá, cơm, chó, ngủ. Thêm dấu kết câu ⟨cuối⟩ là V = 7. Khi đó P(ngủ | chó) = (0 + 1) / (1 + 7) = 1/8.

Mô hình lớn khác ở hai điểm. Thứ nhất, nó nhìn cả đoạn dài phía trước chứ không chỉ một từ, nên mới giữ được mạch ý. Thứ hai, nó không làm việc trên từ mà trên token, những mẩu chữ do bộ tách token chọn. Một token có thể là một âm tiết tiếng Việt, một phần của âm tiết, hay một dấu câu. Nhưng câu hỏi cốt lõi vẫn là: với phần đã có, chữ nào có khả năng đứng tiếp theo.

### Bài T06-E1 · Xác suất một câu

Dùng mô hình bigram chưa làm trơn, tính xác suất câu “chó ăn cá”.

<details>
<summary>Lời giải T06-E1</summary>

P(chó | ⟨đầu⟩) = 1/4. Sau “chó” chỉ có “ăn”, nên P(ăn | chó) = 1. P(cá | ăn) = 1/3. Tích là 1/4 × 1 × 1/3 = 1/12. Câu này chưa có trong kho nhưng vẫn có xác suất dương, vì từng cặp đều đã gặp.

</details>

### Bài T06-E2 · Làm trơn

Với làm trơn cộng một và V = 7, tính P(ăn | mèo). So với khi chưa làm trơn.

<details>
<summary>Lời giải T06-E2</summary>

“mèo” xuất hiện 3 lần, cặp “mèo ăn” 2 lần. P = (2 + 1) / (3 + 7) = 3/10 = 0,3, thấp hơn 2/3. Làm trơn lấy bớt xác suất từ các cặp đã gặp để chia cho các cặp chưa gặp. Với kho quá nhỏ, cộng một lấy bớt quá nhiều. Kho lớn thì ảnh hưởng ít hơn.

</details>

### Bài T06-E3 · Mô hình chỉ biết điều đã đọc

Một bạn thêm 100 câu “mèo ăn cá” vào kho. Điều gì xảy ra với P(cá | ăn)? Liên hệ với dữ liệu huấn luyện của mô hình lớn.

<details>
<summary>Lời giải T06-E3</summary>

Cặp “ăn cá” còn 101 lần trên 103 lần “ăn”, nên P(cá | ăn) = 101/103 ≈ 0,98. Mô hình gần như luôn nói mèo ăn cá. Mô hình chỉ phản ánh tần suất trong dữ liệu nó đọc. Một điều lặp nhiều trên mạng sẽ được mô hình coi là “có khả năng cao”, dù đúng hay sai.

</details>
