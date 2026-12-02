# C06 — Phòng thủ hạ tầng, an ninh chuỗi cung ứng và quyền riêng tư

- **Bàn giao khi viết:** Kế hoạch kiểm soát với bằng chứng build và diễn tập xử lý sự cố.
- **Mạch cũ → mới:** Bảo vệ chu vi → zero trust, provenance, phát hiện và quản trị vòng đời dữ liệu.
- **Kiến thức nối sang:** [C02](c02-delivery-platform.md), [C03](c03-cloud-containers.md), [C05](c05-application-security.md).

**Nguồn cấp chương.** [NIST CSF](https://www.nist.gov/cyberframework) · [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)

## C06.01 — Cloud, chuỗi cung ứng và kiểm soát thay đổi

**Nguồn cấp mục.** [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) · [SLSA](https://slsa.dev/spec/)

- **C06.01.01 Cloud posture, segmentation, workload identity và mTLS.** Vẽ tài nguyên, policy và đường truy cập giữa danh tính máy. [NIST Zero Trust](https://csrc.nist.gov/pubs/sp/800/207/final) · [SPIFFE](https://spiffe.io/docs/latest/spiffe-about/)
- **C06.01.02 SBOM, signing, provenance và admission policy.** Nối khai báo thành phần với bằng chứng nguồn gốc. [SPDX Specification](https://spdx.github.io/spdx-spec/) · [SLSA](https://slsa.dev/spec/)
- **C06.01.03 Mobile, API và OT dưới góc kiểm soát phòng thủ.** Chọn phạm vi xác minh riêng cho thiết bị, API và môi trường công nghiệp. [OWASP MASVS](https://mas.owasp.org/MASVS/) · [NIST OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)

## C06.02 — Điều tra, ứng phó và privacy engineering

**Nguồn cấp mục.** [NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

- **C06.02.01 SOC, alert triage, forensics và bằng chứng.** Xây timeline từ log đã đồng bộ thời gian và mô tả chuỗi lưu giữ. [NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- **C06.02.02 Minimization, retention, consent và xóa dữ liệu.** Lập vòng đời cho một thuộc tính nhạy cảm từ thu thập đến xóa. [NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- **C06.02.03 Tách danh tính, differential privacy và trusted computation.** Chọn cơ chế theo dạng chia sẻ và mô hình đe dọa. [NIST Differential Privacy Guidelines](https://csrc.nist.gov/pubs/sp/800/226/final) · [Confidential Computing Consortium](https://confidentialcomputing.io/)
