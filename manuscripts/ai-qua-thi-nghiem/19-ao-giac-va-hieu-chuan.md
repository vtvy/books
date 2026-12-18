Chatbot đôi khi bịa ra một trích dẫn, một con số hay một bài báo không tồn tại, với giọng chắc chắn như khi nói đúng. Hiện tượng này gọi là ảo giác. Một mô hình tốt không phải không bao giờ sai, mà biết khi nào mình có thể sai. Bài này đo độ hiệu chuẩn của một mô hình trên bộ dữ liệu giả lập, và tính khi nào nên trả lời “tôi không chắc”. [Ảo giác của AI, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Hallucination_(artificial_intelligence))

## Hiệu chuẩn và ECE

Một mô hình được hiệu chuẩn tốt nếu trong các câu nó tự tin 80%, khoảng 80% là đúng. Để kiểm, gom các câu trả lời theo mức tự tin rồi so tỷ lệ đúng thật với mức tự tin. Guo và cộng sự năm 2017 chỉ ra rằng nhiều mạng nơ-ron hiện đại tự tin quá mức, và dùng sai số hiệu chuẩn kỳ vọng ECE để đo. ECE là trung bình có trọng số của độ lệch |tỷ lệ đúng − mức tự tin| ở từng nhóm. [Bài báo của Guo và cộng sự](https://arxiv.org/abs/1706.04599)

Bộ giả lập có 200 câu hỏi chia bốn nhóm. Nhóm tự tin 55% có 40 câu, đúng 22, tức 55%. Nhóm tự tin 70% có 50 câu, đúng 30, tức 60%. Nhóm tự tin 85% có 60 câu, đúng 42, tức 70%. Nhóm tự tin 95% có 50 câu, đúng 38, tức 76%. ECE = (40 × 0 + 50 × 0,10 + 60 × 0,15 + 50 × 0,19) / 200 = 23,5 / 200 ≈ 0,12. Mô hình tự tin quá mức, và càng tự tin thì càng lệch.

![Biểu đồ độ tin cậy. Đường nét đứt là hiệu chuẩn hoàn hảo. Bốn điểm của mô hình ở 55%, 60%, 70% và 76% đều nằm dưới đường đó, với khoảng hụt tăng dần.](hinh/t19-bieu-do-tin-cay.svg)

## Khi nào nên từ chối trả lời

Nếu mô hình chỉ trả lời khi tự tin từ 80% trở lên và nói “không chắc” với phần còn lại, nó trả lời 110 câu, đúng 80, tức 72,7%. Nếu trả lời hết, nó đúng 132 trên 200, tức 66%. Từ chối làm độ phủ giảm còn 55% nhưng độ đúng của các câu được trả lời tăng.

Cách chấm điểm quyết định mô hình học đoán hay học thừa nhận. Nếu bài kiểm tra cho 1 điểm khi đúng và 0 điểm khi sai hay khi nói “không biết”, đoán luôn có lợi, dù chỉ đúng 30%. Nếu câu sai bị trừ 1 điểm, đoán với xác suất đúng p được kỳ vọng p − (1 − p) = 2p − 1. Con số này chỉ dương khi p > 0,5. Muốn mô hình bớt bịa, phải bớt thưởng cho việc đoán bừa, cả khi huấn luyện lẫn khi đánh giá.

### Bài T19-E1 · Độ lệch từng nhóm

Tính độ lệch giữa mức tự tin và tỷ lệ đúng ở từng nhóm. Nhóm nào đóng góp nhiều nhất vào ECE?

<details>
<summary>Lời giải T19-E1</summary>

Độ lệch lần lượt là 0; 0,10; 0,15 và 0,19. Đóng góp có trọng số là 0; 5; 9 và 9,5 phần 200. Nhóm 95% đóng góp nhiều nhất, dù nhóm 85% có nhiều câu hơn. Đây là nhóm nguy hiểm nhất: người dùng tin những câu trả lời rất tự tin nhất, mà gần một phần tư trong số đó sai.

</details>

### Bài T19-E2 · Hạ ngưỡng

Nếu mô hình trả lời khi tự tin từ 70% trở lên, độ phủ và độ đúng là bao nhiêu? So với ngưỡng 80%.

<details>
<summary>Lời giải T19-E2</summary>

Ba nhóm 70%, 85% và 95% có 160 câu, đúng 30 + 42 + 38 = 110 câu. Độ phủ 80%, độ đúng 110 / 160 ≈ 68,8%. Ngưỡng 80% cho độ phủ 55% và độ đúng 72,7%. Hạ ngưỡng thì trả lời nhiều hơn nhưng sai nhiều hơn. Ngưỡng nên chọn theo cái giá của một câu sai so với một câu không trả lời.

</details>

### Bài T19-E3 · Kiểm một trích dẫn

Chatbot trả lời một câu hỏi y học và dẫn “một nghiên cứu năm 2019 trên tạp chí lớn”, kèm tên tác giả. Nêu ba bước kiểm trước khi dùng thông tin này.

<details>
<summary>Lời giải T19-E3</summary>

Một: tìm bài báo bằng tên và năm trên công cụ tìm kiếm học thuật hoặc trang của tạp chí, xem nó có tồn tại không. Hai: nếu có, đọc tóm tắt xem bài nói đúng điều chatbot nói không, kể cả cỡ mẫu và đối tượng. Ba: với câu hỏi y học, đối chiếu với hướng dẫn của cơ quan y tế hoặc hỏi nhân viên y tế. Giọng tự tin của câu trả lời không phải bằng chứng. Hệ thống có tra cứu như ở T20 giúp giảm bịa, nhưng vẫn phải mở nguồn để kiểm.

</details>
