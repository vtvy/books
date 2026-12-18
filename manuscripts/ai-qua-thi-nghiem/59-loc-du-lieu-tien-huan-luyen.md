T54 cho thấy quên có chủ đích thường chỉ ức chế kiến thức. Với mô hình mở trọng số, vấn đề còn khó hơn: ai tải mô hình về cũng có thể tinh chỉnh để gỡ lớp an toàn. Báo cáo An toàn AI Quốc tế năm 2026 nhận định rằng lọc dữ liệu huấn luyện là một biện pháp hiệu quả chống một số năng lực không mong muốn. Bài này đọc một thí nghiệm năm 2025 và tính tay vì sao không cho mô hình học ngay từ đầu bền hơn bắt mô hình quên sau. [International AI Safety Report 2026](https://arxiv.org/abs/2602.21012)

## Không học thì không phải quên

O’Brien và cộng sự năm 2025 lọc văn bản về các chủ đề lưỡng dụng liên quan đến mối đe dọa sinh học ra khỏi dữ liệu tiền huấn luyện, rồi huấn luyện từ đầu các mô hình 6,9 tỷ tham số. Bộ lọc mạnh của họ bỏ 8,42% số tài liệu tiền huấn luyện, và toàn bộ việc lọc tốn chưa tới 1% tính toán huấn luyện. Các biện pháp sau huấn luyện trước đó chỉ chịu được vài chục bước tinh chỉnh tấn công. Mô hình được lọc dữ liệu chịu được tới 10.000 bước và 300 triệu token văn bản liên quan đến mối đe dọa sinh học, tốt hơn các cách cũ hơn một bậc độ lớn, mà không thấy giảm ở các năng lực không liên quan. [Bài báo Deep Ignorance](https://arxiv.org/abs/2508.06601)

## Phòng thủ nhiều lớp

Lọc dữ liệu không đủ một mình. Các tác giả thấy mô hình đã lọc vẫn dùng được thông tin nguy hiểm nếu thông tin đó được đưa vào ngữ cảnh, như qua công cụ tìm kiếm ở T20. Vì vậy cần nhiều lớp, mỗi lớp chặn một kiểu rủi ro: lọc dữ liệu để mô hình không tự biết, huấn luyện an toàn để mô hình từ chối, bộ phân loại ở T50 để chặn đầu vào và đầu ra, và theo dõi khi dùng thật.

```mermaid
%% alt: Các lớp phòng thủ cho một mô hình. Lọc dữ liệu tiền huấn luyện làm mô hình không tự biết kiến thức nguy hiểm, bền trước tinh chỉnh tấn công. Huấn luyện an toàn dạy mô hình từ chối. Bộ phân loại chặn đầu vào và đầu ra. Theo dõi khi dùng thật phát hiện lạm dụng. Thông tin đưa vào qua ngữ cảnh vượt qua lớp lọc dữ liệu, nên cần các lớp sau.
flowchart TD
  D[Lọc dữ liệu tiền huấn luyện:<br>mô hình không tự biết] --> S[Huấn luyện an toàn:<br>mô hình từ chối]
  S --> C[Bộ phân loại:<br>chặn đầu vào và đầu ra]
  C --> M[Theo dõi khi dùng thật]
  X[Thông tin đưa vào ngữ cảnh] -.->|vượt qua lớp lọc| S
```

### Bài T59-E1 · Lọc bao nhiêu dữ liệu

Bộ dữ liệu tiền huấn luyện có 500 tỷ token. Giả sử các tài liệu dài như nhau, bỏ 8,42% số tài liệu là bỏ khoảng bao nhiêu token? Để vẫn huấn luyện đủ 550 tỷ token như mô hình gốc, cần đi qua phần dữ liệu còn lại bao nhiêu lần?

<details>
<summary>Lời giải T59-E1</summary>

0,0842 × 500 ≈ 42 tỷ token bị bỏ, còn khoảng 458 tỷ token. Để huấn luyện đủ 550 tỷ token: 550 / 458 ≈ 1,2 lần, tức hơn một lượt một chút. Bài báo cũng nói mô hình đã lọc được huấn luyện hơn một lượt một chút để khớp lượng token với mô hình gốc. Học lặp trên cùng dữ liệu là một trong các hướng T34 đã nêu khi dữ liệu không còn nhiều.

</details>

### Bài T59-E2 · Chi phí của kẻ tấn công

Giả sử một biện pháp cũ bị gỡ sau 50 bước tinh chỉnh, còn mô hình lọc dữ liệu chịu được 10.000 bước. Chi phí tấn công tăng bao nhiêu lần? Vì sao “chịu được 10.000 bước” vẫn chưa phải là an toàn tuyệt đối?

<details>
<summary>Lời giải T59-E2</summary>

10.000 / 50 = 200 lần. Nhưng an toàn không tuyệt đối vì ba lý do: kẻ tấn công có thể dùng nhiều bước hơn hoặc dữ liệu tốt hơn; kiến thức có thể được đưa vào qua ngữ cảnh; và bộ lọc có thể bỏ sót một phần tài liệu. Như ở T50, mục tiêu thực tế là làm tấn công đắt hơn nhiều, không phải làm tấn công không thể.

</details>

### Bài T59-E3 · Nhiều lớp cộng lại

Ba lớp phòng thủ độc lập, mỗi lớp chặn 90% số lần thử. Xác suất một lần thử vượt qua cả ba lớp là bao nhiêu? Nếu hai lớp không độc lập, ví dụ cùng bị lừa bởi một kiểu diễn đạt, kết quả thay đổi thế nào?

<details>
<summary>Lời giải T59-E3</summary>

0,1 × 0,1 × 0,1 = 0,001, tức 1 trong 1.000. Nếu hai lớp cùng bị lừa bởi một kiểu diễn đạt, khi một lớp lọt thì lớp kia cũng lọt. Hai lớp đó gần như chỉ là một, và xác suất lọt gần 0,1 × 0,1 = 0,01, cao gấp 10 lần. Vì vậy các lớp tốt nhất là các lớp hoạt động theo cách khác nhau, như lọc dữ liệu và bộ phân loại.

</details>
