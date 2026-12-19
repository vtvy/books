Báo cáo An toàn AI Quốc tế năm 2026 ghi nhận rằng hệ thống AI đã có thể tìm lỗ hổng phần mềm và viết mã độc, và trong một cuộc thi, một agent AI tìm ra 77% số lỗ hổng có trong phần mềm thật. AI Index 2026 cho biết trên Cybench, 40 bài an ninh mạng mà người giỏi mất từ hai phút tới gần 25 giờ để giải, tỷ lệ giải không cần gợi ý tăng từ 15% năm 2024 lên 93% năm 2026, mức tăng nhanh nhất trong các bộ đánh giá agent của báo cáo. Bài này đọc hai kết quả lớn và tính tay các con số của chúng. [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)

## Cuộc thi AIxCC

DARPA, cơ quan nghiên cứu quốc phòng của Mỹ, tổ chức cuộc thi AI Cyber Challenge, gọi tắt là AIxCC. Các đội xây hệ thống tự động tìm và vá lỗ hổng trong phần mềm mã nguồn mở thật, tổng cộng 54 triệu dòng mã. Ở vòng chung kết năm 2025, ban tổ chức cài sẵn 63 lỗ hổng. Các hệ thống tìm ra 54, tức 86%, tăng từ 37% ở vòng bán kết năm 2024. Chúng vá được 43, tức 68% số lỗ hổng cài sẵn, tăng từ 25%. Các đội còn tìm ra 18 lỗ hổng thật không do ban tổ chức cài, 6 trong mã C và 12 trong mã Java, và đang báo riêng cho người bảo trì. Mỗi bản vá mất trung bình 45 phút, và chi phí trung bình khoảng 152 đô la mỗi bài. [Kết quả AIxCC của DARPA](https://www.darpa.mil/news/2025/aixcc-results)

![Biểu đồ cột trước và sau. AIxCC tìm lỗ hổng: 37% ở bán kết, 86% ở chung kết. AIxCC vá lỗ hổng: 25% và 68%. Cybench: 15% năm 2024 và 93% năm 2026.](hinh/t61-tim-lo-hong.svg)

## Quét hàng nghìn dự án mã nguồn mở

Năm 2026, Anthropic dùng mô hình Claude Mythos Preview quét hơn 1.000 dự án mã nguồn mở. Mô hình báo 23.019 lỗ hổng, trong đó nó ước tính 6.202 ở mức cao hoặc nghiêm trọng. Sáu công ty bảo mật độc lập, và trong một số ít trường hợp chính Anthropic, đã kiểm kỹ 1.752 lỗ hổng mức cao hoặc nghiêm trọng: 90,6%, tức 1.587, là lỗ hổng thật, và 62,4%, tức 1.094, được xác nhận đúng ở mức cao hoặc nghiêm trọng. Trong lúc thử mô hình, Mozilla tìm và sửa 271 lỗ hổng trong Firefox 150, gấp hơn mười lần số tìm được trong Firefox 148 với mô hình trước. [Bài viết của Anthropic về Project Glasswing](https://www.anthropic.com/research/glasswing-initial-update)

Đây là năng lực lưỡng dụng điển hình. Cùng một khả năng giúp người phòng thủ vá lỗi trước, nhưng cũng giúp kẻ tấn công tìm lỗi để khai thác. Báo cáo An toàn AI Quốc tế 2026 ghi nhận các nhóm tội phạm và nhóm liên quan đến nhà nước đã dùng AI trong hoạt động của họ. Vì vậy các kết quả loại này thường được báo riêng cho người bảo trì để vá trước khi công bố chi tiết.

```mermaid
%% alt: Hai đường đi của một lỗ hổng do AI tìm ra. Mô hình quét mã và báo lỗ hổng. Người kiểm tra loại báo nhầm. Lỗ hổng thật được báo riêng cho người bảo trì, họ vá, rồi mới công bố. Nếu kẻ tấn công tìm ra trước, lỗ hổng bị khai thác.
flowchart TD
  M[Mô hình quét mã] --> F[Báo lỗ hổng]
  F --> T{Người kiểm tra:<br>lỗ hổng thật?}
  T -->|không| X[Loại báo nhầm]
  T ==>|có| D[Báo riêng cho người bảo trì]
  D ==> P[Vá, rồi mới công bố]
  A[Kẻ tấn công tìm ra trước] -.-> E[Lỗ hổng bị khai thác]
```

### Bài T61-E1 · Cùng một con số, hai tỷ lệ

Báo cáo An toàn AI Quốc tế 2026 viết 77%. DARPA ban đầu ghi vòng chung kết có 70 lỗ hổng cài sẵn, sau đó sửa thành 63. Số lỗ hổng tìm được vẫn là 54. Tính hai tỷ lệ. Với 43 lỗ hổng được vá, tính tỷ lệ vá trên tổng số cài sẵn và trên số tìm được. Con số 68% của DARPA ứng với mẫu số nào?

<details>
<summary>Lời giải T61-E1</summary>

54 / 70 ≈ 77% và 54 / 63 ≈ 86%. Báo cáo An toàn dùng mẫu số cũ. Tỷ lệ vá: 43 / 63 ≈ 68% trên tổng số cài sẵn, và 43 / 54 ≈ 80% trên số tìm được. Con số 68% ứng với mẫu số 63. Bài học như ở T03: một tỷ lệ chỉ có nghĩa khi biết rõ mẫu số.

</details>

### Bài T61-E2 · Từ mẫu kiểm suy ra tổng

Trong 1.752 lỗ hổng mức cao hoặc nghiêm trọng đã kiểm, 1.094 được xác nhận đúng mức đó. Tính tỷ lệ. Nếu tỷ lệ này đúng cho cả 6.202 lỗ hổng mức cao hoặc nghiêm trọng mà mô hình ước tính, sẽ có bao nhiêu lỗ hổng thật ở mức đó? Phép suy này cần giả định gì?

<details>
<summary>Lời giải T61-E2</summary>

1.094 / 1.752 ≈ 0,624. Suy ra 6.202 × 0,624 ≈ 3.870, khớp với con số “gần 3.900” của bài viết. Giả định: 1.752 lỗ hổng đã kiểm giống phần chưa kiểm. Nếu người kiểm chọn trước những báo có vẻ rõ ràng nhất, tỷ lệ ở phần còn lại có thể thấp hơn. Như ở T10, mẫu ngẫu nhiên mới cho phép suy ra tổng một cách tin cậy.

</details>

### Bài T61-E3 · Cybench

Cybench có 40 bài. Tính số bài được giải năm 2024 và năm 2026. Vì sao mức tăng nhanh nhất này vừa là tin tốt vừa là mối lo? Liên hệ với T50.

<details>
<summary>Lời giải T61-E3</summary>

0,15 × 40 = 6 bài năm 2024 và 0,93 × 40 ≈ 37 bài năm 2026. Tin tốt: người phòng thủ có công cụ tìm và vá lỗi rẻ, khoảng 152 đô la một bài ở AIxCC, trong khi tiền thưởng tìm lỗi có thể lên tới hàng trăm nghìn đô la. Mối lo: kẻ tấn công cũng có công cụ đó, và như bất đối xứng ở T50, người phòng thủ phải vá mọi lỗ hổng còn kẻ tấn công chỉ cần một.

</details>
