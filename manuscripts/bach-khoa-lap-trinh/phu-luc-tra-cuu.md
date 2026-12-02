# Phụ lục phạm vi, ranh giới và thuật ngữ

## Đối chiếu độ phủ với CS2023 và SWEBOK

Ký hiệu chương trỏ đến [mục lục](README.md) và [manifest](manifest.json). Đây là bản đồ phạm vi biên tập. Các chương có thể tham chiếu nhiều vùng kiến thức.

[ACM CS2023 Knowledge Areas](https://csed.acm.org/knowledge-areas/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

- **AL, MSF, FPL, SDF:** thuật toán, cấu trúc dữ liệu, toán, lập trình và ngôn ngữ ở A02, A06–A10, F01 và F08. [MIT Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [ACM CS2023](https://csed.acm.org/knowledge-areas/)
- **AR, OS, SF, NC, PDC:** phần cứng, hệ thống, mạng, song song và phân tán ở A03–A05, A10, C01, E02, E03 và F06. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)
- **DM, AI:** mô hình dữ liệu, SQL, tìm kiếm, phân tích và mô hình học ở B08–B09, C07–C09 và F03. [PostgreSQL](https://www.postgresql.org/docs/current/) · [ACM CS2023](https://csed.acm.org/knowledge-areas/)
- **HCI, GIT, SPD:** tương tác, đồ họa và nền tảng chuyên biệt ở B05–B07, E01–E07 và F05–F06. [ACM CS2023](https://csed.acm.org/knowledge-areas/)
- **SEC:** kỹ thuật bảo mật và an toàn vận hành ở C05–C06, cùng các ví dụ áp dụng trong D07, D08, D10 và F04. [OWASP ASVS](https://asvs.owasp.org/) · [NIST CSF](https://www.nist.gov/cyberframework)
- **SE, SEP và các nhóm SWEBOK:** yêu cầu, kiến trúc, thiết kế, xây dựng, test, chất lượng, bảo trì và cấu hình ở B01–B04, C01–C02, C04 và F09. Quản lý, quy trình, kinh tế, nghề nghiệp và đạo đức ở E08 và C03. Nền tảng toán và tính toán ở phần A. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf)

## Bản đồ nghiệp vụ

- **Hàng, tiền, người:** D01 ERP, D02 kế toán, D03 HRM, D04 thương mại, D05 kho và D06 sản xuất. [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)
- **Tài chính có kiểm soát:** D07 thanh toán, D08 ngân hàng và D09 bảo hiểm/chứng khoán. [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)
- **Dịch vụ và ngành công nghiệp:** D10 y tế, D11 chính phủ/giáo dục, D12 du lịch/bất động sản, D13 viễn thông/tiện ích, D14 nông nghiệp/năng lượng, D15 xây dựng, D16 giao thông và D17 hỗ trợ/nội dung. [OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)
- **Chuyên ngành giao thoa:** E04 media và AdTech, F04 SaaS, F05 tin học nghiên cứu và F07 thể thao, viện trợ, xuất bản. [W3C ActivityStreams](https://www.w3.org/TR/activitystreams-core/) · [DataCite Metadata Schema](https://schema.datacite.org/)

## Ranh giới để tránh lặp

- **Idempotency và trạng thái.** B04 sở hữu hợp đồng API, C01 sở hữu cơ chế retry và hành vi khi có lỗi từng phần. D07 mô tả nghĩa nghiệp vụ của một lần ủy quyền hoặc ghi tiền. D02 sở hữu invariant ghi sổ. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [Stripe Idempotent Requests](https://docs.stripe.com/api/idempotent_requests)
- **Hàng hóa và tiền.** D04 sở hữu đơn và lời hứa giao. D05 sở hữu movement vật lý. D06 sở hữu consumption và sản xuất. D02 sở hữu bút toán định giá và công nợ. [GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)
- **Danh tính, quyền và hồ sơ.** C05 sở hữu cơ chế xác thực/phân quyền. C06 sở hữu vòng đời dữ liệu và ứng phó. D03 và D10 mô tả luật truy cập và chủ thể trong nghiệp vụ. F04 sở hữu tenant onboarding. [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- **Độ trễ.** A10 sở hữu mô hình concurrent và song song. C04 sở hữu SLO và incident. F02 sở hữu phương pháp đo tối ưu xuyên tầng. B05 và B06 áp dụng vào trình duyệt và thiết bị. [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)
- **API, dữ liệu và liên thông.** B04 sở hữu contract ứng dụng, F03 sở hữu encoding và tương thích schema, E06 sở hữu điều phối tích hợp doanh nghiệp. C07 sở hữu pipeline phân tích, thao tác backfill và lineage. [OpenAPI](https://spec.openapis.org/oas/latest.html) · [OpenLineage](https://openlineage.io/docs/)

## Từ khóa nên tra theo ngữ cảnh

- **Sổ cái, payment rail, số dư khả dụng:** D02, D07, D08. Sổ cái (ledger) giữ bản ghi biến động. Số dư khả dụng phụ thuộc mô hình giữ tiền và thời điểm thanh toán. [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/) · [OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)
- **SKU, lot, serial, tồn khả dụng:** D04–D06. SKU nhận diện đơn vị kinh doanh, lot nhận diện nhóm, serial nhận diện đơn vị cụ thể. [GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview)
- **Idempotency, event time, effective date:** B04, C07, D01. Ba khái niệm trả lời ba câu hỏi khác nhau về lặp thao tác, thời điểm xảy ra và thời điểm quy tắc có hiệu lực. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [Apache Beam](https://beam.apache.org/documentation/programming-guide/)
- **SLI, SLO, SLA:** C04. SLI là chỉ số đo, SLO là mục tiêu của chỉ số và SLA là thỏa thuận có nghĩa vụ khi điều kiện cam kết bị vi phạm. [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)
