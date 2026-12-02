# C07 — Data engineering, BI và quản trị dữ liệu

## Bài toán mở đầu

Báo cáo sáng thứ hai tăng khi đơn chủ nhật đến muộn. Sau một lần đổi địa chỉ, tổng doanh thu lại gấp đôi. Hãy tìm thông tin nào đến muộn và bảng nào sai grain.

## Từ cách cũ đến cách hiện đại

Báo cáo từ tệp tận dụng quy trình sẵn có nhưng khó tái lập. Warehouse quy chuẩn phép biến đổi. Streaming cập nhật sớm và cần xử lý trễ. Metadata, lineage và contract giải thích quá trình tính khi nguồn đổi.

## C07.01 — Batch, stream và lưu trữ phân tích

Tách thời điểm xảy ra, thời điểm nhận và lúc công bố. Chọn thiết kế có thể chạy lại mà vẫn giữ lịch sử.

### C07.01.01 — ETL/ELT, orchestration, incremental và backfill

ETL biến đổi trước khi nạp, ELT đưa dữ liệu vào đích rồi biến đổi. Orchestration thực hiện job theo phụ thuộc và chính sách retry. Incremental theo checkpoint, còn backfill tái xử lý quá khứ. Dùng ID để merge hoặc thay partition rõ ràng. Chạy cùng lô hai lần rồi kiểm số count, tổng và side effect ở sink.

[Apache Airflow Core Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html)

### C07.01.02 — Event time, watermark, window và late data

Event time là mốc theo sự kiện, processing time là lúc hệ xử lý. Window nhóm theo khoảng. Watermark biểu đạt tiến độ theo cơ chế engine. Sự kiện đến muộn có thể cập nhật số đã công bố hoặc đi luồng ngoại lệ. Định nghĩa báo cáo tạm, cutoff và xử lý correction. Sai đồng hồ ở nguồn cần chính sách riêng.

[Apache Beam](https://beam.apache.org/documentation/programming-guide/)

### C07.01.03 — Columnar format, partition, warehouse, OLAP và lakehouse

Columnar format giúp đọc cột cần thiết. Partition pruning giảm tệp đọc nếu filter tương thích, nhưng quá nhiều file nhỏ làm tăng overhead. Warehouse hoặc OLAP cung cấp năng lực truy vấn phân tích. Lakehouse quản lý snapshot và schema trên tệp theo định dạng. So số byte scan, số file mở và nhu cầu cập nhật thay vì chỉ chọn theo tên nền tảng.

[Apache Parquet](https://parquet.apache.org/docs/) · [Apache Iceberg Spec](https://iceberg.apache.org/spec/)

## C07.02 — Mô hình phân tích và data governance

Mỗi fact có một grain. Dữ liệu phát hành cần nghĩa, quyền và nguồn gốc.

### C07.02.01 — Fact, dimension, grain, SCD và semantic layer

Fact có grain như một dòng đơn. Dimension mô tả thuộc tính. SCD giữ lịch sử thuộc tính khi thay đổi. Khi nối một order line với hai version dimension, tổng có thể nhân đôi. Áp quy tắc khoảng thời gian không chồng và match theo event time. Semantic layer định nghĩa số đo, thuế, currency, thời điểm và filter để nhiều báo cáo dùng chung.

[Microsoft Star Schema](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)

### C07.02.02 — Data catalog, lineage, data quality và data contract

Catalog cho thấy owner và nghĩa. Lineage nối dataset và job, có thể tới cột nếu công cụ hỗ trợ. Data quality kiểm tính hợp lệ, độ mới và phân bố. Data contract mô tả schema, nghĩa và chính sách đổi. Khi nguồn đổi cent sang đồng mà kiểu số không đổi, test kiểu không bắt được. Giữ fixture đơn vị và đường thông báo consumer.

[OpenLineage](https://openlineage.io/docs/) · [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/)

### C07.02.03 — CDC, PII masking và phân quyền dữ liệu phân tích

CDC nối snapshot và thay đổi sau mốc chỉ định. Consumer dùng checkpoint và xử lý bản trùng hoặc lệch thứ tự tùy nguồn. Mask định danh khi lớp downstream chỉ cần phân tích tổng hợp. Thực hiện hạn quyền ở lớp raw, curated và công bố, và truyền chính sách retention hoặc correction xuyên warehouse. Ghi mốc và nguồn để tái lập snapshot.

[Debezium Architecture](https://debezium.io/documentation/reference/stable/architecture.html) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

## Doanh thu bị nhân đôi sau khi khách chuyển địa chỉ

Khách K có địa chỉ A hiệu lực trước ngày 15 và B từ ngày 15. Một đơn trị giá 100 được lập ngày 14. Nối theo mỗi mã K cho hai dòng và tổng 200. Nối thêm điều kiện thời gian của đơn thuộc khoảng hiệu lực trả đúng một dòng A và tổng 100. Khi đơn đến kho phân tích ngày 16, ngày nạp phục vụ theo dõi độ trễ, còn ngày 14 quyết định phiên bản địa chỉ cần dùng cho báo cáo này.

## Bài thực hành và tiêu chí kiểm chứng

Dựng ba đơn, hai phiên bản địa chỉ và một sự kiện muộn. Chạy backfill hai lần, so tổng từng kỳ, rồi nối một chỉ số dashboard về field nguồn.

**Đợt rà kỹ thuật:** Chạy trên engine chỉ định, kiểm chứng event time, CDC lặp, quyền raw và schema evolution.

**Đề cương gốc:** [C07 — Data engineering, BI và quản trị dữ liệu](../outline/c07-data-engineering.md).
