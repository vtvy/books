# D02 — Kế toán, treasury và kiểm soát tài chính

## Bài toán mở đầu

Cửa hàng nhận 60 hộp và có hóa đơn của nhà cung cấp. Vài ngày sau, ngân hàng ghi có doanh thu ròng 98.000 đồng sau khi trừ phí. Chủ cửa hàng muốn biết còn nợ bao nhiêu, đã dùng ngân sách phòng ban đến đâu và số nào được phép sửa sau kỳ khóa. Cần ba loại bằng chứng: chứng từ nguồn, bút toán cân bằng và đối soát với hệ thống bên ngoài.

## Từ cách cũ đến cách hiện đại

Ghi chép tiền thu và trả thường đủ để theo dõi tiền mặt cá nhân. Doanh nghiệp còn cần biết quyền và nghĩa vụ đã phát sinh, tài sản còn lại và lý do mỗi số dư. Double-entry dùng một mô hình cân bằng để theo nhiều tài khoản. Hệ thống hiện đại kết hợp sổ phụ, quy tắc ghi sổ, kỳ và đối soát để số liệu có thể xác minh khi phát sinh ở nhiều mô-đun.

## D02.01 — Ledger, GL và vòng kế toán

Journal ghi thay đổi theo nguồn và thời điểm. Báo cáo dựa trên bút toán đã được công nhận và lược đồ tài khoản có nghĩa.

### D02.01.01 — Chart of accounts, debit/credit và journal posting

Chart of accounts định nghĩa loại tài khoản và cấu trúc báo cáo. Bút toán có thể gồm nhiều dòng Nợ hoặc Có. Giả sử tiền từ PSP về ngân hàng 98.000 và phí 2.000, tổng bên Nợ của ngân hàng và chi phí lên 100.000. Có 100.000 trên tài khoản phải thu từ PSP để tất toán khoản chờ. Thuật ngữ Nợ/Có là quy ước vị trí, ảnh hưởng tăng giảm tùy loại tài khoản. Hệ thống ghi mỗi dòng cùng pháp nhân, sổ, tài khoản, số tiền theo đơn vị tiền đã quy ước, chiều nghiệp vụ và nguồn gốc. Xác nhận tổng Nợ bằng tổng Có trong phạm vi ghi sổ đã định nghĩa, rồi lưu cả bút toán nguyên tử.

[OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)

### D02.01.02 — AP/AR, accrual, kỳ, reversal và trial balance

AP quản lý phải trả theo nhà cung cấp và chứng từ. AR quản lý khoản phải thu theo khách và hạn. Sổ phụ giữ chi tiết, còn GL ghi nhận ở mức thích hợp cho báo cáo. Với accrual, nghĩa vụ có thể phát sinh trước khi chi tiền. Hóa đơn đến muộn có thể tất toán khoản đã trích nếu quy trình cho phép. Kỳ khóa ngăn ghi tự do vào giai đoạn đã lập báo cáo. Sửa sai theo chính sách bằng reversal có tham chiếu và bút toán mới. Trial balance giúp phát hiện lệch tổng; một lựa chọn sai tài khoản vẫn có thể cân, nên còn cần đối chiếu sổ phụ và chứng từ.

[OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)

### D02.01.03 — Revenue recognition, chi phí, tài sản và khấu hao

Thời điểm nhận đơn, giao hàng, xuất hóa đơn và thu tiền có thể khác. Quy định ghi nhận doanh thu và chi phí áp dụng theo chuẩn và hợp đồng, nên ví dụ cần tách các sự kiện này. Với tài sản 12.000.000 đồng, giả định giá trị còn lại bằng 0, khấu hao đường thẳng 12 tháng đủ kỳ thì lịch có thể gồm 12 khoản một triệu. Lịch là kế hoạch tính. Journal entry là việc đăng sổ cho kỳ cụ thể và có quy tắc xử lý bỏ dở, chạy lặp và điều chỉnh. Luật thay đổi phương pháp, thời điểm bắt đầu hoặc giá trị còn lại khác theo trường hợp, hãy mô hình hóa phiên bản và quyết định thay đổi.

