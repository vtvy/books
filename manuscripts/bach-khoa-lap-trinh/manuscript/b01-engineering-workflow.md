# B01 — Quy trình kỹ thuật phần mềm và cộng tác

## Bài toán mở đầu

Người quản lý yêu cầu hệ thống duyệt nghỉ “nhanh và linh hoạt”. Hai đội hiểu khác nhau, thay đổi được gộp vào một pull request lớn khiến người duyệt khó nhận ra điểm bất đồng. Ta chuyển yêu cầu thành tình huống có tiêu chí, sau đó tổ chức lịch sử để ý định thay đổi có thể truy lại.

## Từ cách cũ đến cách hiện đại

Bản sao tệp và bàn giao cuối kỳ giúp làm nhanh một lần nhưng mất nguồn gốc và phản hồi. Version control tách lịch sử, review và tích hợp. Nhu cầu và evidence được nối từ đặc tả tới thao tác và kết quả.

## B01.01 — Từ nhu cầu đến đặc tả

Discovery xác định ai cần hành vi và tình huống nào chứng minh giá trị.

### B01.01.01 — Discovery, stakeholder và yêu cầu chức năng

Nói chuyện với người yêu cầu, người duyệt và hỗ trợ. Tìm trở ngại thật: người duyệt nghỉ thì yêu cầu mắc cứng. Viết chức năng theo input, quyền, trạng thái và nhánh lỗi. Ví dụ người được ủy quyền xử lý yêu cầu tạo sau ngày bắt đầu trong phạm vi phòng ban. Ghi điều còn chưa biết và kiểm prototype thay vì giải bằng phiếu yêu cầu mơ hồ.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### B01.01.02 — Quality attributes, acceptance criteria và traceability

Quality attributes cung cấp tiêu chí về latency, độ tin cậy hoặc thay đổi. Đặt tình huống có kích thích, môi trường và response, chẳng hạn 95% thao tác đọc dưới 300 ms ở 100 người dùng với dữ liệu mẫu. Giữ mã yêu cầu nối test, log và phạm vi phát hành. Khi số liệu ngoài mục tiêu, biết ai duyệt và tác động tới quyết định.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### B01.01.03 — Agile, feedback loop và quản trị thay đổi

Agile rút ngắn vòng dự đoán, thử, kiểm và chỉnh. Một increment nhỏ cho phép người dùng thử ủy quyền một phòng trước khi thêm cấu hình cả công ty. Ghi giả định, kết quả và thay đổi backlog. Nếu chính sách phê duyệt thay đổi, giữ trace từ yêu cầu được duyệt và xem dữ liệu cũ chịu quy tắc nào.

[Scrum Guide](https://scrumguides.org/scrum-guide.html) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## B01.02 — Git, review và hồ sơ dự án

Lịch sử tốt giữ được lý do và giúp sửa hoặc khôi phục một thay đổi.

### B01.02.01 — Object, commit graph, branch, merge và rebase

Git giữ các object và commit tham chiếu snapshot cùng parent. Branch là tham chiếu có thể tiến. Merge có thể fast-forward hoặc tạo commit nối nhánh tùy lịch sử và lựa chọn. Rebase thường phát lại thay đổi lên base mới, tạo commit ID mới. Vẽ DAG để dự đoán tác động tới người khác đang dựa trên các commit cũ.

[Pro Git](https://git-scm.com/book/en/v2)

### B01.02.02 — Commit nhỏ, code review và quản lý xung đột

Commit nhỏ gom thay đổi cùng ý định và có thể review độc lập. Review chú ý hợp đồng, test và tác động triển khai. Conflict chỉ ra Git không ghép tự động; conflict ngữ nghĩa vẫn có thể xảy ra khi Git ghép sạch. Khi một nhánh đổi enum còn nhánh kia thêm chính sách, đọc mục tiêu của cả hai và chạy test hành vi sau khi ghép.

[Pro Git](https://git-scm.com/book/en/v2)

### B01.02.03 — README, ADR, RFC và runbook

README giúp tái tạo bối cảnh nhanh. RFC ghi một đề xuất cần phản hồi. ADR ghi quyết định đã chọn, lựa chọn, lý do và điều kiện xét lại. Runbook ghi cách trực vận hành nhận diện và xử lý lỗi. Khi sửa quyết định, liên kết bản thay thế và thay đổi hướng dẫn ở nơi sử dụng.

[ADR — Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## Từ yêu cầu ủy quyền đến một ca nghiệm thu

Lan ủy quyền cho Minh duyệt đơn của tổ Bắc trong khoảng [09:00, 17:00). Hai người duyệt dùng chung giao diện. Để hai đội hiểu cùng một quy tắc, ghi ba kết quả quan sát được: lúc 09:00 Minh duyệt được đơn của tổ Bắc, cùng lúc đó đơn của tổ Nam bị từ chối, và đúng 17:00 quyền hết hiệu lực. Trong cả ba ca, hệ thống lưu danh tính người thực hiện. Khi chủ sản phẩm muốn đổi giờ kết thúc, ba ví dụ cho biết cần sửa hợp đồng nào và giữ nguyên điều kiện nào.

## Bài thực hành và tiêu chí kiểm chứng

Viết ba acceptance criteria cho ủy quyền, thêm một tiêu chí latency có tải và vẽ merge/rebase của DAG nhỏ. Làm một conflict giả lập rồi chứng minh hai ý định còn đúng.

**Đợt rà kỹ thuật:** Đối chiếu chất lượng tiêu chí với người dùng giả lập và chạy Git trên hai nền tảng nếu lệnh có khác.

**Đề cương gốc:** [B01 — Quy trình kỹ thuật phần mềm và cộng tác](../outline/b01-engineering-workflow.md).
