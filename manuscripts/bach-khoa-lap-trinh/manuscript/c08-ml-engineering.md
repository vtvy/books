# C08 — AI, khoa học dữ liệu và machine learning engineering

## Bài toán mở đầu

Bảng giao hàng cần chỉ ra 20 đơn có nguy cơ trễ để nhân viên can thiệp. Đánh cờ sai gây mất thời gian; bỏ sót làm khách đợi. Cần chọn mục tiêu, dữ liệu và cơ chế rollback trước khi triển khai.

## Từ cách cũ đến cách hiện đại

Luật viết tay dễ giải thích và làm baseline. Mô hình học có thể khai thác thêm dữ liệu nhưng kéo theo nguy cơ leakage và phân bố đổi. Từ thí nghiệm tới vận hành cần snapshot, đánh giá và theo dõi.

## C08.01 — Mô hình cổ điển và thiết kế thực nghiệm

Thiết kế phép đo để trả lời bài toán quyết định. Trước khi so model, kiểm dữ liệu và cách lấy nhãn.

### C08.01.01 — Heuristic, regression, classification, clustering và ranking

Heuristic chọn theo quy tắc như đơn chưa có hàng sau một mốc. Regression dự đoán đại lượng, classification dự đoán nhãn, clustering tìm nhóm và ranking sắp theo độ liên quan. Với năng lực xử lý 20 ca, Precision@20 và mức thu hồi ca trễ có thể hữu ích hơn accuracy toàn tập. So mô hình và baseline trên cùng bộ dữ liệu kiểm thử.

[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

### C08.01.02 — Feature, split, leakage, imbalance và calibration

Leakage xảy ra khi feature hoặc split làm lộ thông tin không có lúc dự báo. Đừng dùng thời điểm giao thực tế để dự báo trước giao. Chia theo thời gian hoặc nhóm nếu có quan sát lặp. Imbalance khiến chỉ số trung bình dễ đánh lạc hướng. Calibration xem xác suất báo có phù hợp tần suất trong nhóm thích hợp, còn threshold phụ thuộc chi phí sai.

[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

### C08.01.03 — A/B testing, causal inference và experiment design

A/B test phân assignment có kiểm soát, xác định unit, metric, window và guardrail. Nếu cùng kho xử lý cả nhóm, hiệu ứng có thể lan giữa nhóm do chia tài nguyên. Cân nhắc random theo cụm. Observational correlation còn có confounding. Nêu giả định nhận dạng hiệu ứng, điều kiện loại và cách xử lý sample ratio mismatch trước khi kết luận.

[Microsoft Experimentation Platform](https://www.microsoft.com/en-us/research/group/experimentation-platform-exp/) · [Hernán–Robins Causal Inference](https://miguelhernan.org/whatifbook)

## C08.02 — Deep learning và vận hành mô hình

Mô hình cần được tái tạo, triển khai có kiểm soát và đo lại khi điều kiện đổi.

### C08.02.01 — Tensor, backprop, optimizer, CNN và sequence model

Tensor biểu diễn mảng nhiều chiều. Forward tính dự đoán và loss. Backprop tính gradient theo chain rule. Optimizer dùng gradient để cập nhật. CNN khai thác cấu trúc lân cận; mô hình chuỗi có cách truy quan hệ theo thứ tự. Khi train loss giảm nhưng validation xấu, kiểm overfit, data split và regularization. Báo shape, seed và quy tắc chuẩn hóa.

[PyTorch Tutorials](https://docs.pytorch.org/tutorials/)

### C08.02.02 — Computer vision, NLP, speech và recommender

Vision có thể dùng vùng ảnh; speech dùng audio và transcript; NLP có văn bản và đơn vị token hoặc đoạn. Recommender cần quan sát feedback thay đổi từ chính việc đề xuất. Cold-start có thể dùng metadata hoặc lựa chọn phổ biến. Đo theo từng nhóm và định nghĩa lại metric offline nếu nó không phản ánh người dùng cần gì.

[PyTorch Tutorials](https://docs.pytorch.org/tutorials/) · [Google Recommendation Systems](https://developers.google.com/machine-learning/recommendation)

### C08.02.03 — Feature store, registry, serving, drift và rollback

Feature store quản lý feature online/offline theo thời gian. Registry giữ version, dữ liệu, tham số và kết quả. Serving đo latency và hành vi. Drift cần định lượng và xem nhãn đến chậm. Một model mới có thể chạy shadow hoặc canary. Xác định điều kiện quay lại baseline, bảo đảm feature và schema vẫn tương thích.

[Feast](https://docs.feast.dev/) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)

## Chọn ngưỡng theo năng lực can thiệp

Một ca trực xử lý được 20 đơn. Trong 20 đơn được mô hình xếp đầu, có 8 đơn thật sự giao muộn. Tổng số đơn muộn trong tập đánh giá là 10. Precision@20 bằng 8/20 = 40%, recall@20 bằng 8/10 = 80%. Nếu đổi mô hình, giữ nguyên thời điểm chốt feature và danh sách nhãn. Nếu không, mức thay đổi có thể phản ánh thông tin tương lai lọt vào dữ liệu.

## Bài thực hành và tiêu chí kiểm chứng

Dự báo giao muộn với time split, rule baseline và top 20. Cố ý thử cột biết sau giao trong lab để thấy leakage, bỏ nó rồi báo lại kết quả theo hai nhóm dữ liệu.

**Đợt rà kỹ thuật:** Chạy lại thí nghiệm với dữ liệu tổng hợp, giữ split, model và phép đo hồi quy.

**Đề cương gốc:** [C08 — AI, khoa học dữ liệu và machine learning engineering](../outline/c08-ml-engineering.md).
