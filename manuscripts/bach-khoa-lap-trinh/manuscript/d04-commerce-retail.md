# D04 — E-commerce, marketplace, POS và subscription

## Bài toán mở đầu

Khách thấy áo có hai cỡ và mua cỡ M qua web. Hàng được hứa từ hai địa điểm. Sau khi giao phần đầu, khách muốn đổi hàng ở quầy. Cửa hàng cần giữ giá lúc mua, biết đơn nào đang phục vụ và hoàn đúng phần đã thu. Chương này ghép catalog, tồn, thanh toán và phương thức bán qua cùng một đơn.

## Từ cách cũ đến cách hiện đại

POS cục bộ đồng hành với quầy và một kho. Cửa hàng trực tuyến cần thêm tìm kiếm, báo giá và checkout. Khi có nhiều kênh, hệ quản lý đơn phải phân phối lời hứa giao và đối soát tồn. Marketplace và subscription thêm quan hệ tài chính riêng, nhiều bên hoặc nhiều kỳ.

## D04.01 — Catalog, giá và trải nghiệm mua

Catalog tổ chức thứ có thể tìm, hiển thị hoặc bán. Checkout xác lập cam kết dựa trên phiên bản giá, hạn mức hàng và kết quả thanh toán.

### D04.01.01 — Product, variant, taxonomy, PIM và search

Product biểu diễn một mặt hàng theo cách khách tìm kiếm. Variant biểu diễn cấu hình như cỡ và màu. SKU nhận diện đơn vị có thể quản lý tồn trong mô hình doanh nghiệp. Listing theo kênh có tiêu đề, hình, quốc gia bán hoặc ngôn ngữ khác dù cùng SKU. PIM giữ mô tả và dữ liệu chủ hữu ích cho kênh. Index tìm kiếm có thể tạo từ PIM và giá bán, cập nhật với độ trễ. Trước khi checkout, xác nhận tồn và giá tại nguồn có thẩm quyền thay vì dựa hoàn toàn vào kết quả tìm kiếm.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

### D04.01.02 — Pricing, promotion, cart và tax quote

Giỏ hàng là ý định còn thay đổi trong khi báo giá có giả định và thời hạn. Promotion có thứ tự áp, điều kiện và cách chia ưu đãi theo dòng. Thuế có thể phụ thuộc địa chỉ, nhóm hàng và quy định, nên kết quả quote cần nêu dữ kiện nguồn. Tại thời điểm xác nhận đơn, lưu snapshot số lượng, giá đơn vị, ưu đãi, thuế và đơn vị tiền. Khi khách thay địa chỉ hoặc quote hết hạn, thể hiện giá thay đổi trước khi cam kết. Nếu hoàn một sản phẩm thuộc ưu đãi chung, tính theo cách phân bổ đã ghi để đối soát.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

### D04.01.03 — Checkout, reservation, order và fulfillment

Checkout kiểm thông tin nhận, tạo reservation theo TTL, xác nhận ý định thanh toán và tạo trạng thái đơn phù hợp. Phần việc qua nhiều hệ thống có thể hoàn thành riêng. Nếu PSP đã xác nhận nhưng reservation hết hạn, hệ thống nên vào một nhánh vận hành có rõ người xử lý, kiểm tra lại hàng hoặc hoàn theo chính sách. OMS phân việc fulfillment theo kho, khả năng cấp, chi phí và thời hạn. Dùng định danh khác nhau cho đơn, lần tiếp nhận thanh toán và đợt giao để một phần hoàn thành vẫn giải thích được.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

## D04.02 — Vận hành bán lẻ và mô hình thương mại

Kênh bán tạo khác biệt trải nghiệm. Giữ chuẩn dữ liệu chung cho đơn, trả và nghĩa vụ để lần theo kết quả ở mọi kênh.

### D04.02.01 — POS, omnichannel, return và exchange

POS xử lý quầy, tiền mặt, thiết bị và khả năng giao dịch gián đoạn. Omnichannel cho phép mua và trả qua nhiều kênh nếu chính sách cho phép, đồng thời làm rõ hệ thống nào nhận hàng trả và hệ nào phát refund. Với trả tại quầy đơn online, liên kết dòng gốc, vị trí hàng trả, tình trạng kiểm định và quyết định có đưa lại vào tồn bán hay không. Exchange có thể mô hình thành return cùng đơn mới hoặc quy trình chuyên biệt, nhưng cả chênh tiền và movement cần có hồ sơ.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [Stripe Billing](https://docs.stripe.com/billing)

### D04.02.02 — Marketplace, supplier payout, fee và dispute

Marketplace giữ quan hệ giữa người mua, platform và bên bán. Thu 100.000 không có nghĩa trả toàn bộ 100.000 cho bên bán. Lưu gross, phí, khoản giữ, refund và nghĩa vụ trả theo hợp đồng. Một shipment thất bại có thể hoãn hoặc thay đổi payout, và dispute bổ sung kiểm soát riêng. Bảng đối soát dùng mã đơn, mã người bán, currency, mã payout và kỳ. Nếu có nhiều người bán cùng một giỏ, phân tách dòng và xác định ai chịu phí hoặc refund trước khi chốt trạng thái.

[Stripe Connect](https://docs.stripe.com/connect)

### D04.02.03 — Subscription, proration, usage và dunning

Subscription tách vòng đời gói, hóa đơn và lần thử thanh toán. Với fixture 30 ngày và nâng từ 100 lên 160 tại mốc còn đúng 15 ngày, một quy ước tính theo ngày cho chênh 30, trước thuế và điều chỉnh khác. Hệ thống thật cần chốt thời gian, kỳ, cách làm tròn, discount và khoảnh khắc áp quyền tính năng. Usage-based billing cần event có ID, version và cutoff. Dunning là quy trình theo dõi và thử thu lại, có thể ảnh hưởng entitlement theo chính sách đã công bố.

[Stripe Billing](https://docs.stripe.com/billing)

## Chia một khoản giảm giá khi khách trả một món

Đơn có hai dòng giá 60.000 và 40.000 đồng. Theo chính sách giả lập, voucher 10.000 đồng được phân bổ theo giá trị, thành 6.000 và 4.000 đồng. Khách đã trả 54.000 và 36.000 đồng cho từng dòng. Khi trả dòng thứ hai tại quầy, nhân viên tra snapshot của đơn để đề xuất hoàn 36.000 đồng. Mức giá ở quầy hôm nay và tình trạng hàng nhận lại được ghi riêng.

## Bài thực hành và tiêu chí kiểm chứng

Trace `ORD-01` xuyên catalog, giá, reservation, fulfillment và refund. Tạo ca hàng hết sau thanh toán và đổi tại POS. Ở mỗi bước ghi nguồn trạng thái và trường nào nằm trong snapshot. Tính thử nâng gói giữa kỳ rồi giải thích từng dòng hóa đơn.

**Đợt rà kỹ thuật:** Xác nhận từng quy tắc với vendor hoặc mô hình cửa hàng đã chọn. Chạy thử giao một phần, giải phóng giữ chỗ và refund một dòng có khuyến mãi.

**Đề cương gốc:** [D04 — E-commerce, marketplace, POS và subscription](../outline/d04-commerce-retail.md).
