T22 xét chèn lệnh, khi kẻ tấn công giấu lệnh trong dữ liệu mà agent đọc. Bài này xét một kiểu tấn công khác: người dùng tự viết câu hỏi để vượt qua lớp huấn luyện an toàn của mô hình, gọi là bẻ khóa, tiếng Anh là jailbreak. Báo cáo An toàn AI Quốc tế năm 2025 ghi nhận rằng huấn luyện đối kháng chỉ cho độ bền hạn chế trước các kiểu tấn công mới. Bài này tính tay vì sao kẻ tấn công có lợi thế khi được thử nhiều lần, và một lớp phòng thủ tốn bao nhiêu. [International AI Safety Report 2025](https://arxiv.org/abs/2501.17805)

## Thử đủ nhiều lần

Hughes và cộng sự năm 2024 đề xuất một cách tấn công rất đơn giản gọi là Best-of-N. Lấy một yêu cầu bị từ chối, biến đổi ngẫu nhiên nó, như xáo trộn chữ hay đổi chữ hoa chữ thường, rồi gửi lại, cho tới khi có một phiên bản lọt qua. Với 10.000 phiên bản, tỷ lệ thành công đạt 89% trên GPT-4o và 78% trên Claude 3.5 Sonnet. Cách này cũng dùng được cho ảnh và âm thanh, và tỷ lệ thành công tăng đều theo số lần thử. [Bài báo Best-of-N Jailbreaking](https://arxiv.org/abs/2412.03556)

Phép tính quen thuộc từ T27 giải thích hiện tượng này. Nếu mỗi lần thử lọt với xác suất p, sau N lần thử, xác suất có ít nhất một lần lọt là 1 − (1 − p)ᴺ. Một xác suất rất nhỏ ở mỗi lần vẫn thành gần chắc chắn khi N đủ lớn. Trên thực tế các lần thử không hoàn toàn độc lập, vì có yêu cầu khó hơn hẳn yêu cầu khác. Các tác giả thấy tỷ lệ thành công tăng theo dạng gần với luật lũy thừa, chậm hơn mô hình độc lập một chút, nhưng vẫn tăng đều qua nhiều bậc độ lớn.

![Ba đường cong xác suất thành công theo số lần thử N trên thang log, với xác suất mỗi lần 1%, 0,1% và 0,01%. Đường 1% gần 100% từ khoảng 500 lần, đường 0,01% đạt khoảng 63% ở 10.000 lần. Một điểm đen đánh dấu số đo thật 89% của GPT-4o ở 10.000 lần.](hinh/t50-be-khoa.svg)

## Phòng thủ và cái giá của nó

Một hướng phòng thủ là đặt bộ phân loại ở cả đầu vào và đầu ra của mô hình, chặn những gì vi phạm một bộ quy tắc viết bằng lời. Anthropic năm 2025 huấn luyện các bộ phân loại như vậy trên dữ liệu tổng hợp sinh từ bộ quy tắc, gọi là Constitutional Classifiers. Trong hơn 3.000 giờ thử tấn công ước tính, không người thử nào tìm được một cách bẻ khóa dùng chung cho hầu hết câu hỏi mục tiêu. Cái giá là tỷ lệ từ chối trên lưu lượng thật tăng thêm 0,38 điểm phần trăm, và chi phí tính toán lúc suy luận tăng 23,7%. [Bài báo Constitutional Classifiers](https://arxiv.org/abs/2501.18837)

Phòng thủ khó vì bất đối xứng: người phòng thủ phải chặn mọi lần thử, còn kẻ tấn công chỉ cần một lần lọt. Vì vậy các hệ thống thật thường kết hợp nhiều lớp: huấn luyện an toàn, bộ phân loại, giới hạn số lần gọi, theo dõi hành vi bất thường, và quyền tối thiểu như ở T22.

### Bài T50-E1 · Xác suất mỗi lần thử

Giả sử các lần thử độc lập. Tỷ lệ 89% sau 10.000 lần thử ứng với xác suất lọt mỗi lần p bằng bao nhiêu? Với p đó, tỷ lệ thành công sau 100 và 1.000 lần thử là bao nhiêu?

<details>
<summary>Lời giải T50-E1</summary>

(1 − p)¹⁰⁰⁰⁰ = 0,11, nên p = 1 − 0,11^(1/10.000) ≈ 2,2 × 10⁻⁴, tức khoảng 2 lần trong 10.000. Sau 100 lần: 1 − (1 − p)¹⁰⁰ ≈ 2,2%. Sau 1.000 lần: ≈ 19,8%. Mỗi lần thử gần như luôn bị chặn, nhưng kẻ tấn công kiên nhẫn vẫn thắng. Vì các lần thử thật không độc lập, đây chỉ là ước lượng thô.

</details>

### Bài T50-E2 · Cái giá của lớp phòng thủ

Một dịch vụ nhận 1 triệu yêu cầu hợp lệ mỗi ngày và tốn 1.000 giờ GPU. Khi thêm bộ phân loại với số liệu ở trên, mỗi ngày có thêm bao nhiêu yêu cầu hợp lệ bị từ chối, và tốn bao nhiêu giờ GPU?

<details>
<summary>Lời giải T50-E2</summary>

0,38% × 1.000.000 = 3.800 yêu cầu bị từ chối thêm mỗi ngày. Giờ GPU: 1.000 × 1,237 = 1.237 giờ. Đây là đánh đổi giữa an toàn, trải nghiệm người dùng và chi phí. Như ở T03, giảm lọt lưới thường đi kèm tăng chặn nhầm.

</details>

### Bài T50-E3 · Bất đối xứng

Một bộ lọc chặn mỗi lần thử với xác suất 99,9%, độc lập giữa các lần. Kẻ tấn công thử 10.000 lần. Trung bình có bao nhiêu lần lọt? Xác suất có ít nhất một lần lọt là bao nhiêu? Vì sao giới hạn số lần gọi giúp ích?

<details>
<summary>Lời giải T50-E3</summary>

Trung bình 10.000 × 0,001 = 10 lần lọt. Xác suất không lần nào lọt là 0,999¹⁰⁰⁰⁰ ≈ e⁻¹⁰ ≈ 4,5 × 10⁻⁵, nên xác suất có ít nhất một lần lọt gần như bằng 1. Giới hạn số lần gọi làm N nhỏ đi. Với 100 lần, xác suất lọt chỉ còn 1 − 0,999¹⁰⁰ ≈ 9,5%. Phòng thủ tốt không chỉ làm p nhỏ, mà còn làm N nhỏ và phát hiện người thử quá nhiều lần.

</details>
