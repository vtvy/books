“Năm ngoái vừa có lũ trăm năm, vậy phải gần trăm năm nữa mới có trận tiếp theo.” Câu này nghe hợp lý nhưng sai. “Lũ trăm năm” là mức lũ có xác suất 1% bị đạt tới hoặc vượt qua trong *mỗi* năm, không phải lịch hẹn. Bài này tính xác suất gặp lũ trong nhiều năm và xem người ta ước lượng chu kỳ ấy từ số liệu ra sao. [Lũ trăm năm, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/100-year_flood)

## Xác suất trong nhiều năm

Nếu mỗi năm có xác suất 1% gặp mức lũ ấy thì xác suất *không* gặp trong một năm là 0,99. Giả sử các năm độc lập với nhau, xác suất không gặp trong n năm là 0,99 nhân với chính nó n lần. Vậy:

xác suất gặp ít nhất một lần = 1 − 0,99ⁿ

Trong 30 năm: 1 − 0,99³⁰ ≈ 26%. Trong 100 năm: khoảng 63%, không phải 100%. Một ngôi nhà nằm trong vùng ngập của lũ trăm năm, được dùng trong 30 năm, có hơn một phần tư khả năng gặp lũ ít nhất một lần.

Tính trên nhiều con sông thì khác. Nếu một nước có 200 con sông độc lập, trung bình mỗi năm có 2 con sông gặp lũ trăm năm. Báo chí đưa tin “lũ trăm năm” gần như năm nào cũng có, mà không ai nói sai.

## Ước lượng từ số liệu ngắn

Ít nơi có một trăm năm số liệu. Người ta lấy mực nước cao nhất của mỗi năm, xếp từ cao xuống thấp, rồi dùng công thức gần đúng:

T = (n + 1) / m

n là số năm có số liệu, m là thứ hạng. Với 19 năm số liệu giả định, trận cao nhất (m = 1) có T = 20 năm, trận thứ hai có T = 10 năm. Muốn nói về lũ trăm năm từ 19 năm số liệu, phải kéo dài đường biểu diễn ra ngoài vùng đã đo, và sai số tăng nhanh. Khí hậu và lòng sông thay đổi cũng làm số liệu cũ kém đại diện cho tương lai.

### Bài G31-E1 · Lũ hai mươi năm

Một cây cầu tạm chịu được mức lũ nhỏ hơn lũ hai mươi năm (xác suất 5% mỗi năm) và sẽ dùng trong 10 năm. Tính xác suất mức lũ ấy bị đạt tới hoặc vượt qua ít nhất một lần. Vì sao không thể lấy 5% × 10 = 50%?

<details>
<summary>Lời giải G31-E1</summary>

1 − 0,95¹⁰ ≈ 1 − 0,599 = 0,401, tức khoảng 40%. Phép nhân 5% × 10 cho số trận lũ trung bình trong 10 năm, là 0,5 trận. Nó đếm hai lần những trường hợp có hai trận trở lên. Thử với 30 năm thì thấy ngay chỗ sai: 5% × 30 = 150%, không thể là xác suất.

</details>

### Bài G31-E2 · Sau một năm lũ lớn

Thị trấn vừa gặp lũ trăm năm. Một người bán đất nói: “Yên tâm, trận sau còn lâu lắm.” Xác suất gặp mức lũ ấy vào năm sau là bao nhiêu? Trận lũ vừa rồi có thể khiến con số 1% phải đổi không?

<details>
<summary>Lời giải G31-E2</summary>

Nếu các năm độc lập và ước lượng đúng, xác suất vẫn là 1%. Con sông không nhớ năm ngoái đã có lũ, giống như ở S29, nhóm máu của người con đầu không làm đổi xác suất của người con sau.

Nhưng trận lũ là số liệu mới. Nếu trong 19 năm đã có hai trận “trăm năm”, có thể mức được gọi là trăm năm thật ra đã đặt quá thấp, hoặc điều kiện của lưu vực đã đổi, chẳng hạn do mất rừng. Khi đó phải tính lại, và xác suất thật có thể cao hơn 1%. Trong cả hai trường hợp, câu “còn lâu lắm” đều không có căn cứ.

</details>

### Bài G31-E3 · Viết lại bảng cảnh báo

Một tấm bảng bên sông ghi: “Mực lũ 100 năm: 6,2 m.” Người dân hiểu là trăm năm mới có một lần. Viết lại để người mua nhà hiểu đúng, có dùng con số cho 30 năm.

<details>
<summary>Lời giải G31-E3</summary>

Một cách viết: “Mỗi năm, nước có 1% khả năng lên tới 6,2 m hoặc cao hơn. Trong 30 năm, khả năng xảy ra ít nhất một lần là khoảng 26%, tức khoảng 1 phần 4. Có thể xảy ra hai năm liền. Ước tính từ số liệu 19 năm, nên mức thật có thể khác.” Bảng mới bỏ chữ “trăm năm”, đổi xác suất sang khoảng thời gian người ta thường ở một ngôi nhà, và nói rõ độ dài số liệu. Vạch 6,2 m trên cột cần được giữ, vì con số chỉ có ích khi người đọc hình dung được nó cao đến đâu.

</details>
