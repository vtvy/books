T38 hỏi transformer không tính được những gì. Bài này hỏi chiều ngược lại: với những gì nó tính được, nó mô tả gọn đến đâu? Bergsträßer, Cotterell và Lin chứng minh transformer gọn hơn hẳn các cách mô tả cổ điển, và chính sự gọn ấy làm việc kiểm chứng transformer khó một cách có thể chứng minh. Đây là bài còn lại trong hai bài xuất sắc nhất ICLR 2026, bên cạnh bài về hội thoại nhiều lượt ở T76. [Bài báo Transformers are Inherently Succinct](https://arxiv.org/abs/2510.19315)

## Một bộ đếm nhị phân

Ví dụ 2 trong bài dùng N = 4 bit. Chuỗi hợp lệ có dạng 0000a#0001b#0010a#…#1111c#: các số 4 bit từ 0 đến 15 lần lượt, mỗi số kèm một chữ cái, ngăn nhau bằng #, và hai chữ cái liền nhau phải thuộc một danh sách cặp cho phép. Để kiểm bộ đếm, mỗi vị trí # dùng attention chọn vị trí # gần nhất bên trái, rồi so hai dãy bit đứng ngay trước chúng: dãy sau phải bằng dãy trước cộng 1. Phép so này viết được bằng một biểu thức chỉ lớn cỡ N²: với mỗi vị trí bit k, kiểm các bit trước k chuyển từ 1 về 0, bit k chuyển từ 0 lên 1, các bit sau giữ nguyên. Nhưng chuỗi ngắn nhất được chấp nhận phải đi qua đủ 2^N số, nên dài (N + 2) × 2^N ký tự: 96 ký tự với N = 4. Một ô-tô-mát hữu hạn có q trạng thái, nếu chấp nhận được chuỗi nào, thì chấp nhận được một chuỗi ngắn hơn q, vì chuỗi dài hơn phải đi qua một trạng thái hai lần và có thể cắt bỏ vòng lặp ấy. Vậy ô-tô-mát cần ít nhất (N + 2) × 2^N trạng thái, trong khi transformer chỉ lớn lên cỡ đa thức theo N.

![Đồ thị thang log theo N từ 1 đến 6: transformer lớn lên cỡ N², ô-tô-mát cần ít nhất (N + 2) × 2^N trạng thái, và với cấu trúc nhiều hàng, kích thước ô-tô-mát lên tới cỡ 2^(2^N).](hinh/t77-transformer-gon.svg)

## Gọn thì khó kiểm

Xếp nhiều chuỗi như vậy thành nhiều hàng và thêm ràng buộc giữa các hàng, nhóm tác giả dựng được những transformer cỡ đa thức mà chuỗi ngắn nhất được chấp nhận dài tới cỡ 2^(2^N). Kết quả là, với transformer độ chính xác cố định, cách mô tả tương đương nhỏ nhất bằng logic thời gian tuyến tính hay bằng mạng hồi quy, và theo đó cả mô hình không gian trạng thái của T26, có thể lớn theo hàm mũ, còn bằng ô-tô-mát hữu hạn thì lớn theo hàm mũ chồng hai tầng. Hệ quả: những câu hỏi kiểm chứng cơ bản, như transformer có chấp nhận chuỗi nào không, hay hai transformer có tương đương không, là EXPSPACE-đầy đủ. Theo các giả thiết thông thường của lý thuyết độ phức tạp, không thuật toán nào giải được chúng trong thời gian ít hơn hàm mũ chồng hai tầng. Kết quả được chứng minh cho transformer attention cứng với độ chính xác cố định, một mô hình trừu tượng hay dùng để phân tích transformer thật. Nhưng nó cho thấy vì sao hy vọng kiểm chứng hình thức một mô hình, như ở T33 và T45, gặp giới hạn ngay từ lý thuyết.

```mermaid
%% alt: Chuỗi lập luận của bài. Một transformer cỡ đa thức mô tả được một ngôn ngữ. Cách mô tả tương đương bằng logic thời gian tuyến tính hay mạng hồi quy có thể cần kích thước theo hàm mũ, và bằng ô-tô-mát hữu hạn thì theo hàm mũ chồng hai tầng. Vì gọn như vậy, việc kiểm xem transformer có chấp nhận chuỗi nào không là EXPSPACE-đầy đủ.
flowchart TD
  T[Transformer cỡ đa thức] --> L[Logic thời gian tuyến tính, mạng hồi quy:<br>có thể cần kích thước theo hàm mũ]
  T --> A[Ô-tô-mát hữu hạn:<br>có thể cần kích thước theo hàm mũ chồng hai tầng]
  L --> V[Gọn đến vậy thì khó kiểm]
  A --> V
  V ==> E[Kiểm có chấp nhận chuỗi nào không:<br>EXPSPACE-đầy đủ]
```

### Bài T77-E1 · Độ dài chuỗi ngắn nhất

Với N = 4, viết ba khối đầu của một chuỗi hợp lệ. Mỗi khối dài bao nhiêu ký tự? Kiểm tra cả chuỗi dài 96 ký tự. Với N = 10 thì dài bao nhiêu?

<details>
<summary>Lời giải T77-E1</summary>

Ba khối đầu: 0000a#, 0001b#, 0010a#, với các chữ cái chọn sao cho mỗi cặp liền nhau đều được phép. Mỗi khối gồm N bit, một chữ cái và một dấu #, tức N + 2 = 6 ký tự. Có 2^4 = 16 khối, nên dài 16 × 6 = 96 ký tự. Với N = 10: 2^10 × 12 = 1.024 × 12 = 12.288 ký tự.

</details>

### Bài T77-E2 · Ô-tô-mát cần bao nhiêu trạng thái

Dùng lập luận cắt vòng lặp, chứng tỏ một ô-tô-mát chấp nhận đúng ngôn ngữ này với N = 4 phải có ít nhất 96 trạng thái. Với N = 30, ô-tô-mát cần ít nhất bao nhiêu trạng thái? Còn phép so bằng attention lớn lên thế nào?

<details>
<summary>Lời giải T77-E2</summary>

Nếu ô-tô-mát có q ≤ 95 trạng thái, khi đọc chuỗi 96 ký tự nó đi qua 97 trạng thái kể cả trạng thái đầu, nên có một trạng thái lặp lại. Cắt đoạn giữa hai lần lặp, ta được một chuỗi ngắn hơn vẫn được chấp nhận, trái với việc 96 là độ dài ngắn nhất. Vậy q ≥ 96. Với N = 30: (30 + 2) × 2^30 ≈ 3,4 × 10^10 trạng thái, khoảng 34 tỷ. Phép so bằng attention chỉ cần N vế, mỗi vế kiểm N bit, nên lớn cỡ N²: khoảng 900 thay vì 34 tỷ.

</details>

### Bài T77-E3 · Hàm mũ chồng hai tầng

Tính 2^(2^N) với N = 5 và N = 6. Nếu một thuật toán kiểm chứng cần ngần ấy bước và mỗi giây chạy 10^9 bước, với N = 6 thì mất bao lâu? Vì sao kết quả này không có nghĩa là mọi transformer thật đều không kiểm chứng được?

<details>
<summary>Lời giải T77-E3</summary>

2^32 ≈ 4,3 × 10^9 và 2^64 ≈ 1,8 × 10^19. Với N = 6: 1,8 × 10^19 / 10^9 = 1,8 × 10^10 giây, chia cho khoảng 3,15 × 10^7 giây mỗi năm, được khoảng 570 năm. Nhưng EXPSPACE-đầy đủ là giới hạn cho trường hợp xấu nhất: tồn tại những transformer khó kiểm như vậy, chứ không phải transformer nào cũng khó. Mô hình trong bài cũng là một mô hình trừu tượng. Kết quả cho thấy không thể có một công cụ kiểm chứng vừa tổng quát vừa nhanh cho mọi transformer, nên các phương pháp thực tế phải dựa vào cấu trúc riêng của từng mô hình.

</details>
