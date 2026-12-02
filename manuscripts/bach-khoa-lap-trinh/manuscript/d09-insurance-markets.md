# D09 — Bảo hiểm, chứng khoán và hạ tầng thị trường

## Bài toán mở đầu

Hợp đồng bảo hiểm đổi mức bảo vệ giữa kỳ. Trong hệ khác, lệnh chứng khoán 100 đơn vị chỉ được khớp 40. Cả hai đều cần tách ý định, quyền hoặc nghĩa vụ có hiệu lực, tài liệu bằng chứng và tác động tiền.

## Từ cách cũ đến cách hiện đại

Giấy và tệp lô lưu tốt từng hồ sơ nhưng khó theo thay đổi và đối soát liên tục. Workflow, sổ trạng thái và chuẩn thông điệp giúp các bên hiểu cùng một nghiệp vụ theo mã, thời điểm và phạm vi.

## D09.01 — InsurTech và quản lý hợp đồng

Theo hợp đồng và claim bằng phiên bản, thời điểm và chứng cứ.

### D09.01.01 — Quote, underwriting, policy, renewal và premium

Quote là đề xuất với giả định và hạn. Underwriting quyết định có nhận bảo hiểm, điều kiện và phí. Policy giữ quyền lợi đã hiệu lực. Endorsement thay đổi quyền hoặc điều khoản từ một mốc, khác renewal cho kỳ mới. Premium có lịch thu và có thể điều chỉnh tùy điều khoản. Tạo snapshot quyền lợi tại ngày xảy ra sự kiện thay vì chỉ đọc loại policy hiện tại.

[ACORD Standards](https://www.acord.org/standards-architecture)

### D09.01.02 — Claim, evidence, reserve, settlement và reinsurance

Claim nhận báo, chứng cứ và xác minh theo hợp đồng. Reserve là ước lượng nghĩa vụ theo cơ chế tài chính của bên bảo hiểm, có lịch sử thay đổi. Settlement chi theo quyết định và chứng từ. Reinsurance chia một phần rủi ro theo hợp đồng riêng, với khả năng báo cáo và đối soát. Dữ liệu claim cần audit, phạm vi truy cập và lý do thay đổi.

[ACORD Standards](https://www.acord.org/standards-architecture)

## D09.02 — Thị trường, đầu tư và hậu giao dịch

Theo lệnh đến từng lần khớp, nghĩa vụ hậu giao dịch và định giá.

### D09.02.01 — Order book, execution, trade capture và market data

Order book chứa lệnh theo quy tắc thị trường. Một order 100 có thể có fill 40 rồi 35, còn 25 mở hoặc bị hủy. Execution mang ID và giá của lần khớp. Trade capture giữ dữ liệu giao dịch đã xác nhận. Market data quan sát giá, lệnh hoặc mức theo sản phẩm. Khi xử lý lại message, chứng minh mỗi execution chỉ tác động position một lần theo ID đúng.

[FIX Standards](https://www.fixtrading.org/standards/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)

### D09.02.02 — Clearing, settlement, custody và corporate actions

Clearing xác định nghĩa vụ hoặc xác nhận theo cơ chế thị trường. Settlement trao đổi tiền/chứng khoán, custody quản lý giữ và quyền. Corporate actions như cổ tức dùng ngày và điều kiện entitlement riêng. Đối soát kết quả theo mã giao dịch, mã công cụ, quantity, currency và effective date, đồng thời lưu trường hợp settlement chưa hoàn tất.

[FIX Standards](https://www.fixtrading.org/standards/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)

### D09.02.03 — Position, valuation, risk và reconciliation

Position là số nắm giữ tại phạm vi và mốc. Valuation áp giá và tỷ giá từ nguồn chọn. Risk xem biến động, concentration và giả định. Hai hệ có thể báo số khác vì một hệ dùng giá đóng cửa, hệ kia dùng giá cuối trước cutoff. Đối soát trước khi chỉnh số: xác nhận phiên bản giá, ngày giao dịch, ngày settle và currency.

[CPMI-IOSCO PFMI](https://www.bis.org/publications/principles-financial-market-infrastructures)

## Một lệnh được khớp hai lần

Lệnh mua 100 đơn vị có hai execution độc lập: X1 mua 40 ở mức 10, X2 mua 35 ở mức 12. Trước phí, lượng đã khớp là 75 và giá trị là 820, còn mở 25. Khi X1 được gửi lại, nhóm vận hành vẫn thấy hai mã execution và cùng giá trị 820. Đến ngày thanh toán, đối chiếu nghĩa vụ trên 75 đơn vị đã khớp. Phần 25 còn mở có thể hủy theo quy trình của thị trường.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ quote–policy–claim–payment, rồi order–execution–settlement cho ca 40/100. Liệt kê bất biến về quyền lợi hiệu lực, lệnh còn mở và settlement chưa đến.

**Đợt rà kỹ thuật:** Dùng hợp đồng và thị trường giả lập đã định nghĩa. Rà yêu cầu pháp lý và điều kiện thanh toán với tài liệu có thẩm quyền khi xuất bản.

**Đề cương gốc:** [D09 — Bảo hiểm, chứng khoán và hạ tầng thị trường](../outline/d09-insurance-markets.md).
