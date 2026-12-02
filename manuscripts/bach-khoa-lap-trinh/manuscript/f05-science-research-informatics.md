# F05 — Tin học nghiên cứu, dữ liệu học thuật và khoa học sự sống

## Bài toán mở đầu

Một nhóm khác muốn chạy lại phân tích từ bộ dữ liệu công bố nhưng file đã đổi và notebook không ghi phiên bản thư viện. Chương này bảo toàn đầu vào, phương pháp, metadata và khả năng diễn giải bằng dữ liệu tổng hợp.

## Từ cách cũ đến cách hiện đại

Tệp cá nhân và notebook hỗ trợ khám phá. Workflow và repository cho phép tái chạy với phiên bản cố định và biết kết quả nào dựa trên dữ liệu nào. Tái lập cũng cần hiểu giả định đo.

## F05.01 — Dữ liệu nghiên cứu và phép tính tái lập

Ghi vừa đủ để chạy lại, đối chiếu dữ liệu và tuân thủ điều khoản chia sẻ.

### F05.01.01 — Workflow, container, provenance và dataset versioning

Workflow mô tả job, đầu vào, đầu ra và dependency. Container có thể đóng gói môi trường, nhưng dữ liệu và tham số vẫn cần định danh. Dataset versioning giữ snapshot hoặc digest. Provenance lưu nguồn, biến đổi, công cụ và thời điểm. Chạy lại trên máy khác kiểm hash khi deterministic, hoặc tolerance với số học khác platform.

[Common Workflow Language](https://www.commonwl.org/v1.2/) · [DataCite Metadata Schema](https://schema.datacite.org/)

### F05.01.02 — Metadata, DOI, repository và điều khoản chia sẻ

Metadata mô tả tác giả, thời điểm, phương pháp, định dạng, phiên bản và license. DOI giúp trỏ đối tượng theo cơ chế, vẫn cần xem DOI dẫn phiên bản cụ thể hay landing page tổng. Repository áp quyền, embargo và thông tin cách trích. Kiểm một người đọc độc lập có tìm được đơn vị đo và điều kiện sử dụng.

[Common Workflow Language](https://www.commonwl.org/v1.2/) · [DataCite Metadata Schema](https://schema.datacite.org/)

### F05.01.03 — Dữ liệu tham chiếu, định dạng và phân tích thống kê

Dữ liệu tham chiếu có phiên bản và điều kiện ứng dụng. Kiểm field, đơn vị, mã thiếu, nguồn và phương pháp thu trước khi chọn phân tích. Ví dụ dùng dữ liệu tổng hợp để thử thống kê với nhóm khác nhau và missingness, ghi giả định độc lập hoặc phân phối. Chính sách chia sẻ tách thông tin công khai khỏi những gì chỉ dùng nội bộ.

[NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/) · [NIH Data Sharing](https://www.grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms)

## Tái lập trung bình sau một lần thay dữ liệu

Ba lần đo cho kết quả 4, 5 và 9 mg. Trung bình là 6 mg. Khi phòng thí nghiệm sửa lần cuối thành 6 mg, trung bình mới là 5 mg. Lưu phiên bản bảng đầu vào, đơn vị, quy tắc làm tròn và mã tính cho từng lần công bố. Người đọc có thể tái tạo cả hai kết quả và truy nguyên chênh lệch về đúng phép đo.

## Bài thực hành và tiêu chí kiểm chứng

Tạo workflow hai bước với dữ liệu giả lập, manifest phiên bản và metadata. Chạy lại và ghi tiêu chí kết quả. Đưa cho một người khác thử tìm đơn vị và phép biến đổi.

**Đợt rà kỹ thuật:** Rà chính sách repository, hạn chế dữ liệu và chạy tái lập ở môi trường độc lập.

**Đề cương gốc:** [F05 — Tin học nghiên cứu, dữ liệu học thuật và khoa học sự sống](../outline/f05-science-research-informatics.md).
