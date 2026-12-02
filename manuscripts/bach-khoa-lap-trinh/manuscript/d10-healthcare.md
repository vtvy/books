# D10 — HealthTech, hồ sơ y tế và liên thông

## Bài toán mở đầu

Hệ gửi kết quả gặp hai mã bệnh nhân gần giống và một bản kết quả đã sửa. Mục tiêu kỹ thuật là nối đúng định danh, phiên bản và quyền đọc trong khi giữ dấu vết, bằng dữ liệu tổng hợp.

## Từ cách cũ đến cách hiện đại

Hồ sơ giấy và mã cục bộ thích hợp trong một đơn vị. Khi chuyển giữa hệ EHR, phòng xét nghiệm và bên chi trả, cần chuẩn resource, terminology, profile và quy định truy cập. Trao đổi đúng cú pháp vẫn cần nghĩa chung.

## D10.01 — HIS/EHR, liên thông và nghĩa dữ liệu

Dùng resource và profile theo trường hợp triển khai. Định danh, trạng thái và từ vựng hệ thống có vòng đời riêng.

### D10.01.01 — Patient identity, encounter, observation và order

Patient identity giữ định danh có nguồn cấp. Encounter ghi lượt chăm sóc, order ghi yêu cầu, observation ghi kết quả hoặc phép đo theo mô hình. Mã cục bộ có thể va chạm giữa cơ sở. Ghép hồ sơ theo chính sách và người có quyền, lưu lý do, hỗ trợ sửa gộp sai. Đặt ca giả lập hai bệnh nhân cùng tên và một lượt khám bị gắn nhầm.

[HL7 FHIR](https://hl7.org/fhir/)

### D10.01.02 — FHIR resource, profile, bundle và terminology binding

FHIR resource cho khái niệm có cấu trúc. Profile ràng buộc field, cardinality, extension và terminology theo use case. Bundle gom resource theo loại và ý nghĩa giao dịch. Một Observation đúng JSON có thể sai đơn vị hoặc hệ mã, hoặc dùng subject không hợp profile. Chọn release và implementation guide rồi kiểm cả cú pháp, các ràng buộc và fixture có nghĩa.

[HL7 FHIR](https://hl7.org/fhir/)

### D10.01.03 — ICD, SNOMED CT, LOINC và hình ảnh y khoa

ICD phục vụ phân loại và thống kê theo phiên bản. SNOMED CT mô tả thuật ngữ lâm sàng. LOINC nhận diện quan sát và xét nghiệm theo phạm vi. DICOM cung cấp chuẩn dữ liệu và trao đổi ảnh y khoa. Mapping nhiều hệ mã cần mục đích, phiên bản và trường hợp chỉ gần đúng. Giữ nguồn mapping và không thay một mã bằng một nhãn trông giống nhau khi chưa có tiêu chí.

[HL7 FHIR Terminologies](https://hl7.org/fhir/terminologies.html) · [DICOM Standard](https://www.dicomstandard.org/current)

## D10.02 — Điều phối hệ thống và bảo vệ dữ liệu

Audit, consent và provenance trả lời những câu hỏi khác nhau về quyền và nguồn của dữ liệu.

### D10.02.01 — Consent, provenance, audit và quyền theo ngữ cảnh

Consent biểu diễn điều kiện nếu áp dụng. Provenance ghi dữ kiện được tạo hoặc sửa bằng cách nào. Audit ghi ai truy cập và làm gì. Quyền còn có thể theo vai trò, quan hệ điều trị và mục đích. Dựng ca người phụ trách truy được kết quả, người ngoài phạm vi bị từ chối. Log chứa mã và mốc cần thiết, tránh sao thông tin nhạy cảm vượt nhu cầu.

[HL7 FHIR Security](https://hl7.org/fhir/security.html)

### D10.02.02 — Laboratory, pharmacy, claims và nguồn gốc kết quả

Lab có quy trình yêu cầu, lấy mẫu, kết quả sơ bộ và kết quả xác nhận hoặc sửa. Pharmacy và claims có quyết định, định danh và trạng thái riêng. Theo kết quả bằng mã nguồn và version rồi chuyển bản cập nhật, không ghi đè sao cho người đọc hiểu kết quả chưa bao giờ khác. Khi external system chậm, xác định trạng thái còn chờ và cách thông báo.

[FHIR Workflow](https://hl7.org/fhir/workflow.html) · [FHIR Financial Module](https://hl7.org/fhir/financial-module.html)

## Kết quả được sửa sau khi đã gửi

Trong dữ liệu tổng hợp, phòng xét nghiệm phát kết quả K7 phiên bản 1 đến hệ hồ sơ rồi gửi bản sửa phiên bản 2. Một bản sao v1 đến muộn sau v2. Lớp tiếp nhận lưu lịch sử và đối chiếu thứ tự phiên bản theo hợp đồng nguồn, nên màn hình hiện bản sửa. Khi audit, có thể xác định lúc nào hệ còn hiển thị bản đầu. Phân quyền xem lịch sử được xét cùng chủ thể và bối cảnh truy cập.

## Bài thực hành và tiêu chí kiểm chứng

Trace đặt hẹn, order, kết quả và bản điều chỉnh với Patient tổng hợp. Kiểm theo profile và tạo hai ca truy cập trái phép hoặc trùng định danh.

**Đợt rà kỹ thuật:** Ghi release FHIR, profile, hệ thuật ngữ và các quy định địa phương dùng trong bài. Không dùng dữ liệu thật.

**Đề cương gốc:** [D10 — HealthTech, hồ sơ y tế và liên thông](../outline/d10-healthcare.md).
