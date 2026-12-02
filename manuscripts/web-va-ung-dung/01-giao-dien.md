## Bắt đầu từ hai thao tác của người đọc

Người dùng mở ứng dụng để nhớ một việc và để tìm lại việc đã ghi. Vì vậy trang đầu có biểu mẫu ở trên và danh sách ở dưới. Nút lưu hoạt động bằng chuột, cảm ứng và bàn phím. Tiêu đề của ghi chú vẫn có nghĩa khi danh sách được đọc bằng công nghệ hỗ trợ. Viết hai kịch bản trước khi chọn thư viện giao diện: “Mở trang, ghi Tưới cây và lưu” và “Tìm từ cây, đọc lại ghi chú”.

### Tạo khung HTML

Đặt đoạn sau vào `index.html`, điền khung HTML đầy đủ với `lang="vi"`, UTF-8 và viewport. Tiêu đề trang xuất hiện ở tab, còn `h1` đặt tên cho màn hình.

~~~html
<main>
  <h1>Sổ Tay</h1>
  <form id="ghi-chu">
    <label for="tieu-de">Tiêu đề</label>
    <input id="tieu-de" name="title" required maxlength="80">
    <label for="noi-dung">Nội dung</label>
    <textarea id="noi-dung" name="body" maxlength="1000"></textarea>
    <button type="submit">Lưu ghi chú</button>
  </form>
  <p id="trang-thai" role="status"></p>
  <section aria-labelledby="danh-sach">
    <h2 id="danh-sach">Ghi chú của bạn</h2>
    <ul id="ket-qua"></ul>
  </section>
</main>
<script src="app.js" defer></script>
~~~

Tên trường dùng trong dữ liệu, còn nhãn dùng cho người đọc. Bấm vào chữ “Tiêu đề” sẽ đưa con trỏ vào trường tương ứng. Trình duyệt chặn tiêu đề rỗng và báo lỗi ở trường. Khi lưu thành công, thông báo ngắn trong vùng trạng thái giúp cả người dùng trình đọc màn hình biết thao tác đã hoàn tất.

CSS có thể bắt đầu bằng `main { max-width: 42rem; margin-inline: auto; padding: 1rem; }` và `form { display: grid; gap: .6rem; }`. Mở ở chiều rộng 320 px, phóng chữ 200%, thử Tab từ thanh địa chỉ vào biểu mẫu. Nếu dấu focus khó thấy, đặt `:focus-visible { outline: 3px solid currentColor; outline-offset: .2rem; }`.

### Tự kiểm tra

Thử bấm Lưu khi bỏ trống tiêu đề, dùng Tab tới nút, rồi quay lại bằng Shift + Tab. Thử kích hoạt nhãn bằng chuột để kiểm tra mối nối. Ghi thứ tự focus và lỗi đã gặp. Một kết quả đạt là thứ tự trường tiêu đề, trường nội dung, nút lưu tương ứng với thứ tự đọc. Web có sẵn kiểm tra đầu vào phía trình duyệt. Chương dữ liệu sẽ lặp lại các ràng buộc ở máy chủ để bảo đảm tính nhất quán.

[MDN về biểu mẫu HTML](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/HTML_forms) · [MDN về khả năng tiếp cận](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility)
