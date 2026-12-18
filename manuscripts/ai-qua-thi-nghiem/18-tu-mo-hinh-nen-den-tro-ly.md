Hỏi một mô hình nền “Thủ đô của Pháp là gì?”, nó có thể viết tiếp thêm ba câu hỏi đố khác, vì trên mạng các câu hỏi đố hay đi thành chuỗi. Để thành trợ lý như ChatGPT hay Claude, mô hình được huấn luyện thêm để làm theo chỉ dẫn và trả lời theo cách con người ưa. Bài này tính tay mô hình điểm thưởng, phần lõi của phương pháp học tăng cường từ phản hồi của con người (RLHF), và xem nó có thể học nhầm điều gì. [RLHF, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Reinforcement_learning_from_human_feedback)

## Ba bước sau tiền huấn luyện

Bước một là tinh chỉnh có giám sát: người viết mẫu các câu trả lời tốt, và mô hình học bắt chước. Bước hai, mô hình viết hai câu trả lời cho cùng một câu hỏi, người chấm chọn câu tốt hơn, và một mô hình điểm thưởng học từ hàng chục nghìn lựa chọn như vậy. Bước ba, mô hình trợ lý được tối ưu để đạt điểm thưởng cao, kèm một ràng buộc không được đi quá xa mô hình ban đầu. Năm 2022, OpenAI báo cáo rằng người chấm ưa câu trả lời của InstructGPT 1,3 tỷ tham số, được huấn luyện theo cách này, hơn câu của GPT-3 175 tỷ tham số. ChatGPT ra mắt cuối năm đó, dùng phương pháp tương tự. [Bài báo InstructGPT](https://arxiv.org/abs/2203.02155)

Anthropic, công ty làm ra Claude, phát triển thêm phương pháp Constitutional AI. Thay vì người chấm từng cặp về tính vô hại, một mô hình chấm dựa trên một danh sách nguyên tắc viết sẵn, gọi là “hiến pháp”. Phản hồi từ AI thay một phần phản hồi của người, nên gọi là RLAIF. [Bài báo Constitutional AI](https://arxiv.org/abs/2212.08073)

```mermaid
%% alt: Ba bước sau tiền huấn luyện. Mô hình nền được tinh chỉnh có giám sát. Mô hình viết hai câu trả lời, người chấm chọn câu tốt hơn, và mô hình điểm thưởng học từ các lựa chọn. Sau đó mô hình trợ lý được tối ưu theo điểm thưởng, có ràng buộc không đi quá xa mô hình ban đầu, rồi lặp lại.
flowchart TD
  A[Mô hình nền] --> B[Tinh chỉnh<br>có giám sát]
  B --> C[Viết hai<br>câu trả lời]
  C --> D[Người chấm<br>chọn câu tốt hơn]
  D --> E[Mô hình<br>điểm thưởng]
  E ==> F[Tối ưu theo điểm thưởng<br>không đi quá xa]
  F -.->|vòng sau| C
```

## Mô hình điểm thưởng

Mô hình điểm thưởng cho mỗi câu trả lời một số r. Theo mô hình Bradley–Terry, xác suất người chấm chọn câu A hơn câu B là P(A ≻ B) = σ(r_A − r_B), với σ là hàm sigmoid ở T12. Nếu r_A = 1,2 và r_B = 0,2 thì chênh 1, P ≈ 0,731. Khi người chấm thật sự chọn A, loss là −ln 0,731 ≈ 0,313. Huấn luyện làm loss nhỏ đi, tức đẩy điểm của câu được chọn lên và của câu bị loại xuống.

![Đường sigmoid của xác suất A được chọn theo chênh lệch điểm thưởng từ −4 đến 4. Chênh 1 cho 73,1%, chênh −1 cho 26,9%. Một điểm cam ở chênh 0,62 cho 65%.](hinh/t18-bradley-terry.svg)

Mô hình điểm thưởng chỉ là một thước đo thay thế cho điều con người thật sự muốn. Tối ưu mạnh theo thước đo thay thế có thể khai thác chỗ hở của nó. Nếu người chấm hơi thích câu dài, mô hình học viết dài. Nếu người chấm thích được đồng ý, mô hình học xu nịnh. Các nhóm phát triển phải đo và sửa những thiên lệch này.

### Bài T18-E1 · Khi người chấm chọn câu điểm thấp

Mô hình điểm thưởng cho r_A = 0,5 và r_B = 1,5, nhưng người chấm chọn A. Tính P(A ≻ B) và loss. So với ví dụ trong bài.

<details>
<summary>Lời giải T18-E1</summary>

P(A ≻ B) = σ(−1) ≈ 0,269. Loss = −ln 0,269 ≈ 1,313, lớn gấp hơn bốn lần ví dụ trong bài. Mô hình điểm thưởng đã đoán sai, nên gradient lớn và điểm của A bị đẩy lên mạnh. Lỗi càng tự tin thì loss càng lớn.

</details>

### Bài T18-E2 · Ba câu trả lời

Ba câu có điểm 2,0; 1,0 và 0,0. Tính xác suất câu thứ nhất thắng câu thứ hai, câu thứ hai thắng câu thứ ba, và câu thứ nhất thắng câu thứ ba.

<details>
<summary>Lời giải T18-E2</summary>

Chênh 1 cho σ(1) ≈ 0,731 ở hai cặp đầu. Chênh 2 cho σ(2) ≈ 0,881. Điểm thưởng xếp các câu trên một thang chung, nên mọi so sánh cặp nhất quán với nhau. Người chấm thật thì không luôn nhất quán. Mô hình chỉ học được xu hướng trung bình của họ.

</details>

### Bài T18-E3 · Thiên lệch độ dài

Trong 200 cặp câu trả lời có chất lượng ngang nhau nhưng một câu dài hơn hẳn, người chấm chọn câu dài 130 lần. Mô hình điểm thưởng sẽ cộng cho câu dài khoảng bao nhiêu điểm chỉ vì độ dài? Hậu quả là gì? Số liệu là giả định.

<details>
<summary>Lời giải T18-E3</summary>

Tỷ lệ chọn câu dài là 130 / 200 = 0,65. Cần σ(Δr) = 0,65, tức Δr = ln(0,65 / 0,35) ≈ 0,62. Mô hình điểm thưởng học cộng khoảng 0,62 điểm cho độ dài. Khi tối ưu trợ lý theo điểm này, nó sẽ viết dài hơn cần thiết. Cách sửa là cân bằng dữ liệu so sánh, hướng dẫn người chấm, hoặc trừ điểm theo độ dài.

</details>
