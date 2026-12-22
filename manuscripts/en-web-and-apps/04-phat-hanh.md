## From running on your machine to an address people can open

The single-device version uses static HTML, CSS and JavaScript, so it can go on GitHub Pages. The multi-device version needs an application server, a database, an HTTPS certificate, configuration management and data recovery. Freeze the version to release before you create the environment. Keep a set of examples with fake data so everyone can reproduce a bug.

### Process checklist

1. Test over local HTTP. Open the page directly, reload, and look at the Network panel. For paths under the repo name, use relative links for files in the same project.
2. Teach someone else to deploy from a clean repository. On GitHub Pages, choose the source branch and folder in Settings → Pages. Put the static build in the right folder and check the URL GitHub reports after the build.
3. On the live site, create a note with Vietnamese diacritics, reload, shrink the screen, use the keyboard and try bad data. Check for JavaScript errors and failed HTTP requests.
4. Record the commit hash of the running version. When you find a bug, record the environment, the steps, the expected result and the actual result, then link the test case. If the version has a server, try restoring a copy of the data into a test environment before you need to do it for real.

### Final course project

Add a delete button with confirmation and the ability to export JSON. Run these three cases: add then reload; search with no results then clear the filter; delete an item while the list is filtered. In the third case, keep the ID of the item to delete. Using its position in the filtered results can delete a different item when the order of the source data differs from the display order.

Give the test version to one person with only the URL and two tasks: "write down tomorrow's task" and "find the task you just wrote". They must complete both and show how they can tell the note was saved. If they ask "Where is my task?", check how the interface responds and follow it through to the fix.

[GitHub Docs on configuring a publishing source](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

### Exercise W04-E1 · Deleting the wrong item while filtering

The source data, in order: `n1` “Tưới cây” (Water the plants), `n2` “Mua sữa” (Buy milk), `n3` “Cắt cây” (Trim the plants). With the filter “cây” on, the user deletes the second item on the screen. If the code deletes by position, which note is lost? Write a correct delete function.

<details>
<summary>Solution W04-E1</summary>

The screen shows two items, `n1` and `n3`. The second has position 1, counting from 0. In the source data position 1 is `n2`, so “Mua sữa” is lost although it was not on the screen at all.

~~~js
const remove = (notes, id) => notes.filter((note) => note.id !== id);
~~~

Called with `"n3"`, it leaves `n1` and `n2`. After deleting, clear the filter and look at the whole list. A tester who sees only the filtered list may notice something odd without knowing that “Mua sữa” has gone.

</details>

### Exercise W04-E2 · Paths under a repo name

The page is at `https://ten.github.io/so-tay/index.html`. The real file is `so-tay/app.js`. Which address does the browser load for `src="app.js"`, `src="/app.js"` and `src="../app.js"`? Why might `src="App.js"` work on your Windows machine and break online?

<details>
<summary>Solution W04-E2</summary>

`app.js` → `https://ten.github.io/so-tay/app.js`: correct.

`/app.js` → `https://ten.github.io/app.js`: wrong, because a leading slash goes to the root of the domain. `../app.js` gives that same address.

The `/app.js` mistake is easy to miss in local testing, because there the project folder is itself the root.

Windows usually ignores upper and lower case in file names, but GitHub Pages does not. Open the Network panel on the released page and look for a 404.

</details>

### Exercise W04-E3 · “My notes have disappeared”

A tester writes: “I made notes on my computer yesterday. Today I opened my phone and my notes have disappeared.” This is the single-device version, which uses `localStorage`. Is it a bug? Rewrite the message as a report following step 4 of the checklist.

<details>
<summary>Solution W04-E3</summary>

The code works as designed: the store lives in each browser, so the phone has its own. But the user understood something else, and the page said nothing. The fault is in what the interface promises.

*Environment:* Chrome on a computer, then the browser on a phone, same address; the commit hash in use. *Steps:* save “Tomorrow's task” on the computer, open the page on the phone. *Expected:* the note is there. *Actual:* an empty list with no explanation. *Further check:* reopen on the computer; the note is still there.

A small repair: write “Notes are saved only in this browser” next to the list, and move the JSON export button where people can see it. Syncing is a separate project that needs a server, as in chapter 3.

</details>
