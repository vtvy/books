# A02 — Toán rời rạc, logic và xác suất

## Bài toán mở đầu

Một dịch vụ đánh dấu hóa đơn có sai lệch. Quản lý nói “mọi hóa đơn đều có một người kiểm” và “cảnh báo đúng 90%”. Cả hai phát biểu còn thiếu thông tin. Chương này đưa ra cách đọc chính xác điều kiện, định lượng ngẫu nhiên và biểu diễn quan hệ bằng toán.

## Từ cách cũ đến cách hiện đại

Ví dụ hữu hạn giúp gợi ý quy luật, nhưng có thể bỏ sót đầu vào hoặc biên. Logic và chứng minh đặt điều kiện chính xác. Xác suất, thống kê và đại số tuyến tính mô tả cái chưa biết hoặc các đại lượng nhiều chiều.

## A02.01 — Logic, tập hợp và chứng minh

Biến câu văn thành mệnh đề, mô hình tập hợp và phần cần chứng minh.

### A02.01.01 — Mệnh đề, vị từ và lượng từ

Mệnh đề có thể đúng hoặc sai. Vị từ như `checks(person, invoice)` nhận tham số. “Mỗi hóa đơn có ai đó kiểm” là với mọi hóa đơn tồn tại một người. “Có một người kiểm mọi hóa đơn” đảo lượng từ và mạnh hơn. Dựng hai hóa đơn do hai người khác nhau kiểm để phản ví dụ cho suy luận thứ nhất kéo theo thứ hai. Phủ định “mọi” là “tồn tại cái không”, hữu ích khi test đặc tả.

[MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

### A02.01.02 — Tập hợp, quan hệ, hàm và đồ thị

Tập hợp giữ phần tử theo khái niệm membership; quan hệ là tập bộ có thứ tự; hàm gán mỗi phần tử miền đúng một giá trị. Đồ thị có thể biểu diễn quan hệ phụ thuộc. Quan hệ thứ tự bộ phận phản xạ, phản đối xứng và bắc cầu; trạng thái không phụ thuộc nhau có thể không so được. Với DAG của build, quan hệ đi tới nếu tính cả đường dài 0 cho một thứ tự bộ phận. Một topological order chỉ là một thứ tự toàn phần phù hợp.

[MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

### A02.01.03 — Quy nạp, bất biến và đếm tổ hợp

Quy nạp có cơ sở và bước duy trì. Thí dụ invariant của vòng cộng là sau k phần tử, accumulator bằng tổng k phần tử đầu. Trước khi chạy k=0 và tổng 0. Khi đưa một phần tử mới vào, mệnh đề vẫn đúng. Kết thúc tại k=n cho kết quả. Khi đếm tổ hợp, xác định thứ tự có quan trọng và có lặp được không. Chọn 2 người từ 4 để làm cặp có 6 cách; chọn trưởng và người kiểm trong cùng nhóm có 12 cách nếu hai vai trò khác người.

[MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

Một mệnh đề có thể chứng minh từ giả thiết. Với dữ liệu lấy mẫu, ta còn phải xác định mẫu được sinh như thế nào. Cảnh báo hóa đơn ở đầu chương cho thấy khác biệt này.

## A02.02 — Xác suất, thống kê và đại số tuyến tính

Tách xác suất của một biến cố khỏi suy luận dựa vào mẫu. Dùng ma trận khi dữ liệu nhiều chiều.

### A02.02.01 — Xác suất có điều kiện, Bayes và kỳ vọng

Nếu 1% hóa đơn sai, bộ dò phát hiện 90% ca sai và cảnh báo 5% ca đúng, kỳ vọng 9 cảnh báo thật và khoảng 49,5 cảnh báo sai trên 1.000 hóa đơn theo giả định. Xác suất sai khi đã cảnh báo khoảng 15,4%. Đây là xác suất có điều kiện đảo chiều. Bayes cập nhật theo tỷ lệ nền. Kỳ vọng là trung bình có trọng số, không cam kết số quan sát đúng bằng kỳ vọng trong một ngày.

[MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)

### A02.02.02 — Ước lượng, kiểm định và phân phối

Ước lượng từ mẫu có độ bất định. Khoảng tin cậy theo phương pháp tần suất mô tả tính chất của thủ tục lấy mẫu và dựng khoảng, không tự cho xác suất tham số rơi vào một khoảng đã tính. Kiểm định cần giả thuyết gốc, thiết kế và quy tắc trước khi xem kết quả. Với tập lớn, cải thiện 0,1% có thể được phát hiện nhưng không đáng chi phí. Báo effect size và khoảng bất định, xem cách lấy mẫu và tác động thực tế.

[MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)

### A02.02.03 — Vector, ma trận, trị riêng và SVD

Vector biểu diễn các thành phần, còn ma trận có thể biểu diễn phép biến đổi tuyến tính. Chiếu `(2,3)` lên trục x giữ `(2,0)` và mất thành phần y. Trị riêng mô tả hệ số theo hướng giữ phương đối với một biến đổi trong điều kiện phù hợp. SVD tách ma trận thành các phép biến đổi trực giao và các giá trị kỳ dị; hạ rank giữ các thành phần lớn theo tiêu chí nhất định. Giải thích phần thông tin mất tùy dữ liệu và mục tiêu.

[MIT 18.06](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)

## Ví dụ có lời giải

Lấy 10.000 hóa đơn để tính bằng số nguyên. Nếu có 100 hóa đơn sai, bộ dò tìm được 90. Trong 9.900 hóa đơn đúng, bộ dò báo nhầm 495. Trong 585 hóa đơn bị đánh dấu, 90 hóa đơn thật sự sai. Khi tỷ lệ nền tăng lên 10%, cùng bộ dò cho 900 cảnh báo thật và 450 cảnh báo nhầm. Xác suất sai trong nhóm bị đánh dấu tăng từ khoảng 15,4% lên 66,7% dù bộ dò giữ nguyên.

## Bài thực hành và tiêu chí kiểm chứng

Chứng minh vòng cộng bằng invariant, vẽ DAG ba tác vụ, rồi tính precision ở hai tỷ lệ nền 1% và 10%. Với ma trận chiếu lên x, đưa ra hai vector khác nhau có cùng ảnh.

**Đợt rà kỹ thuật:** Đối chiếu thuật ngữ khoảng tin cậy, kiểm định và đo đạc khi thêm bài thực nghiệm.

**Đề cương gốc:** [A02 — Toán rời rạc, logic và xác suất](../outline/a02-math-logic.md).
