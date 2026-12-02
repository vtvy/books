# Đợt 2 — Bản thô của Bách khoa lập trình

Mục tiêu là có bản thô đọc liền mạch cho từng chương trong manifest. Mỗi chương có bài toán mở đầu, các bước từ cách cũ đến cách hiện đại, diễn giải theo từng mã tiểu mục, nguồn gần đoạn liên quan, bài thực hành có tiêu chí và ghi chú cho đợt rà kỹ thuật.

## Trạng thái

Tên tệp và thứ tự các chương khớp trường `manuscript` trong [manifest](manifest.json). Mỗi chương liên kết về đề cương gốc. Lượt rà đợt 2 đã đối chiếu mã mục, nguồn, liên kết nội bộ và bài thực hành của toàn bộ chương. Đã kiểm một số kết quả số học và chạy câu SELECT tổng thu của B08 trên SQLite bằng bộ dữ liệu nhỏ. Lịch giao dịch đồng thời, restore trên PostgreSQL, sandbox thanh toán và các phép kiểm theo nền tảng vẫn được ghi riêng cho đợt 5.

## Chương mẫu

- [B08 — Cơ sở dữ liệu quan hệ và SQL](manuscript/b08-relational-data.md) dùng một bộ dữ liệu nhỏ để giải thích nhân bản tổng, đồng thời giải thích index, transaction và vận hành.
- [D07 — Fintech, thanh toán, ví và đối soát](manuscript/d07-payments-fintech.md) phân biệt trạng thái thanh toán, bút toán và tiền thực về, rồi nối chúng bằng một ca đối soát giả lập.

## Chuẩn tự rà trước khi bổ sung chương

1. Giải thích cơ chế và vì sao nó xuất hiện. Dẫn theo một tình huống kết nối được các tiểu mục.
2. Khớp mọi mã trong đề cương. Giữ các thuật ngữ, trạng thái, dữ liệu mẫu và giả định nhất quán. Dẫn nguồn trực tiếp ở những đoạn có chi tiết thực thi.
3. Có kết quả hoặc tiêu chí cho bài thực hành. Phân biệt dữ kiện đã kiểm tra, kết quả dự kiến và các bước còn chờ.
4. Tách ghi chú cần rà kỹ thuật khỏi phần nội dung đã có. Để đợt 4 bổ sung hình, sơ đồ và minh họa theo [quy chuẩn biên soạn](bien-soan.md).

## Mục lục bản thô

**62 chương · 113 mục · 334 tiểu mục.**

### Phần A — Nền tảng tính toán

- [A01 — Lịch sử máy tính và tư duy tính toán](manuscript/a01-history-computing.md)
- [A02 — Toán rời rạc, logic và xác suất](manuscript/a02-math-logic.md)
- [A03 — Biểu diễn dữ liệu và kiến trúc máy tính](manuscript/a03-representations-hardware.md)
- [A04 — Hệ điều hành, Unix và lưu trữ](manuscript/a04-os-storage.md)
- [A05 — Mạng máy tính và giao thức Internet](manuscript/a05-networks.md)
- [A06 — Lập trình từ chương trình đầu tiên](manuscript/a06-programming-basics.md)
- [A07 — Cấu trúc dữ liệu và thuật toán](manuscript/a07-data-structures-algorithms.md)
- [A08 — Lý thuyết tính toán, tối ưu và tính toán số](manuscript/a08-theory-numerical.md)
- [A09 — Ngôn ngữ, compiler, runtime và hệ sinh thái](manuscript/a09-languages-compilers.md)
- [A10 — Concurrency, parallelism và hiệu năng tính toán](manuscript/a10-concurrency-parallel.md)

### Phần B — Xây dựng phần mềm ứng dụng

- [B01 — Quy trình kỹ thuật phần mềm và cộng tác](manuscript/b01-engineering-workflow.md)
- [B02 — Thiết kế mã, mô hình miền và bảo trì](manuscript/b02-design-maintainability.md)
- [B03 — Kiểm thử, phân tích và xác minh](manuscript/b03-testing-verification.md)
- [B04 — Backend, API và tích hợp](manuscript/b04-backend-api.md)
- [B05 — Frontend web, trình duyệt và trải nghiệm](manuscript/b05-web-frontend.md)
- [B06 — Mobile native, đa nền tảng và phát hành](manuscript/b06-mobile.md)
- [B07 — HCI, desktop, CLI và công cụ cho lập trình viên](manuscript/b07-ux-desktop-tools.md)
- [B08 — Cơ sở dữ liệu quan hệ và SQL](manuscript/b08-relational-data.md)
- [B09 — NoSQL, tìm kiếm và kho dữ liệu chuyên dụng](manuscript/b09-specialized-stores.md)

### Phần C — Hạ tầng, hệ phân tán, bảo mật và dữ liệu

