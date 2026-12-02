# C07 — Data engineering, BI và quản trị dữ liệu

- **Bàn giao khi viết:** Pipeline tái chạy được với lineage và dashboard có định nghĩa metric.
- **Mạch cũ → mới:** Báo cáo sao chép tay → warehouse và ETL → streaming, lakehouse và quản trị theo hợp đồng.
- **Kiến thức nối sang:** [B08](b08-relational-data.md), [B09](b09-specialized-stores.md), [C01](c01-distributed-systems.md).

**Nguồn cấp chương.** [Apache Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/) · [OpenLineage](https://openlineage.io/docs/)

## C07.01 — Batch, stream và lưu trữ phân tích

**Nguồn cấp mục.** [Apache Beam](https://beam.apache.org/documentation/programming-guide/) · [Apache Iceberg Spec](https://iceberg.apache.org/spec/)

- **C07.01.01 ETL/ELT, orchestration, incremental và backfill.** Chạy cùng partition hai lần và kiểm tra số liệu. [Apache Airflow Core Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html)
- **C07.01.02 Event time, watermark, window và late data.** Giải thích khi một báo cáo phải được cập nhật sau khi phát hành. [Apache Beam](https://beam.apache.org/documentation/programming-guide/)
- **C07.01.03 Columnar format, partition, warehouse, OLAP và lakehouse.** So chi phí scan, schema evolution và snapshot. [Apache Parquet](https://parquet.apache.org/docs/) · [Apache Iceberg Spec](https://iceberg.apache.org/spec/)

## C07.02 — Mô hình phân tích và data governance

**Nguồn cấp mục.** [Microsoft Star Schema](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema) · [OpenLineage](https://openlineage.io/docs/)

- **C07.02.01 Fact, dimension, grain, SCD và semantic layer.** Phát hiện nhân đôi doanh thu sau khi JOIN thuộc tính lịch sử. [Microsoft Star Schema](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)
- **C07.02.02 Data catalog, lineage, data quality và data contract.** Theo dấu một dashboard bị sai đến field nguồn đã đổi. [OpenLineage](https://openlineage.io/docs/) · [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/)
- **C07.02.03 CDC, PII masking và phân quyền dữ liệu phân tích.** Tái lập một snapshot và ràng buộc quyền theo lớp dữ liệu. [Debezium Architecture](https://debezium.io/documentation/reference/stable/architecture.html) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
