Thả một viên bi, nó rơi mỗi lúc một nhanh. Thả một chiếc cốc giấy nướng bánh, nó nhanh lên một chút rồi rơi đều đều. Nó đã đạt *vận tốc giới hạn*: lực cản của không khí vừa bằng trọng lượng. Với một chồng cốc giấy và một chiếc đồng hồ bấm giờ, ta tìm được quy luật của lực cản ngay trong phòng. [Terminal velocity, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Terminal_velocity)

## Ý tưởng

Không khí cản càng mạnh khi vật rơi càng nhanh. Với vật cỡ cái cốc, lực cản tỉ lệ với **bình phương** vận tốc. Khi rơi đều:

trọng lượng = lực cản, nên v² tỉ lệ với khối lượng m, tức **v tỉ lệ với √m**.

Mẹo hay: lồng nhiều cốc vào nhau thì khối lượng tăng, còn hình dạng và bề mặt đón gió gần như giữ nguyên. Ta chỉ đổi đúng một thứ.

## Cách làm

1. Dán một vạch ở độ cao 2 m so với sàn. Thả cốc từ 2,5 m, đáy cốc hướng xuống, để nó có nửa mét “lấy đà”. Nhờ người lớn đứng thả; đừng đứng lên ghế xoay hay bàn yếu.
2. Bấm giờ khi cốc qua vạch, dừng khi chạm sàn. Tắt quạt, đóng cửa.
3. Mỗi chồng thả năm lần, lấy trung bình.

## Số đo (giả định, để luyện tập)

| Số cốc lồng nhau | Thời gian rơi 2 m (s) |
| ---: | ---: |
| 1 | 2,22 |
| 2 | 1,57 |
| 4 | 1,11 |
| 9 | 0,76 |

### Bài S69-E1 · Căn bậc hai hay tỉ lệ thuận?

Tính vận tốc của từng chồng. Bốn cốc có rơi nhanh gấp bốn lần một cốc không? Kiểm tra quy luật v tỉ lệ với √m bằng cách tính v² / số cốc.

<details>
<summary>Lời giải S69-E1</summary>

| Số cốc n | v (m/s) | v² / n |
| ---: | ---: | ---: |
| 1 | 0,90 | 0,81 |
| 2 | 1,27 | 0,81 |
| 4 | 1,80 | 0,81 |
| 9 | 2,63 | 0,77 |

Bốn cốc chỉ nhanh gấp hai, không gấp bốn. Cột cuối gần như không đổi ở ba dòng đầu, đúng với quy luật căn bậc hai. Nếu v tỉ lệ thuận với khối lượng thì v / n phải không đổi, nhưng nó giảm từ 0,90 xuống 0,45 chỉ sau hai dòng. Dòng 9 cốc hơi thấp; bài sau tìm lí do.

</details>

### Bài S69-E2 · Chồng chín cốc làm sai?

Theo quy luật, chín cốc phải rơi 2,70 m/s, nhưng đo được 2,63. Nêu hai nghi phạm. Biết rằng sau khi rơi quãng x từ lúc đứng yên, vận tốc bằng v giới hạn × √(1 − e^(−2gx/v²)). Tính cho 1 cốc và 9 cốc ở x = 0,5 m. Bạn sửa thí nghiệm thế nào?

<details>
<summary>Lời giải S69-E2</summary>

Nghi phạm một: chồng nặng chưa kịp đạt vận tốc giới hạn khi qua vạch. Nghi phạm hai: tay bấm giờ. Lệch 0,1 s trên 0,76 s đã là 13%, lớn hơn nhiều so với chênh lệch đang xét.

Lấy g = 9,8. Với 1 cốc, v² = 0,81: 2gx / v² = 9,8 / 0,81 ≈ 12,1, nên đạt gần 100%. Với 9 cốc, v² = 7,29: 9,8 / 7,29 ≈ 1,34, căn của (1 − 0,26) ≈ 0,86. Lúc qua vạch chồng chín cốc mới đạt 86%.

Vậy nghi phạm một có thật và đủ giải thích hướng lệch. Cách sửa: thả từ cao hơn, ví dụ ở giếng cầu thang có người lớn trông, hoặc quay phim chậm và chỉ đo mét cuối cùng. Quay phim còn chữa luôn nghi phạm hai.

</details>

### Bài S69-E3 · Người nhảy dù và con chuột

(a) Nguồn viết: người nhảy dù nằm sấp có vận tốc giới hạn khoảng 55 m/s, đạt 50% sau 3 giây, 90% sau 8 giây, 99% sau 15 giây. Kiểm bằng v = v giới hạn × tanh(gt / v giới hạn). (b) Thu nhỏ một con vật 10 lần theo cả ba chiều, giữ nguyên hình dạng. Khối lượng và diện tích giảm mấy lần? Vận tốc giới hạn giảm mấy lần? (c) “Vật nặng rơi nhanh hơn vật nhẹ” đúng hay sai?

<details>
<summary>Lời giải S69-E3</summary>

(a) Sau 3 s: tanh(0,535) ≈ 0,49. Sau 8 s: tanh(1,43) ≈ 0,89. Sau 15 s: tanh(2,67) ≈ 0,99. Nguồn khớp với công thức.

(b) Khối lượng giảm 1.000 lần, diện tích giảm 100 lần. v² tỉ lệ với m / diện tích nên giảm 10 lần, và v giảm √10 ≈ 3,2 lần. Con vật nhỏ rơi chậm hơn hẳn, đó là một lí do côn trùng rơi từ bàn xuống mà không sao. Đừng đem con vật nào ra thử.

(c) Tuỳ. Trong chân không thì sai: mọi vật rơi như nhau. Trong không khí, với cùng hình dạng và kích thước thì đúng, như bốn cốc và một cốc. Nhưng với hai viên bi rơi từ mặt bàn, lực cản còn quá nhỏ nên ta gần như không thấy khác biệt.

</details>
