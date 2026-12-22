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

### Bài W04-E1 · Xóa nhầm khi đang lọc

Dữ liệu gốc theo thứ tự: `n1` “Tưới cây”, `n2` “Mua sữa”, `n3` “Cắt cây”. Đang lọc “cây”, người dùng bấm xóa mục thứ hai trên màn hình. Nếu mã xóa theo vị trí thì mục nào mất? Viết hàm xóa đúng.

<details>
<summary>Lời giải W04-E1</summary>

Màn hình có hai mục: `n1` và `n3`. Mục thứ hai có vị trí 1, tính từ 0. Trong dữ liệu gốc, vị trí 1 là `n2`, nên “Mua sữa” mất, dù nó không hề hiện trên màn hình.

~~~js
const remove = (notes, id) => notes.filter((note) => note.id !== id);
~~~

Gọi với `"n3"`, kết quả còn `n1` và `n2`. Sau khi xóa, phải bỏ bộ lọc rồi nhìn lại toàn bộ danh sách. Nếu chỉ nhìn danh sách đang lọc, người thử có thể thấy có gì đó lạ mà không biết “Mua sữa” đã mất.

</details>

### Bài W04-E2 · Đường dẫn dưới tên repo

Trang nằm ở `https://ten.github.io/so-tay/index.html`. Tệp thật là `so-tay/app.js`. Trình duyệt sẽ tải địa chỉ nào với `src="app.js"`, `src="/app.js"` và `src="../app.js"`? Vì sao `src="App.js"` có thể chạy trên máy Windows của bạn mà hỏng khi lên mạng?

<details>
<summary>Lời giải W04-E2</summary>

`app.js` → `https://ten.github.io/so-tay/app.js`: đúng.

`/app.js` → `https://ten.github.io/app.js`: sai, vì dấu gạch đầu đưa về gốc của tên miền. `../app.js` cũng ra địa chỉ ấy.

Lỗi `/app.js` dễ bị bỏ qua khi thử trên máy, vì ở đó thư mục dự án chính là gốc.

Windows thường không phân biệt chữ hoa và chữ thường trong tên tệp, còn GitHub Pages thì có. Mở bảng Network trên trang đã phát hành và tìm dòng 404.

</details>

### Bài W04-E3 · “Ghi chú của tôi biến mất”

Người thử nhắn: “Hôm qua tôi ghi trên máy tính, hôm nay mở điện thoại thì ghi chú của tôi biến mất.” Đây là bản một thiết bị dùng `localStorage`. Đó có phải lỗi không? Viết lại thành một báo cáo theo mục 4 của quy trình.

<details>
<summary>Lời giải W04-E3</summary>

Mã chạy đúng thiết kế: kho nằm trong từng trình duyệt, nên điện thoại có kho riêng. Nhưng người dùng đã hiểu khác, và trang không nói gì. Đó là lỗi của lời hứa trên giao diện.

*Môi trường:* Chrome trên máy tính, rồi trình duyệt trên điện thoại, cùng địa chỉ; mã commit đang chạy. *Thao tác:* lưu “Việc ngày mai” trên máy tính, mở trang trên điện thoại. *Mong đợi:* thấy ghi chú. *Thực tế:* danh sách rỗng, không có giải thích. *Kiểm thêm:* mở lại trên máy tính, ghi chú vẫn còn.

Sửa nhỏ: ghi cạnh danh sách “Ghi chú chỉ lưu trên trình duyệt này”, và đưa nút xuất JSON ra chỗ dễ thấy. Đồng bộ là một dự án khác, cần máy chủ như chương 3.

</details>
