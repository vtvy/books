**Output.** Set a cache policy per resource, trace one conditional request from 200 to 304, and show that note content is never shared between two accounts.

## W10.01 · Choose a policy by data and path

Sổ Tay serves three kinds of resource: HTML that points to the current code, CSS/JS files whose URLs contain a content hash, and the personal notes API. Classify who may store each one before you choose freshness. HTML changes its links after each release, so it can be stored and revalidated. Files whose URL carries a content hash can use a long freshness lifetime, provided each URL always maps to exactly one content. For the private notes API, this lesson chooses `Cache-Control: no-store` so that HTTP caches do not deliberately store the response. The IndexedDB store for offline mode is a separate application policy and needs [scoping and logout handling](05-ghi-khi-mat-mang.md). [RFC 9111 on HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html)

| Resource | Assumed response | Condition |
|---|---|---|
| Public HTML page | `Cache-Control: no-cache` and `ETag` | Revalidate before using the stored copy |
| Code with a hash in the path | `Cache-Control: public, max-age=31536000` | The publisher keeps content immutable per URL |
| Personal notes | `Cache-Control: no-store` | Authenticate and authorise every request |
| Low-sensitivity private page, if policy allows local storage | `Cache-Control: private, no-cache` | A private cache may store it but must revalidate before reuse |

`no-cache` allows storage under the relevant rules but requires successful validation before reuse for a later request. `private` without a list of field names stops shared caches from storing the response. `no-store` tells a compliant cache not to store the new response. The application still has to manage the service worker, in-page memory, its own storage and the user session. Adding this header after an incident does not by itself delete copies already stored in other layers.

## W10.02 · Trace a conditional GET

The first request returns `200 OK`, `ETag: "home-v3"`, `Cache-Control: no-cache` and the HTML. On a later request, the cache can send `If-None-Match: "home-v3"`. If the selected representation still matches, the server returns `304 Not Modified` with the relevant metadata and no body. The cache uses the stored body, updates the metadata and serves the request. If the content has changed to v4, the server returns 200 and the new body. The browser usually shows the merged result in DevTools or to the application, so application code does not need to infer content from an empty 304. [RFC 9110, the If-None-Match field](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.2) · [RFC 9111, updating stored responses](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3.4)

If a document has two languages under the same path and the server chooses by `Accept-Language`, check `Vary: Accept-Language` and the validator of each representation. Likewise, when compression produces different representations, check selection by `Accept-Encoding`. The list of headers in `Vary` describes how the response was selected. For personal data, set a clear cache policy before thinking about adding an identifier to the key.

## W10.03 · Rehearse from browser to server

In the browser, open the Network panel and load the same page several times with the cache enabled. Record the URL, `Cache-Control`, `ETag`, `Age` if present, and the status code on the wire. If the request view only shows 200 after merging, use the server log to confirm the 304. After a release, test two groups: visitors who still have the old version open and visitors who open the new URL. Check that files with an old content hash still work for the published support period. Also run the case of switching accounts in the same browser and confirm that no content from A remains after B logs in.

### Exercise W10-E1 · Same address, code not changed

You overwrite the file `app.af12.js` with new code while planning a one-year freshness lifetime. State the consequence and how to release.

<details>
<summary>Solution W10-E1</summary>

A browser that already holds the old, still-fresh copy can keep using it. Release the new code under a new content-based URL, for example `app.b31c.js`, then update the HTML to point to the new URL. Check that the HTML revalidates and test a session opened earlier. During the transition, keep serving the old path for sessions that are still valid.

</details>

### Exercise W10-E2 · A valid ETag for a user who has logged out

A opened a note, then logged out. A new request carries the old validator. What is the correct order of checks?

<details>
<summary>Solution W10-E2</summary>

Authenticate the session and check permission on the resource before evaluating the condition on the representation. For an expired session, return the authentication or permission status the contract specifies. A validator only describes a representation; it grants no access. Also check the UI snapshot, the local store and the service worker cache when switching accounts.

</details>

### Exercise W10-E3 · Language metadata

One URL returns Vietnamese or English based on a request header. DevTools shows an English request receiving the stored Vietnamese copy. Write a test case and what to check.

<details>
<summary>Solution W10-E3</summary>

Send two requests to the same URL with different `Accept-Language` values. Check the selected content, `Vary` and the validator of each variant. Repeat through the real shared cache layer and check that revalidation uses the correct variant. If language is chosen through separate paths, write test cases for those paths and for the default redirect.

</details>
