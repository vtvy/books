## Từ một lần bấm đến trạng thái có thể đọc lại

Trạng thái là mảng ghi chú. Khi người dùng lưu, ứng dụng tạo mảng kế tiếp, ghi nó xuống bộ nhớ cục bộ rồi vẽ lại danh sách. ID sinh một lần khi tạo. Sau này, dù đổi tiêu đề hay sắp xếp, ID vẫn được dùng để tìm đúng bản ghi.

Tạo `app.js` bên cạnh tệp HTML của chương trước. Chạy `python -m http.server 8000 --bind 127.0.0.1` từ thư mục đó.

~~~js
const key = "so-tay.v1";
const form = document.querySelector("#ghi-chu");
const list = document.querySelector("#ket-qua");
const status = document.querySelector("#trang-thai");
let notes = [];

try {
  const stored = JSON.parse(localStorage.getItem(key) ?? "[]");
  if (!Array.isArray(stored) || !stored.every(
    (note) => note && typeof note.id === "string" &&
      typeof note.title === "string" && typeof note.body === "string"
  )) throw new Error("Dữ liệu sai cấu trúc");
  notes = stored;
} catch {
  status.textContent = "Không đọc được dữ liệu cũ. Cần sao lưu và kiểm tra.";
  form.querySelector("button").disabled = true;
}

function render() {
  const items = notes.map(({ title, body }) => {
    const item = document.createElement("li");
    const heading = document.createElement("h3");
    const paragraph = document.createElement("p");
    heading.textContent = title;
    paragraph.textContent = body;
    item.append(heading, paragraph);
    return item;
  });
  list.replaceChildren(...items);
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const data = new FormData(form);
  const title = data.get("title").trim();
  if (!title) {
    status.textContent = "Hãy nhập tiêu đề.";
    form.elements.title.focus();
    return;
  }
  const next = [{ id: crypto.randomUUID(), title, body: data.get("body") }, ...notes];
  try {
    localStorage.setItem(key, JSON.stringify(next));
  } catch {
    status.textContent = "Chưa lưu được. Bạn có thể sao chép nội dung đang nhập.";
    return;
  }
  notes = next;
  form.reset();
  render();
  status.textContent = "Đã lưu ghi chú.";
  form.elements.title.focus();
});
render();
~~~

Chữ nhập vào được gán bằng `textContent` để trình duyệt hiển thị như văn bản. Bộ nhớ cục bộ được tách theo origin của trình duyệt. Mở cùng trang ở một địa chỉ hoặc hồ sơ trình duyệt khác sẽ thấy kho khác. Nội dung quan trọng cần cơ chế xuất và khôi phục.

### Bài tập

Thêm một ô lọc. Dùng `trim()` và `toLocaleLowerCase("vi")` trên cả truy vấn và tiêu đề. Trả danh sách đầy đủ nếu truy vấn rỗng. Thử lưu tiêu đề “Tưới cây”, rồi tìm “CÂY”. Để thử lỗi dữ liệu, sao lưu giá trị thật của khóa trước, gán chuỗi `{` trong DevTools rồi tải lại. Bạn cần thấy lời nhắc và dữ liệu lỗi vẫn được giữ nguyên cho việc khôi phục.

[MDN về localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)
