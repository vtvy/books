Mô hình bigram ở T06 chỉ nhìn một từ trước đó. Muốn hiểu “nó” trong một câu dài chỉ ai, mô hình phải nhìn lại cả đoạn và biết nên chú ý chỗ nào. Cơ chế attention làm việc đó, và là trái tim của kiến trúc transformer mà GPT, Claude và hầu hết mô hình ngôn ngữ lớn dùng. Bài này tính tay một lớp attention cho ba token. [Attention Is All You Need, Vaswani và cộng sự, 2017](https://arxiv.org/abs/1706.03762)

## Query, key và value

Mỗi token được đổi thành ba vectơ. Query q nói token đang tìm gì. Key k nói token có gì để được tìm thấy. Value v là nội dung token đưa ra nếu được chú ý. Công thức là Attention(Q, K, V) = softmax(QKᵀ / √d) V, với d là số chiều của key. Với một token, ta lấy tích vô hướng của query với từng key, chia cho √d, cho qua softmax như ở T07 để được trọng số cộng lại bằng 1, rồi cộng các value theo trọng số đó.

Lấy ba token “con”, “mèo”, “ngủ” với d = 2. Các key là (1; 0), (0; 2) và (1; 1). Các value là (1; 0), (0; 1) và (1; 1). Token “ngủ” có query (0; 2). Tích với ba key là 0, 4 và 2. Chia cho √2 được 0; 2,83 và 1,41. Softmax cho trọng số 0,045; 0,768 và 0,187. Vậy “ngủ” chú ý chủ yếu vào “mèo”, đúng như ta mong khi hỏi “ai ngủ?”. Đầu ra là 0,045 × (1; 0) + 0,768 × (0; 1) + 0,187 × (1; 1) ≈ (0,232; 0,955).

![Bảng nhiệt ba nhân ba của trọng số attention. Hàng “con” chỉ nhìn chính nó với trọng số 1. Hàng “mèo” chia 0,330 cho “con” và 0,670 cho “mèo”. Hàng “ngủ” chia 0,045; 0,768 và 0,187. Các ô phía trên đường chéo bị che.](hinh/t15-attention.svg)

## Mặt nạ nhân quả và nhiều đầu

Khi sinh văn bản, mô hình chưa biết các token phía sau. Vì vậy mỗi token chỉ được nhìn chính nó và các token trước, gọi là mặt nạ nhân quả. Trong hình, các ô phía trên đường chéo bị che. Các con số Q, K, V không do người đặt như ở đây. Chúng được tính bằng cách nhân vectơ nhúng của token với ba ma trận trọng số học được qua lan truyền ngược ở T13.

Một lớp thật chạy nhiều “đầu” attention song song, mỗi đầu có ma trận riêng, nên có thể học một kiểu quan hệ riêng: đầu này theo dõi chủ ngữ, đầu kia theo dõi dấu ngoặc đang mở. Kết quả các đầu được nối lại. Mô hình chồng hàng chục lớp như vậy. Diễn giải từng đầu đang làm gì là một hướng nghiên cứu riêng, và câu trả lời thường không gọn như ví dụ “ai ngủ”. [Attention, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Attention_(machine_learning))

### Bài T15-E1 · Hàng của “mèo”

Token “mèo” có query (1; 1) và chỉ được nhìn “con” và chính nó. Tính trọng số attention và đầu ra.

<details>
<summary>Lời giải T15-E1</summary>

Tích với key của “con” là 1, với key của “mèo” là 2. Chia √2 được 0,707 và 1,414. e^0,707 ≈ 2,03 và e^1,414 ≈ 4,11, nên trọng số là 2,03 / 6,14 ≈ 0,330 và 0,670. Đầu ra là 0,330 × (1; 0) + 0,670 × (0; 1) = (0,330; 0,670).

</details>

### Bài T15-E2 · Vì sao chia cho √d

Với d = 64, giả sử một token có ba điểm thô 0, 16 và 8. Tính softmax khi không chia và khi chia cho √64 = 8. Phép chia giúp gì?

<details>
<summary>Lời giải T15-E2</summary>

Không chia: softmax(0; 16; 8) ≈ (0,0000; 0,9997; 0,0003). Gần như toàn bộ trọng số dồn vào một token. Khi đó gradient qua softmax gần bằng 0 và mô hình học rất chậm. Chia cho 8 được (0; 2; 1), softmax ≈ (0,090; 0,665; 0,245). Trọng số vẫn ưu tiên token thứ hai nhưng còn chia sẻ. Tích vô hướng của vectơ nhiều chiều thường lớn dần theo d, và phép chia giữ chúng ở cỡ vừa phải. Đây cũng là ý “nhiệt độ” ở T07.

</details>

### Bài T15-E3 · Đếm số điểm

Một đoạn 1.000 token. Một đầu attention không có mặt nạ phải tính bao nhiêu tích query–key? Có mặt nạ nhân quả thì bao nhiêu?

<details>
<summary>Lời giải T15-E3</summary>

Không mặt nạ: 1.000 × 1.000 = 1.000.000 tích. Có mặt nạ, token thứ i nhìn i token, nên tổng là 1 + 2 + … + 1.000 = 1.000 × 1.001 / 2 = 500.500, khoảng một nửa. Cả hai đều tăng theo bình phương độ dài. T16 xem điều này nghĩa là gì khi ngữ cảnh dài tới hàng trăm nghìn token.

</details>
