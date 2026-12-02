# A10 — Concurrency, parallelism và hiệu năng tính toán

## Bài toán mở đầu

Hai luồng tăng cùng bộ đếm đủ 2.000 lần, kết quả nhỏ hơn 2.000. Sau khi thêm mutex, chương trình đúng nhưng throughput giảm. Một request bị hủy vẫn còn worker chạy. Chương này tìm nguyên nhân ở lịch thực thi, phạm vi đồng bộ và độ hữu hạn của tài nguyên.

## Từ cách cũ đến cách hiện đại

Thực thi tuần tự có một thứ tự rõ. Chia việc giữa thread, task hoặc GPU tăng công suất trong điều kiện phù hợp nhưng tạo dữ liệu dùng chung và ranh giới hủy. Từng mô hình giúp đơn giản một phần chi phí và làm một phần khác rõ hơn.

## A10.01 — Chia sẻ trạng thái và đồng bộ

Đưa lỗi về trace nhỏ. Xác định thao tác nguyên tử, cạnh đồng bộ và điều kiện tiến triển.

### A10.01.01 — Race, atomicity, visibility và happens-before

Hai thread cùng đọc 5, tự tăng rồi cùng ghi 6. Atomicity cho phép xem một thao tác như một bước không xen kẽ theo cơ chế. Visibility hỏi luồng khác thấy dữ liệu nào. Happens-before tạo thứ tự quan sát theo mô hình bộ nhớ, ví dụ qua khóa thích hợp. Việc từng lần đọc và ghi là nguyên tử chưa đủ để cả chuỗi đọc–sửa–ghi đúng.

[Java Memory Model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) · [Go Memory Model](https://go.dev/ref/mem)

### A10.01.02 — Mutex, semaphore, condition và deadlock

Mutex bảo vệ vùng tới hạn, semaphore giới hạn số quyền đồng thời, condition giúp chờ một predicate. Khi được đánh thức, kiểm lại predicate dưới quy ước phù hợp vì trạng thái có thể đổi. Deadlock có thể phát sinh khi A giữ K1 chờ K2 và B giữ K2 chờ K1. Đặt thứ tự khóa toàn phần và lấy theo thứ tự loại chu trình trong mô hình đã nêu. Vẫn cần kiểm giữ khóa trong I/O dài.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A10.01.03 — CAS, lock-free và contention

Compare-and-swap cập nhật nếu giá trị đang bằng giá trị kỳ vọng. Nếu cạnh tranh cao, nhiều lần thử lại làm tăng tải. Lock-free nghĩa có tiến triển hệ thống theo bảo đảm cụ thể, còn wait-free có bảo đảm tiến triển từng thao tác theo giới hạn. Cần xem ABA, quản lý bộ nhớ và mô hình memory ordering khi triển khai. Benchmark throughput và tail latency khi số luồng, số khóa nóng thay đổi.

[MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

Khóa bảo vệ trạng thái chung. Khi số tác vụ tăng, ta còn phải quyết định việc nào được chạy, việc nào được chờ và tín hiệu hủy đi tới đâu.

## A10.02 — Async, task và song song dữ liệu

Task và tác vụ song song cần cùng ngân sách, cũng như cách truyền hủy và xử lý khi chậm.

### A10.02.01 — Event loop, coroutine và structured concurrency

Event loop chạy công việc theo lịch của runtime. Coroutine tạm dừng theo điểm suspend; không mặc định chạy trên một lõi riêng. Structured concurrency gắn tác vụ con vào phạm vi cha và quy định hủy hoặc chờ. Khi request bị hủy, truyền tín hiệu xuống bước I/O hoặc kiểm trong vòng lặp. Cancellation hợp tác và cần xử lý cleanup, commit đã có hiệu lực và kết quả đến trễ.

[Kotlin Coroutines](https://kotlinlang.org/docs/coroutines-basics.html) · [Node.js Event Loop](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick)

### A10.02.02 — Actor, channel, backpressure và worker pool

Actor sở hữu trạng thái và nhận message. Channel truyền giữa tác vụ. Worker pool dùng số worker hữu hạn. Nếu sản xuất 1.000 việc/giây và xử lý được 800, queue vô hạn tăng 200 mỗi giây. Backpressure trì hoãn, loại hoặc đổi chiến lược tạo việc theo hợp đồng. Ghi giới hạn, deadline, thứ tự và ca producer xử lý khi gửi bị từ chối.

[Erlang Processes](https://www.erlang.org/doc/system/ref_man_processes.html) · [Go Pipelines](https://go.dev/blog/pipelines)

### A10.02.03 — Amdahl, locality, vectorization và GPU

Định luật Amdahl xem giới hạn tăng tốc theo phần tuần tự nếu khối lượng cố định. Với 10% tuần tự, trần lý tưởng là 10 lần dù nhiều worker. Locality và vectorization có thể cải thiện tốc độ bên trong mỗi worker. GPU phù hợp công việc song song đủ lớn để bù truyền và đồng bộ. Đo từng pha, thay kích thước và dữ liệu để xác định điểm bão hòa.

[MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [NVIDIA CUDA](https://docs.nvidia.com/cuda/cuda-programming-guide/)

## Ví dụ có lời giải

Mỗi giây producer gửi 1.000 việc, worker xử lý 800. Với hàng đợi trống chứa tối đa 600 việc, sau khoảng ba giây ở tốc độ đều, hàng đợi đầy. Tăng sức chứa lên 1.200 chỉ dời mốc tới khoảng sáu giây. Muốn chịu tải lâu dài phải thay đổi tốc độ nhận hoặc xử lý, hoặc xác định việc nào có thể từ chối.

## Bài thực hành và tiêu chí kiểm chứng

Dựng lịch race, sửa bằng một primitive rồi đo khi tranh chấp tăng. Giới hạn queue và hủy request có hai subtask. Xác nhận công việc nào có thể còn tác động sau khi cha dừng.

**Đợt rà kỹ thuật:** Chạy test bằng runtime chọn, rà progress guarantee theo mô hình bộ nhớ và kiểm kết quả benchmark.

**Đề cương gốc:** [A10 — Concurrency, parallelism và hiệu năng tính toán](../outline/a10-concurrency-parallel.md).
