# D07 — Fintech, thanh toán, ví và đối soát

- **Bàn giao khi viết:** State machine thanh toán và bảng đối soát cấp giao dịch.
- **Mạch cũ → mới:** Tiền mặt và file lô → API, webhook và payment rails → đối soát tự động và xử lý bất thường.
- **Kiến thức nối sang:** [C01](c01-distributed-systems.md), [C05](c05-application-security.md), [D02](d02-finance-accounting.md), [D04](d04-commerce-retail.md).

**Nguồn cấp chương.** [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [PCI SSC Document Library](https://www.pcisecuritystandards.org/document_library/)

## D07.01 — Luồng thanh toán và bảo vệ thông tin

**Nguồn cấp mục.** [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents) · [EMVCo Technologies](https://www.emvco.com/emv-technologies/)

- **D07.01.01 Gateway, PSP, acquirer, issuer, card và QR.** Xác định ai nhận tiền, xác minh và giữ bí mật ở từng bước. [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents) · [EMVCo Technologies](https://www.emvco.com/emv-technologies/)
- **D07.01.02 Authorize, capture, settle, refund và chargeback.** Trace giữ tiền, ghi nợ, giải ngân và tranh chấp. [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents) · [Stripe Reconciliation](https://docs.stripe.com/reports)
- **D07.01.03 Idempotency, duplicate webhook và reconciliation.** Mô phỏng phản hồi thất lạc và thống kê chênh có thể điều tra. [Stripe Idempotent Requests](https://docs.stripe.com/api/idempotent_requests) · [Stripe Reconciliation](https://docs.stripe.com/reports)

## D07.02 — Ví, chuyển tiền và kiểm soát rủi ro

**Nguồn cấp mục.** [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [FATF Recommendations](https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html)

- **D07.02.01 Wallet, balance availability, limit và payout.** Phân biệt số dư đã ghi, số dư khả dụng và lệnh đang chờ. [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [Stripe Connect](https://docs.stripe.com/connect)
- **D07.02.02 Thanh toán tức thời, clearing và settlement.** Tách trạng thái nghiệp vụ khỏi thông điệp chuẩn trao đổi. [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [FedNow Service](https://www.frbservices.org/financial-services/fednow)
- **D07.02.03 KYC/AML, fraud screening và human review.** Vẽ luồng kiểm soát và lý do quyết định cần lưu theo phạm vi áp dụng. [FATF Recommendations](https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html)
