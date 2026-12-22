T18, T27 và T51 dùng học tăng cường để huấn luyện mô hình ngôn ngữ, nhưng sách chưa đi qua nền móng của nó: giá trị của một trạng thái, phương trình Bellman, học Q từ kinh nghiệm, và cách AlphaZero kết hợp mạng nơ-ron với tìm kiếm cây. Năm 2017, AlphaZero, bắt đầu từ nước đi ngẫu nhiên và chỉ biết luật chơi, trong vòng 24 giờ đạt trình siêu nhân ở cờ vua, cờ tướng Nhật và cờ vây. Chương này tính những ý ấy bằng tay. [Bài báo AlphaZero](https://arxiv.org/abs/1712.01815)

## Giá trị và phương trình Bellman

Một tác tử ở trạng thái s chọn hành động a, nhận phần thưởng r, rồi sang trạng thái s′. Giá trị V(s) là tổng phần thưởng về sau, mỗi bước xa hơn nhân thêm hệ số chiết khấu γ, chẳng hạn 0,9. Phương trình Bellman nói giá trị tối ưu thỏa V(s) = max theo a của [r(s, a) + γ × V(s′)]: giá trị bây giờ bằng phần thưởng ngay cộng giá trị chiết khấu của nơi đến tiếp. Trên một hành lang năm ô với đích ở bên phải ô 5, bước vào đích được 1, mọi bước khác được 0, ta có V(ô 5) = 1, V(ô 4) = 0,9, V(ô 3) = 0,81, cứ thế lùi dần. Khi không biết trước luật chuyển trạng thái, học Q học thẳng từ kinh nghiệm: sau mỗi bước, cập nhật Q(s, a) ← Q(s, a) + α × [r + γ × max Q(s′, ·) − Q(s, a)], với α là tốc độ học. Đại lượng trong ngoặc vuông là sai số thời gian, cùng một ý với lợi thế mà GRPO ở T51 dùng để cập nhật mô hình.

![Giá trị của năm ô trên một hành lang, phần thưởng 1 khi bước vào đích, hệ số chiết khấu 0,9: ô 5 bằng 1, ô 4 bằng 0,9, ô 3 bằng 0,81, ô 2 bằng 0,729, ô 1 bằng 0,656.](hinh/t84-bellman-alphazero.svg)

## AlphaZero: mạng nơ-ron dẫn đường cho tìm kiếm

Cờ vua có quá nhiều thế cờ để tính hết, nên phải tìm kiếm có chọn lọc. AlphaZero dùng một mạng nơ-ron nhận thế cờ và trả về hai thứ: xác suất cho từng nước đi, và giá trị ước lượng của thế cờ. Tìm kiếm cây Monte Carlo dùng xác suất ấy để ưu tiên nước hứa hẹn và dùng giá trị ấy thay cho việc chơi đến cuối; khi tự đánh với chính mình để huấn luyện, mỗi nước đi dùng 800 lượt mô phỏng. Kết quả tìm kiếm là mục tiêu tốt hơn để mạng học theo, và trận đấu tự chơi cho biết thắng thua để học giá trị. AlphaZero chỉ xét 80 nghìn thế cờ mỗi giây ở cờ vua và 40 nghìn ở cờ tướng Nhật, so với 70 triệu của Stockfish và 35 triệu của Elmo, mà vẫn thắng thuyết phục: mạng nơ-ron giúp nó tập trung vào số ít biến thể đáng xét. Đây cũng là ý của suy nghĩ lâu hơn lúc chạy ở T46. Đưa tìm kiếm cây kiểu này vào mô hình ngôn ngữ khó hơn, vì mỗi bước có hàng chục nghìn token để chọn và phần thưởng thường chỉ đến ở cuối, và đó vẫn là hướng đang được nghiên cứu.

```mermaid
%% alt: Học tăng cường từ nền móng đến AlphaZero. Phương trình Bellman nói giá trị bằng phần thưởng ngay cộng giá trị chiết khấu của trạng thái kế. Học Q cập nhật giá trị từ kinh nghiệm bằng sai số thời gian. AlphaZero dùng mạng nơ-ron cho xác suất nước đi và giá trị, để dẫn đường cho tìm kiếm cây Monte Carlo, rồi học lại từ kết quả tìm kiếm và từ thắng thua khi tự chơi.
flowchart TD
  B[Bellman: V = r + γ × V kế tiếp] --> Q[Học Q từ kinh nghiệm:<br>sai số thời gian]
  B --> N[Mạng nơ-ron cho:<br>xác suất nước đi và giá trị]
  N ==> M[Tìm kiếm cây Monte Carlo:<br>800 lượt mô phỏng mỗi nước]
  M --> S[Tự chơi: học theo kết quả tìm kiếm<br>và theo thắng thua]
  S ==> N
```

### Bài T84-E1 · Giá trị lan ngược

Trên hành lang năm ô, bước vào đích ở bên phải ô 5 được 1, mọi bước khác được 0, γ = 0,9. Dùng V(s) = r + γ × V(s′) để tính giá trị của năm ô. Nếu γ = 0,5 thì V(ô 1) là bao nhiêu? γ nhỏ nói gì về tác tử?

<details>
<summary>Lời giải T84-E1</summary>

V(ô 5) = 1. V(ô 4) = 0 + 0,9 × 1 = 0,9. V(ô 3) = 0,9 × 0,9 = 0,81. V(ô 2) = 0,729. V(ô 1) = 0,9⁴ ≈ 0,656. Với γ = 0,5: V(ô 1) = 0,5⁴ = 0,0625. γ nhỏ làm tác tử thiển cận: phần thưởng chỉ cách bốn bước đã gần như không còn giá trị, nên nó khó học những việc cần nhiều bước mới có kết quả.

</details>

### Bài T84-E2 · Một bước học Q

Q(s, a) ban đầu bằng 0. Tác tử thực hiện a, nhận r = 0, sang s′ có max Q(s′, ·) = 0,8. Với α = 0,5 và γ = 0,9, tính Q(s, a) sau lần cập nhật thứ nhất. Nếu tác tử lặp lại đúng bước này và max Q(s′, ·) vẫn bằng 0,8, tính lần thứ hai. Q(s, a) tiến về đâu?

<details>
<summary>Lời giải T84-E2</summary>

Mục tiêu là r + γ × 0,8 = 0 + 0,72 = 0,72. Lần một: Q = 0 + 0,5 × (0,72 − 0) = 0,36. Lần hai: Q = 0,36 + 0,5 × (0,72 − 0,36) = 0,54. Mỗi lần, khoảng cách tới 0,72 giảm một nửa: 0,72, 0,36, 0,18, ... nên Q tiến về 0,72, đúng giá trị Bellman. Học Q không cần biết luật chuyển trạng thái, chỉ cần kinh nghiệm.

</details>

### Bài T84-E3 · Tìm kiếm có chọn lọc

Stockfish xét 70 triệu thế cờ mỗi giây, AlphaZero 80 nghìn. Tỉ lệ là bao nhiêu lần? Ở cờ vua, mỗi thế cờ có khoảng 35 nước đi hợp lệ. Tính 35³, 35⁴ và 35⁵. Trong một giây, mỗi chương trình đủ để xét hết mọi biến thể đến độ sâu bao nhiêu?

<details>
<summary>Lời giải T84-E3</summary>

70.000.000 / 80.000 = 875 lần. 35³ = 42.875, 35⁴ = 1.500.625, 35⁵ = 52.521.875. Trong một giây, AlphaZero chỉ đủ xét hết đến độ sâu 3, còn Stockfish đến độ sâu 5. Thực ra cả hai đều tìm sâu hơn nhiều nhờ cắt bỏ nhánh: Stockfish cắt bằng cắt tỉa alpha-beta và các quy tắc viết tay, còn AlphaZero cắt bằng xác suất nước đi của mạng nơ-ron, nên dù xét ít hơn 875 lần nó vẫn đi sâu vào những nước đáng xét.

</details>
