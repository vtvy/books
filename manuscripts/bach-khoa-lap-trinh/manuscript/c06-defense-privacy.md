# C06 — Phòng thủ hạ tầng, an ninh chuỗi cung ứng và quyền riêng tư

## Bài toán mở đầu

Một artifact mới đi vào production cùng với thay đổi quyền workload. Gần thời điểm đó xuất hiện hoạt động truy cập khác thường. Nhóm cần chứng minh nguồn build, xác định chính sách đã áp và giữ dữ liệu điều tra đúng phạm vi.

## Từ cách cũ đến cách hiện đại

Phòng thủ chu vi xem vị trí mạng là một dấu hiệu. Khi có nhiều workload, hệ sinh thái build và kho dữ liệu, quyền theo danh tính, provenance và quản trị vòng đời dữ liệu giúp kiểm soát tại từng ranh giới.

## C06.01 — Cloud, chuỗi cung ứng và kiểm soát thay đổi

Xác minh chuỗi source, build, registry, runtime. Đặt điều kiện phòng thủ mà hệ thống có thể kiểm chứng.

### C06.01.01 — Cloud posture, segmentation, workload identity và mTLS

Cloud posture gồm cấu hình, quyền và mức phơi nhiễm đang có. Segmentation giới hạn luồng. Workload identity xác định phần mềm đang gọi dựa trên chứng thực và phạm vi. mTLS bảo vệ kênh và xác thực hai đầu theo cấu hình; ứng dụng hoặc policy vẫn xét được phép đọc, ghi hay không. Thử ca workload đúng danh tính nhưng thiếu quyền theo tài nguyên.

[NIST Zero Trust](https://csrc.nist.gov/pubs/sp/800/207/final) · [SPIFFE](https://spiffe.io/docs/latest/spiffe-about/)

### C06.01.02 — SBOM, signing, provenance và admission policy

SBOM kê thành phần theo lược đồ. Provenance mô tả cách artifact được tạo và đầu vào. Chữ ký xác minh tuyên bố hoặc nội dung theo khóa tin. Admission policy kiểm digest, signer và điều kiện build. Nối bản SBOM và tuyên bố cùng digest của artifact thật. Thiết kế cách xử lý khi nguồn khóa cần thay hoặc bản phát hành phải thu hồi.

[SPDX Specification](https://spdx.github.io/spdx-spec/) · [SLSA](https://slsa.dev/spec/)

### C06.01.03 — Mobile, API và OT dưới góc kiểm soát phòng thủ

Mobile xem dữ liệu ở thiết bị và vòng đời, API xem danh tính và quyền theo đối tượng, OT còn có yêu cầu an toàn vật lý và gián đoạn hạn chế. Mỗi môi trường cần phạm vi kiểm soát và đánh giá riêng. Với OT, ưu tiên cơ chế giám sát và kiểm tra trong môi trường phù hợp, có người phụ trách vận hành cùng xác nhận.

[OWASP MASVS](https://mas.owasp.org/MASVS/) · [NIST OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)

## C06.02 — Điều tra, ứng phó và privacy engineering

Thiết kế trước cách triage, phân quyền vật chứng và xử lý dữ liệu nhạy cảm xuyên các bản sao.

### C06.02.01 — SOC, alert triage, forensics và bằng chứng

SOC nhóm cảnh báo theo tài sản, thời điểm và ảnh hưởng. Timeline ghi nguồn, mức chính xác của đồng hồ, người thu và quyết định. Khi copy vật chứng theo quyền, lưu kiểm tính toàn vẹn và lịch sử bàn giao. Quan sát và diễn giải dùng hai trường khác nhau để kết luận còn sửa được nếu có dữ liệu mới.

[NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### C06.02.02 — Minimization, retention, consent và xóa dữ liệu

Minimization giảm trường thu thập. Retention quy định thời gian giữ và lý do. Consent nếu áp dụng có phạm vi, mốc thu và thu hồi. Xóa cần xét nguồn, cache, log, phân tích và backup. Chu kỳ xử lý có bằng chứng và trạng thái nơi chưa xử lý, thẩm quyền đọc và điều kiện giữ theo quy định.

[NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### C06.02.03 — Tách danh tính, differential privacy và trusted computation

Pseudonymization giảm khả năng thấy danh tính trực tiếp nhưng mapping hoặc nguồn kết hợp có thể nối lại. Differential privacy đặt bảo đảm về ảnh hưởng của một cá nhân theo mô hình lân cận và ngân sách. Trusted computation bảo vệ trong một phạm vi tính toán với giả định cụ thể. Chọn theo mục tiêu nội bộ hay dữ liệu công bố, chất lượng cần giữ và mô hình đe dọa.

[NIST Differential Privacy Guidelines](https://csrc.nist.gov/pubs/sp/800/226/final) · [Confidential Computing Consortium](https://confidentialcomputing.io/)

## Từ một cảnh báo đến bằng chứng có thể kiểm tra

09:01 workload W nhận thêm quyền đọc. 09:04 hệ thống ghi một lượt truy vấn từ W. 09:07 cảnh báo xuất hiện. Muốn xác định artifact nào thực hiện truy vấn, nối log quyền với định danh workload, thời điểm deploy và digest của container tại 09:04. Nếu chỉ biết digest đang chạy lúc điều tra, ghi rõ khoảng trống bằng chứng. Trình tự ba mốc tự nó chưa chứng minh nguyên nhân.

## Bài thực hành và tiêu chí kiểm chứng

Dựng ma trận quyền workload và policy với digest, provenance. Xây timeline khi quyền thay đổi. Vẽ vòng đời một email từ nguồn, cache đến kho phân tích và xử lý xóa.

**Đợt rà kỹ thuật:** Đối chiếu policy với hệ triển khai, diễn tập bằng dữ liệu tổng hợp và rà quyền vật chứng.

**Đề cương gốc:** [C06 — Phòng thủ hạ tầng, an ninh chuỗi cung ứng và quyền riêng tư](../outline/c06-defense-privacy.md).
