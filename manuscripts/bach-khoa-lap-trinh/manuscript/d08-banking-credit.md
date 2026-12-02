# D08 — Core banking, tín dụng và open banking

## Bài toán mở đầu

Khách nhận hạn mức 100 triệu, dự kiến giải ngân 60 triệu. Kênh ngân hàng trả timeout khi thực hiện lệnh. Một ngày sau, khách cho bên thứ ba quyền xem số dư. Để bảo vệ tiền và dữ liệu, hệ thống lưu riêng mốc phê duyệt, giải ngân, tác động kế toán, hợp đồng và vòng đời consent.

## Từ cách cũ đến cách hiện đại

Core banking theo batch ưu tiên xử lý theo kỳ. Khi qua nhiều kênh, cần hợp đồng online, thông tin tài khoản cập nhật theo trạng thái và quyền chia sẻ rõ. Bản đồ capability giúp tách sổ và hệ thống quyết định khỏi kênh. Chuyển đổi còn phải giữ định danh nguồn và thời điểm tính số.

## D08.01 — Tài khoản, tiền gửi và cho vay

Mô hình sản phẩm mô tả điều được phép. Core ghi trạng thái tài khoản và thực hiện lịch và bút toán đã được xác nhận.

### D08.01.01 — Customer, account, product, deposit và interest

Customer là người hoặc tổ chức có quan hệ với ngân hàng. Product mô tả điều khoản mẫu, còn account giữ quan hệ theo hợp đồng với khách và phiên bản điều khoản áp dụng. Deposit có khoản tiền, ngày giá trị, ngày đáo hạn nếu có và lãi theo quy tắc. Dữ liệu ước tính lãi khác bút toán lãi đã phát sinh. Với tài khoản có giữ tiền, số dư khả dụng khác số trên sổ theo chính sách. Nếu điều khoản lãi đổi, tài khoản cũ có thể tiếp tục theo phiên bản cũ hoặc chuyển theo hợp đồng. Mọi sai khác cần truy tới sự kiện và tài liệu áp dụng.

[BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

### D08.01.02 — Origination, underwriting, disbursement và repayment

Origination nhận hồ sơ và mục đích. Underwriting xem dữ liệu chỉ đủ theo quyền, đánh giá theo chính sách, rồi lưu quyết định và giới hạn. Phê duyệt 100 triệu có thể đi kèm điều kiện. Disbursement 60 triệu là giao dịch riêng, với kiểm trước giải ngân, khoá thao tác lặp và bằng chứng. Lịch repayment tách gốc, lãi, phí và ngày theo hợp đồng. Khi khách trả tiền, cần mô hình thứ tự phân bổ và tình huống trả trước hoặc trả thiếu, dùng một fixture công bố chính sách thay vì suy từ ví dụ sang mọi khoản vay.

[BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

### D08.01.03 — Delinquency, collections, restructuring và write-off

Delinquency dựa vào ngày chốt, khoản đến hạn, số đã phân bổ và quy tắc tolerance hoặc ngày nghỉ nếu có. Collections theo dõi hành động, cam kết trả và các ràng buộc bảo vệ khách. Restructuring có thể đổi lịch và điều khoản từ một mốc, nên giữ lịch cũ cùng lý do. Write-off là xử lý tài chính theo chính sách, các nghĩa vụ liên quan còn tùy luật và hợp đồng. Khi tính báo cáo, đừng suy từ việc xóa khỏi một số dư sang việc xóa toàn bộ lịch sử khoản vay.

[BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

## D08.02 — Liên thông ngân hàng và quản trị báo cáo

Mở API và báo cáo cần ranh giới dữ liệu, nguồn gốc và trách nhiệm. Cơ chế chuẩn của từng thị trường có phạm vi riêng.

### D08.02.01 — Consent, account information và payment initiation

Open banking có thể cho phép truy vấn thông tin hoặc khởi tạo thanh toán theo quyền. Một consent lưu chủ thể, bên được cấp, phạm vi, tài khoản, mục đích, hiệu lực và sự kiện thu hồi. Kênh phải kiểm tra quyền truy cập ở thời điểm dùng theo profile. Khi thu hồi, định nghĩa thời điểm ngừng dữ liệu mới, dữ liệu đã chuyển và audit. Với payment initiation, quyền tạo lệnh và bằng chứng tiến trình của rail là các đối tượng riêng. Chuẩn UK đưa ví dụ về một hệ sinh thái, còn triển khai thật phải chọn đúng jurisdiction và phiên bản.

[Open Banking UK Standards](https://standards.openbanking.org.uk/)

### D08.02.02 — Regulatory reporting, liquidity và operational resilience

Báo cáo cần định nghĩa ngày hiệu lực, nguồn, biến đổi và người duyệt. Thanh khoản xem dòng tiền và tài sản khả dụng theo phạm vi và kỳ hạn phân tích. Khi báo cáo đổi định nghĩa, lưu phiên bản và cách đối chiếu với kỳ trước. Operational resilience xét dịch vụ trọng yếu, các phụ thuộc và cách phục hồi trong ca gián đoạn. Tạo kịch bản DR cho kênh chuyển tiền và theo dõi ảnh hưởng tới lệnh chưa rõ. Quy tắc số liệu và nghĩa vụ báo cáo chỉ có thể kết luận sau khi đối chiếu cơ quan quản lý và chính sách áp dụng.

[Basel Committee Standards](https://www.bis.org/committees/bcbs/standards)

## Duyệt hạn mức và giải ngân có hai thời điểm

Hồ sơ L1 được duyệt hạn mức 100 triệu, nhưng chỉ nhận một yêu cầu giải ngân 60 triệu. Kênh mất phản hồi sau khi core đã ghi nhận. Khi khách thử lại, kênh truy theo mã giải ngân cũ để xác định khoản 60 triệu, thay vì lập khoản mới. Trong ví dụ chưa có giao dịch khác, tổng gốc đã giải ngân là 60 triệu. Việc còn được rút thêm bao nhiêu cần kiểm điều kiện hợp đồng và các khoản giữ đang hiệu lực.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ hồ sơ vay `L-01` và timeline duyệt 100, giải ngân 60, một khoản trả và một lần tái cơ cấu. Cho biết mỗi lần cập nhật đi vào lịch khoản vay, sổ và report nào. Mô phỏng timeout giải ngân và dựng ca consent vừa bị thu hồi trong lúc ứng dụng đang đọc.

**Đợt rà kỹ thuật:** Kiểm tra sự khác nhau giữa chuẩn BIAN, profile Open Banking UK và khung quản lý đang dùng. Số tiền và chính sách ví dụ đều giả lập.

**Đề cương gốc:** [D08 — Core banking, tín dụng và open banking](../outline/d08-banking-credit.md).
