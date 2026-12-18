ChatGPT và Claude không đọc từng chữ cái, cũng không đọc từng từ. Chúng đọc token: những mẩu văn bản được chọn sao cho chữ hay gặp gói gọn trong ít token. Giá dùng mô hình, độ dài ngữ cảnh và cả vài lỗi lạ đều tính theo token. Bài này chạy tay thuật toán BPE trên một kho chữ nhỏ, rồi tính hậu quả về chi phí. [Byte pair encoding, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Byte_pair_encoding)

## Ghép cặp hay gặp nhất

BPE bắt đầu với mỗi ký tự là một token. Ở mỗi bước, nó đếm mọi cặp token đứng cạnh nhau, ghép cặp gặp nhiều nhất thành một token mới, rồi lặp lại. Sennrich và cộng sự đưa cách này vào dịch máy năm 2016 để xử lý từ hiếm. [Bài báo của Sennrich và cộng sự](https://arxiv.org/abs/1508.07909)

Kho chữ có bốn từ: “nhanh” 5 lần, “nhà” 4 lần, “anh” 6 lần, “tranh” 3 lần. Ban đầu kho có 5 × 5 + 3 × 4 + 3 × 6 + 5 × 3 = 70 token. Cặp “n h” xuất hiện 10 lần trong “nhanh”, 4 lần trong “nhà”, 6 lần trong “anh” và 3 lần trong “tranh”, tổng 23 lần, nhiều nhất. Ghép thành “nh”, kho còn 47 token. Đếm lại, cặp “a nh” gặp 5 + 6 + 3 = 14 lần. Ghép thành “anh”, còn 33 token. Tiếp theo, “nh anh” gặp 5 lần và được ghép thành “nhanh”, còn 28 token. Sau ba bước, “nhanh” và “anh” mỗi từ chỉ còn một token, còn “tranh” là ba token “t”, “r”, “anh”.

| Bước | Cặp được ghép | Số lần gặp | Tổng số token |
| --- | --- | --- | --- |
| 0 | (ký tự) | | 70 |
| 1 | n + h → nh | 23 | 47 |
| 2 | a + nh → anh | 14 | 33 |
| 3 | nh + anh → nhanh | 5 | 28 |

## Token quyết định giá và giới hạn

Bộ tách từ thật học hàng chục nghìn đến vài trăm nghìn lần ghép từ một kho văn bản khổng lồ. Chữ hay gặp trong kho đó thành token ngắn gọn, còn chữ ít gặp bị chẻ nhỏ. Nếu kho chủ yếu là tiếng Anh, cùng một nội dung viết bằng ngôn ngữ khác thường tốn nhiều token hơn. Một nghiên cứu năm 2023 đo được chênh lệch độ dài lên tới 15 lần giữa một số cặp ngôn ngữ. Người dùng các ngôn ngữ ấy trả nhiều tiền hơn và nhét được ít nội dung hơn vào cùng một cửa sổ ngữ cảnh. [Bài báo của Petrov và cộng sự](https://arxiv.org/abs/2305.15425)

Token cũng giải thích vài lỗi lạ. Mô hình thấy “nhanh” như một khối, không thấy năm chữ cái bên trong. Vì vậy câu hỏi “từ này có mấy chữ h?” khó với nó hơn hẳn so với người. Phép tính trên số dài cũng khó, vì một số có thể bị chẻ thành những mẩu không khớp với hàng đơn vị, hàng chục, hàng trăm.

### Bài T14-E1 · Bước ghép thứ tư

Sau ba bước, các cặp còn lại là “nh à” (4 lần), “t r” (3 lần) và “r anh” (3 lần). Thực hiện bước thứ tư. Tổng số token còn bao nhiêu?

<details>
<summary>Lời giải T14-E1</summary>

Ghép cặp nhiều nhất là “nh à” thành “nhà”. Mỗi lần xuất hiện bớt một token, nên kho còn 28 − 4 = 24 token. Lúc này “nhanh”, “nhà” và “anh” đều là một token, chỉ “tranh” còn ba.

</details>

### Bài T14-E2 · Cùng nội dung, khác ngôn ngữ

Một tài liệu dài 3.000 từ. Giả định bộ tách từ cần 1,3 token mỗi từ với bản tiếng Anh và 2,0 token mỗi từ với bản dịch. Giá đầu vào giả định là 3 đô la cho một triệu token. Mỗi ngày gửi tài liệu này 1.000 lần. Tính chi phí mỗi ngày của hai bản.

<details>
<summary>Lời giải T14-E2</summary>

Bản tiếng Anh: 3.000 × 1,3 = 3.900 token mỗi lần, 3,9 triệu token mỗi ngày, tức 11,7 đô la. Bản dịch: 6.000 token mỗi lần, 6 triệu token mỗi ngày, tức 18 đô la, đắt hơn khoảng 54%. Cùng một cửa sổ ngữ cảnh cũng chứa được ít trang của bản dịch hơn. Các hệ số 1,3 và 2,0 là giả định. Muốn biết số thật, hãy đếm bằng chính bộ tách từ của mô hình mình dùng.

</details>

### Bài T14-E3 · Đếm chữ cái

Một người hỏi chatbot: “Từ ‘nhanh’ có mấy chữ n?” và nhận câu trả lời sai. Dùng ý của bài để giải thích. Gợi ý cách hỏi để dễ được trả lời đúng hơn.

<details>
<summary>Lời giải T14-E3</summary>

Nếu “nhanh” là một token, mô hình chỉ thấy một mã số cho cả từ, không thấy các chữ n, h, a, n, h. Nó phải nhớ cách đánh vần từ dữ liệu huấn luyện thay vì đếm. Cách đỡ hơn là yêu cầu mô hình viết từng chữ cái cách nhau bằng dấu cách rồi mới đếm. Khi đó mỗi chữ thành một token riêng. Nếu mô hình có công cụ chạy mã thì tốt nhất là cho nó đếm bằng mã, xem T21.

</details>
