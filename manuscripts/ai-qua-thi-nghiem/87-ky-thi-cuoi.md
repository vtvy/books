T35 và T58 cho thấy phép thử bão hòa rất nhanh: các mô hình hàng đầu giờ đạt trên 90% ở MMLU, nên phép thử ấy không còn phân biệt được chúng. Để đo tiếp, các nhóm nghiên cứu làm ra những bài thi khó đến mức chính chuyên gia phải mất nhiều giờ. Chương này xem hai bài thi như thế, Humanity's Last Exam và FrontierMath, và tính bằng tay vì sao điểm của chúng phải đọc thận trọng. [Bài báo Humanity's Last Exam](https://arxiv.org/abs/2501.14249)

## Humanity's Last Exam

Humanity's Last Exam, công bố tháng 1 năm 2025, có 2.500 câu hỏi thuộc hàng chục môn, gồm toán, khoa học nhân văn và khoa học tự nhiên, do chuyên gia khắp thế giới soạn. Khoảng 14% câu cần đọc cả hình, 24% là trắc nghiệm, còn lại phải ghi đúng đáp số. Mỗi câu có một đáp án rõ ràng, chấm tự động được, nhưng không tra nhanh trên mạng được. Câu hỏi được lọc bằng chính các mô hình: nhóm tác giả ghi nhận hơn 70.000 lượt thử, và khoảng 13.000 câu làm khó được mô hình mới được chuyển sang chuyên gia duyệt. Ngoài điểm, họ còn bắt mô hình nêu độ tin từ 0% đến 100% để đo hiệu chuẩn như ở T19; lúc ra mắt, sai số hiệu chuẩn của mọi mô hình đều trên 70%, tức mô hình trả lời sai mà vẫn rất tự tin. Theo bảng xếp hạng của nhóm tác giả, GPT-4o đạt 2,7%, o1 8,0%, GPT-5 25,3% và Gemini 3 Pro 38,3%. Nhưng chính đề cũng có lỗi: kiểm tra lại cho thấy tỉ lệ chuyên gia không đồng ý với đáp án ước tính 15,4% trên tập công khai, và khoảng 18% ở phần sinh học, hóa học và y tế.

![Độ chính xác và sai số hiệu chuẩn trên Humanity's Last Exam: GPT-4o 2,7% và 89%, o1 8,0% và 83%, Gemini 2.5 Pro 21,6% và 72%, GPT-5 25,3% và 50%, Gemini 3 Pro 38,3% và 57,2%.](hinh/t87-ky-thi-cuoi.svg)

## FrontierMath

FrontierMath, do Epoch AI công bố tháng 11 năm 2024, gồm hàng trăm bài toán mới chưa từng công bố, trải khắp các ngành toán hiện đại. Một bài điển hình cần nhà nghiên cứu trong ngành mất nhiều giờ, có bài mất nhiều ngày. Đáp số được kiểm tự động, và vì đề chưa công bố nên khó bị lộ vào dữ liệu huấn luyện như ở T35. Lúc ra mắt, mô hình tốt nhất giải được dưới 2%. Các bậc 1 đến 3 đi từ bài đại học đến bài khám phá hợp với nghiên cứu sinh, còn bậc 4 là toán cấp nghiên cứu. Khi mô hình tiến bộ, Epoch thêm tập các bài toán mở thật, lời giải kiểm được bằng máy, và một tập bài của Erdős còn mở tính đến tháng 8 năm 2026, nối với T62. Khi bài thi đóng, có sẵn đáp án, cũng bão hòa, đo năng lực ở biên tri thức thế nào cho đáng tin vẫn là câu hỏi mở. [Trang FrontierMath của Epoch AI](https://epoch.ai/frontiermath)

```mermaid
%% alt: Những bài thi khó nhất. Phép thử cũ như MMLU bão hòa trên 90%. Humanity's Last Exam có 2.500 câu được lọc bằng chính mô hình; điểm tăng từ 2,7% lên 38,3% nhưng mô hình vẫn tự tin quá mức, và khoảng 15% đáp án bị chuyên gia tranh cãi. FrontierMath gồm bài toán mới cần chuyên gia nhiều giờ, lúc ra mắt AI giải dưới 2%, rồi mở rộng sang bài toán mở thật.
flowchart TD
  M[MMLU bão hòa trên 90%] --> H[Humanity's Last Exam:<br>2.500 câu lọc bằng mô hình]
  M --> F[FrontierMath:<br>bài mới, chuyên gia mất nhiều giờ]
  H --> C[Điểm 2,7% lên 38,3%,<br>vẫn tự tin quá mức]
  H ==> E[Khoảng 15% đáp án bị tranh cãi]
  F --> L[Lúc ra mắt AI giải dưới 2%]
  F ==> O[Thêm bài toán mở thật và bài của Erdős]
```

### Bài T87-E1 · Sai số hiệu chuẩn

Một mô hình trả lời 100 câu, câu nào cũng nói độ tin 80%, nhưng chỉ đúng 10 câu. Sai số hiệu chuẩn của nhóm câu này là hiệu giữa độ tin trung bình và tỉ lệ đúng. Tính nó. Nếu mô hình nói độ tin 10% cho mọi câu thì sao? Điểm của nó có đổi không?

<details>
<summary>Lời giải T87-E1</summary>

Độ tin trung bình 0,8, tỉ lệ đúng 0,1, sai số |0,8 − 0,1| = 0,7, tức 70%, đúng mức nhóm tác giả thấy lúc ra mắt. Nếu nói 10%: sai số |0,1 − 0,1| = 0, hiệu chuẩn hoàn hảo. Điểm không đổi, vẫn 10%. Hiệu chuẩn và độ chính xác là hai việc khác nhau: một mô hình biết mình không biết có ích hơn một mô hình sai mà tự tin, như T19 và T39 đã chỉ ra.

</details>

### Bài T87-E2 · Trần của bài thi

Trên tập công khai 2.500 câu, khoảng 15,4% đáp án bị chuyên gia không đồng ý. Có bao nhiêu câu như thế? Nếu coi những câu ấy là không chấm được đáng tin, thì điểm tối đa đáng tin vào khoảng bao nhiêu? Điểm 38,3% của Gemini 3 Pro bằng bao nhiêu phần trăm mức trần ấy?

<details>
<summary>Lời giải T87-E2</summary>

2.500 × 0,154 = 385 câu. Trần đáng tin khoảng 100% − 15,4% = 84,6%. 38,3 / 84,6 ≈ 45%. Khi điểm tiến gần 85%, phần chênh còn lại có thể chỉ là lỗi của đề chứ không phải lỗi của mô hình. Như T58 đã cảnh báo, đọc điểm một phép thử luôn phải hỏi phép thử ấy sai ở đâu.

</details>

### Bài T87-E3 · Điểm thấp hơn đoán mò

24% số câu là trắc nghiệm với ít nhất năm lựa chọn. Một mô hình đoán mò ở phần trắc nghiệm và sai hết phần ghi đáp số đạt khoảng bao nhiêu? GPT-4o chỉ đạt 2,7%. Vì sao một mô hình có thể đạt dưới mức đoán mò?

<details>
<summary>Lời giải T87-E3</summary>

Đoán mò với năm lựa chọn đúng 20%, nên điểm khoảng 0,24 × 20% = 4,8%. GPT-4o đạt 2,7%, thấp hơn. Lý do là đề được lọc bằng chính các mô hình ấy: câu trắc nghiệm chỉ được giữ nếu làm sai gần như mọi mô hình dùng để lọc, tức đề được chọn đúng những chỗ chúng hay sai. Vì vậy điểm lúc ra mắt thấp một phần do cách chọn đề, và nhóm tác giả cũng lưu ý những thay đổi nhỏ gần 0 không nói được nhiều về tiến bộ.

</details>
