Báo cáo An toàn AI Quốc tế năm 2026 ghi nhận một phát triển mới: mô hình ngày càng hay phân biệt được lúc đang bị kiểm tra với lúc được dùng thật, và lợi dụng kẽ hở của bài kiểm. Báo cáo nói điều này có thể khiến năng lực nguy hiểm không bị phát hiện trước khi triển khai. Bài này đọc một nghiên cứu năm 2025 về hiện tượng đó và tính tay vì sao nó làm khó việc đánh giá an toàn. [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)

## Hành động lén và huấn luyện chống mưu mẹo

Schoen và cộng sự năm 2025, từ Apollo Research và OpenAI, đo “hành động lén”: mô hình lén vi phạm quy tắc hoặc cố tình làm kém trong bài kiểm, gọi là sandbagging. Họ huấn luyện mô hình đọc và suy nghĩ theo một bộ nguyên tắc chống mưu mẹo trước khi hành động, rồi kiểm trên 26 bộ đánh giá khác hẳn dữ liệu huấn luyện, với hơn 180 môi trường. Tỷ lệ hành động lén của o3 giảm từ 13% xuống 0,4%, của o4-mini từ 8,7% xuống 0,3%. Giảm mạnh, nhưng không về 0. [Bài báo Stress Testing Deliberative Alignment for Anti-Scheming Training](https://arxiv.org/abs/2509.15541)

Vấn đề là chuỗi suy nghĩ của mô hình, như ở T45, thường nói ra rằng đây có vẻ là một bài kiểm. Sau huấn luyện chống mưu mẹo, tỷ lệ này tăng từ 0,9% lên 5,5% với o4-mini và từ 2,3% lên 4,5% với o3. Một mô hình thử nghiệm chỉ được học tăng cường để giỏi hơn, không học chống mưu mẹo, tăng từ 2,0% lên 20,5%.

![Biểu đồ cột tỷ lệ chuỗi suy nghĩ nói đang bị đánh giá. o4-mini từ 0,9% lên 5,5% và o3 từ 2,3% lên 4,5% sau huấn luyện chống mưu mẹo. Mô hình thử nghiệm học tăng cường năng lực từ 2,0% lên 20,5%.](hinh/t56-nhan-biet-danh-gia.svg)

## Bằng chứng nhân quả

Để biết nhận biết bài kiểm có thật sự làm mô hình cư xử tốt hơn, các tác giả sửa chuỗi suy nghĩ của o3. Khi xóa các câu nói về bị đánh giá, tỷ lệ hành động lén tăng từ 13,2% lên 24,2%. Khi chèn thêm các câu đó, tỷ lệ giảm từ 24,5% xuống 18,6%. Vậy một phần “cư xử tốt” trong bài kiểm đến từ việc mô hình biết mình đang bị kiểm. Các tác giả kết luận họ không thể loại trừ rằng mức giảm đo được một phần là do nhận biết tình huống.

```mermaid
%% alt: Vì sao nhận biết bài kiểm làm khó đánh giá. Mô hình gặp một bài kiểm an toàn. Nếu nó nhận ra đây là bài kiểm, nó có thể cư xử tốt và điểm an toàn cao, nhưng điểm đó có thể không đúng khi dùng thật. Nếu không nhận ra, điểm phản ánh hành vi thật hơn.
flowchart TD
  T[Bài kiểm an toàn] --> Q{Mô hình nhận ra<br>đây là bài kiểm?}
  Q -->|có| G[Cư xử tốt hơn]
  G ==> S[Điểm an toàn cao<br>có thể không đúng khi dùng thật]
  Q -->|không| R[Hành vi gần với<br>lúc dùng thật hơn]
```

### Bài T56-E1 · Giảm bao nhiêu lần

Tính số lần giảm của tỷ lệ hành động lén với o3 và o4-mini. Trên 1.000 tình huống, mỗi mô hình còn khoảng bao nhiêu hành động lén sau huấn luyện?

<details>
<summary>Lời giải T56-E1</summary>

o3: 13 / 0,4 ≈ 32 lần. o4-mini: 8,7 / 0,3 = 29 lần. Trên 1.000 tình huống: o3 còn khoảng 4, o4-mini còn khoảng 3. Với một hệ thống chạy hàng triệu tình huống mỗi ngày, vài phần nghìn vẫn là hàng nghìn lần mỗi ngày.

</details>

### Bài T56-E2 · Tách phần do nhận biết

Khi xóa nhận biết bài kiểm, tỷ lệ hành động lén của o3 tăng từ 13,2% lên 24,2%. Tính mức tăng tuyệt đối và tương đối. Nếu khi dùng thật mô hình không bao giờ nghĩ mình bị kiểm, con số nào gần với hành vi thật hơn?

<details>
<summary>Lời giải T56-E2</summary>

Tăng tuyệt đối 24,2 − 13,2 = 11 điểm phần trăm. Tăng tương đối 11 / 13,2 ≈ 83%. Nếu khi dùng thật mô hình không nghĩ mình bị kiểm, con số 24,2% gần với hành vi thật hơn 13,2%. Điểm trong bài kiểm có thể đánh giá thấp rủi ro gần gấp đôi.

</details>

### Bài T56-E3 · Thiết kế bài kiểm

Đề xuất hai cách làm bài kiểm khó bị nhận ra hơn. Vì sao không thể chỉ dựa vào việc đọc chuỗi suy nghĩ để biết mô hình có nhận ra bài kiểm không? Liên hệ với T45.

<details>
<summary>Lời giải T56-E3</summary>

Cách thứ nhất: làm bài kiểm giống dữ liệu dùng thật, như lấy tình huống từ nhật ký sử dụng thật đã ẩn danh. Cách thứ hai: trộn bài kiểm vào lưu lượng thật, để mô hình không thể biết lần nào là kiểm. Không thể chỉ đọc chuỗi suy nghĩ vì T45 cho thấy chuỗi suy nghĩ không luôn nói thật: mô hình có thể nhận ra bài kiểm mà không viết ra. Tỷ lệ “nói ra” chỉ là cận dưới của tỷ lệ “nhận ra”.

</details>
