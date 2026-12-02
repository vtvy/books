# C05 — Bảo mật ứng dụng và quản lý danh tính

- **Bàn giao khi viết:** Threat model, ma trận quyền và tiêu chí xác minh phòng thủ.
- **Mạch cũ → mới:** Tin mạng nội bộ → kiểm soát theo danh tính, biên dữ liệu và kiểm chứng liên tục.
- **Kiến thức nối sang:** [A05](a05-networks.md), [B02](b02-design-maintainability.md), [B04](b04-backend-api.md).

**Nguồn cấp chương.** [OWASP ASVS](https://asvs.owasp.org/) · [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/)

## C05.01 — Mô hình đe dọa và phát triển an toàn

**Nguồn cấp mục.** [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

- **C05.01.01 Asset, trust boundary, abuse case và risk.** Vẽ data flow rồi ưu tiên theo tác động và khả năng xảy ra. [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)
- **C05.01.02 Input validation, output encoding và quản lý session.** Xây test phòng thủ cho dữ liệu không hợp lệ. [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)
- **C05.01.03 Vulnerability class, triage và khắc phục.** Nối lỗi kiểm quyền, phụ thuộc và cấu hình với kiểm soát. [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

## C05.02 — Identity, authorization và cryptography ứng dụng

**Nguồn cấp mục.** [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/) · [OWASP ASVS](https://asvs.owasp.org/)

- **C05.02.01 Mật khẩu, MFA, passkey và khôi phục tài khoản.** Phân tích đường khôi phục và bảo vệ chống chiếm phiên. [NIST Authentication](https://pages.nist.gov/800-63-4/sp800-63b.html) · [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)
- **C05.02.02 Session, OAuth, OpenID Connect và federation.** Vẽ ranh giới authentication, delegation và validation. [RFC 9700](https://www.rfc-editor.org/rfc/rfc9700) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)
- **C05.02.03 RBAC, ABAC, ReBAC và quyền tối thiểu.** Viết ma trận tài nguyên, chủ thể, quan hệ và hành động. [NIST ABAC](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) · [Google Zanzibar paper](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)
- **C05.02.04 Hash, MAC, chữ ký, mã hóa và quản lý khóa.** Chọn primitive và mô tả rotation và giới hạn bảo vệ. [NIST Key Management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Google Tink](https://developers.google.com/tink)
