T16 cho thấy attention tốn theo bình phương độ dài ngữ cảnh. Muốn mô hình đọc cả cuốn sách hay cả kho mã, có ba hướng chính. Một là tính attention đầy đủ nhưng khéo hơn với bộ nhớ. Hai là chỉ cho mỗi token nhìn một cửa sổ gần. Ba là thay attention bằng một trạng thái có kích thước cố định, như mô hình không gian trạng thái. Bài này tính chi phí của từng hướng và giới hạn của chúng. [Bài báo FlashAttention](https://arxiv.org/abs/2205.14135)

## Attention đầy đủ và cửa sổ trượt

FlashAttention không thay đổi kết quả attention. Nó chia phép tính thành từng khối vừa với bộ nhớ nhanh trên chip, để khỏi ghi cả ma trận n × n ra bộ nhớ chậm. Số phép tính vẫn tăng theo n², nhưng số lần đọc ghi bộ nhớ giảm mạnh. Các tác giả báo cáo tăng tốc khoảng 3 lần khi huấn luyện GPT-2 với ngữ cảnh 1.000 token.

Attention cửa sổ trượt cho mỗi token chỉ nhìn w token gần nhất. Chi phí còn khoảng n × w thay vì n². Với n = 100.000 và w = 4.096, attention đầy đủ cần 10¹⁰ cặp, cửa sổ trượt cần khoảng 4,1 × 10⁸, ít hơn khoảng 24 lần. Cái giá là token không nhìn trực tiếp được những gì ở xa hơn w. Thông tin phải đi qua nhiều lớp mới tới được, và có thể bị mất.

## Mô hình không gian trạng thái

Một mô hình không gian trạng thái đọc chuỗi như một mạng hồi quy: giữ một trạng thái h và cập nhật h_t = a × h_(t−1) + b × x_t ở mỗi bước. Trạng thái có kích thước cố định, nên chi phí tăng tuyến tính theo n, và bộ nhớ khi sinh không phình ra như KV cache. Mamba của Gu và Dao năm 2023 cho a và b thay đổi theo đầu vào, để mô hình tự chọn nhớ gì và quên gì. [Bài báo Mamba](https://arxiv.org/abs/2312.00752)

Lấy a = 0,9, b = 1 và chuỗi đầu vào 1, 0, 0, 2. Trạng thái lần lượt là 1; 0,9; 0,81 và 0,81 × 0,9 + 2 = 2,729. Ảnh hưởng của đầu vào đầu tiên giảm theo 0,9ᵏ. Sau 50 bước chỉ còn khoảng 0,5%. Với a = 0,99, sau 50 bước còn khoảng 60%. Một trạng thái cố định không thể giữ nguyên văn mọi thứ đã đọc. Vì vậy các mô hình này thường kém attention ở việc chép lại chính xác một chi tiết xa. Nhiều mô hình mới ghép cả hai: phần lớn lớp là trạng thái hoặc cửa sổ, xen vài lớp attention đầy đủ.

![Ba đường aᵏ theo số bước k từ 0 đến 200, với a = 0,999; 0,99 và 0,9. Đường 0,9 gần như về 0 sau 50 bước, đường 0,99 còn 60% ở bước 50.](hinh/t26-tri-nho-trang-thai.svg)

### Bài T26-E1 · Cửa sổ và độ sâu

Một mô hình chỉ dùng attention cửa sổ trượt với w = 4.096, qua 32 lớp. Thông tin có thể đi xa tối đa bao nhiêu token? Vì sao con số này lạc quan?

<details>
<summary>Lời giải T26-E1</summary>

Mỗi lớp cho thông tin đi thêm tối đa w token, nên qua 32 lớp là khoảng 32 × 4.096 ≈ 131.000 token. Con số này lạc quan, vì mỗi lần chuyển tiếp, thông tin bị trộn với nhiều thứ khác và có thể bị loãng. Mô hình nhìn được xa về lý thuyết không có nghĩa là dùng tốt được thông tin ở xa.

</details>

### Bài T26-E2 · Trạng thái với a = 0,5

Với a = 0,5, b = 1 và đầu vào 4, 0, 0, 0, 1, tính trạng thái sau mỗi bước. Sau bao nhiêu bước ảnh hưởng của số 4 nhỏ hơn 1% giá trị ban đầu?

<details>
<summary>Lời giải T26-E2</summary>

Trạng thái: 4; 2; 1; 0,5; 0,5 × 0,5 + 1 = 1,25. Ảnh hưởng của số 4 sau k bước là 4 × 0,5ᵏ. Cần 0,5ᵏ < 0,01, tức k > log 0,01 / log 0,5 ≈ 6,6, vậy sau 7 bước. Trạng thái với a nhỏ quên rất nhanh. Mamba cho a gần 1 khi gặp điều cần nhớ và nhỏ khi gặp điều có thể bỏ.

</details>

### Bài T26-E3 · Kim trong đống rơm

Một bài kiểm tra giấu một câu như “mã mở két là 4719” ở giữa một văn bản 100.000 token, rồi hỏi mã ở cuối. Mô hình attention đầy đủ, mô hình cửa sổ trượt w = 4.096 một lớp, và mô hình trạng thái thuần với a = 0,99 cố định, mô hình nào có lợi thế? Bài kiểm tra này đo được gì và không đo được gì?

<details>
<summary>Lời giải T26-E3</summary>

Attention đầy đủ nhìn trực tiếp được câu giấu, nên có lợi thế nhất. Cửa sổ một lớp không nhìn tới câu cách xa 50.000 token. Trạng thái với a = 0,99 cố định giữ lại khoảng 0,99⁵⁰⁰⁰⁰, gần như bằng 0. Bài kiểm tra đo khả năng tìm lại một chi tiết. Nó không đo khả năng tổng hợp nhiều chi tiết rải rác hay hiểu cả văn bản. Một mô hình qua bài này vẫn có thể dùng ngữ cảnh dài kém trong việc thật.

</details>
