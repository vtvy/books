# B09 — NoSQL, tìm kiếm và kho dữ liệu chuyên dụng

## Bài toán mở đầu

Một trang sản phẩm cần đọc nhanh, tìm từ đồng nghĩa và hiển thị lịch sử cảm biến. Cơ sở dữ liệu quan hệ giữ bản ghi giao dịch có thẩm quyền. Chương này xét tải nào đáng dùng kho chuyên dụng và làm sao quản lý bản sao, độ mới và lỗi.

## Từ cách cũ đến cách hiện đại

Tệp hoặc một DB chung giản lược vận hành, nhưng tải tìm kiếm, bộ nhớ đệm và chuỗi thời gian có đặc tính khác. Kho chuyên dụng chọn data model và index theo workload, cùng trách nhiệm đồng bộ, backup và quản trị quyền mới.

## B09.01 — Key-value, document và wide-column

Bắt đầu từ access pattern, kích thước, tỷ lệ ghi và mô hình consistency.

### B09.01.01 — Key-value cache, TTL, eviction và invalidation

Key-value truy theo khóa, phù hợp cache khi có nguồn gốc rõ. TTL giới hạn tuổi, eviction giải phóng bộ nhớ, invalidation đồng bộ với thay đổi theo mức. Nhiều request đồng thời sau hết hạn có thể stampede. Thử cache miss với hot key và áp cơ chế gộp làm mới hoặc jitter TTL theo thiết kế. Định nghĩa phục vụ dữ liệu cũ khi nguồn lỗi.

[Redis Eviction](https://redis.io/docs/latest/develop/reference/eviction/)

### B09.01.02 — Document, aggregate embedding và truy vấn

Document embed tiện khi dữ liệu thường đọc và sửa như một aggregate vừa giới hạn kích thước. Reference phù hợp khi có vòng đời độc lập hoặc quan hệ nhiều-nhiều. So lượng đọc và write amplification khi đổi dữ liệu chung. Index truy vấn theo field cần chọn từ workload. Một document phân mảnh sau khi tăng kích thước có thể làm read chậm theo hệ đã chọn.

[MongoDB Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/)

### B09.01.03 — Wide-column, partition key, LSM và compaction

Wide-column chọn partition key theo cách đọc. Nếu một tenant tạo phần lớn dữ liệu, một partition có thể nóng. LSM gom ghi rồi compact các cấu trúc làm tăng số byte ghi hoặc ảnh hưởng read. Theo dõi partition size, skew và compaction. Hệ phù hợp cho append theo khóa còn cần chiến lược sang ngày mới và cleanup.

[Apache Cassandra Storage Engine](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html)

## B09.02 — Graph, search, time series và vector

Mỗi index phục vụ truy vấn và cách chấm điểm riêng. So với baseline đúng trước khi tối ưu.

### B09.02.01 — Graph model và traversal

Graph model lưu node, cạnh và thuộc tính. Truy đường đi nhiều bước nhanh hay chậm phụ thuộc fan-out và filter. Nếu một node có hàng triệu cạnh, truy không giới hạn có thể không phù hợp. Chọn hướng traversal, độ sâu, loại cạnh và quyền theo nhu cầu. So với truy vấn quan hệ của một đồ thị nhỏ để hiểu giá trị thực.

[Neo4j Cypher Manual](https://neo4j.com/docs/cypher-manual/current/)

### B09.02.02 — Inverted index, BM25, analyzer và relevance

Inverted index nối token tới tài liệu. Analyzer quyết định tách từ, chuẩn hóa và biến thể. BM25 xếp theo khớp từ trong điều kiện cụ thể, khác filter facet hoặc business ranking. Dùng truy vấn có tên tiếng Việt, lỗi gõ và từ đồng nghĩa để so. Chấm relevance trên bộ nhãn thay vì chỉ nhìn điểm do engine sinh.

[Elasticsearch Full Text Queries](https://www.elastic.co/docs/reference/query-languages/query-dsl/full-text-queries)

### B09.02.03 — Time series, retention, downsampling và cardinality

Chuỗi thời gian được lập theo thời điểm và nhãn. Retention giới hạn dữ liệu, downsampling giữ kết quả tóm tắt dùng cho kỳ dài. Label ID thiết bị hoặc request có thể tạo số series cao. Tính số tổ hợp và chọn dimension cần thật. Khi tổng hợp, đừng trung bình các phân vị; giữ thống kê hoặc cấu trúc đủ theo mục tiêu.

[Prometheus Storage](https://prometheus.io/docs/prometheus/latest/storage/)

### B09.02.04 — ANN vector search, hybrid và recall@k

ANN tìm hàng xóm gần đúng theo vector, đánh đổi recall với latency và tài nguyên. Đo recall@k theo kết quả gần nhất chính xác hoặc theo chuẩn đã chọn. Hybrid ghép từ khóa và vector theo cơ chế điểm. Filter quyền và nhóm phải được áp đúng lúc với top K. Đánh giá theo nhóm query và đo riêng khi dữ liệu tăng hoặc embedding đổi.

[pgvector](https://github.com/pgvector/pgvector) · [Elasticsearch kNN](https://www.elastic.co/docs/solutions/search/vector/knn)

## Đo chất lượng tìm kiếm trên một truy vấn

Giả sử phép tìm chính xác trả ba mã gần nhất là A, B, C. Chỉ mục gần đúng trả B, D, A. Có hai mã chung nên recall@3 so với tập chuẩn là 2/3. Đo lại sau khi tăng mức tìm kiếm của chỉ mục, giữ nguyên vector, bộ lọc và tập dữ liệu. Nếu truy vấn theo tenant, tập chuẩn cũng phải được lọc theo cùng tenant. Dùng tập chuẩn toàn hệ thống sẽ trộn sai quyền truy cập với sai số của thuật toán.

## Bài thực hành và tiêu chí kiểm chứng

Chọn ba workload và mô tả index, nguồn có thẩm quyền, độ mới, chi phí và giao thức phục hồi. Dựng ca cache stampede và đánh giá search theo một bộ nhãn.

**Đợt rà kỹ thuật:** Chạy test trên từng engine có version, đo p95, recall, độ mới và mức chuyển sự cố phù hợp.

**Đề cương gốc:** [B09 — NoSQL, tìm kiếm và kho dữ liệu chuyên dụng](../outline/b09-specialized-stores.md).