- [C01 — Hệ phân tán và thiết kế hệ thống](manuscript/c01-distributed-systems.md)
- [C02 — DevOps, CI/CD, hạ tầng dưới dạng mã và platform engineering](manuscript/c02-delivery-platform.md)
- [C03 — Cloud, container và vận hành đa vùng](manuscript/c03-cloud-containers.md)
- [C04 — SRE, observability và phục hồi sự cố](manuscript/c04-reliability-observability.md)
- [C05 — Bảo mật ứng dụng và quản lý danh tính](manuscript/c05-application-security.md)
- [C06 — Phòng thủ hạ tầng, an ninh chuỗi cung ứng và quyền riêng tư](manuscript/c06-defense-privacy.md)
- [C07 — Data engineering, BI và quản trị dữ liệu](manuscript/c07-data-engineering.md)
- [C08 — AI, khoa học dữ liệu và machine learning engineering](manuscript/c08-ml-engineering.md)
- [C09 — LLM, hệ sinh văn bản và ứng dụng AI có công cụ](manuscript/c09-llm-ai-systems.md)

### Phần D — Nghiệp vụ và các ngành ứng dụng

- [D01 — ERP, dữ liệu chủ và quy trình doanh nghiệp](manuscript/d01-erp-foundations.md)
- [D02 — Kế toán, treasury và kiểm soát tài chính](manuscript/d02-finance-accounting.md)
- [D03 — HRM, ca làm và payroll](manuscript/d03-hr-payroll.md)
- [D04 — E-commerce, marketplace, POS và subscription](manuscript/d04-commerce-retail.md)
- [D05 — Warehouse, tồn kho và logistics](manuscript/d05-warehouse-supply-chain.md)
- [D06 — Manufacturing, MES, chất lượng và quản lý tài sản](manuscript/d06-manufacturing.md)
- [D07 — Fintech, thanh toán, ví và đối soát](manuscript/d07-payments-fintech.md)
- [D08 — Core banking, tín dụng và open banking](manuscript/d08-banking-credit.md)
- [D09 — Bảo hiểm, chứng khoán và hạ tầng thị trường](manuscript/d09-insurance-markets.md)
- [D10 — HealthTech, hồ sơ y tế và liên thông](manuscript/d10-healthcare.md)
- [D11 — GovTech, pháp lý, giáo dục và thư viện](manuscript/d11-public-education.md)
- [D12 — Du lịch, khách sạn, sự kiện và bất động sản](manuscript/d12-travel-real-estate.md)
- [D13 — Viễn thông, dịch vụ tiện ích và hạ tầng đô thị](manuscript/d13-telecom-utilities.md)
- [D14 — Nông nghiệp, năng lượng, bảo tồn và các ngành chuyên biệt](manuscript/d14-industry-sector-map.md)
- [D15 — Xây dựng, dịch vụ hiện trường và bảo trì tài sản](manuscript/d15-construction-field-service.md)
- [D16 — Mobility, quản lý đội xe và giao thông công cộng](manuscript/d16-mobility-fleet.md)
- [D17 — Dịch vụ khách hàng, quản trị nội dung và tự động hóa marketing](manuscript/d17-support-content-business.md)

### Phần E — Nền tảng chuyên biệt và trách nhiệm nghề nghiệp

- [E01 — Đồ họa máy tính, game, mô phỏng và XR](manuscript/e01-graphics-games.md)
- [E02 — Embedded, real-time, IoT và robotics](manuscript/e02-embedded-iot-robotics.md)
- [E03 — GIS, tính toán khoa học và high-performance computing](manuscript/e03-geo-science-hpc.md)
- [E04 — Media, truyền phát, mạng xã hội và AdTech](manuscript/e04-media-social-adtech.md)
- [E05 — Blockchain và tính toán lượng tử](manuscript/e05-blockchain-quantum.md)
- [E06 — Tích hợp doanh nghiệp, low-code và tự động hóa nghiệp vụ](manuscript/e06-enterprise-integration.md)
- [E07 — Accessibility, quốc tế hóa và hệ thống có yêu cầu an toàn](manuscript/e07-accessibility-localization-safety.md)
- [E08 — Product engineering, đạo đức và vai trò Tech Lead](manuscript/e08-profession-product-ethics.md)

### Phần F — Chuyên khảo và tra cứu mở rộng

- [F01 — Chọn ngôn ngữ, framework và hệ công cụ theo bài toán](manuscript/f01-language-field-guide.md)
- [F02 — Debugging, profiling và tối ưu đầu cuối](manuscript/f02-application-performance.md)
- [F03 — Định dạng, serialization và khả năng tương tác](manuscript/f03-interoperability-formats.md)
- [F04 — SaaS, enterprise onboarding và quá trình chuyển hệ thống](manuscript/f04-saas-enterprise-adoption.md)
- [F05 — Tin học nghiên cứu, dữ liệu học thuật và khoa học sự sống](manuscript/f05-science-research-informatics.md)
- [F06 — Nền tảng tính toán chuyên dụng và mô hình triển khai mới](manuscript/f06-systems-frontiers.md)
- [F07 — Các ngành ứng dụng mở rộng và phương pháp bổ sung ngành mới](manuscript/f07-industry-long-tail.md)
- [F08 — Thuật toán nâng cao và cấu trúc dữ liệu theo workload](manuscript/f08-advanced-algorithms.md)
- [F09 — Phân phối phần mềm, dependency governance và đa nền tảng](manuscript/f09-advanced-delivery-governance.md)
