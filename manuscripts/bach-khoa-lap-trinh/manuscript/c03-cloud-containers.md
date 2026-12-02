# C03 — Cloud, container và vận hành đa vùng

## Bài toán mở đầu

Dịch vụ kho chạy trên hai zone. Tải tăng, một Pod mới hoạt động nhưng chưa sẵn sàng, còn Pod có dữ liệu đang chờ đĩa tại zone đã mất. Hãy giải thích cách lớp mạng, scheduler và lưu trữ nhìn thấy ba tình huống.

## Từ cách cũ đến cách hiện đại

Máy vật lý mất thời gian cấp phát. VM ảo hóa máy. Container đóng gói tiến trình và dùng kernel của môi trường chạy. Điều phối làm cho trạng thái thực tiến về mong muốn. Dịch vụ quản lý chuyển trách nhiệm theo hợp đồng và thường thay đơn vị tính chi phí.

## C03.01 — Container, image và orchestration

Đọc từ image tới tiến trình và endpoint thực. Khả năng chạy không đủ để kết luận ứng dụng nhận được traffic.

### C03.01.01 — VM, image layer, registry và runtime

VM có hệ điều hành khách, còn container thường dùng kernel host cùng cơ chế cô lập tiến trình. Image gồm cấu hình và layers. Registry phân phối, runtime tạo container. Tag có thể đổi trỏ; digest xác định nội dung. Khi điều tra, truy digest đang chạy tới build, artifact nền và hợp đồng runtime.

[OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

### C03.01.02 — Pod, Deployment, Service, ingress và scheduling

Pod là đơn vị lập lịch. Deployment quản lý rollout, replica và việc thay thế theo controller. Service tạo địa chỉ logic tới endpoint. Ingress hoặc gateway phụ thuộc controller để xử lý lưu lượng. Readiness nói ứng dụng có thể nhận traffic. Nếu probe dùng dependency đang lỗi, cần xem tác động khi cả cụm cùng rút endpoint thay vì chỉ một Pod.

[OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

### C03.01.03 — Resource requests, autoscaling, volume và stateful workloads

Scheduler dựa trên resource requests và ràng buộc, còn limit ảnh hưởng runtime, gồm trường hợp giới hạn bộ nhớ. Autoscaling quan sát một tín hiệu có thời gian phản hồi. Volume có thể giới hạn zone. Một workload stateful bị dời node cần quyền và dữ liệu còn truy cập được. Phân biệt pending, terminated và ứng dụng đang chạy nhưng báo dữ liệu không có.

[OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

## C03.02 — Kiến trúc cloud và kinh tế vận hành

Cloud là phối hợp dịch vụ có trách nhiệm, đường mạng và phạm vi chịu lỗi khác nhau.

### C03.02.01 — IaaS/PaaS/SaaS, serverless và shared responsibility

IaaS giao nhiều lớp tự quản hơn. PaaS quản lý các phần của runtime hoặc platform. SaaS đưa phần mềm tới người dùng. Serverless triển khai theo cơ chế kích hoạt và giới hạn sử dụng cụ thể. Dù quản lý hộ, đội sử dụng vẫn chịu trách nhiệm phần cấu hình, quyền, dữ liệu và hành vi ứng dụng thuộc mình. Lập bảng cho dịch vụ thật trước khi tính công.

[AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)

### C03.02.02 — VPC, network segmentation, IAM và multi-region

VPC giới hạn địa chỉ và luồng mạng. Segmentation quy định hợp đồng giữa nhóm tài nguyên; IAM quy định chủ thể được thực hiện hành động. Khi failover vùng, kiểm tra DNS, key, secret, quota, replication và phụ thuộc bên ngoài. Đặt phương án ngăn hai primary cùng ghi và cách trả lời khi dữ liệu dự phòng còn trễ.

[AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)

### C03.02.03 — FinOps, unit economics, egress và carbon awareness

FinOps xem chi phí theo đơn vị có nghĩa như 1.000 giao dịch hoàn tất. Chi phí egress phụ thuộc đường đi, size, cache và điều khoản. Fixture dùng 2 TB và 0,05 đơn vị/GB, quy đổi 1 TB = 1.000 GB thì phí 100. Carbon awareness cần phạm vi đo và đơn vị chức năng, rồi theo dõi chi phí và chất lượng khi dời workload.

[FinOps Framework](https://www.finops.org/framework/) · [Software Carbon Intensity](https://sci.greensoftware.foundation/)

## Điều gì xảy ra khi mất một vùng khả dụng?

Hai zone có ba replica mỗi nơi, mỗi replica chịu được 100 yêu cầu/giây theo giả định đã đo. Ở tải 420 yêu cầu/giây, sáu replica xử lý trung bình 70 mỗi chiếc. Khi một zone mất, ba chiếc còn lại phải nhận 140 mỗi chiếc. Muốn tiếp tục phục vụ toàn bộ tải với mức 100, zone còn lại cần ít nhất năm replica sẵn sàng. Thời gian khởi động và quota còn quyết định có đạt được mức đó kịp lúc hay không.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ hai zone và ba kịch bản Pod pending, quá bộ nhớ, mất volume. Nêu tín hiệu phân biệt, cách vào service, chi phí bình thường và khi failover.

**Đợt rà kỹ thuật:** Dùng phiên bản Kubernetes và dịch vụ cụ thể để xác nhận probe, quyền, storage class và khả năng restore.

**Đề cương gốc:** [C03 — Cloud, container và vận hành đa vùng](../outline/c03-cloud-containers.md).
