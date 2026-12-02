# F09 — Phân phối phần mềm, dependency governance và đa nền tảng

## Bài toán mở đầu

Hai ứng dụng cùng dùng một thư viện. Bản mới bỏ field và làm client cũ lỗi; một thiết bị kiến trúc khác lại tải binary sai. Chương này đi từ đồ thị phụ thuộc đến tương thích và đường cập nhật.

## Từ cách cũ đến cách hiện đại

Trao binary trực tiếp phù hợp số ít máy, nhưng khó truy provenance và hợp đồng. Registry, versioning và công cụ cập nhật giúp giữ đường phân phối có thể kiểm.

## F09.01 — Package, compatibility và phân phối

Phân phối sản phẩm là hợp đồng theo version, target, nguồn và khả năng trở về trạng thái dùng được.

### F09.01.01 — Dependency graph, lockfile, registry và cache

Dependency graph phân trực tiếp và bắc cầu, có runtime, build hoặc test. Lockfile ghi cách giải theo hệ sinh thái. Registry phân phối và giữ metadata. Cache tăng tốc nhưng cần key từ cấu hình và source có nghĩa. Lập inventory phần thực sự đi vào artifact, kiểm sự khác nhau giữa tệp được lock, package cài và binary phát hành.

[Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

### F09.01.02 — SemVer, deprecation, API/ABI compatibility và LTS

SemVer dùng version phụ thuộc khái niệm public API và quy ước. ABI compatibility xét binary đã build, khác source API. Deprecation công bố đường chuyển, mốc và metric sử dụng. Một bản LTS có hỗ trợ theo chính sách riêng. Đặt contract test cho client cũ, gửi cảnh báo thích hợp và có điều kiện ngừng hỗ trợ theo dữ kiện.

[Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

### F09.01.03 — Cross-compilation, artifact signing và auto-update

Cross-compilation chọn target OS/arch, toolchain và dependency native. Artifact signing xác minh nguồn theo chính sách. Auto-update kiểm version, kênh, target, toàn vẹn, quyền và dữ liệu cũ. Đặt cơ chế thử có thể dừng, lưu trạng thái cập nhật và đường recovery nếu tải hỏng. Phân biệt cập nhật lại bản cũ với hạ version trái chính sách.

[The Update Framework Specification](https://theupdateframework.github.io/specification/latest/) · [Go Build Documentation](https://pkg.go.dev/cmd/go)

## Giữ cho phiên bản cũ đọc được sự kiện mới

Bản 1 nhận sự kiện gồm mã đơn và số tiền. Bản 2 thêm đơn vị tiền tệ. Nếu dữ liệu cũ từng dùng nhiều loại tiền, tự điền VND sẽ làm sai lịch sử. Thử bốn cặp giữa hai phiên bản bên ghi và hai phiên bản bên đọc. Với bản ghi thiếu đơn vị, dùng thông tin có thể truy nguyên từ đơn gốc hoặc đưa vào hàng chờ xử lý. Ghi điều kiện nâng cấp và hạ phiên bản vào quyết định phát hành.

## Bài thực hành và tiêu chí kiểm chứng

Tạo ma trận target và phiên bản. Thử client cũ với cả hai API và kiểm cho thiết bị mẫu chỉ nhận được bản phù hợp. Mô phỏng cập nhật hỏng.

**Đợt rà kỹ thuật:** Xác minh key, metadata, policy version và support matrix của nền phân phối trước khi triển khai thật.

**Đề cương gốc:** [F09 — Phân phối phần mềm, dependency governance và đa nền tảng](../outline/f09-advanced-delivery-governance.md).
