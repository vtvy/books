## Từ chạy trên máy đến một địa chỉ đọc được

Bản một thiết bị dùng HTML, CSS và JavaScript tĩnh nên có thể đưa lên GitHub Pages. Bản nhiều thiết bị cần máy chủ ứng dụng, cơ sở dữ liệu, chứng chỉ HTTPS, quản lý cấu hình và khôi phục dữ liệu. Chốt bản cần phát hành trước khi tạo môi trường. Giữ bộ ví dụ chứa dữ liệu giả để mọi người có thể tái hiện ca lỗi.

### Danh sách quy trình

1. Chạy thử bằng HTTP cục bộ. Truy cập trang trực tiếp, tải lại và xem bảng Network. Với đường dẫn dưới tên repo, dùng liên kết tương đối cho các tệp cùng dự án.
2. Dạy một người khác triển khai từ kho sạch. Với GitHub Pages chọn nhánh và thư mục nguồn trong Settings → Pages. Đưa bản tĩnh vào đúng thư mục và kiểm tra URL mà GitHub báo sau khi dựng.
3. Trên trang trực tuyến, tạo ghi chú có dấu, tải lại, thu nhỏ màn hình, dùng bàn phím và thử dữ liệu lỗi. Kiểm tra lỗi JavaScript và yêu cầu HTTP thất bại.
4. Lưu mã commit của bản đang chạy. Khi phát hiện lỗi, ghi môi trường, thao tác, kết quả mong đợi, kết quả thực tế rồi liên kết ca kiểm thử. Nếu bản có máy chủ, thử khôi phục một bản sao dữ liệu vào môi trường thử trước khi cần dùng thật.

### Dự án cuối khóa

Bổ sung nút xóa có xác nhận và khả năng xuất JSON. Chạy ba ca sau: thêm rồi tải lại, tìm không ra rồi xóa bộ lọc, xóa một mục khi danh sách đang lọc. Ở ca thứ ba, giữ ID của mục cần xóa. Dùng vị trí trong kết quả lọc có thể làm mất một mục khác khi thứ tự dữ liệu gốc khác với thứ tự hiển thị.

Giao bản thử cho một người chỉ với URL và hai nhiệm vụ “ghi việc ngày mai” và “tìm lại việc vừa ghi”. Họ phải hoàn thành được cả hai và chỉ ra cách biết rằng ghi chú đã lưu. Nếu họ hỏi “Việc của mình ở đâu?”, kiểm cách giao diện phản hồi và theo dõi tới bản sửa.

[GitHub Docs về cấu hình nguồn xuất bản](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
