Chiếc thìa trong cốc nước trông như bị gãy, còn đáy hồ bơi trông nông hơn thực tế. Cả hai đều do khúc xạ: ánh sáng đổi hướng khi đi từ nước ra không khí hoặc ngược lại. Bài này đo góc bằng đèn laser hoặc khe sáng, tính chiết suất của nước, rồi dùng nó để tính độ sâu thật. Không chiếu laser vào mắt hoặc vào mặt gương, và cần người lớn hướng dẫn. [Định luật Snell, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Snell%27s_law)

## Đo chiết suất của nước

Đổ nước vào một hộp nhựa trong, đặt lên giấy có vẽ thước đo góc. Kẻ pháp tuyến, tức đường vuông góc với mặt hộp, tại điểm tia sáng đi vào. Góc tới i và góc khúc xạ r đều đo từ pháp tuyến, không phải từ mặt nước. Với ánh sáng đi từ không khí vào nước, định luật Snell viết là sin i = n × sin r, trong đó n là chiết suất của nước.

Số liệu mẫu, do sách soạn để luyện tính:

| i | r | sin i / sin r | i / r |
| --- | --- | --- | --- |
| 20° | 15° | 1,32 | 1,33 |
| 40° | 29° | 1,33 | 1,38 |
| 60° | 40,5° | 1,33 | 1,48 |

Cột thứ ba gần như không đổi, trung bình 1,33, khớp với giá trị thường dùng cho nước. Cột cuối tăng dần, nên không thể lấy thẳng tỷ số hai góc. Đo vài góc khác nhau giúp ta thấy điều đó. Nếu chỉ đo ở 20°, hai công thức trông đúng như nhau.

## Độ sâu nhìn thấy và góc giới hạn

Nhìn thẳng từ trên xuống, vật dưới nước trông gần mặt nước hơn. Độ sâu nhìn thấy xấp xỉ độ sâu thật chia cho n. Một vật ở sâu 40 cm trông như chỉ sâu 40 / 1,33 ≈ 30 cm. Nhìn xiên thì đáy trông còn nông hơn nữa, nên công thức chia cho n chỉ dùng khi nhìn gần như thẳng đứng.

Khi ánh sáng đi từ nước ra không khí, tia ló lệch xa pháp tuyến hơn. Đến góc tới trong nước khoảng 48,8°, tia ló nằm sát mặt nước, vì sin 48,8° ≈ 1/1,33. Góc lớn hơn nữa thì không có tia ló: toàn bộ ánh sáng phản xạ lại vào nước. Hiện tượng đó gọi là phản xạ toàn phần.

### Bài S25-E1 · Dự đoán rồi đo

Dùng n = 1,33, dự đoán góc khúc xạ khi i = 50°. Một bạn đo được 40° vì đặt thước đo từ mặt nước ở phía không khí. Bạn ấy thật ra đã đo góc nào?

<details>
<summary>Lời giải S25-E1</summary>

sin r = sin 50° / 1,33 ≈ 0,766 / 1,33 ≈ 0,576, nên r ≈ 35,2°. Con số 40° là góc giữa tia tới và mặt nước: 90° − 50° = 40°. Đó không phải góc khúc xạ, cũng không phải góc tới. Trong định luật Snell, mọi góc đều đo từ pháp tuyến.

</details>

### Bài S25-E2 · Hồ bơi trông nông

Đứng trên thành hồ nhìn gần như thẳng xuống, một em nhỏ thấy đáy hồ như sâu 1,2 m. Hồ sâu thật bao nhiêu? Vì sao điều này quan trọng với an toàn?

<details>
<summary>Lời giải S25-E2</summary>

Độ sâu thật ≈ 1,2 × 1,33 ≈ 1,6 m. Hồ sâu hơn cảm giác khoảng 40 cm. Một em cao 1,3 m có thể tưởng đứng được mà thật ra nước ngập đầu. Đừng đoán độ sâu bằng mắt. Hãy đọc số ghi trên thành hồ, và chỉ xuống nước khi có người lớn biết bơi trông chừng.

</details>

### Bài S25-E3 · Công thức chỉ đúng ở góc nhỏ

Từ phép đo ở 20°, một bạn kết luận “góc tới luôn gấp 1,33 lần góc khúc xạ”. Dùng quy tắc ấy cho i = 60° thì được r bằng bao nhiêu? So với số đo trong bảng và nêu bài học về thiết kế thí nghiệm.

<details>
<summary>Lời giải S25-E3</summary>

60 / 1,33 ≈ 45,1°, trong khi số đo là 40,5°. Lệch hơn 4°, quá lớn so với sai số khoảng 1° của thước đo góc. Quy tắc này gần đúng ở góc nhỏ vì khi đó sin tỷ lệ gần đúng với góc. Bài học: muốn phân biệt hai công thức, phải đo ở vùng mà chúng cho kết quả khác nhau, ở đây là góc lớn.

</details>
