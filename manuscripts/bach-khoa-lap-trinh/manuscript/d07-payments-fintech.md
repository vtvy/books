# D07 — Fintech, thanh toán, ví và đối soát

> Sau chương này, bạn có thể theo dấu một khoản thanh toán từ yêu cầu đến đối soát, lập state machine cho những trạng thái có thể lệch nhau và xác định bằng chứng của mỗi lần ghi nhận tiền.

## Bài toán mở đầu

Đơn `ORD-01` có số phải trả là 100.000 đồng. Ứng dụng gửi yêu cầu thanh toán và hết thời gian chờ. Khách chưa biết tiền có bị giữ hoặc trừ hay chưa. Hệ thống nhận webhook xác nhận sau đó hai lần. Cuối ngày, PSP báo giao dịch 100.000 đồng, phí 2.000 đồng và số tiền ròng là 98.000 đồng. Người trực phải trả lời ba câu khác nhau. Đơn đã hoàn tất thanh toán chưa? Một hiệu ứng kinh tế hay hai đã xảy ra? Khoản ngân hàng ghi có khớp với nghĩa vụ dự kiến hay chưa? Trả lời được cả ba cần phân biệt đối tượng và bằng chứng.

## Từ tiền mặt và batch đến thanh toán có phản hồi liên tục

Với tiền mặt tại quầy, giao hàng và nhận tiền có thể diễn ra gần nhau. Khi bán từ xa, người mua, người bán, ngân hàng và nhà cung cấp dịch vụ cập nhật ở các hệ thống khác nhau. File batch giúp trao đổi và đối soát nhiều giao dịch theo kỳ, nhưng thông tin đến chậm. API giảm thời gian nhận phản hồi, webhook cho hệ thống biết khi trạng thái đổi. Dù dùng giao diện thời gian thực, trạng thái của giao dịch, phần hàng, bút toán và tiền thực về vẫn có thể đến ở những thời điểm khác nhau. Thiết kế hữu ích giữ từng trạng thái và nối chúng bằng định danh đối soát.

## D07.01 — Luồng thanh toán và bảo vệ thông tin

### D07.01.01 — Gateway, PSP, acquirer, issuer, card và QR

Một bên bán thu tiền từ khách. Gateway cung cấp điểm tích hợp nhận yêu cầu thanh toán. PSP (payment service provider) có thể gom nhiều chức năng như tiếp nhận, định tuyến, xử lý và cung cấp báo cáo. Trong luồng thẻ, acquirer phục vụ bên bán hoặc phía chấp nhận thẻ. Issuer là bên phát hành công cụ thanh toán cho khách. Các vai trò logic có thể do cùng một tổ chức hoặc nhiều tổ chức thực hiện. Sơ đồ phải tách vai trò để có thể giải thích ai quyết định, ai nhận thông điệp và ai chịu trách nhiệm đối với số liệu.

