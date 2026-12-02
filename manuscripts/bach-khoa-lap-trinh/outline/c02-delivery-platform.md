# C02 — DevOps, CI/CD, hạ tầng dưới dạng mã và platform engineering

- **Bàn giao khi viết:** Một đường phát hành có artifact truy xuất được và rollback kiểm thử.
- **Mạch cũ → mới:** Build thủ công và máy chủ lệch cấu hình → pipeline tái lập → IaC, GitOps và nền tảng tự phục vụ.
- **Kiến thức nối sang:** [B01](b01-engineering-workflow.md), [B03](b03-testing-verification.md).

**Nguồn cấp chương.** [DORA Capabilities](https://dora.dev/capabilities/) · [OpenGitOps](https://opengitops.dev/)

## C02.01 — Build, artifact và phát hành

**Nguồn cấp mục.** [DORA Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/)

- **C02.01.01 Package manager, lockfile và reproducible builds.** So đầu vào build và phân biệt tái lập với chỉ có lockfile. [Reproducible Builds](https://reproducible-builds.org/docs/)
- **C02.01.02 Pipeline, runner, artifact promotion và môi trường.** Theo dấu một artifact qua kiểm tra và phê duyệt. [DORA Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/)
- **C02.01.03 Feature flag, canary, blue/green và rollback dữ liệu.** Giải thích giới hạn của rollback khi schema đã đổi. [Google SRE Canarying Releases](https://sre.google/workbook/canarying-releases/) · [OpenFeature](https://openfeature.dev/specification/)

## C02.02 — IaC, GitOps và developer platform

**Nguồn cấp mục.** [Terraform State](https://developer.hashicorp.com/terraform/language/state) · [OpenGitOps](https://opengitops.dev/)

- **C02.02.01 Provisioning, configuration, state và drift.** Phân biệt thay đổi trong repo với trạng thái đang chạy. [Terraform State](https://developer.hashicorp.com/terraform/language/state) · [OpenGitOps](https://opengitops.dev/)
- **C02.02.02 Reconciliation, policy as code và secret delivery.** Trace xử lý drift và đường phân phối secret. [OpenGitOps](https://opengitops.dev/) · [Open Policy Agent](https://www.openpolicyagent.org/docs/)
- **C02.02.03 Golden path, catalog, self-service và DX.** Đo thời gian đến lần deploy đầu và trải nghiệm khi lệch đường chuẩn. [CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/)
