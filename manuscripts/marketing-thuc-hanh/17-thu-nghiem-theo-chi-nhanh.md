**Đầu ra.** Chọn cấp gán khi khách cùng thấy một thay đổi, tính kết quả theo chi nhánh và nêu điều kiện suy luận. Ví dụ thay biển báo ở tám chi nhánh.

## M17.01 · Chọn cấp gán theo cách can thiệp

Một biển báo ở cửa tác động tới mọi người tại điểm. Nếu gán theo từng khách, khách vẫn nhìn chung biển. Gán ngẫu nhiên theo chi nhánh giúp hạn chế lẫn trong cùng điểm. Ghi quy tắc khi một khách tới nhiều nơi. Nếu chi nhánh chia sẻ nhân viên hoặc người đọc, ảnh hưởng vẫn có thể lan. [World Bank về ảnh hưởng lan trong thử nghiệm](https://blogs.worldbank.org/en/impactevaluations/designing-experiments-to-measure-spillover-effects)

A gồm bốn điểm có tỷ lệ hoàn tất 20%, 25%, 25%, 30%, trung bình 25%. B có 25%, 30%, 30%, 35%, trung bình 30%. Chênh là +5 điểm theo chi nhánh trung bình. Trung bình điểm trả lời về một điểm phục vụ điển hình, còn gộp theo người mô tả cơ cấu khách được quan sát. Nếu quy mô khác, hai kết quả có thể lệch.

## M17.02 · Báo cỡ mẫu theo cụm

Tám chi nhánh, mỗi nơi 100 khách, là 800 quan sát và tám đơn vị gán. Khách cùng chi nhánh có thể giống hơn vì dùng chung quy trình. Với cỡ cụm đều và tương quan nội cụm 0,03, hệ số thiết kế xấp xỉ `1 + (100 − 1) × 0,03 = 3,97`. Chia 800/3,97 ≈ 202 chỉ diễn tả độ chính xác tương đối trong một mô hình đơn giản. Phép tính không tạo thêm đơn vị gán độc lập. Lên cỡ mẫu và phân tích theo số cụm, cách phân tầng và kết quả gốc. [World Bank về tương quan nội cụm](https://blogs.worldbank.org/en/impactevaluations/tools-of-the-trade-intra-cluster-correlations)

## M17.03 · Kiểm việc di chuyển giữa hai nhóm

Nếu khách B qua A để tránh đông, lưu lượng hai nơi có thể đổi. Ghi đường liên hệ trước thử, quy tắc phân tích theo đơn vị gán và cách đo việc tiếp xúc. Chọn chỉ số bảo vệ như thời gian chờ hoặc số rời hàng, giữ quy tắc đo theo [M10](10-dac-ta-su-kien.md). Ít cụm vẫn có thể giúp học vận hành; kết luận cần giữ phạm vi và độ bất định.

### Bài M17-E1 · Gộp có trọng số

Hai điểm có 20/100 và 90/300 hoàn tất. Tính trung bình điểm và tỷ lệ gộp.

<details>
<summary>Lời giải M17-E1</summary>

Trung bình điểm là (20% + 30%)/2 = 25%. Gộp theo khách là 110/400 = 27,5%. Điểm lớn có trọng số cao hơn trong phép gộp. Chọn theo mục tiêu đã định.

</details>

### Bài M17-E2 · Đo thêm 100 lượt

So thêm lượt vào điểm cũ với bổ sung điểm mới để tăng thông tin.

<details>
<summary>Lời giải M17-E2</summary>

Với tương quan nội cụm dương, thêm điểm gán độc lập thường cung cấp thông tin có giá trị hơn nhiều lượt cùng nơi. Kiểm chi phí, tính khả thi, số cụm và phương thức gán. Lên lực kiểm định theo thiết kế cụm thay vì chỉ tăng tổng người.

</details>

### Bài M17-E3 · Khách thấy biển ở cả hai nơi

Nhóm B thường qua A. Viết việc kiểm và cách báo.

<details>
<summary>Lời giải M17-E3</summary>

Ghi điểm gán, điểm tiếp xúc và kết quả để đánh giá mức lẫn. Báo theo cách đã định và giới hạn do ảnh hưởng lan. Nếu cần tách tác động lan, thiết kế đợt sau có đủ cụm và quy tắc phân tích, thay vì tự gán lại theo nơi khách chuyển tới.

</details>
