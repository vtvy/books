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

### Exercise W01-E1 · Three lines of HTML that look right

This snippet looks almost like the form in the chapter. Find three places that make life hard for people using a keyboard or a screen reader, then repair them.

~~~html
<p>Tiêu đề</p>
<input name="title" placeholder="Tiêu đề">
<div onclick="save()">Lưu</div>
~~~

<details>
<summary>Solution W01-E1</summary>

One: the text “Tiêu đề” (Title) in a `p` element is not linked to the field, so clicking it does not move the cursor into the field.

Two: a `placeholder` disappears as soon as you type. It is an example and cannot replace a label.

Three: a `div` does not receive focus with Tab, and neither Enter nor Space activates it.

~~~html
<label for="tieu-de">Tiêu đề</label>
<input id="tieu-de" name="title" required maxlength="80">
<button type="submit">Lưu ghi chú</button>
~~~

Put all three inside a `form`. A real button also lets people press Enter in the title field to save.

</details>

### Exercise W01-E2 · Do three spaces get through?

A user types three spaces in the title field and presses Save. Does the `required` attribute stop them? What if someone pastes a title of 100 characters? Can the server trust these two checks?

<details>
<summary>Solution W01-E2</summary>

`required` only stops an empty value. Three spaces are not empty, so they pass. That is why the code in the next chapter calls `trim()` and checks again.

With `maxlength="80"`, the browser cuts the pasted text to 80 characters, usually without a word. The user may lose the ending without noticing, so showing the number of characters left is useful.

The server can trust neither: anyone can send a request without going through the form. Chapter 3 sets both limits again in the database.

</details>

### Exercise W01-E3 · A 320 px screen

One version has `main { width: 42rem; padding: 1rem; }` instead of `max-width`. Assume that 1rem is 16 px, that `body` has no margin and that sizes follow the CSS defaults. On a screen 320 px wide, by how much does the page overflow? With `max-width`, how wide is the text? What if the user sets the root font size to 32 px?

<details>
<summary>Solution W01-E3</summary>

With `width`: 42 × 16 = 672 px, plus 32 px of padding on the two sides, makes 704 px. The page overflows by 704 − 320 = 384 px, and the reader must scroll sideways on every line.

With `max-width`: the text is 320 − 32 = 288 px wide and fits the screen.

With a root font size of 32 px, the padding becomes 32 px on each side and the text has 320 − 64 = 256 px. The page still does not overflow, because `max-width` only sets an upper limit. Text twice as large in a narrower box wraps often, so test the long words on buttons.

</details>
