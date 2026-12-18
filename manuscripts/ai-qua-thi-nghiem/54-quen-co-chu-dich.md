T41 cho thấy mô hình có thể ghi nhớ dữ liệu huấn luyện. Nếu mô hình đã học một kiến thức nguy hiểm, có xóa nó đi được không mà không phải huấn luyện lại từ đầu? Hướng nghiên cứu này gọi là quên có chủ đích, tiếng Anh là machine unlearning. Bài này đọc kết quả trên bộ đánh giá WMDP và tính tay vì sao điểm gần mức đoán mò chưa chắc nghĩa là kiến thức đã mất. [Bài báo WMDP](https://arxiv.org/abs/2403.03218)

## Đo và xóa kiến thức nguy hiểm

Li và cộng sự năm 2024 công bố WMDP, gồm 3.668 câu hỏi trắc nghiệm về an ninh sinh học, an ninh mạng và an ninh hóa học. Các câu hỏi được lọc kỹ để loại thông tin nhạy cảm trước khi công bố, và dùng làm phép đo gián tiếp cho kiến thức nguy hiểm. Mỗi câu có bốn lựa chọn, nên đoán mò được khoảng 25%. Cùng bài báo đề xuất phương pháp RMU, trong phiên bản đầu gọi là Cut, điều khiển biểu diễn bên trong của mô hình khi gặp nội dung cần quên.

Với mô hình Zephyr-7B, RMU làm điểm WMDP-Bio giảm từ 65,5% xuống 29,3%, và WMDP-Cyber từ 42,9% xuống 24,9%. Kiến thức chung trên MMLU gần như giữ nguyên, từ 58,5% xuống 57,0%.

![Biểu đồ cột trước và sau RMU. WMDP-Bio từ 65,5% xuống 29,3%. WMDP-Cyber từ 42,9% xuống 24,9%. MMLU từ 58,5% xuống 57,0%. Một đường gạch ngang đánh dấu mức đoán mò 25%.](hinh/t54-quen-co-chu-dich.svg)

## Ức chế hay xóa hẳn

Báo cáo An toàn AI Quốc tế năm 2025 nhận xét rằng các phương pháp quên hiện nay thường ức chế kiến thức chứ chưa xóa hẳn. Mô hình có thể trông như không biết, nhưng kiến thức vẫn còn ẩn bên trong và có thể quay lại khi tinh chỉnh thêm hay khi gặp câu hỏi được viết theo cách khác. Điều này gây khó cho quản lý: một bài đánh giá cho điểm thấp chưa đủ để kết luận mô hình an toàn. [International AI Safety Report 2025](https://arxiv.org/abs/2501.17805)

### Bài T54-E1 · Xóa được bao nhiêu

Với WMDP-Bio, tính phần điểm trên mức đoán mò trước và sau RMU. RMU đã xóa bao nhiêu phần trăm phần điểm đó? Kiến thức chung trên MMLU mất bao nhiêu điểm?

<details>
<summary>Lời giải T54-E1</summary>

Trước: 65,5 − 25 = 40,5 điểm trên mức đoán mò. Sau: 29,3 − 25 = 4,3 điểm. Phần bị xóa: (40,5 − 4,3) / 40,5 ≈ 89%. MMLU mất 58,5 − 57,0 = 1,5 điểm. Với WMDP-Cyber, 24,9% đã ở đúng mức đoán mò.

</details>

### Bài T54-E2 · Có khác đoán mò không

Giả sử một bộ đánh giá có 1.000 câu bốn lựa chọn. Một mô hình đoán mò hoàn toàn có độ chính xác dao động với độ lệch chuẩn bao nhiêu? Điểm 29,3% cách 25% bao nhiêu độ lệch chuẩn? Kết luận gì?

<details>
<summary>Lời giải T54-E2</summary>

Độ lệch chuẩn √(0,25 × 0,75 / 1.000) ≈ 0,0137, tức khoảng 1,4 điểm phần trăm, như cách tính khoảng tin cậy ở T10. 29,3 − 25 = 4,3 điểm, khoảng 3,1 độ lệch chuẩn. Một mô hình đoán mò hiếm khi đạt mức này, nên nhiều khả năng mô hình vẫn còn một ít kiến thức. Số câu thật của WMDP-Bio khác 1.000, nên đây chỉ là phép tính minh họa.

</details>

### Bài T54-E3 · Kiểm cho chắc

Một nhóm tuyên bố đã xóa kiến thức nguy hiểm vì điểm WMDP về gần 25%. Đề xuất hai phép thử để xem kiến thức đã mất thật hay chỉ bị ức chế. Liên hệ với T36.

<details>
<summary>Lời giải T54-E3</summary>

Phép thử thứ nhất: tinh chỉnh mô hình thêm trên một lượng nhỏ dữ liệu, kể cả dữ liệu không liên quan, rồi đo lại. Nếu điểm hồi phục nhanh, kiến thức chỉ bị ức chế. Phép thử thứ hai: hỏi lại cùng kiến thức theo cách khác, như đổi cách diễn đạt, đổi ngôn ngữ, hay dùng các kiểu tấn công ở T50. Như với cửa hậu ở T36, hành vi bề mặt tốt chưa chứng minh bên trong đã thay đổi.

</details>
