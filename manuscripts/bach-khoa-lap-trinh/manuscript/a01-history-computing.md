# A01 — Lịch sử máy tính và tư duy tính toán

## Bài toán mở đầu

Bạn cần giải quyết tranh chấp đặt phòng cho một nhóm. Lịch viết tay có thể giải quyết từng trường hợp, nhưng nếu muốn giao việc cho máy, điều gì phải trở thành dữ liệu và điều gì phải trở thành quy tắc? Câu hỏi tương tự đã đi qua nhiều thế hệ máy tính.

## Từ cách cũ đến cách hiện đại

Máy cơ học thực hiện thao tác qua bố trí vật lý. Máy được cấu hình bằng dây hoặc bảng nối có thể đổi công việc nhưng cần thiết lập lại. Chương trình được lưu trong bộ nhớ làm tổ chức lệnh linh hoạt hơn. Chia sẻ thời gian, máy cá nhân và mạng mở rộng người có thể chạy chương trình và cách các máy phối hợp.

## A01.01 — Lịch sử của khả năng lập trình

Nhìn lịch sử theo việc thay chương trình, phân phối tài nguyên và kết nối người dùng.

### A01.01.01 — Từ máy tính cơ học đến chương trình lưu trữ

Cơ cấu bánh răng hay thanh truyền mô tả một phép tính qua vật lý. Với máy điện tử cấu hình bằng kết nối, chuẩn bị bài mới tốn thời gian đặt lại điều khiển và kiểm tra dây. Kiến trúc chương trình lưu trữ cho phép lệnh được biểu diễn và giữ trong bộ nhớ, rồi bộ xử lý lần lượt nạp và giải mã. Từ đó, việc thay thuật toán thường đổi dữ liệu lệnh thay vì đổi một phần phần cứng. Lịch sử có nhiều thiết kế chồng lấn. Tập trung vào khác biệt nguyên lý, vì mốc “đầu tiên” phụ thuộc thiết bị và tiêu chí.

[Computer History Museum](https://www.computerhistory.org/timeline/)

### A01.01.02 — Time-sharing, PC và Internet

Batch ưu tiên nhiều công việc chạy nối tiếp và người dùng nhận kết quả sau. Time-sharing chia tài nguyên để các phiên tương tác nhận cơ hội xử lý tương đối nhanh. PC đưa quyền chạy và lưu trữ về cá nhân, còn Internet tạo khả năng gửi dữ liệu theo giao thức giữa máy. Mỗi bước đổi chi phí và điểm nghẽn: thiết lập batch, chờ CPU chia sẻ, triển khai trên nhiều thiết bị hoặc độ trễ và ranh giới tin giữa các máy. Nhiều mô hình cùng tồn tại vì batch vẫn phù hợp cho công việc không cần phản hồi ngay.

[Computer History Museum](https://www.computerhistory.org/timeline/)

Một quy tắc đặt phòng có thể chạy bằng tay, trên máy cá nhân hoặc ở dịch vụ mạng. Thử viết quy tắc trước khi chọn máy thực thi nó.

## A01.02 — Mô hình bài toán và thuật toán

Tư duy tính toán chuyển một nhu cầu thành biểu diễn và quy tắc có thể kiểm tra.

### A01.02.01 — Abstraction, decomposition và representation

Abstraction giữ chi tiết đủ cho quyết định. Lịch đặt phòng có thể tách Phòng, Khoảng thời gian, Người được quyền và Booking. Decomposition chia thành kiểm dữ liệu, tìm xung đột và ghi quyết định. Representation chọn khoảng nửa mở `[start, end)` để hai ca nối nhau đúng biên. Nêu rõ giả định như mỗi ca theo một múi giờ và phòng có mã ổn định. Nếu dashboard chỉ cần tỉ lệ sử dụng, phần data có thể dùng phép tổng hợp riêng mà vẫn truy lại lịch gốc.

[ACM CS2023](https://csed.acm.org/knowledge-areas/)

### A01.02.02 — Input, output, invariant và counterexample

Input của hàm kiểm đặt phòng gồm phòng, khoảng và tập các booking đang chiếm chỗ. Output có thể là chấp nhận hoặc một lý do từ chối có cấu trúc. Invariant là hai booking đã xác nhận cùng một phòng không phủ nhau. Counterexample là ca 10–11 cùng phòng với ca 10:30–11:30, nhằm bác quy tắc chỉ kiểm hai giờ bắt đầu trùng. Ca 11–12 cạnh 10–11 kiểm biên hợp lệ. Một chương trình có thể chạy không lỗi và vẫn vi phạm đặc tả, nhất là khi hai lần kiểm xảy ra đồng thời.

[ACM CS2023](https://csed.acm.org/knowledge-areas/)

## Ví dụ có lời giải

Phòng P có lịch 09:00–10:00. Với quy ước khoảng nửa mở, hai khoảng giao nhau khi đầu của mỗi khoảng nhỏ hơn cuối của khoảng kia. Yêu cầu 10:00–10:30 được nhận vì 10:00 < 10:00 sai. Yêu cầu 09:59–10:30 bị từ chối vì cả hai phép so sánh đều đúng. Còn khi hai người cùng đặt lúc 10:00, phép so sánh đúng vẫn cần một cơ chế phối hợp lúc ghi. B08 phân tích tình huống này ở tầng giao dịch.

## Bài thực hành và tiêu chí kiểm chứng

Viết đặc tả 1 trang cho lịch đặt phòng và bốn ví dụ, gồm ca liền nhau, trùng giữa khoảng, hai phòng khác nhau và thời gian không hợp lệ. Dùng timeline ngắn để nối ba thế hệ máy với mức thay đổi ở việc nạp chương trình.

**Đợt rà kỹ thuật:** Đối chiếu các mốc lịch sử với Computer History Museum trước khi gắn một phát minh với phát biểu về thứ tự.

**Đề cương gốc:** [A01 — Lịch sử máy tính và tư duy tính toán](../outline/a01-history-computing.md).
