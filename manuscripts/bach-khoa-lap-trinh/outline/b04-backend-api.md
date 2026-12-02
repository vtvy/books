# B04 — Backend, API và tích hợp

- **Bàn giao khi viết:** Một service có contract, error model và kịch bản tương thích.
- **Mạch cũ → mới:** CGI và xử lý request rời rạc → framework và hợp đồng API → nền tảng tích hợp đồng bộ và bất đồng bộ.
- **Kiến thức nối sang:** [A05](a05-networks.md), [A06](a06-programming-basics.md), [B02](b02-design-maintainability.md).

**Nguồn cấp chương.** [OpenAPI](https://spec.openapis.org/oas/latest.html) · [IETF HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)

## B04.01 — HTTP service và đồng bộ ứng dụng

**Nguồn cấp mục.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [OpenAPI](https://spec.openapis.org/oas/latest.html)

- **B04.01.01 Routing, middleware, DI và lifecycle request.** Trace một request qua filter, handler và xử lý lỗi. [Spring MVC](https://docs.spring.io/spring-framework/reference/web/webmvc.html) · [ASP.NET Core middleware](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/)
- **B04.01.02 REST, resource design, pagination và error response.** Thiết kế endpoint ổn định khi tập dữ liệu tiếp tục đổi. [RFC 9457](https://www.rfc-editor.org/rfc/rfc9457) · [Google AIP Pagination](https://google.aip.dev/158)
- **B04.01.03 GraphQL, gRPC, streaming và lựa chọn transport.** So sánh contract, backward compatibility và chi phí gọi. [GraphQL Specification](https://spec.graphql.org/) · [gRPC Core Concepts](https://grpc.io/docs/what-is-grpc/core-concepts/)

## B04.02 — Tích hợp qua sự kiện và biên API

**Nguồn cấp mục.** [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest) · [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)

- **B04.02.01 Webhook, xác nhận tính toàn vẹn và redelivery.** Thiết kế consumer bỏ qua bản trùng mà vẫn lưu audit. [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks)
- **B04.02.02 Schema evolution, compatibility và hợp đồng sự kiện.** Chọn thay đổi cộng thêm và kiểm tra consumer cũ. [CloudEvents](https://cloudevents.io/) · [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest)
- **B04.02.03 API gateway, quota, rate limiting và tenancy.** Giới hạn tài nguyên theo tenant và xác định biên kiểm quyền. [Kubernetes Gateway API](https://gateway-api.sigs.k8s.io/) · [Google AIP Quota](https://google.aip.dev/211)
