# B09 — NoSQL, tìm kiếm và kho dữ liệu chuyên dụng

- **Bàn giao khi viết:** Ma trận workload, cơ chế lưu trữ và nghĩa vụ vận hành.
- **Mạch cũ → mới:** SQL dùng chung cho mọi tải → chọn data model và index theo access pattern.
- **Kiến thức nối sang:** [A07](a07-data-structures-algorithms.md), [B08](b08-relational-data.md).

**Nguồn cấp chương.** [AWS Database Decision Guide](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html)

## B09.01 — Key-value, document và wide-column

**Nguồn cấp mục.** [Redis Data Types](https://redis.io/docs/latest/develop/data-types/) · [Apache Cassandra Data Modeling](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/)

- **B09.01.01 Key-value cache, TTL, eviction và invalidation.** Kiểm tra stampede và độ mới khi bản ghi gốc đổi. [Redis Eviction](https://redis.io/docs/latest/develop/reference/eviction/)
- **B09.01.02 Document, aggregate embedding và truy vấn.** Chọn embed hay reference dựa trên giới hạn ghi và access pattern. [MongoDB Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/)
- **B09.01.03 Wide-column, partition key, LSM và compaction.** Tìm hot partition và đánh đổi write amplification. [Apache Cassandra Storage Engine](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html)

## B09.02 — Graph, search, time series và vector

**Nguồn cấp mục.** [Neo4j Cypher Manual](https://neo4j.com/docs/cypher-manual/current/) · [Elasticsearch Reference](https://www.elastic.co/docs/reference/elasticsearch)

- **B09.02.01 Graph model và traversal.** Đo truy vấn nhiều bước theo fan-out. [Neo4j Cypher Manual](https://neo4j.com/docs/cypher-manual/current/)
- **B09.02.02 Inverted index, BM25, analyzer và relevance.** Đánh giá khác biệt giữa khớp từ, lọc facet và xếp hạng. [Elasticsearch Full Text Queries](https://www.elastic.co/docs/reference/query-languages/query-dsl/full-text-queries)
- **B09.02.03 Time series, retention, downsampling và cardinality.** Tính ảnh hưởng của tag có số giá trị lớn. [Prometheus Storage](https://prometheus.io/docs/prometheus/latest/storage/)
- **B09.02.04 ANN vector search, hybrid và recall@k.** Đo đánh đổi tốc độ–recall theo dữ liệu có bộ nhãn cố định. [pgvector](https://github.com/pgvector/pgvector) · [Elasticsearch kNN](https://www.elastic.co/docs/solutions/search/vector/knn)
