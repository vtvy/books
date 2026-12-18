T29 xét mô hình khuếch tán sinh ảnh. AI Index 2026 ghi nhận rằng mô hình sinh video bắt đầu nắm được cách vật thể chuyển động, và đưa video gần hơn tới ý tưởng mô hình thế giới: hệ thống dự đoán cảnh vật sẽ thay đổi thế nào theo thời gian. Báo cáo cũng nêu các mô hình nền tảng thế giới, như Cosmos của Nvidia, là một cách giải bài toán thiếu dữ liệu robot ở T48, bằng cách sinh dữ liệu vật lý tổng hợp. Bài này đọc một thí nghiệm năm 2025 và tính tay các con số của nó. [AI Index 2026, Stanford HAI](https://hai.stanford.edu/ai-index/2026-ai-index-report)

## Mô hình video làm việc nó không được dạy

Wiedemer và cộng sự năm 2025, từ Google DeepMind, thử Veo 3 trên 18.384 video sinh ra, qua 62 nhiệm vụ định tính và 7 nhiệm vụ định lượng. Họ chỉ viết lời nhắc và đưa ảnh đầu vào, không huấn luyện thêm. Veo 3 tìm được cạnh của vật, phân vùng vật thể, mô phỏng vật nổi, và giải mê cung. Với mê cung 5 × 5, Veo 3 đạt pass@10 là 78%, so với 14% của Veo 2. Với tìm cạnh, Veo 3 đạt 0,77, còn mô hình chuyên dụng tốt nhất đạt 0,90. Với phân vùng, Veo 3 đạt mIoU 0,74, ngang Nano Banana ở 0,73. Mô hình chuyên dụng vẫn tốt hơn, nhưng bước tiến từ Veo 2 lên Veo 3 rất rõ. [Bài báo Video models are zero-shot learners and reasoners](https://arxiv.org/abs/2509.20328)

![Biểu đồ cột cho ba nhiệm vụ. Mê cung 5 × 5: Veo 3 0,78, Veo 2 0,14. Tìm cạnh: Veo 3 0,77, mô hình chuyên dụng 0,90. Phân vùng: Veo 3 0,74, Nano Banana 0,73.](hinh/t60-mo-hinh-video.svg)

## Chuỗi khung hình

Các tác giả gọi cách Veo 3 giải mê cung là chuỗi khung hình, tương tự chuỗi suy nghĩ ở T27: thay vì viết từng bước bằng chữ, mô hình vẽ từng khung hình, mỗi khung đi thêm một bước. Điều này cũng mang theo giới hạn của chuỗi suy nghĩ. Như ở T49, không có gì bảo đảm mỗi bước hợp lệ: một khung hình có thể cho nhân vật đi xuyên tường. Muốn dùng kết quả cho việc quan trọng, như dữ liệu huấn luyện robot, vẫn cần một bộ kiểm.

```mermaid
%% alt: Chuỗi khung hình khi mô hình video giải mê cung, kèm một bộ kiểm như bài đề xuất. Ảnh mê cung và lời nhắc đi vào mô hình. Mô hình sinh từng khung hình, mỗi khung đi thêm một bước. Một bộ kiểm xem mỗi bước có hợp lệ không. Nếu tới đích hợp lệ thì xong, nếu đi xuyên tường thì thử lại.
flowchart TD
  I[Ảnh mê cung và lời nhắc] --> V[Mô hình video]
  V --> F[Sinh từng khung hình:<br>mỗi khung đi thêm một bước]
  F --> C{Bộ kiểm:<br>mọi bước hợp lệ?}
  C ==>|hợp lệ, tới đích| D([Xong])
  C -.->|sai: thử lại| V
```

### Bài T60-E1 · Từ pass@10 về pass@1

Giả sử 10 lần thử độc lập. Từ pass@10 = 78% của Veo 3 và 14% của Veo 2, tính xác suất đúng mỗi lần p bằng 1 − (1 − p)¹⁰. Veo 3 tốt hơn Veo 2 bao nhiêu lần ở pass@1?

<details>
<summary>Lời giải T60-E1</summary>

Veo 3: (1 − p)¹⁰ = 0,22, p = 1 − 0,22^0,1 ≈ 0,14. Veo 2: (1 − p)¹⁰ = 0,86, p = 1 − 0,86^0,1 ≈ 0,015. Ở pass@1, Veo 3 tốt hơn khoảng 0,14 / 0,015 ≈ 9 lần, trong khi ở pass@10 chỉ là 78 / 14 ≈ 5,6 lần. Như ở T27 và T52, pass@1 và pass@k trả lời hai câu hỏi khác nhau.

</details>

### Bài T60-E2 · Quy mô thí nghiệm

18.384 video được chia cho 62 + 7 nhiệm vụ. Trung bình mỗi nhiệm vụ có bao nhiêu video? Với một nhiệm vụ có khoảng 260 video và tỷ lệ thành công 50%, khoảng tin cậy 95% của tỷ lệ rộng khoảng bao nhiêu?

<details>
<summary>Lời giải T60-E2</summary>

18.384 / 69 ≈ 266 video mỗi nhiệm vụ. Độ lệch chuẩn của tỷ lệ: √(0,5 × 0,5 / 260) ≈ 0,031. Khoảng tin cậy 95% khoảng ±1,96 × 0,031 ≈ ±6 điểm phần trăm, như cách tính ở T10. Vì vậy khác biệt vài điểm giữa hai mô hình trên một nhiệm vụ chưa đủ để kết luận.

</details>

### Bài T60-E3 · Mô hình thế giới cho robot

Một nhóm muốn dùng video do mô hình sinh ra làm dữ liệu huấn luyện robot. Nêu một lợi ích và hai rủi ro. Liên hệ với T40 và T48.

<details>
<summary>Lời giải T60-E3</summary>

Lợi ích: dữ liệu robot thật đắt và chậm, như ở T48, còn video sinh ra rẻ và nhiều. Rủi ro thứ nhất: video có thể vi phạm vật lý, như đi xuyên tường, và robot học theo sẽ làm sai trong thế giới thật. Rủi ro thứ hai: như sụp đổ mô hình ở T40, học quá nhiều từ dữ liệu do mô hình sinh có thể làm mất các tình huống hiếm. Cách giảm rủi ro là kiểm dữ liệu bằng mô phỏng vật lý hoặc trộn với dữ liệu thật.

</details>
