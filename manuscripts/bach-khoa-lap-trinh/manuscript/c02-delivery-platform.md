# C02 — DevOps, CI/CD, hạ tầng dưới dạng mã và platform engineering

## Bài toán mở đầu

Hai môi trường báo cùng tên bản phát hành nhưng một nơi lỗi vì dependency khác. Hãy tìm digest của mã đang chạy, quyết định xem có thể chuyển traffic về phiên bản cũ và ghi điều kiện dừng phát hành.

## Từ cách cũ đến cách hiện đại

Phát hành tay ít khâu nhưng khó lặp lại. Pipeline mô tả công việc kiểm tra, digest giữ định danh, còn IaC và GitOps mô tả trạng thái đích và độ lệch. Cấu hình và trách nhiệm vẫn phải được quyết định ở từng lớp.

## C02.01 — Build, artifact và phát hành

Đường phát hành giữ bằng chứng từng bước, từ đầu vào của build đến thứ người dùng nhận.

### C02.01.01 — Package manager, lockfile và reproducible builds

Package manager giải phụ thuộc bắc cầu. Lockfile giữ kết quả theo hợp đồng của công cụ. Build tái lập còn cần cố định toolchain, image nền, dữ liệu tải ngoài và những đầu vào như timestamp. Build hai lần ở môi trường sạch rồi so digest. Nếu lệch, thu nhỏ theo từng bước để tìm tệp khác, như đường dẫn được nhúng khi compile.

[Reproducible Builds](https://reproducible-builds.org/docs/)

### C02.01.02 — Pipeline, runner, artifact promotion và môi trường

Runner giải quyết tác vụ trong môi trường có quyền đã đặt. Artifact nên được tạo một lần cho đường promotion, gắn digest và kết quả kiểm tra rồi triển khai ở các môi trường với cấu hình riêng. Nếu mỗi môi trường tự build, so kết quả test có thể không còn ý nghĩa. Truy ngược từ digest đang chạy đến commit, pipeline và chính sách duyệt.

[DORA Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/)

### C02.01.03 — Feature flag, canary, blue/green và rollback dữ liệu

Feature flag tách deploy khỏi mở tính năng. Canary gửi một phần traffic sang bản mới rồi so tỷ lệ lỗi hoặc latency với đối chứng. Blue/green chuyển traffic giữa hai môi trường; dữ liệu dùng chung và chi phí cần tính riêng. Nếu bản mới thay đổi schema khiến bản cũ không đọc được, chỉ chuyển traffic về có thể thất bại. Dùng expand/contract và tập dượt rollback hoặc forward fix.

[Google SRE Canarying Releases](https://sre.google/workbook/canarying-releases/) · [OpenFeature](https://openfeature.dev/specification/)

## C02.02 — IaC, GitOps và developer platform

Khai báo tài nguyên khác việc vận hành ứng dụng. Tự phục vụ cần phân quyền và đường xử lý ngoại lệ.

### C02.02.01 — Provisioning, configuration, state và drift

IaC mô tả tài nguyên mong muốn. State giữ ánh xạ khai báo với ID ngoài và có thể chứa dữ liệu cần bảo vệ. Drift có thể đến từ thao tác sửa trực tiếp hoặc thay đổi của hệ thống ngoài. Xem plan, quyết định đưa tài nguyên về khai báo hay chấp nhận bổ sung thay đổi vào repo. Đặt khóa, quyền và cách xử lý khi thao tác bị gián đoạn.

[Terraform State](https://developer.hashicorp.com/terraform/language/state) · [OpenGitOps](https://opengitops.dev/)

### C02.02.02 — Reconciliation, policy as code và secret delivery

GitOps dùng cấu hình khai báo có phiên bản và controller đối chiếu trạng thái. Khi cụm đổi tay, controller có thể sửa hoặc cảnh báo theo policy. Policy as code kiểm nguồn artifact, giới hạn và cấu hình. Cấp secret lúc chạy qua cơ chế lưu phù hợp, quyền ngắn hạn nếu có thể. Khi bị gián đoạn hoặc secret hết hạn, cần hành vi có thể quan sát.

[OpenGitOps](https://opengitops.dev/) · [Open Policy Agent](https://www.openpolicyagent.org/docs/)

### C02.02.03 — Golden path, catalog, self-service và DX

Golden path là lựa chọn chuẩn giúp đội dựng service có pipeline và vận hành cơ bản. Catalog ghi owner, phụ thuộc, runbook và trạng thái. Self-service giảm thời gian chờ nếu biểu mẫu và phạm vi quyền rõ. Đo thời gian đến deploy đầu và số ticket phát sinh khi đi lệch chuẩn. Đường ngoại lệ cần có owner để template không trở thành nút thắt.

[CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/)

## Dừng canary khi tổng thể vẫn có vẻ tốt

Bản mới nhận 100 trong 10.000 request và lỗi 10 lần. Bản cũ nhận 9.900 request và lỗi 9 lần. Tỷ lệ toàn hệ thống là 0,19%, nhưng riêng bản mới lỗi 10%. Nếu hai nhóm có lưu lượng tương đương về loại yêu cầu, chênh lệch này đủ để điều tra trước khi mở rộng. Ghi digest và cấu hình của cả hai nhóm để có thể lặp phép so sánh.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ commit → build → test → staging → canary → production. Ghi digest và điều kiện chuyển tại mỗi bước. Tạo một drift, một canary lỗi và một migration phá tương thích để xác định hành động.

**Đợt rà kỹ thuật:** Chạy pipeline với runner sạch, kiểm chứng digest và diễn tập phương án phục hồi.

**Đề cương gốc:** [C02 — DevOps, CI/CD, hạ tầng dưới dạng mã và platform engineering](../outline/c02-delivery-platform.md).
