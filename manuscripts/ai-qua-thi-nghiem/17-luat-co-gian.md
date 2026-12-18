Bước đầu tạo ra một mô hình như GPT hay Claude là tiền huấn luyện: cho mô hình đoán token tiếp theo, như mô hình bigram ở T06, nhưng trên hàng nghìn tỷ token văn bản. Kết quả là một mô hình nền, biết viết tiếp văn bản nhưng chưa biết làm trợ lý. Bài này ước lượng lượng tính toán cần cho tiền huấn luyện và đọc luật co giãn, quy luật cho biết loss giảm thế nào khi tăng tính toán. [Luật co giãn, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Neural_scaling_law)

## Đếm phép tính

Mỗi token huấn luyện cần một lượt xuôi và một lượt ngược qua mô hình. Kaplan và cộng sự năm 2020 ước lượng tổng cộng khoảng 6 phép tính dấu phẩy động (FLOP) cho mỗi tham số trên mỗi token. Với N tham số và D token, lượng tính toán là C ≈ 6ND. [Bài báo của Kaplan và cộng sự](https://arxiv.org/abs/2001.08361)

Năm 2022, nhóm của Hoffmann huấn luyện hơn 400 mô hình và kết luận rằng với một ngân sách tính toán cố định, số tham số và số token nên tăng cùng nhịp. Mô hình Chinchilla của họ có 70 tỷ tham số, học trên 1,4 nghìn tỷ token, tức khoảng 20 token cho mỗi tham số. Lượng tính toán là 6 × 70 × 10⁹ × 1,4 × 10¹² ≈ 5,9 × 10²³ FLOP. Với cùng ngân sách như mô hình Gopher 280 tỷ tham số, Chinchilla vượt Gopher trên nhiều bài kiểm tra. Mô hình lớn hơn không tự động tốt hơn nếu học quá ít dữ liệu. [Bài báo của Hoffmann và cộng sự](https://arxiv.org/abs/2203.15556)

## Luật lũy thừa và lợi ích giảm dần

Các nghiên cứu trên thấy loss giảm theo hàm lũy thừa của lượng tính toán, trên một dải rộng nhiều bậc độ lớn. Trên trục log, đường gần như thẳng. Hình dưới là đường minh họa với dạng L(C) = 1,7 + 2 × (C / 10¹⁸)^(−0,15), không phải số đo của mô hình nào. Phần 1,7 là mức sàn không giảm được, vì văn bản vốn có phần không đoán trước được. Phần còn lại là “loss thừa”. Mỗi lần tăng tính toán 10 lần, loss thừa nhân với 10^(−0,15) ≈ 0,708, tức giảm khoảng 29%.

![Đường cong minh họa loss theo lượng tính toán trên thang log, từ 10¹⁸ đến 10²⁴ FLOP. Loss giảm từ 3,70 xuống 2,41 rồi 1,95, tiến dần về mức sàn 1,7 vẽ bằng nét đứt.](hinh/t17-luat-co-gian.svg)

Luật co giãn giúp các phòng thí nghiệm dự đoán kết quả của một lần huấn luyện lớn từ nhiều lần huấn luyện nhỏ. Nhưng loss thấp hơn không tự biến thành một kỹ năng cụ thể, và luật chỉ đúng trong dải đã đo. Gần đây, nhiều tiến bộ còn đến từ những bước sau tiền huấn luyện, như ở T18, và từ việc cho mô hình dùng thêm tính toán khi trả lời.

### Bài T17-E1 · Huấn luyện một mô hình 7 tỷ tham số

Một mô hình 7 tỷ tham số học 140 tỷ token, theo tỷ lệ 20 token mỗi tham số. Tính lượng tính toán. Nếu một bộ tăng tốc thực hiện thực tế 4 × 10¹⁴ FLOP mỗi giây, một bộ mất bao lâu? 1.000 bộ chạy song song hoàn hảo thì sao?

<details>
<summary>Lời giải T17-E1</summary>

C ≈ 6 × 7 × 10⁹ × 1,4 × 10¹¹ ≈ 5,9 × 10²¹ FLOP. Một bộ: 5,88 × 10²¹ / (4 × 10¹⁴) ≈ 1,47 × 10⁷ giây, khoảng 170 ngày. 1.000 bộ: khoảng 4,1 giờ. Thực tế còn tốn thời gian truyền dữ liệu giữa các bộ và thường phải huấn luyện nhiều lần thử, nên tổng chi phí lớn hơn nhiều.

</details>

### Bài T17-E2 · Giảm một nửa loss thừa

Theo đường minh họa, mỗi lần tăng 10 lần tính toán thì loss thừa nhân với 0,708. Cần tăng tính toán bao nhiêu lần để loss thừa còn một nửa?

<details>
<summary>Lời giải T17-E2</summary>

Cần 0,708ᵏ = 0,5, tức k = log 0,5 / log 0,708 ≈ 2,0. Vậy cần 10² = 100 lần tính toán. Đó là ý của “lợi ích giảm dần”: mỗi bước tiến cùng cỡ đòi hỏi chi phí nhân lên.

</details>

### Bài T17-E3 · “Lớn hơn là tốt hơn”

Một bài viết nói: “Mô hình 280 tỷ tham số chắc chắn giỏi hơn mô hình 70 tỷ tham số.” Dùng kết quả của Chinchilla để sửa câu.

<details>
<summary>Lời giải T17-E3</summary>

“Với cùng ngân sách tính toán, mô hình 70 tỷ tham số học trên lượng dữ liệu gấp khoảng bốn lần đã vượt mô hình 280 tỷ tham số trên nhiều bài kiểm tra.” Kích thước chỉ là một yếu tố. Lượng và chất lượng dữ liệu, cách huấn luyện sau đó và cách đo đều quan trọng. Muốn so hai mô hình, phải so trên cùng bài kiểm tra, như ở T04 và T10.

</details>
