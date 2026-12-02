# A10 — Concurrency, parallelism và hiệu năng tính toán

- **Bàn giao khi viết:** Thí nghiệm tái hiện race và biểu đồ scaling.
- **Mạch cũ → mới:** Thực thi tuần tự → đa luồng có bộ nhớ chia sẻ → task, actor và song song dữ liệu.
- **Kiến thức nối sang:** [A04](a04-os-storage.md), [A06](a06-programming-basics.md), [A07](a07-data-structures-algorithms.md).

**Nguồn cấp chương.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

## A10.01 — Chia sẻ trạng thái và đồng bộ

**Nguồn cấp mục.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

- **A10.01.01 Race, atomicity, visibility và happens-before.** Chỉ ra lịch chạy làm bộ đếm sai. [Java Memory Model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) · [Go Memory Model](https://go.dev/ref/mem)
- **A10.01.02 Mutex, semaphore, condition và deadlock.** Phân tích thứ tự lấy khóa và phép chứng minh loại bỏ chu trình. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- **A10.01.03 CAS, lock-free và contention.** Đo hiệu năng khi số thread tăng, phân biệt progress guarantee. [MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

## A10.02 — Async, task và song song dữ liệu

**Nguồn cấp mục.** [MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

- **A10.02.01 Event loop, coroutine và structured concurrency.** Trace cancellation lan từ request xuống tác vụ con. [Kotlin Coroutines](https://kotlinlang.org/docs/coroutines-basics.html) · [Node.js Event Loop](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick)
- **A10.02.02 Actor, channel, backpressure và worker pool.** Đặt hạn mức queue khi phía nhận chậm. [Erlang Processes](https://www.erlang.org/doc/system/ref_man_processes.html) · [Go Pipelines](https://go.dev/blog/pipelines)
- **A10.02.03 Amdahl, locality, vectorization và GPU.** Tìm phần tuần tự và chi phí truyền quyết định điểm bão hòa. [MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [NVIDIA CUDA](https://docs.nvidia.com/cuda/cuda-programming-guide/)
