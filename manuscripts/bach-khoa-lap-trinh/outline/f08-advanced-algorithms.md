# F08 — Thuật toán nâng cao và cấu trúc dữ liệu theo workload

- **Bàn giao khi viết:** Bộ thí nghiệm so exact, approximate và external-memory theo phân bố dữ liệu.
- **Mạch cũ → mới:** Cấu trúc trong RAM → thuật toán quan tâm block, luồng dữ liệu và sai số.
- **Kiến thức nối sang:** [A07](a07-data-structures-algorithms.md), [A08](a08-theory-numerical.md), [B09](b09-specialized-stores.md).

**Nguồn cấp chương.** [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/) · [Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

## F08.01 — Cây, chuỗi và cấu trúc chuyên dụng

**Nguồn cấp mục.** [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

- **F08.01.01 Fenwick tree, segment tree và range query.** So point update, range aggregate và chi phí bộ nhớ. [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)
- **F08.01.02 String matching, suffix array và rolling hash.** So truy vấn mẫu đơn với nhiều mẫu và trường hợp đụng hash. [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)
- **F08.01.03 Persistent structure, external memory và cache-oblivious.** Tính chi phí giữ phiên bản và số block phải truy cập. [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

## F08.02 — Luồng dữ liệu, sketch và thuật toán quy mô lớn

**Nguồn cấp mục.** [Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

- **F08.02.01 Bloom filter, Count-Min Sketch và HyperLogLog.** Mô tả loại sai số, tham số bộ nhớ và truy vấn phù hợp. [Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)
- **F08.02.02 Reservoir sampling, locality-sensitive hashing và gần đúng.** So chất lượng với exact baseline khi dữ liệu tăng dần. [Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)
