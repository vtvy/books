# A07 — Cấu trúc dữ liệu và thuật toán

- **Bàn giao khi viết:** Bộ bài tập gồm chứng minh, counterexample và benchmark.
- **Mạch cũ → mới:** Duyệt tuyến tính thường chậm ở quy mô lớn → index, hashing, cây và chọn chiến lược theo dữ liệu.
- **Kiến thức nối sang:** [A02](a02-math-logic.md), [A06](a06-programming-basics.md).

**Nguồn cấp chương.** [MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

## A07.01 — Độ phức tạp và cấu trúc dữ liệu

**Nguồn cấp mục.** [MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

- **A07.01.01 Big-O, worst/average/amortized và đo đạc.** Đo mảng tăng kích thước rồi giải thích chi phí amortized. [MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- **A07.01.02 Array, list, stack, queue, deque và hash map.** Chọn cấu trúc theo thao tác chủ đạo và cân nhắc locality. [MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
- **A07.01.03 Heap, cây cân bằng, trie, B-tree và union–find.** Chọn cấu trúc cho priority, prefix và kết nối. [Princeton Algorithms — tác giả](https://algs4.cs.princeton.edu/home/) · [PostgreSQL B-tree](https://www.postgresql.org/docs/current/btree.html)

## A07.02 — Kỹ thuật thiết kế thuật toán

**Nguồn cấp mục.** [MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

- **A07.02.01 Sắp xếp, tìm kiếm và divide-and-conquer.** Chứng minh biên của binary search và chọn stable sort khi thích hợp. [MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)
- **A07.02.02 BFS, DFS, topo sort, shortest path và max flow.** Dựng đồ thị phụ thuộc và giải thích khi trọng số làm BFS sai. [MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)
- **A07.02.03 Backtracking, greedy và dynamic programming.** So sánh lời giải qua counterexample của một chiến lược greedy. [MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)
- **A07.02.04 Randomized, approximation và online algorithm.** Giải thích đánh đổi khi chưa biết hết input hoặc exact solution quá đắt. [MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)
