Luật co giãn ở T17 nói rằng muốn mô hình tốt hơn thì cần thêm tính toán và thêm dữ liệu. Phần cuối của sách hỏi: còn tăng được bao lâu nữa? Bài này tính tốc độ tăng của tính toán, thời điểm tập huấn luyện đuổi kịp kho văn bản công khai, và lượng điện của một lần huấn luyện lớn. Các con số dự báo đều có khoảng bất định rộng. [Xu hướng AI, Epoch AI](https://epoch.ai/trends)

## Tính toán và dữ liệu

Theo Epoch AI, lượng tính toán dùng để huấn luyện các mô hình ngôn ngữ ở biên tăng khoảng 5 lần mỗi năm kể từ năm 2020. Thời gian tăng gấp đôi là ln 2 / ln 5 năm ≈ 0,43 năm, khoảng 5,2 tháng. Bốn năm như vậy là gấp 5⁴ = 625 lần.

Dữ liệu tăng chậm hơn. Villalobos và cộng sự ước lượng kho văn bản công khai do người viết, sau khi điều chỉnh chất lượng và việc dùng lặp, tương đương khoảng 4 × 10¹⁴ token. Kích thước tập huấn luyện của các mô hình nổi bật tăng khoảng 2,4 lần mỗi năm. Theo số trung vị, tập huấn luyện sẽ chạm kho này khoảng năm 2028, trong khoảng 2026 tới 2032. Các mô hình năm 2024 học trên khoảng 1,5 × 10¹³ token, như Llama 3 với khoảng 15 nghìn tỷ token. [Bài báo của Villalobos và cộng sự](https://arxiv.org/abs/2211.04325) · [Bài báo Llama 3](https://arxiv.org/abs/2407.21783)

![Đường kích thước tập huấn luyện tăng 2,4 lần mỗi năm trên thang log, từ 1,5 × 10¹³ token năm 2024, cắt đường nét đứt kho hiệu dụng 4 × 10¹⁴ token khoảng năm 2028.](hinh/t34-buc-tuong-du-lieu.svg)

Chạm kho không có nghĩa là tiến bộ dừng lại. Các hướng đang được thử gồm học lặp nhiều lượt trên cùng dữ liệu, dữ liệu tổng hợp do mô hình tạo ra, dữ liệu ảnh và video, và học tăng cường với bộ kiểm như ở T27. Mỗi hướng có giới hạn riêng. Ví dụ, dữ liệu tổng hợp có thể khuếch đại lỗi của chính mô hình tạo ra nó.

## Năng lượng

Giả sử một lần huấn luyện dùng 100.000 bộ tăng tốc, mỗi bộ tiêu thụ khoảng 700 W, và hệ thống làm mát cùng phần phụ trợ cộng thêm 30%. Công suất là 100.000 × 700 × 1,3 ≈ 91 MW. Chạy 90 ngày, tức 2.160 giờ, tiêu thụ khoảng 91 × 2.160 ≈ 196.600 MWh, tức gần 197 GWh. Nếu một hộ gia đình dùng 2.400 kWh mỗi năm, lượng điện này bằng điện của khoảng 82.000 hộ trong một năm. Các con số ở đoạn này là giả định để tính. Epoch AI ước lượng một trung tâm dữ liệu cỡ gigawatt có thể xây trong khoảng 2 năm. Điện, chip và vốn đều có thể trở thành giới hạn trước dữ liệu.

### Bài T34-E1 · Kiểm năm 2028

Từ 1,5 × 10¹³ token năm 2024, tăng 2,4 lần mỗi năm, bao lâu thì tới 4 × 10¹⁴ token? Nếu tốc độ chỉ là 2 lần mỗi năm thì sao?

<details>
<summary>Lời giải T34-E1</summary>

Cần 2,4ⁿ = 4 × 10¹⁴ / 1,5 × 10¹³ ≈ 26,7, tức n = ln 26,7 / ln 2,4 ≈ 3,3 / 0,875 ≈ 3,75 năm, khoảng năm 2028. Với 2 lần mỗi năm: n = ln 26,7 / ln 2 ≈ 4,7 năm, khoảng cuối 2028 hoặc 2029. Dự báo khá nhạy với tốc độ tăng, và còn nhạy hơn với ước lượng kích thước kho.

</details>

### Bài T34-E2 · Tính toán gặp dữ liệu

Theo T17, mô hình tối ưu tính toán học khoảng 20 token mỗi tham số và cần C ≈ 6ND. Nếu D = 4 × 10¹⁴ token, N bằng bao nhiêu và C bằng bao nhiêu? So với Chinchilla ở T17.

<details>
<summary>Lời giải T34-E2</summary>

N = D / 20 = 2 × 10¹³ tham số, tức 20 nghìn tỷ. C ≈ 6 × 2 × 10¹³ × 4 × 10¹⁴ = 4,8 × 10²⁸ FLOP. Con số này khớp với cỡ 5 × 10²⁸ FLOP mà Villalobos và cộng sự nêu. Nó gấp khoảng 80.000 lần Chinchilla với khoảng 5,9 × 10²³ FLOP. Ở tốc độ tăng 5 lần mỗi năm, khoảng cách đó là 7 năm, tính từ năm 2022.

</details>

### Bài T34-E3 · Điện cho một câu trả lời

Giả sử một câu trả lời tốn khoảng 0,3 Wh điện. Mỗi ngày có 1 tỷ câu trả lời. Tính điện mỗi năm. So với lần huấn luyện giả định trong bài.

<details>
<summary>Lời giải T34-E3</summary>

Mỗi ngày: 10⁹ × 0,3 Wh = 3 × 10⁸ Wh = 300 MWh. Mỗi năm: khoảng 109.500 MWh, tức khoảng 110 GWh, hơn một nửa lần huấn luyện 197 GWh. Với các mô hình được dùng rộng rãi, điện cho phục vụ người dùng có thể ngang hoặc vượt điện huấn luyện. Con số 0,3 Wh là giả định, vì điện mỗi câu trả lời thay đổi nhiều theo mô hình, độ dài và phần cứng.

</details>
