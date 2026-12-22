T09 so sánh tỉ lệ được chọn giữa hai nhóm. Nhưng tỉ lệ được chọn bằng nhau chưa nói gì về chuyện mô hình sai với ai: người đáng được chọn mà bị loại, hay người không đáng mà lại được chọn. Năm 2016, Hardt, Price và Srebro đề xuất đo công bằng bằng chính các lỗi ấy, và bài báo của họ nhận giải Test of Time của NeurIPS 2026. Chương này tính các tiêu chí ấy bằng tay, rồi chỉ ra vì sao không mô hình nào thỏa được mọi tiêu chí cùng lúc. [Thông báo giải Test of Time NeurIPS 2026](https://blog.neurips.cc/2026/12/12/neurips-2026-test-of-time-paper-award/)

## Ba cách đo công bằng

Gọi Y là nhãn thật, chẳng hạn người vay có trả được nợ hay không, Ŷ là quyết định của mô hình, và A là nhóm. Ngang bằng nhân khẩu học, tiêu chí ở T09, đòi tỉ lệ được duyệt P(Ŷ = 1) bằng nhau giữa các nhóm. Cân bằng tỉ lệ lỗi đòi cả tỉ lệ dương tính thật P(Ŷ = 1 | Y = 1) lẫn tỉ lệ dương tính giả P(Ŷ = 1 | Y = 0) bằng nhau giữa các nhóm. Cơ hội bình đẳng nhẹ hơn: chỉ đòi tỉ lệ dương tính thật bằng nhau, tức người thật sự trả được nợ thì được duyệt với cùng tỉ lệ dù thuộc nhóm nào. Hardt và cộng sự chỉ ra cách điều chỉnh bất kỳ mô hình nào cho đạt các tiêu chí này mà không cần huấn luyện lại: chọn ngưỡng riêng cho từng nhóm trên đường ROC của nhóm đó, có thể kèm ngẫu nhiên hóa. Trong ví dụ điểm tín dụng FICO của họ, ngưỡng chung 620 ứng với điểm mà 82% người không vỡ nợ, và một ngưỡng chung như thế làm người da đen không vỡ nợ ít được duyệt hơn hẳn người da trắng hay người gốc Á. [Bài báo Equality of Opportunity in Supervised Learning](https://arxiv.org/abs/1610.02413)

![Tỉ lệ dương tính giả theo tỉ lệ nền p, khi giá trị dự đoán dương bằng 0,6 hoặc 0,7 và tỉ lệ âm tính giả bằng 0,3. Hai nhóm có tỉ lệ nền 39% và 51% buộc phải có tỉ lệ dương tính giả khác nhau, khoảng 0,30 và 0,49.](hinh/t81-cong-bang-nhom.svg)

## Không thể có tất cả

Một tiêu chí khác là ngang bằng giá trị dự đoán: trong số người bị mô hình xếp vào nhóm rủi ro cao, tỉ lệ thật sự rủi ro, gọi là PPV, phải bằng nhau giữa các nhóm. Chouldechova năm 2017 chỉ ra từ bảng nhầm lẫn một đẳng thức: FPR = p/(1 − p) × (1 − PPV)/PPV × (1 − FNR), với p là tỉ lệ nền, FPR là tỉ lệ dương tính giả, FNR là tỉ lệ âm tính giả. Nếu hai nhóm có tỉ lệ nền khác nhau mà PPV bằng nhau, thì FPR và FNR không thể cùng bằng nhau. Trong dữ liệu COMPAS về dự đoán tái phạm, tỉ lệ tái phạm là 51% ở bị cáo da đen và 39% ở bị cáo da trắng, nên một công cụ đạt ngang bằng giá trị dự đoán tất yếu có tỉ lệ lỗi chênh lệch. Vì vậy chọn tiêu chí nào là một quyết định về giá trị, tùy bối cảnh, chứ không phải một bài toán kỹ thuật có đáp án duy nhất. Với mô hình ngôn ngữ đa năng, nơi không có một nhãn Y rõ ràng cho mỗi câu trả lời, đo công bằng thế nào vẫn là câu hỏi mở. [Bài báo của Chouldechova](https://arxiv.org/abs/1703.00056)

```mermaid
%% alt: Các tiêu chí công bằng theo nhóm. Ngang bằng nhân khẩu học so sánh tỉ lệ được duyệt. Cân bằng tỉ lệ lỗi và cơ hội bình đẳng so sánh lỗi theo nhãn thật. Ngang bằng giá trị dự đoán so sánh độ chính xác của dự đoán dương. Khi tỉ lệ nền khác nhau, ngang bằng giá trị dự đoán và cân bằng tỉ lệ lỗi không thể cùng đạt, nên phải chọn theo bối cảnh.
flowchart TD
  M[Mô hình quyết định cho hai nhóm] --> D[Ngang bằng nhân khẩu học:<br>tỉ lệ được duyệt bằng nhau]
  M --> E[Cân bằng tỉ lệ lỗi:<br>dương tính thật và giả bằng nhau]
  M --> P[Ngang bằng giá trị dự đoán:<br>PPV bằng nhau]
  E --> O[Cơ hội bình đẳng:<br>chỉ dương tính thật bằng nhau]
  E ==> X[Tỉ lệ nền khác nhau:<br>không thể cùng đạt với PPV bằng nhau]
  P ==> X
```

### Bài T81-E1 · Tính các tỉ lệ

Nhóm A có 100 người trả được nợ, mô hình duyệt 80, và 100 người không trả được, mô hình duyệt 20. Nhóm B có 50 người trả được nợ, mô hình duyệt 30, và 150 người không trả được, mô hình duyệt 15. Tính tỉ lệ được duyệt, tỉ lệ dương tính thật và tỉ lệ dương tính giả của mỗi nhóm. Mô hình vi phạm tiêu chí nào?

<details>
<summary>Lời giải T81-E1</summary>

Nhóm A: tỉ lệ được duyệt (80 + 20) / 200 = 50%, dương tính thật 80 / 100 = 0,8, dương tính giả 20 / 100 = 0,2. Nhóm B: tỉ lệ được duyệt (30 + 15) / 200 = 22,5%, dương tính thật 30 / 50 = 0,6, dương tính giả 15 / 150 = 0,1. Mô hình vi phạm ngang bằng nhân khẩu học, và vi phạm cả cơ hội bình đẳng: người trả được nợ ở nhóm B chỉ được duyệt 60%, so với 80% ở nhóm A. Nó cũng vi phạm cân bằng tỉ lệ lỗi, vì dương tính giả cũng khác nhau.

</details>

### Bài T81-E2 · Đẳng thức của Chouldechova

Một công cụ có PPV = 0,6 và tỉ lệ âm tính giả FNR = 0,3 ở cả hai nhóm. Tỉ lệ nền là 51% ở nhóm thứ nhất và 39% ở nhóm thứ hai. Dùng đẳng thức FPR = p/(1 − p) × (1 − PPV)/PPV × (1 − FNR) để tính tỉ lệ dương tính giả của mỗi nhóm.

<details>
<summary>Lời giải T81-E2</summary>

(1 − PPV)/PPV = 0,4 / 0,6 ≈ 0,667 và 1 − FNR = 0,7. Nhóm thứ nhất: 0,51 / 0,49 ≈ 1,041, nên FPR ≈ 1,041 × 0,667 × 0,7 ≈ 0,49. Nhóm thứ hai: 0,39 / 0,61 ≈ 0,639, nên FPR ≈ 0,639 × 0,667 × 0,7 ≈ 0,30. Cùng một công cụ, cùng độ chính xác của dự đoán dương, cùng tỉ lệ âm tính giả, nhưng người không tái phạm ở nhóm thứ nhất bị xếp nhầm vào rủi ro cao với tỉ lệ 49%, so với 30% ở nhóm thứ hai. Muốn hai tỉ lệ này bằng nhau thì phải bỏ ngang bằng PPV hoặc để FNR khác nhau.

</details>

### Bài T81-E3 · Cái giá của cơ hội bình đẳng

Ở bài E1, hạ ngưỡng của nhóm B để tỉ lệ dương tính thật lên 0,8 như nhóm A, khiến tỉ lệ dương tính giả của nhóm B tăng từ 0,1 lên 0,2. Nhóm B có thêm bao nhiêu người trả được nợ được duyệt, và thêm bao nhiêu người không trả được cũng được duyệt? Tỉ lệ được duyệt của nhóm B giờ là bao nhiêu? Ai gánh cái giá của sự điều chỉnh này?

<details>
<summary>Lời giải T81-E3</summary>

Người trả được nợ được duyệt thêm 50 × (0,8 − 0,6) = 10 người. Người không trả được cũng được duyệt thêm 150 × (0,2 − 0,1) = 15 người. Nhóm B giờ được duyệt 40 + 30 = 70 trên 200, tức 35%. Người cho vay gánh thêm 15 khoản vay xấu; đó là ý của Hardt và cộng sự khi nói tiêu chí này chuyển cái giá của việc phân loại kém từ nhóm thiệt thòi sang bên ra quyết định, và tạo động lực để bên ấy cải thiện độ chính xác cho nhóm B, chẳng hạn bằng dữ liệu tốt hơn.

</details>
