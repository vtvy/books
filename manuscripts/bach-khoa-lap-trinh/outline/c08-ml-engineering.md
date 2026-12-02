# C08 — AI, khoa học dữ liệu và machine learning engineering

- **Bàn giao khi viết:** Bài toán dự đoán với baseline, tập đánh giá và kế hoạch theo dõi.
- **Mạch cũ → mới:** Luật viết tay khó mở rộng → mô hình học từ dữ liệu → vận hành và đánh giá liên tục.
- **Kiến thức nối sang:** [A02](a02-math-logic.md), [B03](b03-testing-verification.md), [C07](c07-data-engineering.md).

**Nguồn cấp chương.** [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)

## C08.01 — Mô hình cổ điển và thiết kế thực nghiệm

**Nguồn cấp mục.** [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

- **C08.01.01 Heuristic, regression, classification, clustering và ranking.** Đặt baseline và chọn metric phù hợp chi phí lỗi. [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- **C08.01.02 Feature, split, leakage, imbalance và calibration.** Tái thiết kế split cho dữ liệu theo thời gian để tránh biết trước tương lai. [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- **C08.01.03 A/B testing, causal inference và experiment design.** Phân biệt correlation, vấn đề assignment và nhiễu từ network effect. [Microsoft Experimentation Platform](https://www.microsoft.com/en-us/research/group/experimentation-platform-exp/) · [Hernán–Robins Causal Inference](https://miguelhernan.org/whatifbook)

## C08.02 — Deep learning và vận hành mô hình

**Nguồn cấp mục.** [PyTorch Tutorials](https://docs.pytorch.org/tutorials/) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)

- **C08.02.01 Tensor, backprop, optimizer, CNN và sequence model.** Theo dõi gradient và thực nghiệm với học quá khớp. [PyTorch Tutorials](https://docs.pytorch.org/tutorials/)
- **C08.02.02 Computer vision, NLP, speech và recommender.** So annotation, metric và hành vi cold-start giữa hai bài toán. [PyTorch Tutorials](https://docs.pytorch.org/tutorials/) · [Google Recommendation Systems](https://developers.google.com/machine-learning/recommendation)
- **C08.02.03 Feature store, registry, serving, drift và rollback.** Đặt kiểm tra training-serving skew và ngưỡng quay lại baseline. [Feast](https://docs.feast.dev/) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)