[IFRS Issued Standards](https://www.ifrs.org/issued-standards/list-of-standards/)

## D02.02 — Tiền, ngân sách và kiểm soát

Số dư sổ kế toán, số dư ngân hàng và số đã cam kết dùng ngân sách thường khác về mục đích và thời gian.

### D02.02.01 — Bank statement, đối soát, tiền mặt và ngoại tệ

Bank statement chứa chuyển động theo góc nhìn ngân hàng. Đối soát ghép mã và số tiền với ledger và phân biệt phí, thời điểm hoặc giao dịch còn chờ. Nhà cung cấp muốn nhận 100 nhưng ngân hàng ghi 98 vì phí, hoặc hai chuyển động được gom thành một khoản. Mô hình nên hỗ trợ nhiều-nhiều và yêu cầu giải thích khi match dựa vào số tiền hoặc ngày thay vì định danh chắc chắn. Với ngoại tệ, lưu số tiền nguyên tệ, số theo đồng tiền chức năng, tỷ giá và ngày. Chênh tỷ giá giữa lúc ghi nhận và thanh toán được xử lý theo chính sách báo cáo áp dụng.

[Odoo Accounting](https://github.com/odoo/documentation/blob/19.0/content/applications/finance/accounting.rst) · [OpenStax Managerial Accounting](https://openstax.org/details/books/principles-managerial-accounting)

### D02.02.02 — Budget, commitment, cost center và budget-vs-actual

Budget là hạn mức hoặc kế hoạch theo kỳ và chiều như cost center. Commitment là nghĩa vụ đã đặt hoặc giữ ngân sách, actual là khoản đã ghi theo nguồn dữ liệu báo cáo. Với PO 100, nhận và ghi actual 60, nếu commitment ban đầu là 100 và được giải phóng theo phần đã ghi, phần cam kết mở còn 40. Báo cáo cộng actual và cam kết mở theo chính sách để tránh cộng trùng. Khi đổi cost center hoặc giải phóng PO, giữ dự liệu về thời điểm hiệu lực. Người sử dụng phải biết số nào cập nhật ngay và số nào chỉ chốt khi cuối kỳ.

[Odoo Accounting](https://github.com/odoo/documentation/blob/19.0/content/applications/finance/accounting.rst) · [OpenStax Managerial Accounting](https://openstax.org/details/books/principles-managerial-accounting)

### D02.02.03 — E-invoice, tax code, hiệu lực và audit

Hóa đơn điện tử có định danh, trạng thái phát hành và lịch sử điều chỉnh hoặc hủy riêng. Một tax code nên có phạm vi áp dụng, thời điểm hiệu lực và thông tin làm tròn theo chính sách. Lưu dữ kiện dùng để tính cùng mã phiên bản, để lần tra cứu sau tái hiện đúng kết quả. Quy trình phát hành còn phải biết nơi nhận phản hồi, trạng thái chưa rõ và cách gửi lại tránh tạo chứng từ mới ngoài ý muốn. Chuẩn trao đổi UBL giúp mô tả cấu trúc; yêu cầu pháp lý, nội dung và thủ tục áp dụng cần đọc ở phạm vi luật cụ thể.

[OASIS UBL](https://docs.oasis-open.org/ubl/os-UBL-2.3/UBL-2.3.html) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

## Lần theo 2.000 đồng phí

Bên thu hộ còn nợ cửa hàng 100.000 đồng. Sao kê ghi tăng 98.000 đồng và báo cáo PSP xác nhận phí 2.000 đồng. Bút toán trong ví dụ ghi Nợ tiền gửi 98.000, Nợ chi phí 2.000 và Có phải thu PSP 100.000. Số phải thu được tất toán. Nếu sao kê cũng là 98.000 nhưng chưa có bằng chứng về phí, giữ 2.000 là chênh lệch đang điều tra. Hai phép cộng bằng nhau chưa đủ xác nhận ý nghĩa của từng dòng.

## Bài thực hành và tiêu chí kiểm chứng

Lập bút toán cho tình huống PSP 100.000, phí 2.000 và tiền ròng 98.000. Thử một reversal trong kỳ kế tiếp và kiểm tra tổng Nợ/Có, số dư phải thu PSP, truy vết nguồn. Với PO 100, nhận 60, trình bày commitment mở và actual theo quy ước đã tuyên bố.

**Đợt rà kỹ thuật:** Nhờ người có chuyên môn rà sơ đồ tài khoản, cách ghi nhận và các tình huống kỳ khóa. Mọi số liệu mẫu là giả lập.

**Đề cương gốc:** [D02 — Kế toán, treasury và kiểm soát tài chính](../outline/d02-finance-accounting.md).
