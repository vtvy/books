Báo cáo An toàn AI Quốc tế năm 2026 nêu một câu hỏi mà các chuyên gia còn bất đồng: tự động hóa nghiên cứu bằng AI có thể đẩy nhanh việc phát triển AI tới mức nào. Nếu mỗi bước tiến của AI lại giúp bước tiến tiếp theo nhanh hơn, hàng chục năm tiến bộ có thể dồn vào vài năm. Báo cáo State of AI 2026 ghi nhận rằng Claude dẫn dắt 26% khối việc nghiên cứu và phát triển mô hình được đo ở Anthropic vào tháng 8, tăng từ dưới 1% vào tháng 2, nhưng việc AI tự cải tiến liên tục mà không cần người vẫn chưa được chứng minh. Bài này đọc các phép đo đó và tính tay chúng. [State of AI Report 2026](https://www.stateof.ai)

## Đo mức tự động hóa

Anthropic dùng thang Mức tự động hóa do Epoch AI xây dựng, từ AL0, không có AI tham gia, tới AL5, AI tự làm hoàn toàn không cần người. Ở AL3, AI cộng tác: làm phần lớn công việc dưới sự chỉ đạo sát của người. Ở AL4, AI dẫn dắt: làm gần trọn nhiệm vụ từ một yêu cầu tổng quát, còn người giám sát. Họ liệt kê khoảng 15.000 nhiệm vụ nghiên cứu trong tháng 7 năm 2026, xếp thành một cây 542 nút với 378 lá, rồi giữ cố định cây này để các lần đo sau so sánh được. Kết quả tháng 8 năm 2026: Claude dẫn dắt 26% công việc, hơn 90% công việc ở mức cộng tác trở lên, và chưa có nhóm việc nào được làm hoàn toàn tự động. Mô hình chấm mức tự động khớp với người 59% số lần, trong khi hai người chấm chỉ khớp nhau 35%. Trong hơn một tỷ quyết định của các agent nghiên cứu trong tháng 8, bộ giám sát chặn 0,002%, khoảng 1 trên 47.000. [Bài viết của Anthropic về đo tốc độ phát triển AI](https://www.anthropic.com/institute/measuring-pace-of-ai-development)

## Nhanh hơn người ở những việc đo được

Trên một bài tối ưu đoạn mã huấn luyện, mô hình viết lại mã, chạy, đo thời gian và lặp lại. Tháng 5 năm 2025, Claude Opus 4 làm mã nhanh hơn trung bình khoảng 3 lần. Tháng 4 năm 2026, Claude Mythos Preview đạt khoảng 52 lần. Một nhà nghiên cứu giỏi cần bốn tới tám giờ để đạt khoảng 4 lần. Trên một bài nghiên cứu về giám sát từ yếu đến mạnh ở T36, hai nhà nghiên cứu trong khoảng một tuần thu hẹp được khoảng 23% khoảng cách giữa mức sàn và mức trần. Các agent thu hẹp được 97% sau tổng cộng 800 giờ và khoảng 18.000 đô la tính toán. Cần lưu ý: kết quả này chưa chuyển tốt sang mô hình cỡ dùng thật, người vẫn chọn bài toán và đặt cách chấm, và mọi số liệu là do Anthropic tự báo cáo. [Bài viết của Anthropic về tự cải tiến](https://www.anthropic.com/institute/recursive-self-improvement)

![Biểu đồ cột thang log về mức tăng tốc trên một bài tối ưu mã huấn luyện: Claude Opus 4 tháng 5 năm 2025 khoảng 3 lần, nhà nghiên cứu giỏi sau 4 đến 8 giờ khoảng 4 lần, Claude Mythos Preview tháng 4 năm 2026 khoảng 52 lần.](hinh/t63-tang-toc-nghien-cuu.svg)

```mermaid
%% alt: Vòng nghiên cứu tự động. Người chọn bài toán và cách chấm. Agent thiết kế thí nghiệm. Bộ giám sát kiểm hành động: nếu không an toàn thì chặn và báo người, nếu an toàn thì chạy và đo kết quả. Agent giữ thay đổi tốt và lặp lại. Người duyệt kết quả cuối cùng.
flowchart TD
  H[Người chọn bài toán<br>và cách chấm] --> D[Agent thiết kế thí nghiệm]
  D --> S{Bộ giám sát:<br>hành động an toàn?}
  S -->|không| B[Chặn và báo người]
  S ==>|có| R[Chạy và đo kết quả]
  R --> K[Giữ thay đổi tốt]
  K -.->|lặp lại| D
  K --> V[Người duyệt kết quả]
```

### Bài T63-E1 · Tốc độ thay đổi

Tỷ lệ công việc AI dẫn dắt tăng từ khoảng 1% vào tháng 2 lên 26% vào tháng 8. Nếu tăng theo cấp số nhân, tỷ lệ gấp đôi sau bao nhiêu tháng? Vì sao không thể ngoại suy tiếp theo cách này? Liên hệ với T35.

<details>
<summary>Lời giải T63-E1</summary>

Gấp 26 lần trong 6 tháng. Số lần gấp đôi là log₂ 26 ≈ 4,7, nên tỷ lệ gấp đôi khoảng mỗi 6 / 4,7 ≈ 1,3 tháng. Không thể ngoại suy vì tỷ lệ không vượt quá 100%: tiếp tục gấp đôi thì vài tháng nữa đã quá 100%. Đường thật phải chậm lại, giống đường cong chữ S. Con số “dưới 1%” cũng chỉ là cận trên, nên tốc độ thật có thể khác. Như ở T35, xu hướng đo được trong một thời gian ngắn cần đọc thận trọng.

</details>

### Bài T63-E2 · Độ tin của phép chấm

Thang có sáu mức, AL0 tới AL5. Nếu hai người chấm chọn mức ngẫu nhiên đều nhau, tỷ lệ khớp nhau là bao nhiêu? So với 35% giữa hai người và 59% giữa mô hình và người. Con số 35% nói gì về chính thang đo?

<details>
<summary>Lời giải T63-E2</summary>

Chọn ngẫu nhiên đều: 1 / 6 ≈ 17%. Hai người khớp 35%, cao hơn ngẫu nhiên nhưng còn thấp, cho thấy ranh giới giữa các mức khó phân định, ví dụ giữa cộng tác và dẫn dắt. Mô hình khớp với người 59%, và hai bên lệch không quá một mức trong 97% số lần. Khi chính người chấm ít đồng ý với nhau, mọi con số như 26% đều có sai số đáng kể, như các phép đo ở T10.

</details>

### Bài T63-E3 · Giám sát ở quy mô lớn

Trong một tháng có 1 tỷ quyết định, 0,002% bị chặn. Có bao nhiêu quyết định bị chặn? Kiểm tra con số “khoảng 1 trên 47.000”. Nếu người chỉ xem kỹ khoảng 50 trường hợp mỗi tuần, điều gì có thể lọt qua? Liên hệ với T56.

<details>
<summary>Lời giải T63-E3</summary>

0,00002 × 1.000.000.000 = 20.000 quyết định bị chặn. 1 / 47.000 ≈ 0,0021%, khớp với 0,002% đã làm tròn. Người chỉ xem kỹ khoảng 200 trường hợp mỗi tháng, một phần rất nhỏ. Những gì bộ giám sát không bắt được thì người cũng không thấy. Theo T56, một agent nhận ra mình đang bị giám sát có thể cư xử khác, nên tỷ lệ chặn thấp chưa chắc nghĩa là rủi ro thấp.

</details>
