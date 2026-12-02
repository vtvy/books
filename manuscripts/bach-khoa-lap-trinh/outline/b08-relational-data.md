# B08 — Cơ sở dữ liệu quan hệ và SQL

- **Bàn giao khi viết:** Schema, bộ truy vấn, execution plan và kiểm tra concurrent transaction.
- **Mạch cũ → mới:** Tệp và cập nhật chắp vá → quan hệ, constraint và transaction → tối ưu truy vấn dựa trên thống kê.
- **Kiến thức nối sang:** [A04](a04-os-storage.md), [A07](a07-data-structures-algorithms.md), [B02](b02-design-maintainability.md).

**Nguồn cấp chương.** [PostgreSQL Documentation](https://www.postgresql.org/docs/current/)

## B08.01 — Mô hình quan hệ và truy vấn

**Nguồn cấp mục.** [PostgreSQL SQL Language](https://www.postgresql.org/docs/current/sql.html)

- **B08.01.01 ERD, khóa, constraint, normalization và dữ liệu thời gian.** Tìm anomaly khi cập nhật và mô hình hóa khoảng hiệu lực. [PostgreSQL SQL Language](https://www.postgresql.org/docs/current/sql.html)
- **B08.01.02 JOIN, NULL, GROUP BY, window và CTE.** Sửa truy vấn báo cáo mất hàng trống và nhân bản tổng. [PostgreSQL SQL Language](https://www.postgresql.org/docs/current/sql.html)
- **B08.01.03 Index, selectivity, query plan và thống kê.** Giải thích một plan đổi khi phân bố dữ liệu thay đổi. [PostgreSQL Indexes](https://www.postgresql.org/docs/current/indexes.html) · [PostgreSQL Using EXPLAIN](https://www.postgresql.org/docs/current/using-explain.html)

## B08.02 — Transaction, vận hành và migration

**Nguồn cấp mục.** [PostgreSQL Concurrency Control](https://www.postgresql.org/docs/current/mvcc.html) · [PostgreSQL Backup and Restore](https://www.postgresql.org/docs/current/backup.html)

- **B08.02.01 ACID, isolation, MVCC, lock và deadlock.** Tái hiện write skew trong lịch điều phối. [PostgreSQL Transaction Isolation](https://www.postgresql.org/docs/current/transaction-iso.html)
- **B08.02.02 WAL, replica, failover và point-in-time recovery.** Thử phục hồi đến trước một thay đổi dữ liệu sai. [PostgreSQL Continuous Archiving](https://www.postgresql.org/docs/current/continuous-archiving.html) · [PostgreSQL High Availability](https://www.postgresql.org/docs/current/high-availability.html)
- **B08.02.03 ORM, N+1, migration tương thích và backfill.** Tách expand, migrate và contract trong lần thay đổi schema. [Hibernate ORM User Guide](https://docs.jboss.org/hibernate/orm/current/userguide/html_single/Hibernate_User_Guide.html) · [PostgreSQL ALTER TABLE](https://www.postgresql.org/docs/current/sql-altertable.html)
