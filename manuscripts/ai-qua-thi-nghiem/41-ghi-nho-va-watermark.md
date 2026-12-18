Mô hình ngôn ngữ học từ dữ liệu, và đôi khi nhớ nguyên văn một phần dữ liệu đó. Văn bản AI viết cũng ngày càng khó phân biệt với văn bản người viết. Bài này xem hai mặt của cùng một câu hỏi về nguồn gốc: trích xuất được gì từ một mô hình, và đánh dấu văn bản AI bằng watermark thế nào. Phép kiểm watermark là một phép kiểm thống kê làm tay được. [Bài báo Extracting Training Data](https://arxiv.org/abs/2012.07805)

## Mô hình nhớ dữ liệu huấn luyện

Năm 2020, Carlini và cộng sự cho thấy chỉ bằng cách đặt câu hỏi, họ trích xuất được hàng trăm đoạn văn bản nguyên văn từ dữ liệu huấn luyện của GPT-2. Trong đó có tên, số điện thoại, địa chỉ email công khai, đoạn mã, và cả những mã UUID 128 bit. Có những đoạn chỉ xuất hiện trong đúng một tài liệu. Mô hình lớn hơn dễ bị trích xuất hơn mô hình nhỏ.

Một chuỗi UUID 128 bit gần như không thể đoán trúng: xác suất là 1 / 2¹²⁸. Nếu mô hình in ra đúng chuỗi đó, nó phải nhớ chứ không đoán. Các cách phòng ngừa gồm loại bỏ bản trùng lặp trong dữ liệu, xóa thông tin cá nhân trước khi huấn luyện, và kiểm tra mô hình bằng chính các phép trích xuất trước khi công bố.

## Watermark và phép kiểm z

Kirchenbauer và cộng sự năm 2023 đề xuất một cách đánh dấu văn bản do mô hình sinh ra. Trước mỗi token, dùng token trước đó để chia ngẫu nhiên bộ từ vựng thành danh sách xanh, chiếm tỷ lệ γ, và phần còn lại. Khi sinh, mô hình được đẩy nhẹ về phía token xanh. Người kiểm không cần mô hình, chỉ cần cách chia. Họ đếm số token xanh g trong T token và tính z = (g − γT) / √(Tγ(1 − γ)). Văn bản người viết có trung bình γT token xanh. [Bài báo A Watermark for Large Language Models](https://arxiv.org/abs/2301.10226)

Với γ = 0,25 và T = 200, văn bản người viết có trung bình 50 token xanh, độ lệch chuẩn √(200 × 0,25 × 0,75) ≈ 6,1. Một đoạn có 90 token xanh cho z ≈ 40 / 6,1 ≈ 6,5. Với ngưỡng z = 4, xác suất văn bản người viết bị nhận nhầm chỉ khoảng 3 trên 100.000. Giới hạn: viết lại một phần văn bản làm giảm tỷ lệ token xanh, nên cần văn bản dài hơn để phát hiện. Người tự chạy mô hình mã nguồn mở có thể sinh văn bản không gắn watermark. Không có watermark cũng không chứng minh được văn bản do người viết.

![Ba đường điểm z theo số token. Văn bản có watermark với 50% token xanh vượt ngưỡng z = 4 ở khoảng 48 token. Văn bản bị viết lại với 40% token xanh vượt ngưỡng ở khoảng 133 token. Văn bản người viết với 25% token xanh nằm ở z = 0.](hinh/t41-watermark.svg)

```mermaid
%% alt: Kiểm watermark. Từ văn bản, dùng token trước để dựng danh sách xanh cho mỗi vị trí, đếm số token xanh g trong T token, rồi tính z. Nếu z lớn hơn 4, kết luận văn bản có watermark. Nếu không, không kết luận được gì, kể cả việc văn bản do người viết.
flowchart TD
  T[Văn bản T token] --> L[Dựng danh sách xanh<br>từ token trước] --> G[Đếm token xanh g] --> Z[Tính z] --> D{z > 4?}
  D -->|có| W([Có watermark])
  D -.->|không| U([Không kết luận được])
```

### Bài T41-E1 · Đoạn ngắn và đoạn dài

Với γ = 0,25, một đoạn 100 token có 40 token xanh. Tính z. Một đoạn 300 token có cùng tỷ lệ 40% token xanh thì sao? Đoạn nào bị phát hiện với ngưỡng 4?

<details>
<summary>Lời giải T41-E1</summary>

100 token: z = (40 − 25) / √18,75 ≈ 15 / 4,33 ≈ 3,46, chưa vượt ngưỡng. 300 token: g = 120, z = (120 − 75) / √56,25 = 45 / 7,5 = 6, bị phát hiện. Cùng tỷ lệ token xanh, z tăng theo căn bậc hai của số token.

</details>

### Bài T41-E2 · Báo động nhầm

Một trường kiểm 10.000 bài luận do học sinh tự viết. Với ngưỡng z = 4, xác suất báo nhầm mỗi bài khoảng 3,2 × 10⁻⁵. Với ngưỡng z = 2, xác suất này khoảng 0,023. Tính số bài bị báo nhầm trong hai trường hợp.

<details>
<summary>Lời giải T41-E2</summary>

Ngưỡng 4: 10.000 × 3,2 × 10⁻⁵ ≈ 0,3 bài, tức nhiều khả năng không có bài nào. Ngưỡng 2: 10.000 × 0,023 ≈ 230 bài, mỗi bài là một học sinh bị nghi oan. Khi kiểm rất nhiều bài mà hầu hết do người viết, một tỷ lệ báo nhầm nhỏ vẫn sinh ra nhiều ca oan, như bài toán tỷ lệ cơ sở ở T05. Vì vậy ngưỡng phải rất cao.

</details>

### Bài T41-E3 · Tinh chỉnh trên email khách hàng

Một công ty muốn tinh chỉnh mô hình trên email hỗ trợ khách hàng, trong đó có số điện thoại và địa chỉ của khách. Nêu rủi ro và ba biện pháp.

<details>
<summary>Lời giải T41-E3</summary>

Rủi ro: mô hình có thể nhớ và in lại thông tin cá nhân khi được hỏi khéo, kể cả thông tin chỉ xuất hiện một lần. Biện pháp: xóa hoặc thay thông tin cá nhân bằng nhãn như [SỐ ĐIỆN THOẠI] trước khi huấn luyện; loại bỏ email trùng lặp; trước khi triển khai, thử trích xuất bằng cách đưa phần đầu của các email thật và xem mô hình có hoàn thành nguyên văn không. Thêm một lớp lọc đầu ra để chặn chuỗi giống số điện thoại.

</details>
