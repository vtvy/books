## From one click to state you can read back

The state is an array of notes. When the user saves, the app builds the next array, writes it to local storage, then redraws the list. The ID is generated once, at creation. Later, even after the title changes or the list is re-sorted, the ID is still used to find the right record.

Create `app.js` next to the HTML file from the previous chapter. Run `python -m http.server 8000 --bind 127.0.0.1` from that folder.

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

Typed text is assigned with `textContent` so the browser displays it as text. Local storage is separated by the browser's origin. Opening the same page at a different address or in a different browser profile shows a different store. Important content needs a way to export and restore it.

### Exercise

Add a filter box. Apply `trim()` and `toLocaleLowerCase("vi")` to both the query and the title. Return the full list if the query is empty. Save the title "Tưới cây" (Water the plants), then search for "CÂY". To test bad data, first back up the real value of the key, set it to the string `{` in DevTools, then reload. You should see the warning, and the bad data should stay untouched for recovery.

[MDN on localStorage](https://developer.mozilla.org/en-US/docs/Web/API/Window/localStorage)
