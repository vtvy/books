## Start from the reader's two actions

People open the app to remember a task and to find a task they wrote down. So the first page has a form at the top and a list below it. The save button works with a mouse, touch and the keyboard. Note titles still make sense when assistive technology reads the list aloud. Write two scenarios before you choose a UI library: "Open the page, write Tưới cây (Water the plants) and save" and "Search for the word cây (plants), read the note again".

### Create the HTML skeleton

Put the snippet below in `index.html`, and complete the HTML skeleton with `lang="vi"`, UTF-8 and a viewport. The page title appears on the tab, and the `h1` names the screen.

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

The field names are for the data, and the labels are for the reader. Clicking the text "Tiêu đề" (Title) moves the cursor into the matching field. The browser blocks an empty title and reports the error at the field. When a save succeeds, a short message in the status region tells everyone, including screen reader users, that the action is complete.

The CSS can start with `main { max-width: 42rem; margin-inline: auto; padding: 1rem; }` and `form { display: grid; gap: .6rem; }`. Open the page at a width of 320 px, zoom text to 200%, and Tab from the address bar into the form. If the focus indicator is hard to see, set `:focus-visible { outline: 3px solid currentColor; outline-offset: .2rem; }`.

### Check yourself

Try pressing Save with the title empty, Tab to the button, then go back with Shift + Tab. Click a label with the mouse to check the link between label and field. Record the focus order and any errors you hit. A pass means the order title field, body field, save button matches the reading order. The web has built-in input validation in the browser. The data chapter repeats these constraints on the server to keep the data consistent.

[MDN on HTML forms](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Structuring_content/HTML_forms) · [MDN on accessibility](https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Accessibility)
