# A03 — Biểu diễn dữ liệu và kiến trúc máy tính

## Bài toán mở đầu

Một file lưu số 256, tên “Hòa” và lịch họp 09:00. Máy đọc sai byte, phép so tên bỏ sót trùng và lịch đổi giờ khi qua DST. Đây là ba lỗi biểu diễn. Phần hai nối cách dữ liệu được biểu diễn với cách CPU truy cập nó.

## Từ cách cũ đến cách hiện đại

Cổng logic cho phép xây phép tính và thanh ghi. Lệnh và chương trình che chi tiết phần cứng. Khi CPU nhanh hơn truy cập bộ nhớ và chương trình cần làm nhiều việc, cache, pipeline, vector và nhiều lõi cải thiện công suất với các đánh đổi riêng.

## A03.01 — Số, văn bản và thời gian

Tách giá trị và cách mã hóa. Khi chuyển hệ thống, đừng dựa vào giả định mặc định về số, văn bản hay thời gian.

### A03.01.01 — Byte, two’s complement, endianness và overflow

Byte là nhóm bit. Với hai byte `01 00`, thứ tự big-endian biểu diễn 256 và little-endian biểu diễn 1 nếu diễn giải số nguyên không dấu. Two’s complement trên 8 bit mã `11111111` là −1, cùng dãy là 255 nếu không dấu. Giới hạn bề rộng tạo overflow. Kết quả ngôn ngữ tùy kiểu và chế độ kiểm, nên tránh giả định rằng mọi phép cộng số nguyên đều quay vòng.

[MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

### A03.01.02 — IEEE 754, fixed-point và sai số

Floating-point biểu diễn các giá trị theo số mũ và phần định trị, có độ chính xác hữu hạn. 0,1 không được biểu diễn chính xác dưới dạng nhị phân hữu hạn. Phép cộng nhiều lần có thể tích lũy sai số và không luôn kết hợp. Fixed point hoặc đơn vị nhỏ như cent hữu ích khi scale cố định; cần xử lý làm tròn, overflow và tiền tệ. Decimal cũng có độ chính xác và chính sách rounding riêng.

[Goldberg — Floating-point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)

### A03.01.03 — Unicode, UTF-8, normalization và grapheme

Unicode xác định code point. UTF-8 mã hóa code point thành một hay nhiều byte. Cùng một dạng chữ tiếng Việt có thể tạo bằng ký tự đã ghép hoặc ký tự và dấu kết hợp. Chọn normalization theo mục đích tra cứu, duy trì dữ liệu gốc khi cần. Grapheme gần với đơn vị người dùng thấy, nên cắt UI theo byte có thể làm tách chuỗi, theo code point cũng có thể tách dấu hoặc emoji tổ hợp.

[Unicode Core Specification](https://www.unicode.org/versions/Unicode17.0.0/)

### A03.01.04 — Instant, múi giờ, lịch địa phương và DST

Instant là điểm thời gian. Ngày và giờ địa phương cần timezone để ánh xạ, và có thể rơi vào khoảng bị bỏ hoặc lặp ở vùng DST. Lịch họp tuần lúc 09:00 cần lưu quy tắc, timezone khu vực và điều kiện khi giờ không tồn tại hoặc trùng. Nếu chỉ lưu offset hiện tại, giờ có thể đổi khi quy tắc vùng thay. Nếu log giao dịch, ghi instant cùng múi giờ liên quan cho phép hiển thị và điều tra.

[IANA Time Zone Database](https://www.iana.org/time-zones) · [RFC 5545](https://www.rfc-editor.org/rfc/rfc5545)

Quy ước biểu diễn cho biết các byte có nghĩa gì. Phần cứng quyết định chi phí di chuyển và xử lý những byte ấy. Ta sẽ lần theo một phép cộng qua cả hai lớp.

## A03.02 — CPU, ISA và bộ nhớ

Đọc từ lệnh tới thanh ghi và bộ nhớ, sau đó tìm hạn mức tốc độ theo workload.

### A03.02.01 — Cổng logic, thanh ghi, ISA và assembly

Cổng logic thực hiện phép toán trên bit. Thanh ghi giữ trạng thái có thể đọc và cập nhật theo nhịp. ISA là giao diện kiến trúc nhìn thấy được, gồm lệnh, thanh ghi và hành vi. Assembly biểu đạt chỉ thị ở mức gần ISA. Theo dấu một lệnh nạp, một phép cộng và một lệnh lưu. Cùng ISA có thể có nhiều vi kiến trúc với pipeline khác.

[MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

### A03.02.02 — Pipeline, branch prediction và cache locality

Pipeline chồng giai đoạn lệnh. Phụ thuộc hoặc dự đoán nhánh sai có thể giảm throughput. Cache giữ dữ liệu gần CPU. Locality theo không gian và thời gian giúp truy cập lặp hoặc liên tiếp hiệu quả. Duyệt mảng bố trí theo hàng bằng hàng trước thường làm việc với dữ liệu liền nhau hơn duyệt cột trước, dù cùng số phép tính. Đo trên kích thước vượt cache và pipeline của máy.

[MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

### A03.02.03 — Nhiều lõi, SIMD, GPU và DMA

Nhiều lõi thực hiện nhiều luồng, SIMD làm cùng thao tác trên nhiều lane, GPU dùng nhiều phần tử song song theo mô hình nền tảng. DMA giúp thiết bị trao đổi dữ liệu với bộ nhớ mà phần mềm không xử lý từng byte. Khi tăng GPU mà tổng thời gian không giảm, đo truyền host–device, đồng bộ và kernel. Tốc độ cải thiện phụ thuộc cấu trúc dữ liệu và nút thắt.

[NVIDIA CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) · [Linux DMA API](https://docs.kernel.org/core-api/dma-api-howto.html)

## Ví dụ có lời giải

Một gói ghi số lượng bằng hai byte không dấu theo big-endian. Nhận `01 00`, lấy byte đầu nhân 256 rồi cộng byte sau, được 256. Nếu đọc theo little-endian, cùng gói cho kết quả 1. Cả hai giá trị đều nằm trong miền hợp lệ nên kiểm kiểu và kiểm tràn đều không phát hiện lỗi. Một fixture trao đổi phải ghi cả dãy byte lẫn kết quả mong đợi.

## Bài thực hành và tiêu chí kiểm chứng

Giải mã byte hai cách, so hai biểu diễn của một tên, xác định hai ca DST. Benchmark duyệt hàng/cột trên mảng đủ lớn, ghi layout, kích thước và máy.

**Đợt rà kỹ thuật:** Xác nhận giả định overflow của ngôn ngữ chọn, quy tắc timezone và điều kiện benchmark.

**Đề cương gốc:** [A03 — Biểu diễn dữ liệu và kiến trúc máy tính](../outline/a03-representations-hardware.md).
