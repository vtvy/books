# A04 — Hệ điều hành, Unix và lưu trữ

- **Bàn giao khi viết:** Mô hình một tiến trình đọc và ghi tệp dưới giới hạn tài nguyên.
- **Mạch cũ → mới:** Chạy trực tiếp trên máy → kernel đa nhiệm → cô lập tài nguyên bằng cơ chế hệ điều hành.
- **Kiến thức nối sang:** [A03](a03-representations-hardware.md).

**Nguồn cấp chương.** [OSTEP — tác giả](https://pages.cs.wisc.edu/~remzi/OSTEP/)

## A04.01 — Kernel, tiến trình và bộ nhớ ảo

**Nguồn cấp mục.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

- **A04.01.01 Syscall, user/kernel mode, process và thread.** Trace một tiến trình nhận lỗi quyền khi gọi open. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- **A04.01.02 Scheduling, context switch và IPC.** So sánh pipe, shared memory và socket theo chi phí truyền và cách đồng bộ. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- **A04.01.03 Paging, TLB, page fault và memory mapping.** Giải thích tại sao chạm trang lần đầu có thể gây độ trễ. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

## A04.02 — Tệp, thiết bị và cách ly tài nguyên

**Nguồn cấp mục.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [Linux cgroups](https://docs.kernel.org/admin-guide/cgroup-v2.html)

- **A04.02.01 File descriptor, inode, journaling và fsync.** Tách ghi thành công ở user space khỏi dữ liệu còn sau mất điện. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- **A04.02.02 SSD, block storage, RAID và sao lưu.** Chỉ ra trường hợp từng lớp chịu lỗi và mô phỏng phục hồi tệp. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)
- **A04.02.03 Namespaces, cgroups và giới hạn tài nguyên.** Giải thích bộ đếm nhìn từ tiến trình và bộ nhớ bị giới hạn. [Linux cgroups](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Linux namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html)
