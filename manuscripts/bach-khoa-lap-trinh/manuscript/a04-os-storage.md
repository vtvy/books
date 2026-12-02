# A04 — Hệ điều hành, Unix và lưu trữ

## Bài toán mở đầu

Một tiến trình mở file bị từ chối. Tiến trình khác đọc file lần đầu chậm nhưng lần hai nhanh. Ứng dụng lại báo đã ghi thành công trước khi mất điện. Chương này lần từ syscall, bộ nhớ ảo đến ý nghĩa của ghi bền.

## Từ cách cũ đến cách hiện đại

Chương trình chạy trực tiếp dễ truy tài nguyên nhưng không có ranh giới cho nhiều công việc. Kernel thêm quản lý tiến trình, phân quyền và bộ nhớ ảo. Hệ thống tệp và cô lập tài nguyên giúp dùng chung máy, đồng thời có nhiều tầng cache và quy tắc phải hiểu.

## A04.01 — Kernel, tiến trình và bộ nhớ ảo

Kernel quản lý các tài nguyên chương trình không trực tiếp điều khiển.

### A04.01.01 — Syscall, user/kernel mode, process và thread

User mode giới hạn lệnh và vùng dữ liệu chương trình đụng tới. Syscall chuyển điều khiển sang kernel để yêu cầu thao tác. Process sở hữu môi trường địa chỉ và tài nguyên theo hệ điều hành. Thread là luồng thực thi chia sẻ nhiều tài nguyên trong process. Khi mở file, kernel phân giải đường dẫn, xem thông tin quyền của tiến trình và trả lỗi phù hợp. Đừng nhầm lỗi tồn tại với chính sách truy cập.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.01.02 — Scheduling, context switch và IPC

Scheduler chọn thread theo chính sách và tài nguyên. Context switch lưu, phục hồi trạng thái và có thể ảnh hưởng cache. Pipe phù hợp truyền luồng giữa tiến trình. Shared memory giảm truyền bản sao ở một số thiết kế nhưng yêu cầu đồng bộ. Socket hỗ trợ trao đổi qua endpoint và có thể đi mạng. Benchmark cần xét kích thước, số lần chuyển ngữ cảnh, luồng khởi động và tình huống phía nhận chậm.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.01.03 — Paging, TLB, page fault và memory mapping

Paging chia vùng ảo và ánh xạ đến trang vật lý. TLB giữ một số ánh xạ gần CPU. Khi chạm địa chỉ mới, page fault có thể khiến kernel cấp trang, nạp dữ liệu tệp hoặc từ chối truy cập. Memory mapping gắn tệp hoặc vùng vào địa chỉ. Độ trễ lần đầu còn phụ thuộc trang đã có trong cache, tệp và cơ chế cấp trang. Queue I/O và page fault không cùng một khái niệm.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

Một tiến trình có thể chờ đĩa khi chạm trang ánh xạ vào tệp. Câu hỏi tiếp theo là khi nó sửa trang hoặc ghi tệp, ai chịu trách nhiệm đưa dữ liệu tới thiết bị?

## A04.02 — Tệp, thiết bị và cách ly tài nguyên

Lưu trữ có nhiều lớp đảm bảo khác nhau. Tách hiển thị tài nguyên khỏi cách đo và giới hạn nó.

### A04.02.01 — File descriptor, inode, journaling và fsync

File descriptor là tham chiếu quá trình dùng cho đối tượng mở. Inode là cấu trúc metadata trong nhiều hệ tệp kiểu Unix. Tên và nội dung được quản lý theo quy tắc hệ tệp. Journaling giúp khôi phục cấu trúc hoặc dữ liệu theo chế độ, nhưng write thành công có thể chỉ báo đã vào cache. `fsync` yêu cầu đồng bộ theo contract, còn thiết kế tạo hoặc đổi tên file có thể cần đồng bộ thư mục theo hệ tệp và hệ điều hành.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.02.02 — SSD, block storage, RAID và sao lưu

SSD che các chi tiết flash sau giao diện block. RAID cung cấp một số đảm bảo trước lỗi thiết bị theo mức, không bảo vệ việc xóa logic hoặc hỏng ngoài giả định. Snapshot giúp quay lại mốc nếu còn truy được kho tương ứng. Backup độc lập dùng để restore khi lỗi lan hoặc mất vùng. Chọn ví dụ xóa tệp và mất một đĩa, rồi nói tầng nào phục hồi được từng loại lỗi.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.02.03 — Namespaces, cgroups và giới hạn tài nguyên

Namespace tạo góc nhìn khác cho tài nguyên như process hoặc mount theo triển khai. cgroups nhóm và giới hạn hoặc đo sử dụng tài nguyên trên Linux. Khi ứng dụng báo còn RAM host nhưng bị kết thúc vì limit, kiểm thông số trong cgroup, log và hành vi runtime. Namespace không tự giới hạn CPU hoặc memory. Container còn chia sẻ những tài nguyên host ngoài phạm vi được cấu hình.

[Linux cgroups](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Linux namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html)

## Ví dụ có lời giải

Một tác vụ tạo tệp báo cáo thay thế. Nó ghi vào tệp tạm cùng thư mục, đồng bộ nội dung theo hợp đồng hệ tệp, rồi đổi tên sang tên chính thức. Tại mốc giữa hai bước đầu, tiến trình đọc tên chính thức vẫn có thể thấy bản cũ. Sau đổi tên, muốn suy luận về mất điện còn phải xét độ bền của cập nhật thư mục. Đọc lại thành công trong cùng phiên chỉ kiểm được góc nhìn hiện tại.

## Bài thực hành và tiêu chí kiểm chứng

Trace mở file bị từ chối, đo lần đọc đầu và sau, giải thích thời điểm dữ liệu đã ghi bền theo giả định. Dựng ca giới hạn bộ nhớ trên Linux hoặc môi trường Linux tương đương, ghi quyền và cấu hình.

**Đợt rà kỹ thuật:** Kiểm semantics `fsync`, hệ tệp, scheduler và cgroups ở đúng môi trường lab.

**Đề cương gốc:** [A04 — Hệ điều hành, Unix và lưu trữ](../outline/a04-os-storage.md).
