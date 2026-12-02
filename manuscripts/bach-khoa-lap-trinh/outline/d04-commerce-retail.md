# D04 — E-commerce, marketplace, POS và subscription

- **Bàn giao khi viết:** Mô hình đơn xuyên từ catalog đến refund với giải thích tồn và tiền ở mỗi bước.
- **Mạch cũ → mới:** Quầy bán đơn kênh → storefront và OMS → fulfillment đa kênh, marketplace và subscription.
- **Kiến thức nối sang:** [B04](b04-backend-api.md), [B05](b05-web-frontend.md), [D01](d01-erp-foundations.md), [D02](d02-finance-accounting.md).

**Nguồn cấp chương.** [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [GS1 Standards](https://ref.gs1.org/standards/)

## D04.01 — Catalog, giá và trải nghiệm mua

**Nguồn cấp mục.** [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

- **D04.01.01 Product, variant, taxonomy, PIM và search.** Đặt ranh giới SKU với cấu hình bán theo kênh. [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)
- **D04.01.02 Pricing, promotion, cart và tax quote.** Khoá snapshot giá tại thời điểm cam kết. [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)
- **D04.01.03 Checkout, reservation, order và fulfillment.** Xử lý điểm đứt giữa hết hàng, thanh toán và xác nhận đơn. [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

## D04.02 — Vận hành bán lẻ và mô hình thương mại

**Nguồn cấp mục.** [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [Stripe Billing](https://docs.stripe.com/billing)

- **D04.02.01 POS, omnichannel, return và exchange.** Trace đổi hàng tại quầy cho đơn online. [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [Stripe Billing](https://docs.stripe.com/billing)
- **D04.02.02 Marketplace, supplier payout, fee và dispute.** Đối soát obligation của người bán với tiền thực trả. [Stripe Connect](https://docs.stripe.com/connect)
- **D04.02.03 Subscription, proration, usage và dunning.** Tính nâng gói giữa kỳ với một hóa đơn có thể giải thích. [Stripe Billing](https://docs.stripe.com/billing)
