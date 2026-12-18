Mỗi mô hình mới ra mắt kèm một bảng điểm trên các bài kiểm tra. Nhưng bài kiểm tra cũ nhanh chóng bị “bão hòa”: mô hình nào cũng gần 100%, và không còn phân biệt được. Bài kiểm tra công khai cũng có thể lọt vào dữ liệu huấn luyện. Bài này tính ảnh hưởng của nhiễm dữ liệu, rồi xem một thước đo mới của METR: độ dài nhiệm vụ mà AI hoàn thành được. [Bài báo của METR](https://arxiv.org/abs/2503.14499)

## Nhiễm dữ liệu và bão hòa

Nếu một phần đề kiểm tra đã nằm trong dữ liệu huấn luyện, mô hình có thể nhớ đáp án thay vì giải. Giả sử 20% đề bị nhiễm, mô hình đúng 100% ở phần đó và 60% ở phần sạch. Điểm chung là 0,2 × 1 + 0,8 × 0,6 = 68%, cao hơn năng lực thật 8 điểm. Các nhóm đánh giá kiểm nhiễm bằng cách tìm các đoạn trùng giữa đề và dữ liệu huấn luyện, giữ lại đề bí mật, hoặc viết đề mới sau ngày mô hình ngừng thu dữ liệu.

Khi điểm đã gần trần, chênh lệch giữa hai mô hình thường nhỏ hơn sai số do mẫu. Với 500 câu và điểm khoảng 90%, sai số chuẩn là √(0,9 × 0,1 / 500) ≈ 1,3 điểm, nên chênh lệch 1 điểm không nói lên gì, như đã tính ở T10.

## Độ dài nhiệm vụ

METR đo thời gian các chuyên gia cần để làm từng nhiệm vụ phần mềm, rồi tìm độ dài nhiệm vụ mà mô hình hoàn thành với tỷ lệ 50%. Đầu năm 2025, các mô hình ở biên như Claude 3.7 Sonnet đạt khoảng 50 phút. Từ năm 2019, con số này tăng gấp đôi khoảng mỗi 7 tháng, và có thể nhanh hơn trong năm 2024. Nếu xu hướng giữ nguyên, trong vòng 5 năm AI sẽ làm được nhiều nhiệm vụ phần mềm mà người mất một tháng.

Ngoại suy theo cấp số nhân rất nhạy với thời gian tăng gấp đôi. Từ 50 phút, sau 24 tháng với nhịp 7 tháng, độ dài là 50 × 2^(24/7) ≈ 540 phút, khoảng 9 giờ. Với nhịp 4 tháng, con số là khoảng 53 giờ. Với nhịp 10 tháng, khoảng 4,4 giờ. Các tác giả cũng nêu giới hạn: nhiệm vụ của họ là phần mềm, có tiêu chí chấm rõ ràng, và có thể không đại diện cho công việc thật vốn lộn xộn hơn.

![Ba đường độ dài nhiệm vụ theo tháng trên thang log, bắt đầu từ 50 phút, với nhịp tăng gấp đôi 4, 7 và 10 tháng. Đường nét đứt đánh dấu khoảng một tháng làm việc, 167 giờ.](hinh/t35-do-dai-nhiem-vu.svg)

### Bài T35-E1 · Một tháng làm việc

Một tháng làm việc khoảng 167 giờ, tức khoảng 10.000 phút. Từ 50 phút, cần bao nhiêu lần gấp đôi? Với nhịp 4, 7 và 10 tháng, mất bao lâu?

<details>
<summary>Lời giải T35-E1</summary>

10.000 / 50 = 200, cần log₂ 200 ≈ 7,6 lần gấp đôi. Nhịp 4 tháng: khoảng 31 tháng, tức 2,5 năm. Nhịp 7 tháng: khoảng 53 tháng, tức 4,5 năm. Nhịp 10 tháng: khoảng 76 tháng, tức 6,4 năm. Cùng một xu hướng, kết luận có thể chênh nhau gần 4 năm.

</details>

### Bài T35-E2 · Sửa điểm vì nhiễm dữ liệu

Một mô hình đạt 92% trên một bài kiểm tra, trong đó 15% đề được biết là đã có trên mạng trước khi mô hình được huấn luyện. Nếu giả định mô hình đúng hết phần bị nhiễm, độ đúng trên phần sạch là bao nhiêu? Vì sao đây là ước lượng thận trọng?

<details>
<summary>Lời giải T35-E2</summary>

Gọi x là độ đúng trên phần sạch: 0,15 × 1 + 0,85 × x = 0,92, nên x = 0,77 / 0,85 ≈ 0,906. Đây là ước lượng thận trọng, vì nó giả định mô hình đúng hết phần bị nhiễm, tức đẩy toàn bộ điểm thừa vào đó. Cách tốt hơn là báo cáo riêng điểm của phần sạch.

</details>

### Bài T35-E3 · Tỷ lệ 50% và 80%

Một mô hình hoàn thành 50% các nhiệm vụ dài 2 giờ, nhưng chỉ hoàn thành 80% các nhiệm vụ dài khoảng 25 phút. Một công ty muốn giao cho AI những nhiệm vụ cần độ tin cậy 95%. Nên dựa vào con số nào, và cần thêm gì?

<details>
<summary>Lời giải T35-E3</summary>

Con số 50% nói về những gì mô hình đôi khi làm được, không phải những gì có thể giao phó. Với yêu cầu 95%, độ dài nhiệm vụ phù hợp còn ngắn hơn 25 phút nhiều. Cần đo trực tiếp tỷ lệ thành công trên nhiệm vụ của chính công ty, có khoảng tin cậy như T10, và thiết kế bước kiểm của người cho phần còn lại, như ở T21 và T23.

</details>
