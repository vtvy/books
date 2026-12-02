# A07 — Cấu trúc dữ liệu và thuật toán

## Bài toán mở đầu

Một công cụ quản lý công việc cần tìm theo mã, lấy việc ưu tiên cao, và sắp phụ thuộc. Tăng kích thước dữ liệu làm chương trình chậm khác nhau ở mỗi thao tác. Ta sẽ đặt câu hỏi về chi phí và chứng minh tính đúng trước khi chọn cấu trúc.

## Từ cách cũ đến cách hiện đại

Duyệt tuyến tính có chi phí khởi động thấp. Index, cây và hashing giảm công việc ở thao tác chủ đạo bằng cách lưu thêm cấu trúc. Chọn kỹ thuật theo giả định về dữ liệu, mô hình chi phí và hợp đồng đầu ra.

## A07.01 — Độ phức tạp và cấu trúc dữ liệu

Đếm thao tác trước, đo sau. Chọn cấu trúc theo workload gồm đọc, ghi, bộ nhớ và thứ tự.

### A07.01.01 — Big-O, worst/average/amortized và đo đạc

Big-O mô tả cận trên tiệm cận theo mô hình, không cho số miligiây. Worst-case xét đầu vào xấu nhất, average cần phân bố, amortized xét cả chuỗi. Dynamic array thỉnh thoảng sao chép O(n); nếu tăng sức chứa theo cấp số nhân thì tổng chi phí thêm n phần tử vẫn O(n) trong mô hình chuẩn. Benchmark cần đủ kích thước, warm-up và tách thời gian cấp phát.

[MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

### A07.01.02 — Array, list, stack, queue, deque và hash map

Array hỗ trợ truy cập theo chỉ số và locality tốt khi liền nhau. List liên kết thường đổi một liên kết rẻ khi đã có node, nhưng tìm node vẫn tốn. Stack lấy phần mới nhất, queue lấy phần cũ theo FIFO, deque hỗ trợ hai đầu. Hash map thuận tra theo khóa, phụ thuộc hash, phân bố và resize. Nếu cần đọc có thứ tự hoặc tìm range, chọn cấu trúc hỗ trợ trực tiếp thay vì sort lại ở mỗi lần gọi.

[MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

### A07.01.03 — Heap, cây cân bằng, trie, B-tree và union–find

Heap cho lấy phần tử ưu tiên và cập nhật theo quy tắc, không trả thứ tự tất cả phần tử trong O(1). Cây cân bằng hỗ trợ tìm và range có thứ tự. Trie dùng prefix với chi phí theo độ dài và bộ nhớ node. B-tree cho mỗi nút nhiều nhánh, nên cây thấp hơn và mỗi lần đọc một block (trang đĩa) loại được nhiều khóa hơn. Union–find gộp tập và kiểm kết nối, nhưng không tự hỗ trợ xóa cạnh tùy ý. Chọn dựa trên thao tác nào thật sự cần.

[Princeton Algorithms — tác giả](https://algs4.cs.princeton.edu/home/) · [PostgreSQL B-tree](https://www.postgresql.org/docs/current/btree.html)

Cấu trúc dữ liệu quyết định thao tác nào rẻ. Thuật toán phải giải thích vì sao thực hiện những thao tác đó theo thứ tự đã chọn sẽ tìm được đáp án.

## A07.02 — Kỹ thuật thiết kế thuật toán

Tính đúng dựa vào invariant và điều kiện. Chọn thuật toán sao cho điều kiện đầu vào thật sự được bảo đảm.

### A07.02.01 — Sắp xếp, tìm kiếm và divide-and-conquer

Với dãy đã sắp tăng dần, điều kiện `a[i] >= x` chuyển từ sai sang đúng nhiều nhất một lần. Khi tìm vị trí đầu tiên thỏa điều kiện, giữ bất biến: mọi chỉ số trước `lo` có giá trị nhỏ hơn `x`, còn mọi chỉ số hợp lệ từ `hi` trở đi có giá trị ít nhất bằng `x`. Nếu `a[mid] >= x`, đặt `hi = mid`. Nếu nhỏ hơn, đặt `lo = mid + 1`. Khi `[lo, hi)` rỗng, trả `lo`. Kết quả bằng độ dài dãy khi không có phần tử nào thỏa điều kiện, kể cả dãy trống. Kiểm thử điểm biên và giá trị trùng. Merge sort chia đôi và ghép. Tính ổn định giữ được thứ tự cũ giữa các phần tử có cùng khóa mới.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/) · [Python — bisect_left](https://docs.python.org/3/library/bisect.html#bisect.bisect_left)

### A07.02.02 — BFS, DFS, topo sort, shortest path và max flow

BFS đi theo lớp, tìm đường ít cạnh nhất trên đồ thị không trọng số hoặc cạnh bằng nhau. DFS phù hợp khám phá và phát hiện cấu trúc. Topo sort tồn tại nếu DAG. Với trọng số không âm, Dijkstra tối ưu tổng trọng số; BFS có thể lấy cạnh đường thẳng tốn 10 thay đường 2 cạnh, mỗi cạnh 1. Max flow thêm capacity và conservation để tối đa lượng truyền giữa nguồn và đích.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

### A07.02.03 — Backtracking, greedy và dynamic programming

Backtracking thử lựa chọn và cắt nhánh khi không thể hoàn thành. Greedy chọn cục bộ, cần chứng minh có thể hoán đổi để không mất tối ưu. Với đồng 1, 3, 4 và mục tiêu 6, greedy chọn 4+1+1 trong khi 3+3 tốt hơn. Dynamic programming lưu lời giải bài con có trạng thái và quan hệ chuyển phù hợp, chẳng hạn ít đồng nhất cho từng tổng đến 6. Đặt base case và hành vi không thể tạo tổng.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

### A07.02.04 — Randomized, approximation và online algorithm

Randomized algorithm dùng ngẫu nhiên, bảo đảm có thể ở kỳ vọng hoặc xác suất. Approximation làm rõ khoảng cách tới tối ưu trong điều kiện đã chứng minh. Online algorithm phải quyết định khi tương lai chưa biết, nên có thể đánh giá theo competitive ratio hoặc regret tùy bài. Một chọn nghịch với đầu vào không nhất thiết sai: cần xem được phép nhìn dữ liệu và chọn chuẩn đối chiếu nào.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

## Ví dụ có lời giải

Tìm vị trí đầu tiên có giá trị ≥ 4 trong `[1, 4, 4, 9]`. Ban đầu `[lo, hi) = [0, 4)`. Tại chỉ số 2, giá trị 4 cho phép đặt `hi = 2`. Tại 1, lại đặt `hi = 1`. Tại 0, giá trị 1 buộc đặt `lo = 1`. Hai biên gặp ở 1. Trả ngay khi lần đầu nhìn thấy 4 sẽ nhầm chỉ số 2 với vị trí đầu tiên.

## Bài thực hành và tiêu chí kiểm chứng

Implement tìm biên và kiểm bằng brute force trên mảng nhỏ. So BFS với Dijkstra trên đồ thị ví dụ. Chạy benchmark append và mô tả số lần resize, rồi dùng counterexample để bác một greedy.

**Đợt rà kỹ thuật:** Chạy fixture và kiểm độ phức tạp theo thao tác thật của cấu trúc đã chọn.

**Đề cương gốc:** [A07 — Cấu trúc dữ liệu và thuật toán](../outline/a07-data-structures-algorithms.md).
