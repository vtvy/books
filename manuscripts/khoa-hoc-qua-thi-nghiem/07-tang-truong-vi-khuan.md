Trong điều kiện nuôi cấy thuận lợi, một số vi khuẩn như *E. coli* có thể phân chia khoảng 20 phút một lần. Tăng trưởng theo cấp số nhân làm số lượng tăng rất nhanh, nhưng không kéo dài mãi. Bài này tính số tế bào theo thời gian thế hệ, dùng logarit để tìm thời gian và đọc các pha của đường cong tăng trưởng. [Tăng trưởng vi khuẩn, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Bacterial_growth)

## Pha tăng trưởng theo cấp số nhân

Nếu mỗi tế bào chia đôi sau mỗi thời gian thế hệ g, số tế bào sau thời gian t là N = N₀ × 2^(t/g). Bắt đầu với 1.000 tế bào và g = 20 phút, sau 3 giờ có 9 thế hệ: 1.000 × 2⁹ = 512.000 tế bào. Để tìm thời gian đạt một số cho trước, lấy logarit: t = g × log₂(N / N₀). Từ 1.000 lên 1.000.000 cần log₂(1.000) ≈ 9,97 thế hệ, khoảng 199 phút.

## Bốn pha của đường cong

Trong môi trường nuôi cấy kín, đường cong thường có bốn pha. Pha tiềm phát: tế bào thích nghi, gần như chưa tăng. Pha lũy thừa: tăng theo cấp số nhân như công thức. Pha cân bằng: chất dinh dưỡng cạn và chất thải tích tụ, số tế bào gần như không đổi. Pha suy vong: số tế bào sống giảm. Công thức cấp số nhân chỉ dùng được trong pha lũy thừa. Kéo công thức ra ngoài pha ấy cho những con số không có thật.

### Bài S07-E1 · Bao lâu để gấp 1.000 lần

Với g = 30 phút, cần bao lâu để số tế bào tăng 1.000 lần?

<details>
<summary>Lời giải S07-E1</summary>

Khoảng 9,97 thế hệ × 30 phút ≈ 299 phút, gần 5 giờ.

</details>

### Bài S07-E2 · Ước lượng thời gian thế hệ

Mẫu tăng từ 2 × 10⁴ lên 3,2 × 10⁵ tế bào trong 80 phút ở pha lũy thừa. Thời gian thế hệ là bao nhiêu?

<details>
<summary>Lời giải S07-E2</summary>

Tỷ số là 16 = 2⁴, tức 4 thế hệ trong 80 phút. g = 20 phút.

</details>

### Bài S07-E3 · Phép ngoại suy vô lý

Một bạn tính rằng sau 48 giờ với g = 20 phút, một tế bào thành 2¹⁴⁴ tế bào, nặng hơn Trái Đất. Sai ở đâu?

<details>
<summary>Lời giải S07-E3</summary>

Phép tính áp dụng pha lũy thừa cho 48 giờ. Trong môi trường thật, chất dinh dưỡng và không gian giới hạn đưa quần thể vào pha cân bằng sớm hơn nhiều. Công thức đúng trong phạm vi điều kiện của nó, và báo cáo phải ghi phạm vi ấy.

</details>
