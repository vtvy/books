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

### Bài W01-E1 · Ba dòng HTML nhìn thì đúng

Đoạn sau hiện lên gần giống biểu mẫu trong chương. Tìm ba chỗ gây khó cho người dùng bàn phím hoặc trình đọc màn hình, rồi sửa.

~~~html
<p>Tiêu đề</p>
<input name="title" placeholder="Tiêu đề">
<div onclick="save()">Lưu</div>
~~~

<details>
<summary>Lời giải W01-E1</summary>

Một: chữ “Tiêu đề” trong thẻ `p` không nối với ô nhập, nên bấm vào chữ không đưa con trỏ vào ô.

Hai: `placeholder` biến mất khi bắt đầu gõ. Nó là ví dụ, không thay được nhãn.

Ba: `div` không nhận focus khi bấm Tab, và phím Enter hay Space không kích hoạt được nó.

~~~html
<label for="tieu-de">Tiêu đề</label>
<input id="tieu-de" name="title" required maxlength="80">
<button type="submit">Lưu ghi chú</button>
~~~

Đặt cả ba trong `form`. Nút thật còn cho phép bấm Enter ngay từ ô tiêu đề để lưu.

</details>

### Bài W01-E2 · Ba dấu cách có qua được không?

Người dùng gõ ba dấu cách vào ô tiêu đề rồi bấm Lưu. Thuộc tính `required` có chặn không? Người khác dán một tiêu đề 100 ký tự thì sao? Máy chủ có thể tin hai kiểm tra này không?

<details>
<summary>Lời giải W01-E2</summary>

`required` chỉ chặn giá trị rỗng. Ba dấu cách là giá trị không rỗng nên đi qua. Vì vậy mã ở chương sau gọi `trim()` rồi kiểm lại.

Với `maxlength="80"`, trình duyệt cắt phần dán vào còn 80 ký tự, thường không báo gì. Người dùng có thể mất phần cuối mà không biết, nên hiện số ký tự còn lại sẽ có ích.

Máy chủ không thể tin cả hai: ai cũng có thể gửi yêu cầu mà không qua biểu mẫu. Chương 3 đặt lại hai giới hạn này trong cơ sở dữ liệu.

</details>

### Bài W01-E3 · Màn hình 320 px

Một bản viết `main { width: 42rem; padding: 1rem; }` thay vì `max-width`. Giả sử 1rem là 16 px, `body` không có lề và kích thước tính theo mặc định của CSS. Trên màn hình rộng 320 px, trang tràn bao nhiêu? Với `max-width`, phần chữ rộng bao nhiêu? Nếu người dùng đặt cỡ chữ gốc thành 32 px thì sao?

<details>
<summary>Lời giải W01-E3</summary>

Với `width`: 42 × 16 = 672 px, cộng lề trong hai bên 32 px là 704 px. Trang tràn 704 − 320 = 384 px, người đọc phải cuộn ngang ở mỗi dòng.

Với `max-width`: phần chữ rộng 320 − 32 = 288 px, vừa màn hình.

Khi cỡ chữ gốc là 32 px, lề trong thành 32 px mỗi bên và phần chữ còn 320 − 64 = 256 px. Trang vẫn không tràn, vì `max-width` chỉ đặt mức trên. Chữ lớn gấp đôi trong khung hẹp hơn sẽ xuống dòng nhiều, nên cần thử những từ dài trên nút.

</details>
