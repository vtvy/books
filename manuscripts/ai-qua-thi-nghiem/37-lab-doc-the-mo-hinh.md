Bài tổng hợp cuối cùng đọc thông báo ra mắt của một mô hình ở biên, như cách một nhà báo, một kỹ sư hay một người làm chính sách cần đọc. Thông báo dưới đây là giả lập, nhưng mỗi dòng giống những gì các công ty thường công bố. Câu trả lời phải dùng lại MoE ở T24, lượng tử hóa ở T25, ngữ cảnh ở T16 và T26, luật co giãn ở T17, đánh giá ở T10 và T35, và căn chỉnh ở T36. Với mỗi tuyên bố, hãy hỏi: con số này đo gì, trên tập nào, và còn thiếu gì. [Bài báo Model Cards for Model Reporting](https://arxiv.org/abs/1810.03993)

## Thông báo

“Mô hình X là mô hình mixture of experts với 1,2 nghìn tỷ tham số, trong đó 60 tỷ tham số hoạt động cho mỗi token. Mô hình được huấn luyện trên 30 nghìn tỷ token và có cửa sổ ngữ cảnh 200.000 token. Mô hình X đạt 92% trên bài kiểm tra lập luận Y, cao hơn mô hình tốt nhất trước đó 1,5 điểm. Bài kiểm tra Y có 600 câu. Phân tích nội bộ cho thấy 15% câu hỏi của Y đã xuất hiện trên mạng trước ngày thu dữ liệu. Mô hình hoàn thành 50% các nhiệm vụ phần mềm dài 2 giờ. Trong 500 tình huống kiểm tra an toàn, không ghi nhận hành vi lừa dối nào. Mô hình X suy luận như một chuyên gia.”

## Cách làm

Tính lượng tính toán huấn luyện theo tham số hoạt động. Tính bộ nhớ cần để chạy mô hình. Sửa điểm kiểm tra theo nhiễm dữ liệu và xét xem chênh 1,5 điểm có ý nghĩa không. Đặt con số 2 giờ cạnh xu hướng ở T35. Diễn đạt lại tuyên bố an toàn bằng quy tắc ba. Cuối cùng, chỉ ra câu nào trong thông báo không kiểm được bằng số liệu.

### Bài T37-E1 · Tính toán và bộ nhớ

Dùng C ≈ 6ND với N là số tham số hoạt động, tính lượng tính toán huấn luyện. Nếu lưu trọng số ở 8 bit, cần bao nhiêu bộ nhớ, và tối thiểu bao nhiêu bộ tăng tốc 80 GB chỉ để chứa trọng số?

<details>
<summary>Lời giải T37-E1</summary>

C ≈ 6 × 6 × 10¹⁰ × 3 × 10¹³ ≈ 1,1 × 10²⁵ FLOP. Ở 8 bit, mỗi tham số 1 byte, nên 1,2 nghìn tỷ tham số cần khoảng 1,2 TB. Chia 80 GB được 15 bộ, chưa tính KV cache cho ngữ cảnh 200.000 token. Phép tính mỗi token như một mô hình 60 tỷ tham số, nhưng bộ nhớ như một mô hình 1,2 nghìn tỷ tham số. Xem lại T24 và T25.

</details>

### Bài T37-E2 · Điểm 92%

Sửa điểm 92% theo giả định mô hình đúng hết phần bị nhiễm. Tính sai số chuẩn của điểm trên 600 câu. Chênh 1,5 điểm so với mô hình trước có thuyết phục không?

<details>
<summary>Lời giải T37-E2</summary>

Phần sạch: (0,92 − 0,15) / 0,85 ≈ 0,906. Sai số chuẩn: √(0,92 × 0,08 / 600) ≈ 0,011, tức khoảng 1,1 điểm. Chênh lệch giữa hai mô hình độc lập có sai số chuẩn khoảng √2 × 1,1 ≈ 1,6 điểm, lớn hơn 1,5. Chênh lệch này không có ý nghĩa thống kê, nhất là khi phần nhiễm có thể đẩy điểm lên khác nhau ở hai mô hình. Xem lại T10 và T35.

</details>

### Bài T37-E3 · Hai câu cuối

Viết lại câu về an toàn cho chính xác. Câu “Mô hình X suy luận như một chuyên gia” có vấn đề gì? Đề xuất một cách viết kiểm được.

<details>
<summary>Lời giải T37-E3</summary>

An toàn: “Không ghi nhận hành vi lừa dối trong 500 tình huống đã thử. Với độ tin cậy 95%, tỷ lệ trên các kiểu tình huống này nhỏ hơn khoảng 0,6%. Kết quả không áp dụng cho các tình huống chưa thử.” Câu “suy luận như một chuyên gia” không nói chuyên gia lĩnh vực nào, đo bằng gì và so với ai, nên không kiểm được. Cách viết kiểm được: “Trên bộ đề Z gồm 300 câu do chuyên gia lĩnh vực W soạn, mô hình đúng 71%, còn các chuyên gia làm cùng đề đúng trung bình 65%.” Câu này nêu tập đề, người so sánh và con số, để người đọc tự kiểm.

</details>
