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
