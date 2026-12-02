# B07 — HCI, desktop, CLI và công cụ cho lập trình viên

## Bài toán mở đầu

Một nhóm vận hành duyệt nhiều yêu cầu. Người mới dùng desktop, người trực muốn CLI tự động và người viết plugin cần diagnostic trong IDE. Chương này cho thấy cách chia một quy trình thành các thao tác nghiệp vụ dùng chung cho nhiều giao diện.

## Từ cách cũ đến cách hiện đại

Batch tự động được nhưng không cho phản hồi trực tiếp. Desktop tăng tương tác; CLI, plugin và protocol giữ khả năng ghép công cụ. Thiết kế giao diện theo công việc để tránh đưa cơ chế nội bộ vào thao tác.

## B07.01 — Tương tác người–máy và giao diện desktop

Quan sát luồng người dùng trước khi chọn control hay kiến trúc desktop.

### B07.01.01 — Task analysis, prototype, usability và trợ năng

Task analysis ghi người dùng muốn đạt gì và nơi đang dừng. Prototype đưa một cách làm vào thử sớm. Đo thời gian hoàn thành, lỗi người dùng và khả năng giải thích kết quả. Thử bàn phím, focus, phóng to và công cụ hỗ trợ. Đừng lấy thời gian thao tác của người đã biết hệ thống làm tiêu chí duy nhất.

[ACM CS2023](https://csed.acm.org/knowledge-areas/) · [W3C WAI](https://www.w3.org/WAI/)

### B07.01.02 — Native desktop, model/view, Electron và cập nhật ứng dụng

Native desktop thường gần control và event loop của nền tảng. Model/view tách dữ liệu khỏi cách hiển thị, cần chọn nơi giữ selection và thông báo thay đổi. Electron tách phạm vi main và renderer, với quyền và IPC phải kiểm soát. So footprint, khả năng trợ năng, ký và update theo nơi phân phối. Khi phát hành, giữ khả năng xử lý cấu hình cũ và recovery nếu tải cập nhật hỏng.

[Qt Model/View](https://doc.qt.io/qt-6/model-view-programming.html) · [Electron Process Model](https://www.electronjs.org/docs/latest/tutorial/process-model)

## B07.02 — Shell, automation và IDE tooling

CLI và extension cần hợp đồng mà công cụ khác hiểu và lỗi có thể chẩn đoán.

### B07.02.01 — CLI, pipe, stdin/stdout, mã thoát và cấu hình

CLI nhận option, arg, stdin và config theo thứ tự ưu tiên đã công bố. Gửi dữ liệu máy đọc ra stdout và chẩn đoán ra stderr. Exit code phân biệt thành công, lỗi sử dụng và lỗi thực thi theo contract. Pipe có thể đóng sớm; xử lý cancellation và không in thêm progress vào output có cấu trúc. Thử lệnh ở terminal lẫn pipeline.

[POSIX Shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)

### B07.02.02 — IDE extension, LSP, DAP và debugging

IDE extension là lớp tích hợp editor. LSP định nghĩa thông điệp cho khả năng ngôn ngữ như diagnostics và go-to-definition. DAP mô tả giao tiếp debugger. Tách parser hoặc debugger process khỏi editor giúp dùng lại ở nhiều UI, đồng thời cần quy tắc đồng bộ thay đổi, version tài liệu và báo lỗi nếu server khởi động chậm.

[Microsoft LSP](https://microsoft.github.io/language-server-protocol/) · [Microsoft DAP](https://microsoft.github.io/debug-adapter-protocol/)

## Một thao tác, hai cách báo kết quả

Lệnh duyệt đơn R12 thành công trả một dòng JSON trên stdout và mã thoát 0. Với đơn đã đóng, nó trả mã thoát theo hợp đồng và ghi lý do lên stderr. Pipeline downstream nhờ đó có thể đọc JSON mà không lẫn thông báo chẩn đoán. Trên desktop, cùng kết quả nghiệp vụ được thể hiện bằng thông báo có thể đọc qua screen reader, giữ người dùng ở đúng đơn. Hai giao diện dùng chung phép kiểm trạng thái trong tầng nghiệp vụ.

## Bài thực hành và tiêu chí kiểm chứng

Chọn một workflow và làm desktop mock cùng CLI spec. Đo thao tác trên bàn phím và kiểm stdout/stderr bằng công cụ nhận. Vẽ luồng editor–language server khi hai sửa đổi đến liên tiếp.

**Đợt rà kỹ thuật:** Kiểm xuất bản desktop theo nền tảng, thử E2E cho CLI và xác nhận version giao thức LSP/DAP.

**Đề cương gốc:** [B07 — HCI, desktop, CLI và công cụ cho lập trình viên](../outline/b07-ux-desktop-tools.md).
