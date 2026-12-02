# Biên bản kiểm tra bản đọc thứ nhất

**Phạm vi.** Bản đọc tiếng Việt có sáu phần, 62 chương, 113 mục và 334 tiểu mục. Tác giả tiếp theo sửa từng chương trong `manuscript/`. Thứ tự ghép, số mục và các chương liên quan nằm trong [manifest](manifest.json).

| Đợt | Sản phẩm có thể kiểm tra |
| --- | --- |
| 1. Đề cương | Mỗi chương có một tệp phạm vi. Từng mục và tiểu mục có nguồn để tra cứu. [Mục lục](README.md) |
| 2. Bản thô | Có bản thảo theo từng mã, bài mở đầu, cơ chế, bài thực hành và điều kiện kiểm chứng. [Danh sách chương](dot-2.md) |
| 3. Biên tập nội dung | Nối kiến thức nền với câu hỏi của chương sau, làm rõ trường hợp biên và tách trách nhiệm giữa API, kho, sổ và dịch vụ thanh toán. [Bản đồ ranh giới](phu-luc-tra-cuu.md) |
| 4. Giọng văn và minh họa | Mỗi chương có ví dụ riêng. Hình B06-1 theo dấu vòng đời màn hình Android. Bảng D05-1 đối chiếu tồn vật lý với lượng khả dụng. Hình D07-1 giải thích hai thông báo cùng xác nhận một khoản thu. Các hình do nhóm biên soạn dựng cho tình huống tổng hợp. |
| 5. Rà kỹ thuật | Đối chiếu nguồn gốc ở các điểm dưới đây, chạy thử nghiệm SQL và kiểm các kết quả mẫu bằng mã. Phạm vi bằng chứng phụ thuộc từng bài. |
| 6. Soát bản ghép | Kiểm thứ tự mã, liên kết mục lục, liên kết chương liên quan, số nguồn tiểu mục và khả năng tái tạo bản đọc từ cùng bộ tệp. Năm tình huống T01–T05 có lời giải và dữ liệu thử. [Bản ghép](bach-khoa-lap-trinh.md) |

## Những điểm đã đối chiếu

- **B06.** Khi Activity được tạo lại do đổi cấu hình, ViewModel còn trong cùng phạm vi sở hữu có thể giữ trạng thái và công việc đang thực hiện. Sơ đồ đặt yêu cầu tải vào ViewModel và để Activity mới quan sát. Khôi phục sau khi hệ điều hành kết thúc cả tiến trình là bài toán khác. [Android Developers — ViewModel](https://developer.android.com/topic/libraries/architecture/viewmodel)
- **B08.** Lịch hai phiên được chạy trên PostgreSQL 16.16. Repeatable Read cho phép cả hai người rời ca trong lịch thử. Serializable hủy một giao dịch. Khi chạy lại cần đọc và xét điều kiện nghiệp vụ từ đầu giao dịch. [PostgreSQL 16 — Transaction Isolation](https://www.postgresql.org/docs/16/transaction-iso.html)
- **D05, D07.** EPCIS mô tả sự kiện truy xuất qua các ứng dụng. Chính sách giữ hàng của bảng D05-1 là giả định riêng của kho mẫu. Tài liệu Stripe nêu cả sự kiện được gửi lại và hai đối tượng Event riêng có thể cùng liên quan đến một đối tượng nghiệp vụ. Ví dụ C9 dùng khóa chống ghi nhận tiền trùng theo phạm vi tài khoản và nhà cung cấp. [GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [Stripe — Webhooks](https://docs.stripe.com/webhooks)
- **E06, E07.** Tài liệu thư mục UNECE cung cấp cấu trúc interchange và các segment dịch vụ. Bản thảo dùng đường dẫn đến phần tài liệu này. Với hộp thoại, hướng dẫn WAI cho phép chuyển focus tới vị trí hợp lý trong luồng tác vụ khi phần tử mở hộp thoại đã bị xóa. [UNECE — EDIFACT](https://service.unece.org/trade/untdid/texts/d426_d.htm) · [WAI — Dialog Modal Pattern](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)

## Kiểm chứng lại

Từ thư mục gốc dự án, chạy hai lệnh dưới đây với Python 3.10 trở lên. Trên macOS có thể dùng `python3` thay cho `python`. Bước đầu tạo lại bản ghép. Bước sau so nội dung ghép với bản chương, kiểm mã, liên kết, nguồn tiểu mục và chạy các bộ dữ liệu tổng hợp trong bộ nhớ.

```sh
python docs/book/ghep-sach.py
python docs/book/kiem-tra.py
```

Các phép thử gồm tìm kiếm nhị phân, thứ tự byte, tối ưu theo giờ nguyên, hàng đợi, tỷ lệ lỗi, độ chính xác của tìm kiếm, tồn kho, định mức vật tư, bộ đệm và phân vị. T01–T05 kiểm các kết quả cốt lõi bằng SQLite hoặc dữ liệu Python. T05 kiểm điều kiện chọn tài liệu, chưa đo chất lượng trả lời của một mô hình triển khai.

Các bài thực hành về thiết bị, cloud, sandbox thanh toán và quy trình theo từng quốc gia còn tùy cấu hình triển khai. Chỉ dẫn cuối chương cho biết bằng chứng cần thu khi áp dụng. Bản đọc đã được soát cấu trúc toàn bộ và kiểm chứng kỹ thuật theo mẫu. Các quy tắc lương, phí, thuế và hạn mức giả lập chỉ dùng để tái hiện bài tập. [Biên bản nguồn của đề cương](ra-soat.md)

## Vòng đọc ngày 02/12/2026

- **Giáo sư.** Rà ví dụ có lời giải ở 62 chương và chọn các lập luận cần làm rõ. A07 phát biểu bất biến của tìm kiếm biên, gồm trường hợp không có đáp án. A08 chứng minh hai chi phí tối ưu khi giờ thuê liên tục hoặc nguyên. B08 giải thích dữ kiện được đọc lại sau lỗi `40001`. T01 kiểm riêng số thông báo, số khoản thu và phạm vi tài khoản. Các thử nghiệm Python và SQLite kiểm kết quả trên dữ liệu giả lập.
- **Độc giả.** Thử lối vào theo lời mở đầu, đọc theo phần, tra bằng mã và chuyển tới chương liên quan. Bản HTML có một trang cho mỗi chương, liên kết theo mã mục và tiểu mục, và bản ảnh của hai sơ đồ có mô tả thay thế.
- **Người học.** Giải T01–T05 từ dữ kiện trong đề, sau đó thay một điều kiện để thử cách suy luận. Các lời giải thu gọn mặc định. T05 chấm riêng khả năng chọn nguồn và khả năng rút ra đáp án đúng điều khoản.
