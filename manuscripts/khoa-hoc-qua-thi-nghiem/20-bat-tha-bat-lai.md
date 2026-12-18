Không ai đếm được từng con ốc sên trong một khu vườn. Nhà sinh thái học ước lượng số cá thể bằng cách bắt một nhóm, đánh dấu, thả ra, rồi bắt lại lần nữa. Tỷ lệ con có dấu trong lần bắt thứ hai cho biết cả quần thể lớn cỡ nào. Bài này thử phương pháp trên một hũ đậu, nơi biết được đáp số thật, rồi áp dụng cho ốc sên. [Bắt và bắt lại, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Mark_and_recapture)

## Tỷ lệ trong mẫu bằng tỷ lệ trong quần thể

Lần đầu bắt và đánh dấu n con rồi thả. Lần sau bắt K con, trong đó có k con mang dấu. Nếu các con có dấu đã trộn đều, tỷ lệ k / K trong mẫu gần bằng tỷ lệ n / N trong cả quần thể. Từ đó có ước lượng Lincoln–Petersen: N ≈ n × K / k.

Khi k nhỏ, công thức này hay cho kết quả quá lớn. Ước lượng Chapman, N ≈ (n + 1)(K + 1) / (k + 1) − 1, ít lệch hơn với mẫu nhỏ. Kết quả lấy phần nguyên, không làm tròn lên. Cả hai công thức dựa trên cùng giả định. Quần thể khép kín, không có con sinh ra, chết, đến hay đi giữa hai lần bắt. Dấu không mất. Con có dấu và con không dấu có cùng khả năng bị bắt.

## Hũ đậu và vườn ốc

Một hũ có đậu trắng. Bốc ra 50 hạt, tô dấu bằng bút, bỏ lại và lắc kỹ. Bốc lần hai 60 hạt, thấy 10 hạt có dấu. Ước lượng Lincoln–Petersen là 50 × 60 / 10 = 300 hạt. Đổ hũ ra đếm sẽ biết phép ước lượng lệch bao nhiêu. Làm lại vài lần sẽ thấy k đổi từ lần này sang lần khác. Với cùng n và K, k = 8 cho 375 hạt, k = 12 cho 250 hạt.

Trong vườn, một nhóm bắt 60 con ốc sên sau cơn mưa tối, chấm sơn móng tay lên vỏ rồi thả tại chỗ. Hai đêm sau, nhóm bắt 45 con, có 9 con mang dấu. Lincoln–Petersen cho 60 × 45 / 9 = 300 con. Chapman cho 61 × 46 / 10 − 1 = 279,6, tức khoảng 279 con. Nhóm nên báo kết quả là “khoảng 280–300 con” kèm giả định, không báo một con số chính xác đến đơn vị.

### Bài S20-E1 · Hũ đậu thật

Đổ hũ ra đếm được 312 hạt. Với lần bốc cho k = 10, ước lượng Lincoln–Petersen và Chapman lệch bao nhiêu phần trăm so với số thật?

<details>
<summary>Lời giải S20-E1</summary>

Lincoln–Petersen cho 300 hạt, lệch (300 − 312) / 312 ≈ −3,8%. Chapman cho (51 × 61) / 11 − 1 ≈ 281,8, lấy phần nguyên là 281 hạt, lệch khoảng −9,9%. Một lần bốc không đủ để nói công thức nào tốt hơn. Cần lặp nhiều lần và so trung bình của từng cách.

</details>

### Bài S20-E2 · Mưa làm trôi sơn

Giữa hai lần bắt có mưa to, một phần dấu sơn bị trôi. Lần bắt hai chỉ thấy 6 con có dấu thay vì 9. Ước lượng thay đổi thế nào và lệch theo hướng nào so với thực tế?

<details>
<summary>Lời giải S20-E2</summary>

N ≈ 60 × 45 / 6 = 450 con, lớn hơn 300 con. Mất dấu làm k nhỏ đi, nên ước lượng lớn hơn thực tế. Có thể thử độ bền của dấu trên vài con nuôi riêng, hoặc đánh dấu bằng hai cách khác nhau để kiểm số dấu bị mất.

</details>

### Bài S20-E3 · Mẫu quá nhỏ

Một nhóm khác đánh dấu 20 con, lần sau bắt 15 con. Tính ước lượng Lincoln–Petersen khi k = 2 và khi k = 3. Kết luận gì về cỡ mẫu?

<details>
<summary>Lời giải S20-E3</summary>

k = 2 cho 20 × 15 / 2 = 150 con. k = 3 cho 20 × 15 / 3 = 100 con. Chỉ một con ốc khác nhau mà ước lượng đổi 50%. Khi k chỉ vài con, kết quả gần như không dùng được. Cần đánh dấu nhiều hơn hoặc bắt lần hai nhiều hơn, để k lên khoảng vài chục.

</details>
