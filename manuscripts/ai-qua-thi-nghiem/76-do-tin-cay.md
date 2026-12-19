Ở T27, pass@k đo xác suất ít nhất một trong k lần thử là đúng. Con số đó hợp với bài toán có người chấm lại, nhưng một trợ lý bán hàng hay một agent đặt vé phải làm đúng lần nào cũng như lần nào. Bản tổng kết nghiên cứu AI năm 2026 khuyên đánh giá bằng độ tin cậy, như pass^k và hội thoại nhiều lượt, thay vì chỉ một lần thử. Bài này tính tay hai thước đo ấy. [Bài báo τ-bench](https://arxiv.org/abs/2406.12045)

## Cả k lần đều đúng

Yao và cộng sự năm 2024 dựng τ-bench: một agent dùng công cụ để phục vụ khách hàng ảo trong hai lĩnh vực bán lẻ và hàng không, phải theo đúng quy định của từng lĩnh vực. Họ đề xuất pass^k, xác suất cả k lần thử độc lập đều đúng. Với một nhiệm vụ chạy n lần, đúng c lần, ước lượng không chệch là pass^k = C(c, k) / C(n, k), còn pass@k = 1 − C(n − c, k) / C(n, k), rồi lấy trung bình trên các nhiệm vụ. Với gọi hàm, GPT-4o đạt 61,2% ở lần thử đầu trên phần bán lẻ và 35,2% trên phần hàng không. Nhưng xác suất làm đúng cả 8 lần trên phần bán lẻ chỉ còn khoảng 25%. Khi bỏ bản quy định khỏi lời nhắc hệ thống, điểm trên phần hàng không rơi từ 33,2% xuống 10,8%.

![Đồ thị pass@k và pass^k theo k từ 1 đến 8, minh họa với xác suất 0,6 mỗi lần: pass@k tăng gần tới 1, pass^k giảm còn khoảng 0,017. Hai chấm xanh là số đo thật của GPT-4o trên τ-bench bán lẻ: 61,2% với k = 1 và khoảng 25% với k = 8.](hinh/t76-do-tin-cay.svg)

## Lạc trong hội thoại nhiều lượt

Người dùng thật hiếm khi nói hết yêu cầu trong một câu. Laban và cộng sự cắt mỗi đề bài thành nhiều mảnh, mỗi lượt hội thoại chỉ tiết lộ một mảnh, rồi so với khi đưa đủ đề trong một lượt. Với 15 mô hình, 600 đề thuộc sáu loại việc và mỗi cặp chạy 10 lần, tổng cộng hơn 200.000 cuộc hội thoại, điểm trung bình giảm 39% khi chuyển sang nhiều lượt. Họ tách mức giảm thành hai phần: năng lực, là điểm ở phân vị thứ 90 của 10 lần chạy, chỉ giảm 16%; còn độ bất ổn, là khoảng cách giữa phân vị 90 và phân vị 10, tăng 112%. Trung bình, lần chạy tốt nhất và tệ nhất của cùng một đề cách nhau 50 điểm phần trăm. Mô hình hay đoán sớm ở những lượt đầu, vội đưa ra lời giải rồi bám vào nó, và một khi rẽ sai thì không quay lại được. Hạ nhiệt độ của T07 về 0 cũng không cứu được: độ bất ổn vẫn còn khoảng 30%. Bài này là một trong hai bài xuất sắc nhất ICLR 2026. [Bài báo LLMs Get Lost In Multi-Turn Conversation](https://arxiv.org/abs/2505.06120)

```mermaid
%% alt: Hai cách đo độ tin cậy. pass^k đòi cả k lần thử cùng một nhiệm vụ đều đúng, và giảm nhanh khi k tăng. Hội thoại nhiều lượt tiết lộ đề bài từng mảnh; mô hình đoán sớm, bám vào lời giải đầu và không quay lại, nên năng lực chỉ giảm nhẹ nhưng độ bất ổn tăng hơn gấp đôi.
flowchart TD
  M[Đo một mô hình] --> K[pass^k: chạy cùng một nhiệm vụ k lần]
  M --> H[Hội thoại nhiều lượt:<br>đề bài lộ ra từng mảnh]
  K ==> K2[Phải đúng cả k lần:<br>giảm nhanh khi k tăng]
  H --> H1[Đoán sớm, bám vào lời giải đầu]
  H1 ==> H2[Năng lực giảm 16%,<br>độ bất ổn tăng 112%]
```

### Bài T76-E1 · Ước lượng từ bốn lần chạy

Một nhiệm vụ chạy n = 4 lần, đúng c = 3 lần. Tính pass^1, pass^2 và pass@2 theo công thức trên. Giải thích bằng lời vì sao pass@2 bằng 1.

<details>
<summary>Lời giải T76-E1</summary>

pass^1 = C(3, 1) / C(4, 1) = 3/4 = 0,75. pass^2 = C(3, 2) / C(4, 2) = 3/6 = 0,5: trong 6 cách chọn 2 lần chạy, có 3 cách mà cả hai đều đúng. pass@2 = 1 − C(1, 2) / C(4, 2) = 1 − 0/6 = 1: chỉ có 1 lần sai, nên không thể chọn 2 lần mà cả hai đều sai. Cùng một nhiệm vụ, pass@2 là 1 còn pass^2 chỉ là 0,5.

</details>

### Bài T76-E2 · Vì sao không phải 0,612^8

Nếu mỗi nhiệm vụ đều có xác suất đúng 0,612 và các lần độc lập, pass^8 bằng bao nhiêu? Thực tế là khoảng 25%. Giả sử 25% số nhiệm vụ lần nào cũng đúng, còn 75% có xác suất đúng 0,483 mỗi lần. Kiểm tra pass^1 và tính pass^8.

<details>
<summary>Lời giải T76-E2</summary>

0,612^8 ≈ 0,020, tức khoảng 2%. Với hai nhóm: pass^1 = 0,25 × 1 + 0,75 × 0,483 ≈ 0,612. pass^8 = 0,25 × 1 + 0,75 × 0,483^8 ≈ 0,25 + 0,75 × 0,003 ≈ 0,252. Nhóm nhiệm vụ lần nào cũng đúng giữ pass^8 lại ở khoảng 25%, còn nhóm kia gần như không đóng góp gì. Vì vậy pass^k cho biết bao nhiêu nhiệm vụ agent làm chắc chắn, điều mà pass^1 che đi.

</details>

### Bài T76-E3 · Độ bất ổn

Trong hội thoại nhiều lượt, khoảng cách trung bình giữa lần chạy tốt nhất và tệ nhất là khoảng 50 điểm, sau khi tăng 112% so với một lượt. Khoảng cách ở một lượt là bao nhiêu? Nếu năng lực một lượt là 90 điểm và giảm 16%, năng lực nhiều lượt là bao nhiêu? Vì sao hạ nhiệt độ về 0 không giúp được nhiều?

<details>
<summary>Lời giải T76-E3</summary>

50 / 2,12 ≈ 23,6 điểm ở một lượt. Năng lực nhiều lượt: 90 × (1 − 0,16) ≈ 75,6 điểm. Mô hình vẫn có thể làm tốt, nhưng không chắc lần nào cũng tốt. Theo nhóm tác giả, ở hội thoại một lượt ít chỗ để lệch, còn ở hội thoại nhiều lượt, chỉ một token khác ở lượt đầu cũng kéo theo cả chuỗi khác đi. Hơn nữa, mô hình hiện nay trên thực tế không hoàn toàn tất định ngay cả ở nhiệt độ 0.

</details>
