Học tăng cường với bộ kiểm ở T27 và T51 làm mô hình suy luận giỏi hơn rõ rệt. Nhưng nó dạy mô hình cách suy luận mới, hay chỉ làm mô hình chọn đúng thường xuyên hơn những cách nó vốn đã biết? Yue và cộng sự năm 2025 trả lời câu hỏi này bằng pass@k ở k rất lớn. Bài này đọc kết quả của họ và tính tay hiện tượng đường cong cắt nhau. [Bài báo Does Reinforcement Learning Really Incentivize Reasoning Capacity in LLMs Beyond the Base Model?](https://arxiv.org/abs/2504.13837)

## Hai đường cong cắt nhau

pass@1 đo xác suất đúng ngay lần đầu. pass@k với k lớn đo một thứ khác: bài nào mô hình có thể giải được nếu được thử nhiều lần. Các tác giả so mô hình Qwen2.5-7B gốc với chính nó sau khi học tăng cường bằng GRPO. Trên MATH500, pass@1 tăng từ 34,5% lên 74,4%, nhưng pass@256 gần như không đổi: 96,2% so với 97,2%. Trên tập kiểm tra Omni-MATH, pass@1 tăng từ 10,2% lên 25,1%, còn pass@256 giảm nhẹ, từ 69,1% xuống 68,3%. Kết quả tương tự với năm thuật toán học tăng cường khác.

Cách giải thích của các tác giả: học tăng cường làm mô hình tập trung vào những lời giải đúng nó vốn đã có thể sinh ra, nên đúng ngay lần đầu thường hơn. Nhưng nó không mở rộng tập bài mô hình giải được. Nó còn có thể làm hẹp tập đó, vì mô hình bớt thử những hướng ít gặp. Ngược lại, các tác giả thấy chưng cất từ mô hình thầy mạnh hơn, như ở T47, có thể đưa vào cách suy luận mới.

![Hai đường pass@k theo số lần thử k từ 1 đến 256 trên thang log, cho bốn bài giả định. Mô hình sau học tăng cường bắt đầu cao hơn, khoảng 45%, nhưng dừng ở 50%. Mô hình gốc bắt đầu khoảng 32% và tăng lên gần 98%. Hai đường cắt nhau gần k = 4.](hinh/t52-mai-sac.svg)

## Vì sao đây là câu hỏi mở

Kết quả này đúng với cách huấn luyện và quy mô các tác giả đã thử. Họ kết luận rằng các phương pháp hiện nay chưa khai thác hết tiềm năng của học tăng cường, và gợi ý những hướng như huấn luyện lâu hơn hay tương tác nhiều lượt với môi trường. Câu hỏi học tăng cường có tạo ra năng lực mới hay không vẫn đang được tranh luận. Bài học thực tế là: khi đọc một kết quả, cần hỏi nó đo pass@1 hay pass@k lớn, vì hai con số trả lời hai câu hỏi khác nhau.

### Bài T52-E1 · Tính tay đường cắt nhau

Mô hình gốc giải bốn bài với xác suất đúng mỗi lần 0,9; 0,3; 0,05 và 0,01. Sau học tăng cường, các xác suất là 0,99; 0,8; 0 và 0. Tính pass@1 và pass@256 trung bình của mỗi mô hình bằng 1 − (1 − p)ᵏ.

<details>
<summary>Lời giải T52-E1</summary>

pass@1 là trung bình các p: gốc (0,9 + 0,3 + 0,05 + 0,01) / 4 = 0,315; sau học tăng cường (0,99 + 0,8) / 4 ≈ 0,448. pass@256: với mô hình gốc, ba bài đầu gần như chắc chắn được giải, bài cuối 1 − 0,99²⁵⁶ ≈ 0,924, nên trung bình ≈ (1 + 1 + 1 + 0,924) / 4 ≈ 0,981. Mô hình sau học tăng cường giải chắc hai bài đầu và không bao giờ giải được hai bài sau, nên trung bình 0,5. Mô hình thắng ở k = 1 lại thua ở k = 256.

</details>

### Bài T52-E2 · Đọc số liệu Omni-MATH

Từ số liệu Omni-MATH ở trên, tính mức thay đổi của pass@1 và pass@256 sau học tăng cường. Nếu một sản phẩm chỉ cho người dùng một câu trả lời, con số nào quan trọng hơn? Nếu có bộ kiểm tự động và được thử 256 lần thì sao?

<details>
<summary>Lời giải T52-E2</summary>

pass@1 tăng 25,1 − 10,2 = 14,9 điểm. pass@256 giảm 69,1 − 68,3 = 0,8 điểm. Khi chỉ có một câu trả lời, pass@1 quan trọng hơn, và học tăng cường giúp rất nhiều. Khi có bộ kiểm và được thử nhiều lần, như ở T27 và T46, mô hình gốc giải được nhiều bài ngang hoặc hơn một chút, vì nó đa dạng hơn.

</details>

### Bài T52-E3 · Không thấy thì không học được

GRPO ở T51 chỉ học được từ một câu hỏi khi trong nhóm có ít nhất một câu đúng. Với G = 64, tính xác suất nhóm có ít nhất một câu đúng khi xác suất đúng mỗi lần là 0,01 và 0,001. Điều này giúp giải thích kết quả của bài như thế nào?

<details>
<summary>Lời giải T52-E3</summary>

Với p = 0,01: 1 − 0,99⁶⁴ ≈ 0,47. Với p = 0,001: 1 − 0,999⁶⁴ ≈ 0,062. Khi mô hình gần như không bao giờ tự tìm ra lời giải, nhóm hầu như toàn câu sai, lợi thế bằng 0, và không có tín hiệu để học. Học tăng cường vì vậy chủ yếu khuếch đại những gì mô hình gốc đã có thể làm, ít khi tạo ra lời giải nó chưa từng sinh ra.

</details>
