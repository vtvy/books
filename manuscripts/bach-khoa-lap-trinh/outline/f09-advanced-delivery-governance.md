# F09 — Phân phối phần mềm, dependency governance và đa nền tảng

- **Bàn giao khi viết:** Một gói phát hành có version, bảng tương thích và quy trình cập nhật.
- **Mạch cũ → mới:** Trao binary thủ công → registry, release policy và tự động cập nhật có nguồn gốc.
- **Kiến thức nối sang:** [A09](a09-languages-compilers.md), [B01](b01-engineering-workflow.md), [C02](c02-delivery-platform.md), [C06](c06-defense-privacy.md).

**Nguồn cấp chương.** [Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

## F09.01 — Package, compatibility và phân phối

**Nguồn cấp mục.** [Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

- **F09.01.01 Dependency graph, lockfile, registry và cache.** Vẽ phần phụ thuộc trực tiếp, bắc cầu và thành phần đi vào artifact. [Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)
- **F09.01.02 SemVer, deprecation, API/ABI compatibility và LTS.** Đề xuất lộ trình bỏ tính năng có contract test và thời gian chuyển. [Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)
- **F09.01.03 Cross-compilation, artifact signing và auto-update.** Định nghĩa điều kiện nhận phiên bản mới theo kiến trúc máy và kênh release. [The Update Framework Specification](https://theupdateframework.github.io/specification/latest/) · [Go Build Documentation](https://pkg.go.dev/cmd/go)
