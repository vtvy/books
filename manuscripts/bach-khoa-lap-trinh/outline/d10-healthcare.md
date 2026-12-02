# D10 — HealthTech, hồ sơ y tế và liên thông

- **Bàn giao khi viết:** Workflow kỹ thuật trên dữ liệu giả, có hợp đồng FHIR và audit.
- **Mạch cũ → mới:** Hồ sơ giấy và mã cục bộ → EHR → liên thông qua resource, terminology và chính sách truy cập.
- **Kiến thức nối sang:** [B04](b04-backend-api.md), [B08](b08-relational-data.md), [C05](c05-application-security.md), [C06](c06-defense-privacy.md).

**Nguồn cấp chương.** [HL7 FHIR](https://hl7.org/fhir/) · [DICOM Standard](https://www.dicomstandard.org/current)

## D10.01 — HIS/EHR, liên thông và nghĩa dữ liệu

**Nguồn cấp mục.** [HL7 FHIR](https://hl7.org/fhir/)

- **D10.01.01 Patient identity, encounter, observation và order.** Vẽ quy trình hẹn, khám, yêu cầu kết quả và xử lý trùng định danh. [HL7 FHIR](https://hl7.org/fhir/)
- **D10.01.02 FHIR resource, profile, bundle và terminology binding.** Chỉ rõ vì sao resource hợp cú pháp vẫn có thể sai ngữ nghĩa. [HL7 FHIR](https://hl7.org/fhir/)
- **D10.01.03 ICD, SNOMED CT, LOINC và hình ảnh y khoa.** Phân biệt phân loại, thuật ngữ và mã quan sát với tài liệu hình ảnh. [HL7 FHIR Terminologies](https://hl7.org/fhir/terminologies.html) · [DICOM Standard](https://www.dicomstandard.org/current)

## D10.02 — Điều phối hệ thống và bảo vệ dữ liệu

**Nguồn cấp mục.** [HL7 FHIR Security](https://hl7.org/fhir/security.html)

- **D10.02.01 Consent, provenance, audit và quyền theo ngữ cảnh.** Trace ai xem hoặc chỉnh dữ liệu và dùng fixture tổng hợp. [HL7 FHIR Security](https://hl7.org/fhir/security.html)
- **D10.02.02 Laboratory, pharmacy, claims và nguồn gốc kết quả.** Theo dõi phiên bản và trạng thái nghiệp vụ qua các resource. [FHIR Workflow](https://hl7.org/fhir/workflow.html) · [FHIR Financial Module](https://hl7.org/fhir/financial-module.html)
