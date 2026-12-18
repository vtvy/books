Agent ở T21 gọi vài công cụ đơn giản. Ở biên hiện nay, người ta đo agent trên công việc thật: sửa lỗi trong một kho mã lớn, hay dùng máy tính như con người qua màn hình, chuột và bàn phím. Bài này xem hai bộ đánh giá như vậy, SWE-bench và OSWorld, cách chúng chấm điểm bằng cách chạy thử, và vì sao điểm ban đầu rất thấp. [Bài báo SWE-bench](https://arxiv.org/abs/2310.06770)

## Chấm bằng cách chạy thử

SWE-bench gồm 2.294 vấn đề lấy từ GitHub của 12 dự án Python phổ biến. Mỗi bài cho agent một kho mã và mô tả một lỗi. Agent phải sửa mã, rồi bộ kiểm thử mà nhóm phát triển đã viết cho bản sửa thật được chạy để chấm. Không có người chấm cảm tính: mã qua kiểm thử hoặc không. Khi công bố năm 2023, mô hình tốt nhất là Claude 2 chỉ giải được 1,96% số bài.

OSWorld, công bố năm 2024, gồm 369 nhiệm vụ trên máy tính thật chạy Ubuntu, Windows hoặc macOS, như sửa bảng tính hay chuyển dữ liệu giữa hai ứng dụng. Mỗi nhiệm vụ có một kịch bản kiểm tra trạng thái cuối của máy. Con người hoàn thành hơn 72,36% số nhiệm vụ. Mô hình tốt nhất lúc đó chỉ đạt 12,24%, chủ yếu vì khó xác định đúng nút cần bấm trên màn hình. [Bài báo OSWorld](https://arxiv.org/abs/2404.07972)

```mermaid
%% alt: Vòng chấm điểm bằng cách chạy thử. Bộ đánh giá dựng sẵn trạng thái ban đầu và đưa mô tả nhiệm vụ cho agent. Agent quan sát, hành động, rồi quan sát lại cho tới khi xong. Sau đó kịch bản kiểm tra chạy trên trạng thái cuối và cho kết quả đạt hoặc không đạt.
flowchart TD
  S[Dựng trạng thái ban đầu] --> T[Mô tả nhiệm vụ]
  T --> O[Agent quan sát<br>màn hình hoặc mã]
  O --> A[Agent hành động:<br>bấm, gõ, sửa tệp]
  A -->|chưa xong| O
  A ==>|xong| C{Kịch bản kiểm tra<br>trạng thái cuối}
  C -->|đúng| P([Đạt])
  C -.->|sai| F([Không đạt])
```

## Vì sao điểm thấp, và vì sao tăng nhanh

Một nhiệm vụ trên máy tính thường cần hàng chục bước, và theo T21, xác suất thành công giảm theo cấp số nhân với số bước. Nếu mỗi bước đúng 95%, 20 bước liên tiếp chỉ đúng khoảng 36%. Nâng mỗi bước lên 99% thì 20 bước đúng khoảng 82%. Một cải thiện nhỏ ở từng bước, như nhìn màn hình chính xác hơn, làm điểm cả nhiệm vụ tăng mạnh. Các mô hình sau đó đã tăng điểm trên cả hai bộ rất nhanh, nhưng các con số cụ thể thay đổi theo từng tháng. Vì vậy khi đọc một con số, cần kiểm ngày đo và phiên bản của bộ đánh giá, như ở T35.

### Bài T44-E1 · Đổi tỷ lệ ra số bài

Tính số bài Claude 2 giải được trên SWE-bench khi công bố. Tính số nhiệm vụ con người và mô hình tốt nhất hoàn thành trên OSWorld.

<details>
<summary>Lời giải T44-E1</summary>

SWE-bench: 0,0196 × 2.294 ≈ 45 bài. OSWorld: con người 0,7236 × 369 ≈ 267 nhiệm vụ, mô hình 0,1224 × 369 ≈ 45 nhiệm vụ. Con số phần trăm nhỏ vẫn ứng với vài chục bài, đủ để tính khoảng tin cậy ở bài sau.

</details>

### Bài T44-E2 · Khoảng tin cậy

Tính khoảng tin cậy 95% gần đúng cho tỷ lệ 12,24% của mô hình và 72,36% của con người trên 369 nhiệm vụ. Khoảng cách giữa hai bên có chắc chắn không?

<details>
<summary>Lời giải T44-E2</summary>

Mô hình: 1,96 × √(0,1224 × 0,8776 / 369) ≈ 3,3 điểm, nên khoảng 9% tới 16%. Con người: 1,96 × √(0,7236 × 0,2764 / 369) ≈ 4,6 điểm, nên khoảng 68% tới 77%. Hai khoảng cách nhau hơn 50 điểm, nên khoảng cách là chắc chắn. Khác với chênh lệch 1,5 điểm ở T37.

</details>

### Bài T44-E3 · Mười bước hay hai mươi bước

Một agent đúng mỗi bước với xác suất 0,9. Tính xác suất hoàn thành nhiệm vụ 10 bước và 20 bước. Nếu thêm một bước tự kiểm ở cuối, phát hiện và sửa được một nửa số lỗi, nhiệm vụ 10 bước thành công với xác suất bao nhiêu?

<details>
<summary>Lời giải T44-E3</summary>

10 bước: 0,9¹⁰ ≈ 0,349. 20 bước: 0,9²⁰ ≈ 0,122. Với bước tự kiểm, giả định đơn giản rằng nó cứu được một nửa số lần thất bại: 0,349 + 0,5 × 0,651 ≈ 0,674. Kiểm tra và sửa lại là cách các agent thật tăng độ tin cậy, nhưng nó tốn thêm token và thời gian.

</details>
