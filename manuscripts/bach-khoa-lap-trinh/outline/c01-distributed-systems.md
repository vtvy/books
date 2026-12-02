# C01 — Hệ phân tán và thiết kế hệ thống

- **Bàn giao khi viết:** Một thiết kế có ước lượng tải và trace cho ba lỗi từng phần.
- **Mạch cũ → mới:** Một tiến trình và một DB → phân vùng, sao chép và truyền thông có thể lỗi từng phần.
- **Kiến thức nối sang:** [A05](a05-networks.md), [A10](a10-concurrency-parallel.md), [B04](b04-backend-api.md), [B08](b08-relational-data.md).

**Nguồn cấp chương.** [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/) · [Google SRE Book](https://sre.google/sre-book/table-of-contents/)

## C01.01 — Thời gian, đồng thuận và nhất quán

**Nguồn cấp mục.** [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)

- **C01.01.01 Đồng hồ vật lý, logical clocks và ordering.** Tách thứ tự nhân quả khỏi timestamp quan sát. [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)
- **C01.01.02 Partition, replication, quorum và CAP.** Xác định hành vi đọc/ghi khi cụm mất liên lạc. [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)
- **C01.01.03 Consensus, Raft, leader election và split-brain.** Trace một leader cũ sau khi mất quorum. [Raft paper](https://raft.github.io/raft.pdf)

## C01.02 — Kiến trúc, chịu lỗi và sizing

**Nguồn cấp mục.** [Google SRE Book](https://sre.google/sre-book/table-of-contents/) · [AWS Builders’ Library](https://aws.amazon.com/builders-library/)

- **C01.02.01 Modular monolith, service boundary và microservices.** So chi phí vận hành, độc lập phát hành và phối hợp thay đổi. [Microsoft Architecture Styles](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/)
- **C01.02.02 Queue, log, pub/sub, ordering và consumer groups.** Trace trạng thái sau consumer crash trước khi commit offset. [Kafka Design](https://kafka.apache.org/documentation/#design)
- **C01.02.03 Retry, timeout, jitter, circuit breaker và load shedding.** Tính khi nào retry khuếch đại tải và chỉ định nơi áp dụng budget. [AWS Timeouts, Retries, Backoff and Jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)
- **C01.02.04 Outbox, CDC, saga, CQRS và event sourcing.** Phân biệt trạng thái nghiệp vụ, phát thông điệp và hành động bù. [Debezium Outbox](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html) · [Azure Architecture Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)
- **C01.02.05 Sharding, CDN, hot key và capacity model.** Ước lượng băng thông, working set và chi phí một vùng quá tải. [Google SRE Book](https://sre.google/sre-book/table-of-contents/) · [AWS Builders’ Library](https://aws.amazon.com/builders-library/)
