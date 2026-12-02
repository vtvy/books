# B05 — Frontend web, trình duyệt và trải nghiệm

- **Bàn giao khi viết:** Một màn hình responsive và accessible, có đo render và tương tác.
- **Mạch cũ → mới:** HTML tĩnh → JavaScript/DOM → component, SSR và hydration khi SPA gặp chi phí tải ban đầu.
- **Kiến thức nối sang:** [A05](a05-networks.md), [A06](a06-programming-basics.md), [B04](b04-backend-api.md).

**Nguồn cấp chương.** [WHATWG HTML](https://html.spec.whatwg.org/) · [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)

## B05.01 — Nền web và mô hình trình duyệt

**Nguồn cấp mục.** [WHATWG HTML](https://html.spec.whatwg.org/) · [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)

- **B05.01.01 HTML semantic, form, CSS cascade, grid và responsive.** Xây trang có bố cục thích nghi và form dùng được bằng bàn phím. [WHATWG HTML](https://html.spec.whatwg.org/) · [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)
- **B05.01.02 JS/TS, DOM, task, microtask và vòng render.** Dự đoán trình tự xử lý input, microtask và paint. [WHATWG Event loops](https://html.spec.whatwg.org/multipage/webappapis.html#event-loops) · [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- **B05.01.03 Origin, Fetch, CORS và browser storage.** Trace request đi qua kiểm soát origin và chọn nơi lưu dữ liệu. [WHATWG Fetch](https://fetch.spec.whatwg.org/) · [WHATWG Storage](https://storage.spec.whatwg.org/)

## B05.02 — Kiến trúc ứng dụng, accessibility và delivery

**Nguồn cấp mục.** [React Learn](https://react.dev/learn) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

- **B05.02.01 Component, routing, server state và state management.** Đặt quyền sở hữu state cho filter, form và bản sao cache. [React Learn](https://react.dev/learn) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)
- **B05.02.02 SPA, SSR, SSG, hydration và SEO.** So thời gian có nội dung, khả năng tương tác và độ phức tạp cache. [Next.js Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) · [Google Search — JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)
- **B05.02.03 Focus, screen reader, design system và i18n.** Thử tương tác bằng bàn phím, phóng to và đổi locale. [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [W3C Internationalization](https://www.w3.org/International/)
- **B05.02.04 Core Web Vitals, bundling, PWA và offline.** Đo nút thắt ở thiết bị chậm và định nghĩa hành vi mất mạng. [Core Web Vitals](https://web.dev/articles/vitals) · [Service Workers](https://w3c.github.io/ServiceWorker/)
