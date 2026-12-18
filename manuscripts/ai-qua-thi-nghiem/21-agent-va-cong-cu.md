Một chatbot chỉ viết chữ. Một agent thì làm việc: tìm kiếm trên web, đọc tệp, chạy mã, gọi API đặt lịch hay tra đơn hàng, rồi dùng kết quả để quyết định bước tiếp theo. Các trợ lý lập trình, trợ lý nghiên cứu và nhiều bot hỗ trợ khách hàng hiện nay là agent. Bài này mô tả vòng lặp agent, rồi tính vì sao một chuỗi dài nhiều bước dễ hỏng và tốn hơn ta tưởng. [Agent AI, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/AI_agent)

## Vòng lặp gọi công cụ

Nhà phát triển mô tả mỗi công cụ bằng tên, chức năng và các tham số, thường ở dạng JSON. Ví dụ công cụ tra_don_hang nhận tham số ma_don là một chuỗi. Khi cần, mô hình không tự chạy công cụ, mà viết ra một lệnh gọi như {"ten": "tra_don_hang", "tham_so": {"ma_don": "A123"}}. Chương trình bao quanh mô hình chạy lệnh đó, nhận kết quả và đưa kết quả vào lịch sử. Mô hình đọc lại toàn bộ lịch sử, rồi gọi công cụ khác hoặc trả lời. Kiểu xen kẽ giữa suy luận và hành động được Yao và cộng sự mô tả năm 2022 với tên ReAct. [Bài báo ReAct](https://arxiv.org/abs/2210.03629)

![Sơ đồ vòng lặp agent. Mục tiêu từ người dùng đi vào mô hình. Mô hình gửi lệnh gọi JSON sang chương trình chạy công cụ. Kết quả quay lại lịch sử của mô hình. Khi đủ thông tin, mô hình trả lời.](hinh/t21-vong-lap-agent.svg)

Anthropic khuyên bắt đầu bằng cách đơn giản nhất có thể. Một lời gọi mô hình kèm truy xuất thường đủ. Một quy trình cố định gồm vài bước nối nhau thường dễ kiểm hơn một agent tự quyết mọi bước. Agent tự do chỉ nên dùng khi số bước thật sự không đoán trước được. [Building effective agents, Anthropic](https://www.anthropic.com/research/building-effective-agents)

## Lỗi cộng dồn và token cộng dồn

Nếu mỗi bước đúng với xác suất p, độc lập với nhau, thì n bước đều đúng với xác suất pⁿ. Với p = 0,95 và 10 bước, pⁿ ≈ 0,60. Mỗi bước nghe rất ổn, nhưng cứ năm lần chạy thì hai lần hỏng ở đâu đó. Với p = 0,99, mười bước còn khoảng 90%. Muốn agent làm được việc dài, độ tin cậy của từng bước phải rất cao, hoặc agent phải biết kiểm kết quả và thử lại.

![Ba đường pⁿ theo số bước từ 0 đến 20. Ở 10 bước, p = 0,99 còn 90%, p = 0,95 còn 60%, p = 0,90 còn 35%.](hinh/t21-chuoi-buoc.svg)

Chi phí cũng cộng dồn. Mỗi vòng, toàn bộ lịch sử được gửi lại, nên vòng sau dài hơn vòng trước. Một agent bắt đầu với 2.000 token, mỗi vòng thêm 500 token kết quả, sau 10 vòng đã gửi tổng cộng 42.500 token đầu vào, gấp hơn sáu lần con số 2.000 + 10 × 500 = 7.000 mà ta dễ nghĩ tới.

### Bài T21-E1 · Hai mươi bước

Một agent cần 20 bước. Tính xác suất hoàn thành không lỗi với p = 0,99; 0,95 và 0,90.

<details>
<summary>Lời giải T21-E1</summary>

0,99²⁰ ≈ 0,82. 0,95²⁰ ≈ 0,36. 0,90²⁰ ≈ 0,12. Gấp đôi số bước thì xác suất thành công bị bình phương. Một agent đúng 90% mỗi bước gần như chắc chắn hỏng ở việc 20 bước.

</details>

### Bài T21-E2 · Kiểm và thử lại

Mỗi bước đúng với xác suất 0,90. Agent kiểm được mọi lỗi và thử lại đúng một lần, độc lập với lần đầu. Xác suất mỗi bước đúng là bao nhiêu? Xác suất cả 10 bước đúng là bao nhiêu?

<details>
<summary>Lời giải T21-E2</summary>

Một bước chỉ hỏng khi cả hai lần đều sai: 0,10 × 0,10 = 0,01. Vậy mỗi bước đúng 0,99, và 10 bước đúng 0,99¹⁰ ≈ 0,90, so với 0,35 khi không thử lại. Giả định “kiểm được mọi lỗi” rất mạnh. Thực tế, khâu kiểm như chạy kiểm thử hay so với dữ liệu gốc cũng có lúc lọt lỗi.

</details>

### Bài T21-E3 · Đếm token

Kiểm con số 42.500 token: vòng thứ k, với k từ 0 đến 9, gửi 2.000 + 500k token. Nếu cắt lịch sử, chỉ giữ 2.000 token đầu và kết quả của hai vòng gần nhất, tổng còn bao nhiêu?

<details>
<summary>Lời giải T21-E3</summary>

Tổng = 10 × 2.000 + 500 × (0 + 1 + … + 9) = 20.000 + 500 × 45 = 42.500. Khi chỉ giữ tối đa hai kết quả: vòng 0 gửi 2.000, vòng 1 gửi 2.500, từ vòng 2 đến vòng 9 mỗi vòng gửi 3.000. Tổng = 2.000 + 2.500 + 8 × 3.000 = 28.500 token, bớt khoảng một phần ba. Đổi lại, agent có thể quên một kết quả cũ mà nó cần.

</details>
