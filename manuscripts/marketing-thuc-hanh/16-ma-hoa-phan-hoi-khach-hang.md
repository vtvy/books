**Đầu ra.** Viết quy tắc gắn nhãn, đếm phản hồi nhiều chủ đề và kiểm hai người có đang đọc dữ liệu giống nhau không. Tình huống giả định phản hồi cho việc đặt chỗ ở thư viện Mộc.

## M16.01 · Xác định đơn vị đếm trước khi gắn nhãn

Đợt có 50 phản hồi tự nguyện, 12 phản ánh vấn đề. Trong 12 này, 8 nhắc thời gian chờ, 5 nhắc lỗi màn hình, 3 nhắc cả hai. Vậy có 8 + 5 − 3 = 10 phản hồi nhắc ít nhất một trong hai chủ đề, còn 2 nói về việc khác. Tổng số nhãn có thể cao hơn số người vì một người có nhiều vấn đề. Ghi mẫu số là người đã gửi phản hồi, người phản ánh vấn đề, hoặc số lượt đặt đã mời tùy câu hỏi. Không lấy 8/50 làm tần suất trên mọi lượt đặt nếu nhóm trả lời tự chọn.

Định nghĩa nhãn gồm điều kiện vào, điều kiện loại, ví dụ khó và cách xử lý thiếu dữ kiện. Ví dụ “tôi chờ nhưng cuối cùng vẫn vào được” được gắn thời gian chờ; “lịch mở vào thứ Hai” không tự suy ra có chờ. Thử mã hóa một nhóm nhỏ độc lập rồi sửa quy tắc, giữ mẫu khác để kiểm lại. [Pew Research Center về xây dựng quy tắc mã hóa phản hồi mở](https://www.pewresearch.org/global/2024/03/13/appendix-a-coding-methodology-democracy/)

## M16.02 · Tách mức đồng ý khỏi phần dễ đồng ý

Hai người mã hóa 40 phản hồi độc lập về nhãn “thời gian chờ”. Mẫu này dành riêng để kiểm quy tắc.

|  | B gắn nhãn | B không gắn | Tổng A |
|---|---:|---:|---:|
| A gắn nhãn | 9 | 3 | 12 |
| A không gắn | 6 | 22 | 28 |
| Tổng B | 15 | 25 | 40 |

Tỷ lệ đồng ý quan sát là (9 + 22)/40 = 77,5%. Với hai suất gắn và không gắn theo cột dòng, mức đồng ý kỳ vọng theo mô hình biên của Cohen là `(12×15 + 28×25)/40² = 55%`. Khi đó `κ = (0,775 − 0,55)/(1 − 0,55) = 0,50`. Dùng con số để biết có cần rà, rồi đọc 9 trường hợp bất đồng. Tỷ lệ đơn giản và kappa có thể đổi mạnh với nhãn hiếm hoặc lệch biên. Nên giữ bảng và ví dụ, thay vì chỉ ghi một điểm. [Pew Research Center, ví dụ dùng Cohen’s kappa để kiểm mã hóa](https://www.pewresearch.org/religion/2018/11/20/where-americans-find-meaning-methodology/)

## M16.03 · Chọn việc tiếp theo từ bằng chứng

Nếu chờ chủ yếu xảy ra lúc mở buổi, đối chiếu giờ trên nguồn nghiệp vụ và quan sát tại chỗ. Tách phản hồi nói chậm xác nhận qua email khỏi chậm tại quầy. Chọn một thay đổi nhỏ, đặt cách đo và ghi điều kiện có thể làm kết quả khác. Giữ phản hồi gốc có phân quyền; báo cáo tổng hợp tránh đưa nội dung khiến người đọc nhận ra người gửi.

### Bài M16-E1 · Đếm ba nhóm

Từ 8 nhắc chờ, 5 nhắc màn hình và 3 nhắc cả hai, tính số chỉ nhắc chờ, chỉ nhắc màn hình và nhắc ít nhất một.

<details>
<summary>Lời giải M16-E1</summary>

Chỉ chờ 8 − 3 = 5. Chỉ màn hình 5 − 3 = 2. Ít nhất một là 5 + 2 + 3 = 10. Nếu báo tỷ lệ trong 12 phản ánh vấn đề, ghi 10/12 ≈ 83,3% với đúng mẫu số đó.

</details>

### Bài M16-E2 · Kiểm lại số bất đồng

Trong bảng 40, có bao nhiêu phản hồi A và B gắn khác nhau? Nên xem nhóm nào trước?

<details>
<summary>Lời giải M16-E2</summary>

Có 3 + 6 = 9, tức 22,5%. Rà cả hai ô bất đồng, đặc biệt mẫu dễ lẫn “chờ email” và “chờ tại chỗ”, rồi làm rõ định nghĩa. Sau khi sửa, thử trên nhóm mới và giữ kết quả trước, sau.

</details>

### Bài M16-E3 · Mẫu nhỏ có một phản ánh nghiêm trọng

Một phản hồi có dấu hiệu ảnh hưởng lớn nhưng nhãn đó xuất hiện ít. Viết cách ưu tiên.

<details>
<summary>Lời giải M16-E3</summary>

Dùng tần suất để hiểu độ phổ biến trong mẫu và một luồng riêng để xác minh mức tác động của báo cáo nghiêm trọng. Ghi người phụ trách và chứng cứ cần kiểm. Khi báo tổng, nêu đây là một phản hồi cần rà thay vì suy rộng từ một trường hợp, đồng thời không bỏ qua chỉ vì ít gặp.

</details>
