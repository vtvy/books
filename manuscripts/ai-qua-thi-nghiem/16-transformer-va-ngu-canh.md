Một transformer chồng nhiều khối giống nhau. Mỗi khối có một lớp attention như ở T15 và một mạng nơ-ron hai lớp như ở T12, cùng các kết nối tắt. Bài này đếm số tham số của một mô hình cỡ GPT-2 nhỏ, rồi tính chi phí khi cửa sổ ngữ cảnh dài ra. Đây là lý do một cuộc trò chuyện rất dài làm chatbot chậm hơn và tốn hơn. [Transformer, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Transformer_(deep_learning_architecture))

## Đếm tham số

Gọi d là số chiều của vectơ ẩn. Lớp attention có bốn ma trận d × d cho query, key, value và đầu ra, tức 4d² tham số. Mạng hai lớp phía sau thường mở rộng lên 4d chiều rồi thu về d, tức 2 × d × 4d = 8d² tham số. Mỗi khối có khoảng 12d² tham số, chưa tính các số hạng nhỏ như độ lệch.

Một mô hình có d = 768, 12 khối, từ vựng 50.257 token và ngữ cảnh 1.024 token. Các khối có 12 × 12 × 768² ≈ 84,9 triệu tham số. Bảng nhúng token có 50.257 × 768 ≈ 38,6 triệu. Bảng nhúng vị trí có 1.024 × 768 ≈ 0,8 triệu. Tổng khoảng 124 triệu tham số. Đây đúng là cấu hình và con số thường được nêu cho GPT-2 bản nhỏ, ra mắt năm 2019. Mô hình ngôn ngữ lớn ngày nay có từ hàng tỷ đến hàng trăm tỷ tham số, theo cùng công thức. [GPT-2, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/GPT-2)

## Ngữ cảnh dài tốn gì

Cửa sổ ngữ cảnh là số token tối đa mô hình nhìn được cùng lúc, gồm lời nhắn hệ thống, lịch sử trò chuyện, tài liệu dán vào và câu trả lời đang viết. Ngoài cửa sổ, mô hình không thấy gì. Mỗi lớp attention so mọi cặp token, nên số phép so tăng theo bình phương độ dài n. Ngữ cảnh dài gấp đôi thì phần attention tốn gấp bốn.

Khi sinh từng token, mô hình lưu sẵn key và value của các token trước để khỏi tính lại, gọi là KV cache. Bộ nhớ này tăng tuyến tính theo n: 2 × số lớp × d × n số. Với mô hình trên, n = 1.024 và mỗi số 2 byte, KV cache cần 2 × 12 × 768 × 1.024 × 2 ≈ 37,7 MB cho một cuộc trò chuyện. Mô hình lớn hơn và ngữ cảnh dài hơn nhân con số này lên rất nhiều. Đó là lý do nhà cung cấp tính tiền theo token, và có giới hạn độ dài ngữ cảnh.

![Biểu đồ hai đường trên thang log. Khi ngữ cảnh tăng từ 1k lên 32k token, số điểm attention tăng 1.024 lần còn bộ nhớ KV cache tăng 32 lần.](hinh/t16-chi-phi-ngu-canh.svg)

### Bài T16-E1 · Mô hình rộng hơn

Một mô hình có d = 1.024, 24 khối, cùng từ vựng 50.257 token. Ước lượng số tham số của các khối và của bảng nhúng token.

<details>
<summary>Lời giải T16-E1</summary>

Các khối: 12 × 24 × 1.024² ≈ 302 triệu. Bảng nhúng token: 50.257 × 1.024 ≈ 51,5 triệu. Tổng khoảng 350 triệu, chưa tính bảng vị trí. Con số này gần với bản GPT-2 cỡ vừa, thường được nêu là 355 triệu tham số. Tăng d gấp 1,33 lần và số khối gấp đôi thì phần khối tăng khoảng 1,33² × 2 ≈ 3,6 lần.

</details>

### Bài T16-E2 · Từ 4k lên 32k

Một mô hình được mở rộng ngữ cảnh từ 4.096 lên 32.768 token. Phần attention và KV cache tăng bao nhiêu lần cho một yêu cầu dùng hết cửa sổ?

<details>
<summary>Lời giải T16-E2</summary>

Độ dài tăng 8 lần. Phần attention tăng 8² = 64 lần. KV cache tăng 8 lần. Các phần khác của mô hình, như mạng hai lớp, tăng tuyến tính, cũng 8 lần. Vì vậy với ngữ cảnh rất dài, attention chiếm phần lớn chi phí, và nhiều kỹ thuật được đề xuất để giảm nó.

</details>

### Bài T16-E3 · “Nó nhớ hết cuộc trò chuyện”

Một người nói: “Chatbot nhớ mọi điều tôi từng nói với nó.” Câu này đúng đến đâu?

<details>
<summary>Lời giải T16-E3</summary>

Trong một cuộc trò chuyện, mô hình chỉ “nhớ” những gì còn nằm trong cửa sổ ngữ cảnh. Khi vượt giới hạn, phần cũ phải bị cắt hoặc tóm tắt. Bản thân mô hình không tự học thêm từ cuộc trò chuyện, vì trọng số không đổi khi dùng. Một số sản phẩm có thêm tính năng ghi nhớ, nhưng đó là phần mềm lưu ghi chú rồi chèn lại vào ngữ cảnh. Câu đúng hơn: “Chatbot thấy được những gì còn trong ngữ cảnh, cộng với những gì sản phẩm lưu lại và chèn vào.”

</details>
