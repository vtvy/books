# C03 — Cloud, container và vận hành đa vùng

- **Bàn giao khi viết:** Sơ đồ triển khai kèm mô hình rủi ro và bảng chi phí.
- **Mạch cũ → mới:** Máy vật lý cấp phát chậm → VM, container → điều phối, dịch vụ quản lý và serverless.
- **Kiến thức nối sang:** [A04](a04-os-storage.md), [A05](a05-networks.md), [C01](c01-distributed-systems.md), [C02](c02-delivery-platform.md).

**Nguồn cấp chương.** [NIST Cloud Definition](https://csrc.nist.gov/pubs/sp/800/145/final) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

## C03.01 — Container, image và orchestration

**Nguồn cấp mục.** [OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

- **C03.01.01 VM, image layer, registry và runtime.** Giải thích các ranh giới cách ly và nguồn gốc image. [OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)
- **C03.01.02 Pod, Deployment, Service, ingress và scheduling.** Trace rolling update cùng readiness probe. [OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)
- **C03.01.03 Resource requests, autoscaling, volume và stateful workloads.** Phân biệt hết bộ nhớ, scheduler từ chối và mất zone. [OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

## C03.02 — Kiến trúc cloud và kinh tế vận hành

**Nguồn cấp mục.** [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)

- **C03.02.01 IaaS/PaaS/SaaS, serverless và shared responsibility.** Xác định trách nhiệm vận hành theo dịch vụ và cách tính tiền. [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)
- **C03.02.02 VPC, network segmentation, IAM và multi-region.** Vẽ đường đi và điểm phụ thuộc khi failover. [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)
- **C03.02.03 FinOps, unit economics, egress và carbon awareness.** Ước lượng chi phí mỗi giao dịch khi thay topology. [FinOps Framework](https://www.finops.org/framework/) · [Software Carbon Intensity](https://sci.greensoftware.foundation/)
