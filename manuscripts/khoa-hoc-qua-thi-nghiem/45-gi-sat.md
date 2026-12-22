Vì sao chiếc đinh để ngoài mưa thì gỉ, còn chiếc đinh trong hộp khô thì không? Muốn biết sắt cần gì để gỉ, ta không chỉ thêm từng thứ vào mà phải lần lượt *bớt* từng thứ đi. Bài này dùng bốn ống nghiệm, rồi tính xem sắt nặng thêm bao nhiêu khi gỉ. Số liệu là giả định. [Gỉ sắt, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Rust)

## Bốn ống nghiệm

Bốn chiếc đinh sắt giống nhau, không mạ, đã lau sạch dầu. Để ở cùng một chỗ trong bảy ngày.

| Ống | Nước | Oxy | Muối | Ngày thấy gỉ đầu tiên |
| --- | --- | --- | --- | --- |
| A, nước máy, để hở | có | có | rất ít | 2 |
| B, nước đun sôi để nguội, phủ lớp dầu | có | rất ít | rất ít | không thấy |
| C, không khí khô, có hạt hút ẩm, đậy kín | rất ít | có | không | không thấy |
| D, nước muối, để hở | có | có | có | 1 |

Đun sôi đuổi bớt oxy hòa tan ra khỏi nước; lớp dầu ngăn oxy vào lại. Để nước nguội trong bình đậy kín rồi mới rót, có người lớn giúp.

## Đọc bảng theo từng cặp

So A với B: khác nhau ở oxy. So A với C: khác nhau ở nước. Vậy cần *cả* nước *và* oxy. So A với D: khác nhau ở muối; muối làm nhanh hơn, nhưng không bắt buộc vì ống A vẫn gỉ.

Gỉ sắt xốp và dễ bong, nên không che được phần sắt bên dưới. Nhôm thì tạo một lớp oxit bám chặt, và lớp ấy bảo vệ nó.

### Bài S45-E1 · So sánh nào không hợp lệ?

Một bạn so ống C với ống D và kết luận: “Muối làm sắt gỉ.” Vì sao không kết luận được? Muốn thử riêng muối trong không khí khô thì làm thế nào?

<details>
<summary>Lời giải S45-E1</summary>

C và D khác nhau ở cả nước lẫn muối, nên không biết cái nào gây ra khác biệt. Phải so A với D.

Thêm ống E: đinh, hạt muối khô, hạt hút ẩm, đậy kín. Nếu E không gỉ, muối một mình không đủ. Cẩn thận: muối hút ẩm từ không khí, nên phải sấy khô và đậy thật kín.

</details>

### Bài S45-E2 · “Không thấy” sau bảy ngày

Viết lại kết luận cho ống B một cách chính xác. Nếu đến ngày 20 có vài chấm nâu thì kết luận “cần oxy” có đổ không?

<details>
<summary>Lời giải S45-E2</summary>

“Sau bảy ngày, không nhìn thấy gỉ bằng mắt thường.” Không viết “sắt không bao giờ gỉ trong nước không có oxy”.

Vài chấm nâu ở ngày 20 chưa làm kết luận đổ: lớp dầu không kín tuyệt đối và nước đun sôi vẫn còn chút oxy. Kết quả ấy phù hợp với ý “ít oxy thì gỉ chậm”. Nhưng ta cũng không được dùng lý do ấy để cứu giả thuyết mãi. Hãy đo oxy hòa tan, hoặc làm một ống kín hơn và dự đoán trước rằng nó sẽ gỉ chậm hơn nữa.

</details>

### Bài S45-E3 · Nặng thêm bao nhiêu?

Một nắm bùi nhùi thép 5,00 g để ẩm nhiều ngày, sấy khô rồi cân được 5,60 g. Coi gỉ là Fe₂O₃: 112 g sắt kết hợp với 48 g oxy. Bao nhiêu gam sắt đã gỉ? Bao nhiêu phần trăm? Điều gì làm kết quả sai?

<details>
<summary>Lời giải S45-E3</summary>

Oxy thêm vào: 0,60 g. Sắt đã gỉ: 0,60 × 112 / 48 = 1,40 g, tức 1,40 / 5,00 = 28%.

Gỉ thật còn chứa nước trong cấu trúc, nên một phần của 0,60 g là nước chứ không phải oxy. Gỉ bong ra khi cầm làm khối lượng giảm. Dầu trên bùi nhùi mất đi cũng làm sai. Hai lỗi đầu kéo về hai phía khác nhau: phần nước làm ta tính quá nhiều sắt đã gỉ, phần bong ra làm ta tính quá ít.

</details>
