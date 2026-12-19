Mọi mô hình ngôn ngữ trong sách đến giờ đều viết từ trái sang phải, mỗi lượt tính một token. Mô hình ngôn ngữ khuếch tán làm khác: bắt đầu từ một câu toàn ô bị che, rồi điền nhiều ô cùng lúc, như mô hình khuếch tán ở T29 gỡ nhiễu dần khỏi một bức ảnh. Theo bản tổng kết nghiên cứu AI năm 2026, đây là một trong những biến số lớn nhất về năng lực trong năm. Bài này tính tay cách che và điền, cái lợi về chiều và về tốc độ, và một giới hạn mới được chỉ ra. [Bài báo Large Language Diffusion Models](https://arxiv.org/abs/2502.09992)

## Che rồi đoán lại

Nie và cộng sự năm 2025 huấn luyện LLaDA 8B từ đầu theo cách này. Lúc huấn luyện, chọn một tỷ lệ t ngẫu nhiên đều từ 0 đến 1, rồi che từng token độc lập với xác suất t. Một transformer, trong đó mọi vị trí nhìn thấy nhau, đoán tất cả các ô bị che cùng lúc. Hàm mất mát này là cận trên của âm log hợp lý, nên vẫn là một cách học phân phối văn bản đúng nghĩa. Lúc sinh, bắt đầu từ câu trả lời che toàn bộ. Mỗi bước, mô hình đoán mọi ô che, rồi che lại những ô nó kém tự tin nhất, và số ô che giảm dần về 0. Số bước là một nút vặn giữa tốc độ và chất lượng. Huấn luyện trên 2,3 nghìn tỷ token, LLaDA 8B đạt 65,9 điểm MMLU, ngang LLaMA3 8B với 65,4 dù LLaMA3 học trên 15 nghìn tỷ token. Vì học đoán ô che ở mọi vị trí, nó gần như không mắc lời nguyền đảo chiều của T38: với bài nối thơ, nó đạt 51,8% chiều xuôi và 45,6% chiều ngược, trong khi GPT-4o đạt 82,7% và 34,3%.

![Biểu đồ cột bài nối thơ hai chiều. GPT-4o: xuôi 82,7%, ngược 34,3%. Qwen2.5 7B: 75,9% và 38,0%. LLaDA 8B, mô hình khuếch tán: 51,8% và 45,6%.](hinh/t75-khuech-tan-van-ban.svg)

## Nhanh hơn, nhưng thứ tự tự do chưa chắc có lợi

Năm 2026, Google công bố DiffusionGemma, tinh chỉnh từ mô hình Gemma 4 dạng hỗn hợp chuyên gia, với 3,8 tỷ tham số hoạt động trên 25,2 tỷ, bằng dưới 10% số token đã dùng để huấn luyện mô hình gốc. Nó tinh chỉnh từng khối 256 token song song, trung bình sinh khoảng 20 token mỗi lượt tính, khoảng 1.500 token mỗi giây trên một GPU H100, nhanh hơn hẳn mô hình viết từng token kể cả khi dùng giải mã suy đoán của T25. Nhưng một bài tháng 1/2026 chỉ ra cái bẫy của sự linh hoạt: khi được điền theo thứ tự tùy ý, mô hình hay né những token khó đoán, mà đó lại là những chỗ cần thử nhiều hướng, nên các lời giải sớm dồn về một kiểu. Bỏ thứ tự tùy ý và dùng GRPO chuẩn của T51, họ đạt 89,1% trên GSM8K mà vẫn giữ được khả năng giải mã song song. Khi nào thứ tự tự do có lợi cho suy luận vẫn là câu hỏi mở. [Bài báo The Flexibility Trap](https://arxiv.org/abs/2601.15165)

```mermaid
%% alt: Hai cách sinh văn bản. Mô hình tự hồi quy viết từ trái sang phải, mỗi lượt tính một token, và chỉ học đoán theo một chiều. Mô hình khuếch tán bắt đầu từ câu che toàn bộ, mỗi lượt đoán mọi ô che rồi che lại ô kém tự tin, nên điền nhiều token mỗi lượt và học đoán theo cả hai chiều.
flowchart TD
  Q[Một câu hỏi] --> A[Tự hồi quy:<br>viết từ trái sang phải]
  Q --> D[Khuếch tán:<br>bắt đầu từ câu che toàn bộ]
  A --> A2[Mỗi lượt tính một token,<br>học đoán theo một chiều]
  D --> D1[Đoán mọi ô che,<br>che lại ô kém tự tin]
  D1 ==> D2[Nhiều token mỗi lượt,<br>học đoán theo cả hai chiều]
```

### Bài T75-E1 · Số lượt tính

Một khối 256 token. Mô hình viết từng token cần bao nhiêu lượt tính? DiffusionGemma, trung bình 20 token mỗi lượt, cần khoảng bao nhiêu? Vì sao số lượt ít hơn chưa có nghĩa là rẻ hơn đúng bấy nhiêu lần?

<details>
<summary>Lời giải T75-E1</summary>

Viết từng token: 256 lượt. Khuếch tán: 256 / 20 = 12,8, tức khoảng 13 lượt, ít hơn khoảng 20 lần. Nhưng mỗi lượt khuếch tán xử lý cả khối, và vì mọi vị trí trong khối nhìn thấy nhau, khó dùng lại bộ đệm KV của T16 như khi viết từ trái sang phải. Ở T25, giải mã suy đoán cũng nhanh hơn nhờ kiểm nhiều token một lượt. Cái lợi thật nằm ở chỗ GPU thường rảnh khi chỉ sinh một token mỗi lượt, nên làm nhiều việc hơn trong một lượt gần như không tốn thêm thời gian.

</details>

### Bài T75-E2 · Che và điền

Một câu 10 token. Lúc huấn luyện, với t = 0,3, trung bình bao nhiêu token bị che? Với t ngẫu nhiên đều từ 0 đến 1, trung bình bao nhiêu? Lúc sinh, đi từ t = 1 về t = 0 trong 5 bước đều nhau, mỗi bước chỉ giữ số ô điền bằng 10 × (1 − t mới). Sau mỗi bước có bao nhiêu ô đã điền?

<details>
<summary>Lời giải T75-E2</summary>

Với t = 0,3: trung bình 10 × 0,3 = 3 token bị che. Với t đều từ 0 đến 1: trung bình t là 0,5, nên 5 token. Lúc sinh, t đi qua 0,8; 0,6; 0,4; 0,2; 0. Số ô đã điền: 10 × 0,2 = 2, rồi 4, 6, 8 và 10. Mỗi bước mô hình đoán cả 10 ô nhưng chỉ giữ những ô nó tự tin nhất, còn lại che đi để đoán lại ở bước sau.

</details>

### Bài T75-E3 · Lời nguyền đảo chiều

Tính khoảng cách giữa chiều xuôi và chiều ngược của GPT-4o, Qwen2.5 7B và LLaDA 8B. Vì sao mô hình khuếch tán gần như không lệch chiều? Nó trả giá gì? Nối với T38.

<details>
<summary>Lời giải T75-E3</summary>

GPT-4o: 82,7 − 34,3 = 48,4 điểm. Qwen2.5 7B: 75,9 − 38,0 = 37,9 điểm. LLaDA 8B: 51,8 − 45,6 = 6,2 điểm. Theo T38, mô hình viết từ trái sang phải chỉ học đoán token sau từ token trước, nên biết “A là B” chưa chắc suy ra được “B là A”. Mô hình khuếch tán học đoán ô che ở bất kỳ vị trí nào, nên học cả hai chiều như nhau. Nhưng chiều xuôi của nó thấp hơn hẳn, 51,8% so với 82,7%, và GPT-4o lớn hơn, học nhiều dữ liệu hơn nhiều. So sánh này cho thấy cách huấn luyện ảnh hưởng tới sự cân bằng hai chiều, chưa cho thấy cách nào giỏi hơn.

</details>
