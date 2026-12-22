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

### Exercise W02-E1 · A filter that finds “CÂY”

Write a function `search(notes, query)` as the exercise section asks. The notes are “Tưới cây” (Water the plants), “Mua sữa” (Buy milk) and “Cắt cành” (Prune branches). What do you get for “ CÂY ”, for an empty string and for “cay”? What would you add so that “cay” also finds “Tưới cây”?

<details>
<summary>Solution W02-E1</summary>

~~~js
const fold = (text) => text.trim().toLocaleLowerCase("vi");

function search(notes, query) {
  const wanted = fold(query);
  return notes.filter((note) => fold(note.title).includes(wanted));
}
~~~

“ CÂY ” gives “Tưới cây”. The empty string gives all three, because every string contains the empty string. “cay” gives nothing: “â” and “a” are different letters.

To search without diacritics, remove them on both sides:

~~~js
const plain = (text) => fold(text)
  .normalize("NFD")
  .replace(/\p{M}/gu, "")
  .replaceAll("đ", "d");
~~~

The letter “đ” needs its own replacement because it does not decompose into “d” and a mark. The price is that “cay” now finds “cây” (plant), “cày” (plough) and “cấy” (transplant) alike. You could list exact matches first.

</details>

### Exercise W02-E2 · Swapping two lines

In the chapter's code, `localStorage.setItem` runs before `notes = next`. Suppose that someone moves `notes = next; render();` in front and writes to storage afterwards. The store is full, so the write fails. What does the user see, and what after reloading the page?

<details>
<summary>Solution W02-E2</summary>

The new note is already in the list, even though a line says that it could not be saved. People tend to believe the list rather than a small line of text. After a reload the note is gone.

The order in the chapter avoids this: if the write fails, the function stops, the list does not change, and the form still holds the typed text for copying.

Some apps deliberately show first and save later, to feel faster. Each note then needs its own status, such as “saving” or “not saved”.

</details>

### Exercise W02-E3 · What is in the old store?

What does the loading code do when the key `so-tay.v1` (a) does not exist; (b) holds `[]`; (c) holds `null`; (d) holds `{}`; (e) holds `[{"id":1,"title":"Tưới cây","body":""}]`? Why should it not replace bad data with `[]` by itself?

<details>
<summary>Solution W02-E3</summary>

(a) `getItem` returns `null`, the `??` operator turns that into `"[]"`, and the app runs normally with an empty list. (b) The same.

(c) The key exists and holds the text `null`. `JSON.parse` gives the value `null`, which is not an array, so the warning appears and the save button is disabled. (d) An object, not an array: the same warning. (e) The `id` is a number, not a string: the same warning.

In (e) the data are almost intact; only a type is wrong. If the code wrote `[]` by itself, that note would be lost for good. Stopping and leaving the data alone lets you copy and repair them.

</details>
