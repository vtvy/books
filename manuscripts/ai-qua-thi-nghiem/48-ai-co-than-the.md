Phần lớn sách nói về AI làm việc với chữ, ảnh và mã. Bài này xem AI điều khiển vật thể trong thế giới thật: robot và xe tự lái. Theo AI Index 2025, Waymo đã chở hơn 150.000 chuyến tự lái mỗi tuần, và AI Index 2026 ghi nhận con số đã lên khoảng 450.000 chuyến mỗi tuần ở năm thành phố của Mỹ. Bài này tính tay cách một mô hình ngôn ngữ biến hành động của robot thành token, và vì sao độ tin cậy trong thế giới thật khó đạt hơn nhiều so với trên màn hình. [Bài báo RT-2](https://arxiv.org/abs/2307.15818)

## Hành động thành token

RT-2 của Google DeepMind, công bố năm 2023, là một mô hình thị giác ngôn ngữ hành động, viết tắt VLA. Ý tưởng chính: biểu diễn hành động của robot như văn bản. Mỗi hành động gồm 6 số cho dịch chuyển và xoay của tay robot, 1 số cho độ mở của kẹp, và 1 lệnh kết thúc. Mỗi số liên tục được chia đều thành 256 khoảng, nên một hành động là 8 số nguyên. Mô hình dành riêng 256 token để biểu diễn các khoảng đó. Nó được huấn luyện cùng lúc trên dữ liệu robot và dữ liệu hỏi đáp về ảnh từ internet, nên làm được cả những lệnh không có trong dữ liệu robot, như đặt một vật lên một con số hay biểu tượng cụ thể. Các tác giả đánh giá qua khoảng 6.000 lần thử.

```mermaid
%% alt: Vòng điều khiển của một mô hình thị giác ngôn ngữ hành động. Ảnh từ camera và câu lệnh đi vào mô hình. Mô hình sinh 8 token hành động, được đổi lại thành số đo dịch chuyển, xoay và độ mở kẹp. Robot thực hiện, camera chụp ảnh mới, và vòng lặp tiếp tục cho tới khi mô hình sinh lệnh kết thúc.
flowchart TD
  L[Câu lệnh:<br>đặt quả táo vào bát] --> M[Mô hình VLA]
  C[Ảnh từ camera] --> M
  M --> T[8 token hành động]
  T --> D[Đổi token thành<br>dịch chuyển, xoay, kẹp]
  D ==> R[Robot thực hiện]
  R -->|ảnh mới| C
  T -.->|lệnh kết thúc| E([Xong])
```

## Vì sao thế giới thật khó

Nghịch lý Moravec, nêu từ những năm 1980, nói rằng những việc khó với người như cờ vua lại dễ với máy, còn những việc dễ với một đứa trẻ như cầm một cái cốc lại khó với máy. Một lý do là sai số tích lại qua rất nhiều bước. Robot điều khiển 3 lần mỗi giây trong một phút thực hiện 180 hành động. Nếu mỗi hành động đúng 99%, cả chuỗi chỉ đúng khoảng 16%. Phải lên 99,9% mỗi hành động thì cả chuỗi mới đúng khoảng 84%, trừ khi robot nhìn lại và sửa sai ở mỗi bước. [Nghịch lý Moravec, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Moravec%27s_paradox)

Một lý do khác là dữ liệu. Văn bản trên mạng có hàng chục nghìn tỷ token, nhưng dữ liệu robot phải thu bằng robot thật, chậm và đắt. Khi sai, hậu quả cũng là vật lý: đổ vỡ hay va chạm, không chỉ là một câu trả lời sai. Vì vậy xe tự lái được đánh giá trên hàng triệu chuyến đi, và các phép tính như quy tắc ba ở T36 trở nên rất quan trọng.

### Bài T48-E1 · Độ phân giải của 256 khoảng

Dịch chuyển của tay robot theo một trục nằm trong khoảng −10 cm tới +10 cm, chia đều thành 256 khoảng. Mỗi khoảng rộng bao nhiêu? Sai số lớn nhất khi làm tròn về giữa khoảng là bao nhiêu?

<details>
<summary>Lời giải T48-E1</summary>

20 cm / 256 ≈ 0,078 cm, tức khoảng 0,8 mm. Làm tròn về giữa khoảng sai tối đa nửa khoảng, khoảng 0,4 mm. Đủ cho việc cầm nắm thông thường, nhưng có thể chưa đủ cho việc cần độ chính xác cao như lắp linh kiện điện tử.

</details>

### Bài T48-E2 · Chuỗi 180 hành động

Tính xác suất cả chuỗi 180 hành động đều đúng khi mỗi hành động đúng 99% và 99,9%. Muốn cả chuỗi đúng 95%, mỗi hành động cần đúng bao nhiêu?

<details>
<summary>Lời giải T48-E2</summary>

0,99¹⁸⁰ ≈ 0,164 và 0,999¹⁸⁰ ≈ 0,835. Cần p¹⁸⁰ = 0,95, tức p = 0,95^(1/180) ≈ 0,99972. Mỗi hành động chỉ được sai khoảng 3 lần trong 10.000. Đây là cùng phép tính lỗi cộng dồn ở T21 và T44, nhưng với số bước lớn hơn nhiều.

</details>

### Bài T48-E3 · Bằng chứng an toàn

Một đội xe tự lái chạy 150.000 chuyến mỗi tuần trong một năm mà không có tai nạn nghiêm trọng nào. Dùng quy tắc ba để ước lượng cận trên 95% cho tỷ lệ tai nạn nghiêm trọng mỗi chuyến. Kết quả này cho biết gì và không cho biết gì?

<details>
<summary>Lời giải T48-E3</summary>

Một năm khoảng 150.000 × 52 = 7,8 triệu chuyến. Cận trên ≈ 3 / 7.800.000 ≈ 3,8 × 10⁻⁷, tức khoảng 4 tai nạn trên 10 triệu chuyến. Kết quả chỉ áp dụng cho các thành phố, thời tiết và loại đường đội xe đã chạy. Nó không cho biết tỷ lệ ở nơi mới, và cần so với tỷ lệ của người lái trên cùng loại chuyến đi mới biết xe tự lái an toàn hơn hay không.

</details>
