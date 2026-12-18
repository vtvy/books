Từ phần này, sách đi tới những gì đang diễn ra ở biên của ngành. Mô hình càng lớn thì mỗi token càng tốn nhiều phép tính, như ở T16. Mixture of experts (MoE), tức hỗn hợp chuyên gia, tách hai thứ đó ra: mô hình giữ rất nhiều tham số, nhưng mỗi token chỉ đi qua một phần nhỏ. Bài này đếm tham số tổng và tham số hoạt động của một lớp MoE, rồi xem cái giá phải trả. [Bài báo Switch Transformers](https://arxiv.org/abs/2101.03961)

## Bộ định tuyến và chuyên gia

Trong một khối transformer thường, mọi token đi qua cùng một mạng hai lớp. Trong khối MoE, mạng hai lớp được nhân thành nhiều bản, gọi là chuyên gia. Một bộ định tuyến nhỏ chấm điểm các chuyên gia cho từng token và chỉ chọn vài chuyên gia điểm cao nhất. Đầu ra là tổng có trọng số của các chuyên gia được chọn, với trọng số lấy từ softmax của điểm như ở T07.

Lấy d = 4.096. Theo T16, mỗi mạng hai lớp có 8d² ≈ 134 triệu tham số. Một lớp có 8 chuyên gia giữ 8 × 134 triệu ≈ 1,07 tỷ tham số. Nếu mỗi token chọn 2 chuyên gia, nó chỉ dùng khoảng 268 triệu. Phần attention 4d² ≈ 67 triệu tham số thì mọi token đều dùng. Mô hình Mixtral 8x7B dùng đúng kiểu chọn 2 trong 8 này: tổng 47 tỷ tham số, mỗi token dùng 13 tỷ. DeepSeek-V3 đẩy xa hơn, với 671 tỷ tham số tổng và 37 tỷ tham số hoạt động. [Bài báo Mixtral](https://arxiv.org/abs/2401.04088) · [Báo cáo DeepSeek-V3](https://arxiv.org/abs/2412.19437)

![Hai cặp thanh ngang. Mixtral 8x7B có 47 tỷ tham số tổng và 13 tỷ hoạt động, tức 27,7%. DeepSeek-V3 có 671 tỷ tham số tổng và 37 tỷ hoạt động, tức 5,5%.](hinh/t24-moe.svg)

## Cái giá của MoE

Phép tính cho mỗi token tỷ lệ với số tham số hoạt động, nên một mô hình MoE 47 tỷ tham số chạy gần nhanh như một mô hình dày đặc 13 tỷ. Nhưng bộ nhớ thì phải chứa đủ 47 tỷ tham số, vì token sau có thể chọn chuyên gia khác. Ở 2 byte mỗi tham số, đó là khoảng 94 GB so với 26 GB. MoE đổi bộ nhớ lấy tốc độ.

Vấn đề thứ hai là cân bằng tải. Nếu bộ định tuyến dồn phần lớn token vào vài chuyên gia, các chuyên gia đó quá tải trong khi số còn lại ngồi không và học ít. Các hệ thống đặt một mức sức chứa cho mỗi chuyên gia và thêm cơ chế khuyến khích chia đều. Token vượt sức chứa bị bỏ qua lớp đó hoặc chuyển đi chỗ khác. DeepSeek-V3 dùng một cách cân bằng tải không cần thêm hàm loss phụ.

### Bài T24-E1 · Tỷ lệ hoạt động

Tính tỷ lệ tham số hoạt động của Mixtral và của DeepSeek-V3. Mỗi token của DeepSeek-V3 dùng nhiều hơn mỗi token của Mixtral bao nhiêu lần phép tính?

<details>
<summary>Lời giải T24-E1</summary>

Mixtral: 13 / 47 ≈ 27,7%. DeepSeek-V3: 37 / 671 ≈ 5,5%. Phép tính mỗi token tỷ lệ với tham số hoạt động, nên DeepSeek-V3 tốn khoảng 37 / 13 ≈ 2,8 lần, dù tổng số tham số lớn hơn khoảng 14 lần.

</details>

### Bài T24-E2 · Bộ nhớ và tốc độ

So một mô hình MoE 47 tỷ tham số, 13 tỷ hoạt động, với một mô hình dày đặc 13 tỷ tham số. Lưu ở 2 byte mỗi tham số. So bộ nhớ cần để chứa trọng số và phép tính mỗi token.

<details>
<summary>Lời giải T24-E2</summary>

Bộ nhớ: MoE cần 47 × 2 = 94 GB, mô hình dày đặc cần 13 × 2 = 26 GB, gấp khoảng 3,6 lần. Phép tính mỗi token gần như bằng nhau, khoảng 2 × 13 tỷ phép tính cho một lượt xuôi. Đổi lại, mô hình MoE thường giỏi hơn, vì nó học được nhiều tri thức hơn trong 47 tỷ tham số.

</details>

### Bài T24-E3 · Quá tải

Một lô có 1.000 token, mỗi token chọn 2 trong 8 chuyên gia. Nếu chia đều, mỗi chuyên gia nhận bao nhiêu suất? Sức chứa đặt bằng 1,25 lần mức đều. Một chuyên gia được 600 token chọn. Bao nhiêu suất bị tràn?

<details>
<summary>Lời giải T24-E3</summary>

Tổng số suất là 1.000 × 2 = 2.000, chia đều là 250 cho mỗi chuyên gia. Sức chứa là 1,25 × 250 ≈ 312. Chuyên gia nhận 600 thì khoảng 288 suất bị tràn, gần một nửa. Những token đó không được chuyên gia này xử lý ở lớp này. Vì vậy cân bằng tải ảnh hưởng trực tiếp tới chất lượng.

</details>