QR là một cách chuyển thông tin khởi tạo, chẳng hạn định danh bên nhận và dữ liệu giao dịch, tùy chuẩn hoặc hệ thống. Hãy tách bước quét mã khỏi rail dùng để chuyển tiền và khỏi thời điểm hoàn tất. Khi thiết kế tích hợp, giảm dữ liệu thanh toán nhạy cảm đi qua các bước do ứng dụng kiểm soát, mô tả bên nào lưu hoặc xử lý, rồi xác nhận nghĩa vụ với bên vận hành và tiêu chuẩn áp dụng. [EMVCo — Technologies](https://www.emvco.com/emv-technologies/) · [PCI SSC — Document Library](https://www.pcisecuritystandards.org/document_library/)

### D07.01.02 — Authorize, capture, settle, refund và chargeback

Trong một luồng thẻ có authorize và capture tách biệt, authorization là quyết định cho phép giao dịch theo điều kiện của rail, thường có giữ hạn mức hoặc số tiền. Capture xác nhận khoản cần thu theo điều kiện đã được cho phép. Một số sản phẩm gộp hai bước hoặc có chính sách khác về số lần capture và hạn xử lý. Clearing thiết lập hoặc trao đổi các nghĩa vụ. Settlement hoàn tất việc chuyển tiền giữa các bên theo cơ chế rail. Sau đó, payout có thể chuyển số tiền ròng từ bên cung cấp dịch vụ về tài khoản nhận của merchant.

Refund là một hành động hoàn tiền có tham chiếu đến giao dịch gốc. Chargeback thuộc quy trình tranh chấp và có thể có tác động đến số dư hoặc khoản phải trả. Tùy rail, biểu diễn các nhánh bằng các đối tượng khác nhau. Trong mô hình của chương, payment attempt giữ kết quả authorize/capture, refund là bản ghi có số tiền và trạng thái riêng, còn dispute có timeline và chứng cứ. Một cột `order.status` khó cung cấp đủ thông tin để đối soát các trạng thái này. [Stripe — Payment Intents](https://docs.stripe.com/payments/payment-intents)

### D07.01.03 — Idempotency, duplicate webhook và reconciliation

Khi callback ứng dụng báo timeout, ghi trạng thái “chưa xác định kết quả” và tìm bằng chứng tiếp theo qua truy vấn, webhook hoặc báo cáo. Tạo `payment_attempt_id` cho một ý định nghiệp vụ cụ thể. Nếu phải gửi lại cùng thao tác bên PSP, dùng cùng khóa idempotency theo hợp đồng của PSP và bảo toàn nội dung yêu cầu. Cần phân biệt một lần thử lại do đường truyền lỗi với một lần thanh toán mới theo chủ ý của khách.

Đầu nhận webhook cần kiểm tra chữ ký theo yêu cầu của nhà cung cấp, lưu định danh sự kiện, rồi xử lý có thể chạy lại. Nếu hai event khác mã cùng xác nhận một capture, chỉ chống trùng theo mã event vẫn có thể ghi nhận tiền hai lần. Bảo vệ nghiệp vụ bằng khóa duy nhất hoặc kiểm tra chuyển trạng thái dựa trên mã capture có thẩm quyền, trong cùng transaction với tác động ở DB. Giữ dữ liệu sự kiện đủ để điều tra nhưng giới hạn quyền và thời gian lưu theo chính sách. [Stripe — Idempotent Requests](https://docs.stripe.com/api/idempotent_requests) · [Stripe — Webhooks](https://docs.stripe.com/webhooks)

Trong ca mở đầu, đối chiếu mã tham chiếu, tiền tệ, số gộp, phí, tiền ròng, trạng thái và ngày ghi có. Khoản 98.000 đồng có thể khớp hoàn toàn khi phí 2.000 đồng đã được xác minh. Xếp chênh lệch theo loại, chẳng hạn thiếu bản ghi, sai số tiền, sai tiền tệ, khác kỳ hoặc trạng thái còn chờ. Mỗi chênh lệch cần hành động tiếp theo, người chịu trách nhiệm và bằng chứng đóng.

## D07.02 — Ví, chuyển tiền và kiểm soát rủi ro

### D07.02.01 — Wallet, balance availability, limit và payout

Số dư đã ghi nhận (posted balance) lấy từ các bút toán đã được công nhận theo chính sách sản phẩm. Số dư khả dụng (available balance) dùng để quyết định khách có thể cam kết thêm bao nhiêu. Ví dụ giả lập có 120.000 đồng đã ghi nhận, 30.000 đang giữ và 10.000 chưa khả dụng. Nếu hai khoản giảm khả dụng này thuộc hai nhóm không chồng lấp, số khả dụng là 80.000 đồng. Khi khoản giữ được dùng để ghi nợ, hệ thống cập nhật khoản giữ và số dư theo một quy trình nhất quán để tránh tính giảm hai lần. Dữ liệu mỗi sản phẩm nên kèm định nghĩa công thức và nguồn số liệu.

Giới hạn giao dịch có thể phụ thuộc khách, phương thức, chu kỳ và luật áp dụng. Hạn mức cùng số tiền giữ phải được kiểm tra và cập nhật trong ranh giới ghi phù hợp để hai yêu cầu đồng thời không cùng tiêu một khoản tiền. Sau khi payout được yêu cầu, còn cần theo dõi xác nhận, khoản trả lại và mã bên ngoài. Dùng bút toán bù cho thay đổi đã ghi nhận để giữ đường kiểm tra lịch sử. [Stripe — Connect](https://docs.stripe.com/connect) · [ISO 20022 — Message Definitions](https://www.iso20022.org/iso-20022-message-definitions)

### D07.02.02 — Thanh toán tức thời, clearing và settlement

Một lệnh chuyển tiền nội bộ có mã `transfer_id`. Khi gửi qua rail, nó có thể phát sinh nhiều message với vòng đời riêng. Lưu mã message, mã liên kết, mốc thời gian và loại phản hồi để xác định thông điệp nào là nhận yêu cầu, xác nhận xử lý hoặc thông báo kết quả. ISO 20022 cung cấp mô hình và các định nghĩa thông điệp theo miền. Profile của từng rail quy định thông điệp nào dùng, trường nào bắt buộc, trạng thái nào có ý nghĩa và cách xử lý thời điểm không rõ kết quả.

Một rail tức thời giảm thời gian xử lý trong phạm vi dịch vụ. Các bước kiểm soát, thông báo và đối soát của ứng dụng vẫn có lịch riêng. Nếu cửa hàng dựa vào phản hồi để giao hàng, cần ghi rõ phản hồi nào đủ bằng chứng, chính sách khi lỗi liên lạc và cách xử lý khi báo cáo sau đó khác dự kiến. FedNow minh họa một hệ thống cụ thể và không đại diện cho cơ chế pháp lý hoặc hợp đồng của mọi rail. [ISO 20022 — Message Definitions](https://www.iso20022.org/iso-20022-message-definitions) · [Federal Reserve — FedNow](https://www.frbservices.org/financial-services/fednow-service/)

### D07.02.03 — KYC/AML, fraud screening và human review

Quy trình KYC xác minh danh tính hoặc thông tin cần thiết trong phạm vi áp dụng. Kiểm soát AML theo dõi rủi ro tài chính bất hợp pháp theo chính sách của tổ chức và khung pháp lý. Fraud screening đánh giá rủi ro gian lận của hoạt động cụ thể. Một giao dịch có thể cần điều tra vì thông tin thiếu dù hệ thống chưa thấy thiệt hại. Luồng có người duyệt cần cho thấy lý do chuyển ca, dữ kiện và phiên bản quy tắc có tại thời điểm tính điểm, người quyết định và trạng thái xử lý. Dữ liệu hồ sơ nên có quyền theo vai trò, giới hạn xuất dữ liệu và thời hạn lưu theo quy định áp dụng.

Với ví dụ giả lập, chọn chính sách cho phép, tạm giữ để duyệt hoặc từ chối, rồi xác định yêu cầu phối hợp giữa ca rủi ro và payment attempt. Ghi lý do nội bộ theo mã có thể phân tích. Tách nội dung gửi cho khách theo quy định và chính sách. Yêu cầu cụ thể nào đến từ luật cần được đối chiếu với thẩm quyền, pháp nhân, sản phẩm và thời gian hiệu lực trong đợt rà kỹ thuật. [FATF — Recommendations](https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html)

## Hai webhook, một lần nhận tiền

Lần nhận thứ nhất mang event E1 và capture C9 cho 100.000 đồng. Lần thứ hai mang E2 nhưng cũng mô tả C9. Lưu cả hai sự kiện giúp điều tra lịch gửi. Ở ranh giới ghi nhận khoản thu, khóa theo nhà cung cấp, tài khoản và mã C9 chỉ cho một tác động. Bảng đối soát kỳ này có một khoản gross 100.000, phí 2.000 và net 98.000. Nếu chỉ chống trùng bằng E1/E2, sổ có thể ghi gross 200.000 dù báo cáo provider chỉ ghi một khoản. [Stripe — Reports](https://docs.stripe.com/stripe-reports)

**Hình D07-1. Hai thông báo cùng xác nhận một khoản thu.** Nhật ký giữ cả E1 và E2. Sổ ghi một tác động theo khóa của C9. Báo cáo phía nhà cung cấp cung cấp số tiền dùng để đối soát.

```mermaid
flowchart LR
    E1["E1 xác nhận C9"] --> J["Nhật ký thông báo"]
    E2["E2 xác nhận C9"] --> J
    J --> K["Kiểm khóa khoản thu C9"]
    K --> L["Ghi nhận 100.000 đồng một lần"]
    L --> R["Đối soát"]
    P["Báo cáo: phí 2.000, ròng 98.000"] --> R
```

## Bài thực hành và tiêu chí kiểm chứng

1. Với `ORD-01`, tạo một attempt bị timeout, gửi lại với cùng idempotency key, rồi phát hai event trùng mã và một event khác mã cũng chỉ cùng capture. Kết quả kỳ vọng là một capture được ghi nhận.
2. Lập bảng đối soát gồm mã attempt, mã PSP, gross, fee, net, tiền tệ và ngày. Chứng minh vì sao 98.000 đồng tiền ròng khớp khoản thu 100.000 đồng trong fixture. Thử thiếu phí hoặc sai tiền tệ và ghi loại chênh lệch.
3. Bổ sung yêu cầu refund 25.000 đồng. Giữ lịch sử khoản thu gốc, lưu tham chiếu refund và mô tả cách phân biệt refund được yêu cầu, refund xác nhận và refund xuất hiện trong báo cáo.

**Đợt rà kỹ thuật:** Dùng fixtures hoặc sandbox, xác minh kịch bản capture/refund theo một cấu hình PSP cụ thể, rồi nhờ người có chuyên môn rà các thuật ngữ giữa rail, kế toán và báo cáo. Tất cả số tiền trong chương là giả lập.

**Đề cương gốc:** [D07 — Fintech, thanh toán, ví và đối soát](../outline/d07-payments-fintech.md).
