Một nhóm muốn có tiền thay thiết bị ở cuối quý thứ ba. Mỗi quý nhóm dành 10 triệu đồng. Hai lịch cùng góp 30 triệu nhưng số tiền có mặt lúc mua thiết bị phụ thuộc vào từng ngày góp. Dùng mô hình lãi kép 2% mỗi quý, giữ nguyên suốt bài, tiền lãi nhập gốc, bỏ qua phí và thuế. Đây là giả định để tập dựng lịch dòng tiền. [Chuỗi tiền đều, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Annuity)

## Vẽ trục trước khi dùng công thức

Đặt hôm nay ở mốc 0, cuối ba quý ở mốc 1, 2 và 3. Nếu góp cuối quý, khoản góp đầu sinh lãi hai quý, khoản kế sinh lãi một quý, khoản cuối vừa được góp khi đo. Giá trị tại mốc 3 bằng 10 × 1,02² + 10 × 1,02 + 10 = **30,604 triệu**. Để tự phát hiện lỗi lệch một kỳ, hãy viết số mũ dưới mỗi mũi tên. Số mũ là số khoảng thời gian từ lúc góp đến ngày đo.

Nếu góp đầu quý, tiền vào ở mốc 0, 1 và 2. Từng khoản hưởng thêm đúng một quý. Tổng cuối kỳ là 30,604 × 1,02 = **31,21608 triệu**. Phần tăng 0,61208 triệu là tiền lãi của việc đưa cả ba khoản vào sớm hơn. Điều kiện thực tế là ngay hôm nay phải có sẵn khoản góp đầu tiên.

## Đi ngược từ đích

Nếu cần 31 triệu ở mốc 3 và chọn góp cuối quý, gọi mỗi khoản góp là A. Hệ số tích lũy chung là 1,02² + 1,02 + 1 = 3,0604. Giải A = 31 / 3,0604 được khoảng 10,1294 triệu. Nếu chỉ góp theo bội số 10.000 đồng, làm tròn lên thành 10,13 triệu rồi thế lại được 31,001852 triệu. Khi lãi thay đổi giữa các quý, hãy nhân từng khoản với các hệ số của đúng những kỳ còn lại.

### Bài F18-E1 · Trễ một quý

Theo lịch góp cuối quý, khoản 10 triệu tại mốc 1 bị dời sang mốc 2. Số dư ở mốc 3 giảm bao nhiêu?

<details>
<summary>Lời giải F18-E1</summary>

Hai khoản cùng đến ở mốc 2. Cuối kỳ có 20 × 1,02 + 10 = 30,4 triệu. Phần thiếu 0,204 triệu bằng 10 × (1,02² − 1,02).

</details>

### Bài F18-E2 · Thay lãi suất

Góp cuối quý như ban đầu. Quý thứ hai hưởng 1%, quý thứ ba hưởng 3%. Tổng cuối kỳ là bao nhiêu?

<details>
<summary>Lời giải F18-E2</summary>

Khoản đầu thành 10 × 1,01 × 1,03 = 10,403 triệu. Khoản thứ hai thành 10,3 triệu. Cộng khoản cuối được 30,703 triệu. Lãi quý đầu không đi vào phép tính vì tiền chỉ đến cuối quý đầu.

</details>

### Bài F18-E3 · Đổi ngày đo

Vẫn góp cuối quý, nhưng phải chuyển tiền mua thiết bị ngay trước khi góp lần thứ ba. Có sẵn bao nhiêu?

<details>
<summary>Lời giải F18-E3</summary>

Hai khoản đầu lúc ấy đã thành 10,404 và 10,2 triệu nếu lãi đã được ghi. Chỉ có 20,604 triệu sẵn sàng. Cần ghi thứ tự ghi lãi, chuyển tiền và nhận khoản góp nếu cả ba diễn ra cùng ngày.

</details>
