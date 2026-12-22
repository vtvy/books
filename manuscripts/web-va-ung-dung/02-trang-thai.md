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

### Bài W02-E1 · Ô lọc tìm được “CÂY”

Viết hàm `search(notes, query)` theo yêu cầu ở phần bài tập. Có ghi chú “Tưới cây”, “Mua sữa” và “Cắt cành”. Tìm “ CÂY ”, tìm chuỗi rỗng và tìm “cay” cho kết quả gì? Muốn “cay” cũng tìm ra “Tưới cây” thì thêm gì?

<details>
<summary>Lời giải W02-E1</summary>

~~~js
const fold = (text) => text.trim().toLocaleLowerCase("vi");

function search(notes, query) {
  const wanted = fold(query);
  return notes.filter((note) => fold(note.title).includes(wanted));
}
~~~

“ CÂY ” cho “Tưới cây”. Chuỗi rỗng cho cả ba, vì chuỗi nào cũng chứa chuỗi rỗng. “cay” không cho gì: “â” và “a” là hai chữ khác nhau.

Để tìm không dấu, bỏ dấu ở cả hai phía:

~~~js
const plain = (text) => fold(text)
  .normalize("NFD")
  .replace(/\p{M}/gu, "")
  .replaceAll("đ", "d");
~~~

Chữ “đ” phải thay riêng vì nó không tách được thành “d” và một dấu. Đổi lại, tìm “cay” sẽ ra cả “cây”, “cày” và “cấy”. Có thể đưa kết quả khớp đúng dấu lên trước.

</details>

### Bài W02-E2 · Đổi chỗ hai dòng

Trong mã của chương, `localStorage.setItem` chạy trước `notes = next`. Giả sử ai đó đặt `notes = next; render();` lên trước, rồi mới ghi xuống bộ nhớ. Kho đầy nên lệnh ghi báo lỗi. Người dùng thấy gì, và thấy gì sau khi tải lại trang?

<details>
<summary>Lời giải W02-E2</summary>

Ghi chú mới đã hiện trong danh sách, dù có dòng báo chưa lưu được. Người dùng dễ tin vào danh sách hơn dòng chữ nhỏ. Sau khi tải lại, ghi chú biến mất.

Thứ tự trong chương tránh điều này: ghi lỗi thì hàm dừng, danh sách không đổi, và biểu mẫu vẫn giữ nội dung đang nhập để sao chép.

Có những ứng dụng cố ý hiện trước, lưu sau cho nhanh. Khi ấy mỗi ghi chú cần trạng thái riêng như “đang lưu” hoặc “chưa lưu”.

</details>

### Bài W02-E3 · Kho cũ chứa gì?

Đoạn đọc dữ liệu xử lý thế nào khi khóa `so-tay.v1`: (a) chưa có; (b) chứa `[]`; (c) chứa `null`; (d) chứa `{}`; (e) chứa `[{"id":1,"title":"Tưới cây","body":""}]`? Vì sao không nên tự thay dữ liệu lỗi bằng `[]`?

<details>
<summary>Lời giải W02-E3</summary>

(a) `getItem` trả `null`, toán tử `??` đổi thành `"[]"`, danh sách rỗng và chạy bình thường. (b) Cũng vậy.

(c) Khóa có tồn tại và chứa chữ `null`. `JSON.parse` cho giá trị `null`, không phải mảng, nên hiện lời nhắc và khóa nút lưu. (d) Là đối tượng, không phải mảng: cũng báo lỗi. (e) `id` là số chứ không phải chuỗi: cũng báo lỗi.

Ở (e), dữ liệu gần như còn nguyên; chỉ sai kiểu. Nếu mã tự ghi `[]`, ghi chú ấy mất hẳn. Dừng lại và giữ nguyên cho phép sao chép rồi sửa.

</details>
