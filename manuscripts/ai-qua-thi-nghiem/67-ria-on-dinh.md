Ở T02, tốc độ học quá lớn làm gradient descent vọt qua đáy rồi xa dần. Lý thuyết tối ưu cổ điển dựa trên đúng ngưỡng ấy. Nhưng năm 2021, Cohen và cộng sự cho thấy mạng nơ-ron thật được huấn luyện ngay tại ngưỡng, thậm chí hơi vượt qua, mà mất mát vẫn giảm. Họ gọi vùng đó là rìa ổn định. Bài này tính tay ngưỡng cổ điển và đọc vì sao hiện tượng này vẫn là câu hỏi mở. [Bài báo Gradient Descent on Neural Networks Typically Occurs at the Edge of Stability](https://arxiv.org/abs/2103.00065)

## Ngưỡng 2/a của lý thuyết cổ điển

Xét hàm bậc hai có độ cong a. Mỗi bước gradient descent nhân khoảng cách tới đáy với 1 − η a. Nếu |1 − η a| < 1, khoảng cách co lại. Nếu a > 2/η, hệ số nhỏ hơn −1, nên khoảng cách đổi dấu và lớn dần sau mỗi bước. Hàm ở T02 có a = 28/3, nên ngưỡng là η < 2/a = 6/28 ≈ 0,214, khớp với bài đó. Với hàm nhiều biến, độ cong theo từng hướng là các trị riêng của ma trận Hessian, và trị riêng lớn nhất gọi là độ sắc. Cohen và cộng sự minh họa bằng hàm có hai trị riêng 20 và 1: với η = 0,09, gradient descent hội tụ theo cả hai hướng. Với η = 0,11, nó hội tụ theo hướng có trị riêng 1 nhưng phân kỳ theo hướng có trị riêng 20.

![Ba đường độ lớn sai số trên thang log qua 20 bước, với độ cong 20. Tốc độ học 0,09 nhân sai số với −0,8 mỗi bước nên giảm dần. Tốc độ học 0,1 nhân với −1 nên giữ nguyên. Tốc độ học 0,11 nhân với −1,2 nên tăng vọt.](hinh/t67-ria-on-dinh.svg)

## Huấn luyện thật chạy ngay tại rìa

Cohen và cộng sự chạy gradient descent đủ lô, tức dùng toàn bộ dữ liệu ở mỗi bước, trên nhiều kiến trúc mạng. Họ thấy hai điều. Thứ nhất, độ sắc tăng dần trong lúc huấn luyện. Với VGG trên CIFAR-10 chạy bằng bước rất nhỏ, độ sắc tăng từ 6,3 lên 2.227,6. Thứ hai, với tốc độ học η cố định, độ sắc tăng tới 2/η rồi lơ lửng ngay tại hoặc hơi trên giá trị đó. Trong vùng này, mất mát lên xuống trong ngắn hạn nhưng vẫn giảm trong dài hạn. Theo lý thuyết cổ điển, vượt ngưỡng 2/η thì phải phân kỳ. Nhóm tác giả viết thẳng rằng họ không biết vì sao độ sắc tăng dần, và đặt câu hỏi vì sao gradient descent không phân kỳ ở rìa ổn định.

```mermaid
%% alt: Diễn biến ở rìa ổn định. Độ sắc tăng dần trong lúc huấn luyện tới khi chạm 2/η. Tại đó mô hình dao động theo hướng sắc nhất và mất mát lên xuống. Độ sắc lơ lửng quanh 2/η, còn mất mát vẫn giảm về dài hạn. Vì sao không phân kỳ vẫn là câu hỏi mở.
flowchart TD
  A[Độ sắc tăng dần trong lúc huấn luyện] --> B{Độ sắc chạm 2/η?}
  B -->|chưa| A
  B ==>|rồi| C[Dao động theo hướng sắc nhất:<br>mất mát lên xuống trong ngắn hạn]
  C --> D[Độ sắc lơ lửng quanh 2/η]
  D ==> E[Mất mát vẫn giảm về dài hạn]
  E -.-> F[Vì sao không phân kỳ?<br>Lý thuyết cổ điển chưa giải thích được]
```

### Bài T67-E1 · Hệ số mỗi bước

Với độ cong a = 20, tính hệ số 1 − η a khi η = 0,09 và η = 0,11. Sau 10 bước, khoảng cách tới đáy nhân với bao nhiêu? Ngưỡng tốc độ học là bao nhiêu?

<details>
<summary>Lời giải T67-E1</summary>

η = 0,09: 1 − 1,8 = −0,8, sau 10 bước nhân với 0,8^10 ≈ 0,107, tức còn khoảng một phần mười. η = 0,11: 1 − 2,2 = −1,2, sau 10 bước nhân với 1,2^10 ≈ 6,19, tức xa đáy hơn sáu lần. Ngưỡng là 2/20 = 0,1. Dấu trừ nghĩa là mỗi bước vọt sang phía bên kia đáy, như ở T02.

</details>

### Bài T67-E2 · Vượt ngưỡng mà vẫn học

Với η = 0,01, ngưỡng độ sắc là bao nhiêu? Giả sử độ sắc là 210, hơi trên ngưỡng. Theo mô hình bậc hai, sau 50 bước sai số theo hướng sắc nhất nhân với bao nhiêu? Vì sao huấn luyện thật vẫn không hỏng?

<details>
<summary>Lời giải T67-E2</summary>

2 / 0,01 = 200. Hệ số 1 − 0,01 × 210 = −1,1, sau 50 bước 1,1^50 ≈ 117 lần. Mô hình bậc hai dự đoán phân kỳ, nhưng thí nghiệm cho thấy mất mát vẫn giảm về dài hạn. Mô hình bậc hai coi độ cong là cố định, còn trong mạng thật, độ cong thay đổi khi trọng số di chuyển. Chính phần mô hình bậc hai bỏ qua này phải giải thích vì sao huấn luyện không hỏng, và lý thuyết cho nó vẫn chưa hoàn chỉnh.

</details>

### Bài T67-E3 · Tốc độ học chọn lời giải

VGG trên CIFAR-10 có độ sắc tăng từ 6,3 lên 2.227,6. Tính tốc độ học lớn nhất còn ổn định ở đầu và ở cuối. Độ sắc tăng bao nhiêu lần? Nếu huấn luyện với η cố định thì độ sắc của lời giải tìm được bị giới hạn ở đâu? Liên hệ với T31.

<details>
<summary>Lời giải T67-E3</summary>

Đầu: 2 / 6,3 ≈ 0,317. Cuối: 2 / 2.227,6 ≈ 0,0009. Độ sắc tăng khoảng 354 lần. Với η cố định, độ sắc lơ lửng quanh 2/η, nên lời giải tìm được không sắc hơn nhiều so với 2/η: tốc độ học lớn hơn dẫn tới lời giải phẳng hơn. Như ở T31, có rất nhiều lời giải khớp dữ liệu, và cách huấn luyện quyết định mô hình rơi vào lời giải nào. Lời giải phẳng có khái quát tốt hơn không vẫn là câu hỏi mở; chính nhóm tác giả cũng nêu nó.

</details>
