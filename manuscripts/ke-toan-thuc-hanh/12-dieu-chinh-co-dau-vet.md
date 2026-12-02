**Đầu ra.** Từ bản chốt tháng của thư viện Mộc, lập hai chứng từ điều chỉnh, đối chiếu số trước và sau, rồi bàn giao bộ hồ sơ có thể truy ngược. Đơn vị là nghìn đồng. Bài tiếp nối [K11](11-dat-cho-va-nhan-truoc.md), bỏ qua thuế và các dòng ngoài phạm vi.

## K12.01 · Khởi đầu bằng chứng từ và tình trạng kỳ

Bản nháp đã khóa nội bộ ghi ngân hàng 816, phải nhận cổng 84, nhận trước 120, doanh thu 780 và phí 0. Phát hiện hai lỗi: một lượt chưa phục vụ 60 đã ghi vào doanh thu, và bảng cổng ghi phí 24 nhưng sổ chưa phản ánh. Tổng tài sản bản nháp là 900, bằng 120 + 780. Bảng vẫn cân dù số từng tài khoản sai. Để tìm lỗi, mở vết đặt chỗ, trạng thái cung cấp theo thời gian, batch của cổng, bản đã khóa và người được phép lập hoặc duyệt điều chỉnh.

Luật Kế toán Điều 27 quy định giữ dấu vết khi sửa sổ. Với sổ điện tử, văn bản quy định phương pháp ghi điều chỉnh bằng chứng từ điều chỉnh. Điều này cũng phân biệt thời điểm phát hiện trước và sau khi báo cáo tài chính năm đã nộp cho cơ quan có thẩm quyền. Bài này giả sử mới khóa báo cáo quản trị tháng, chưa xử lý báo cáo năm. Khi áp dụng thực tế cần tra văn bản, chế độ và tình trạng kỳ theo đúng chủ thể. [Công báo, Luật Kế toán, Điều 27](https://congbaocdn.chinhphu.vn/180507251028987904/2026/3/31/469126-1774925150_v1_1774926294_signed.pdf#page=15)

## K12.02 · Điều chỉnh đúng đối ứng

| Mã | Căn cứ | Ghi Nợ | Ghi Có |
|---|---|---|---|
| DC-01 | Lượt chưa hoàn thành nhưng bản trước đã ghi doanh thu | Doanh thu 60 | Nhận trước 60 |
| DC-02 | Báo cáo cổng có phí 24 | Chi phí thanh toán 24 | Phải nhận cổng 24 |

Trong bài, DC-01 giảm doanh thu từ 780 còn 720, tăng nhận trước từ 120 lên 180. DC-02 giảm phải nhận còn 60, tăng chi phí lên 24. Ngân hàng giữ 816. Tổng tài sản 876; phía nghĩa vụ và kết quả là 180 + 720 − 24 = 876. Cả hai số khớp với cầu nối ở K11.

Ghi ngày phát hiện, kỳ kinh tế, ngày ghi điều chỉnh, tài khoản, lý do, ID nguồn và người duyệt. Phiếu điều chỉnh chỉ đúng khi chi tiết sổ phụ cũng tốt. Khoản nhận trước tăng phải gắn với đúng lượt. Phí giảm công nợ phải gắn đúng batch để ngày sau đối soát được. Nếu cần phát hành lại báo cáo quản trị, ghi phiên bản, đối tượng đã nhận bản cũ và thay đổi. Giữ quyền xem chứng từ phù hợp, đặc biệt với tệp chứa thông tin khách.

## K12.03 · Chứng từ đến muộn chưa đủ để gọi là lỗi

Hỏi điều gì đã xảy ra ở ngày chốt và lúc đó có căn cứ nào. Một biên bản đến ngày hôm sau có thể chứng minh dịch vụ đã hoàn thành trước chốt. Một dịch vụ thật sự hoàn thành sau chốt nằm ở kỳ sau theo giả định bài. Một ước tính dựa vào dữ liệu hợp lý có thể đổi khi có thông tin mới. Trường hợp cuối cần tra cách xử lý ước tính theo chế độ áp dụng thay vì tự động đảo bút toán của kỳ đã lập.

### Bài K12-E1 · Đối chiếu số nháp trước khi sửa

Tính tổng tài sản và tổng nghĩa vụ cộng kết quả của bản nháp. Vì sao cân được chưa đủ?

<details>
<summary>Lời giải K12-E1</summary>

Ngân hàng 816 cộng phải nhận 84 bằng 900. Nhận trước 120 cộng doanh thu 780, chưa có phí, cũng bằng 900. Một ghi nhận doanh thu sớm chuyển số giữa nghĩa vụ và kết quả, còn thiếu phí làm tài sản và kết quả cùng cao 24. Kiểm chứng từ độc lập và trạng thái cung cấp để nhận ra hai lỗi.

</details>

### Bài K12-E2 · Phân biệt đảo sai kỳ và thu tiền

Giả sử DC-01 đã ghi. Ngân hàng cần thay đổi bao nhiêu và sổ chi tiết nào phải đổi?

<details>
<summary>Lời giải K12-E2</summary>

Ngân hàng giữ 816. Khoản 60 chỉ chuyển từ doanh thu về nhận trước vì dịch vụ chưa cung cấp. Sổ theo từng lượt cần phản ánh nghĩa vụ của đúng khách và mốc dự kiến cung cấp. Đến lúc thực hiện đủ điều kiện mới xét ghi lại doanh thu hoặc xử lý hoàn nếu có.

</details>

### Bài K12-E3 · Phát hiện sau khi đã nộp năm

Lỗi tương tự được phát hiện sau mốc nộp báo cáo tài chính năm. Người lập đề xuất áp dụng lại nguyên quy trình sửa báo cáo tháng. Viết ba mục cần làm rõ.

<details>
<summary>Lời giải K12-E3</summary>

Xác định chính xác kỳ sai và mốc đã nộp. Tra khoản tương ứng của Điều 27 và chế độ áp dụng để xác định kỳ ghi điều chỉnh, thuyết minh và nghĩa vụ liên quan. Định lượng ảnh hưởng, trình người có thẩm quyền, giữ chứng từ điều chỉnh và tài liệu đã phát hành. Bài tháng chỉ minh họa đường đối chiếu nội bộ.

</details>
