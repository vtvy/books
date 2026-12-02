# B05 — Frontend web, trình duyệt và trải nghiệm

## Bài toán mở đầu

Bạn xây trang danh sách đơn hàng. Người dùng lọc theo trạng thái, mở xem nhanh và xử lý một đơn. Khi tải lại trang, người dùng muốn giữ nguyên bộ lọc. Người dùng bàn phím phải vào và trở lại đúng vị trí. Trên điện thoại rẻ, nút lọc phản hồi chậm. Chương này tìm từng nguyên nhân theo mô hình của trình duyệt, kiến trúc state và phân phối ứng dụng.

## Từ cách cũ đến cách hiện đại

HTML gửi tài liệu đã đọc được ngay, nhưng mỗi thay đổi từng cần tải lại trang. JavaScript và DOM cho phép cập nhật cục bộ. Khi các phần phụ thuộc nhau tăng, component và state model giúp thay đổi có cấu trúc. SPA đưa phần lớn công việc sang client. SSR và các cách dựng trước giải một phần chi phí hiển thị và phân phối ở những trang phù hợp, đồng thời yêu cầu hiểu dữ liệu, cache và hydration.

## B05.01 — Nền web và mô hình trình duyệt

Bắt đầu với semantics, sự kiện và ranh giới origin để dự đoán hành vi ngay cả khi không có framework.

### B05.01.01 — HTML semantic, form, CSS cascade, grid và responsive

Dùng form có label liên kết tới input, nút submit có ý nghĩa và thứ tự DOM hợp lý. Browser đã có hành vi bàn phím cho phần tử native. CSS cascade quyết định khai báo thắng dựa vào nguồn, độ quan trọng, layer, specificity và thứ tự tương ứng. Dùng Grid để mô tả hàng/cột, flex khi trọng tâm là một trục. Đặt layout theo nội dung và breakpoint thật, thử văn bản dài và phóng to. Một label nút có thể bọc dòng mà vẫn hoạt động. Bảng cần giữ nghĩa tiêu đề và khả năng đọc khi cột không vừa.

[WHATWG HTML](https://html.spec.whatwg.org/) · [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)

### B05.01.02 — JS/TS, DOM, task, microtask và vòng render

Khi trình duyệt xử lý click, JavaScript chạy handler như một task. Promise reaction thường được lên lịch dưới dạng microtask và chạy khi tới checkpoint thích hợp trước cơ hội render kế tiếp. Điều đó giúp dự đoán thứ tự log, nhưng không bảo đảm mỗi thao tác DOM có một paint riêng. JavaScript dài hoặc chuỗi microtask lớn chiếm thời gian main thread và trì hoãn input. TypeScript kiểm tra kiểu lúc phát triển. Dữ liệu JSON từ mạng vẫn cần xác thực runtime. DOM change và việc framework cập nhật UI không nhất thiết trùng thời điểm với lần vẽ thực tế.

[WHATWG Event loops](https://html.spec.whatwg.org/multipage/webappapis.html#event-loops) · [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)

### B05.01.03 — Origin, Fetch, CORS và browser storage

Origin được xác định bởi scheme, host và port. Trình duyệt áp chính sách với việc đọc response khác origin, có thể yêu cầu preflight theo loại request. Server vẫn phải kiểm quyền, kể cả khi client ngoài browser gửi trực tiếp. Dùng URL cho filter có thể chia sẻ, dữ liệu tạm theo phiên báo cáo có thể giữ theo chính sách app, IndexedDB phù hợp khi cần lưu có cấu trúc phía client. Chọn cách lưu dựa vào thời gian sống, truy cập từ JavaScript và chính sách đồng bộ. Không để dữ liệu nhạy cảm trong URL hoặc lưu dài hơn mức cần thiết.

[WHATWG Fetch](https://fetch.spec.whatwg.org/) · [WHATWG Storage](https://storage.spec.whatwg.org/)

## B05.02 — Kiến trúc ứng dụng, accessibility và delivery

Tổ chức màn hình theo quyền sở hữu state, dự định phân phối và thiết kế để dùng được trên nhiều thiết bị và phương thức hỗ trợ.

### B05.02.01 — Component, routing, server state và state management

Filter thuộc URL để quay lại và chia sẻ. Draft trong form thuộc màn hình cho đến lúc gửi. Dữ liệu danh sách từ server có chủ sở hữu phía server, còn frontend giữ cache với quy tắc làm mới. Nếu dùng optimistic update, ghi phiên bản trước của cache, biết khi nào hoàn tác và làm mới khi server từ chối. Không sao cùng state vào nhiều store nếu có thể suy ra từ nguồn gốc. Khi route đổi nhanh, request cũ có thể trả sau request mới. Hủy tác vụ hoặc so query key trước khi nhận kết quả.

[React Learn](https://react.dev/learn) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

### B05.02.02 — SPA, SSR, SSG, hydration và SEO

SPA dựng nhiều nội dung tại client sau khi tải JS. SSR trả HTML theo request. SSG dựng trước khi publish hoặc theo cơ chế rebuild. Hydration nối state và event handler client vào HTML đã có, có thể gây chênh nếu server và client dùng dữ liệu ban đầu khác hoặc format thời gian khác. Trang danh mục công khai ít đổi có thể dùng SSG hoặc tái dựng theo sự kiện. Trang quản trị có dữ liệu theo người cần ranh giới cache rõ. Đo riêng thời gian có nội dung, phản hồi tương tác và chi phí làm mới dữ liệu.

[Next.js Server and Client Components](https://nextjs.org/docs/app/getting-started/server-and-client-components) · [Google Search — JavaScript SEO](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics)

### B05.02.03 — Focus, screen reader, design system và i18n

Người dùng bàn phím cần focus có thể thấy, theo thứ tự logic và được trả về đúng nút mở sau khi đóng dialog. Screen reader dùng tên, vai trò và trạng thái của control. Design system có thể cung cấp component đã xử lý các tình huống đó, nhưng sản phẩm vẫn cần test luồng khi ghép. Với i18n, định dạng ngày và số theo locale, dự liệu câu dài và để thư viện xử lý plural. Cho phép zoom và bố cục reflow, dành thêm kiểm tra bằng thiết bị thật hoặc công cụ trợ năng khi chức năng quan trọng.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [W3C Internationalization](https://www.w3.org/International/)

### B05.02.04 — Core Web Vitals, bundling, PWA và offline

Core Web Vitals đo các khía cạnh nhìn thấy của tải, phản hồi và ổn định bố cục. Nếu input bị trễ, đo long task và thời gian xử lý thay vì chỉ giảm kích thước bundle. Chia code theo route có thể giảm tải đầu, đồng thời phải dự liệu tải chunk lỗi sau deploy. Service worker cho phép chiến lược offline có cache và phiên bản. Hiển thị dữ liệu cũ kèm dấu hiệu, chặn lệnh đòi hỏi trạng thái mới hoặc xếp hàng với hợp đồng an toàn, rồi mô tả cách xử lý khi offline kết thúc.

[Core Web Vitals](https://web.dev/articles/vitals) · [Service Workers](https://w3c.github.io/ServiceWorker/)

## Bộ lọc hiện tại thắng một phản hồi cũ

Người dùng lọc đơn đang chờ rồi chuyển ngay sang đơn đã giao. Request A cho trạng thái đang chờ trả sau request B. Component lưu kết quả theo khóa truy vấn. Dữ liệu A có thể vào cache của khóa A, còn màn hình đang quan sát khóa B nên vẫn hiển thị đơn đã giao. Khi người dùng đóng hộp thoại của đơn, đưa focus về nút đã mở nó nếu nút còn tồn tại. Nếu đơn vừa rời danh sách, đưa focus tới vị trí kế cận có nhãn rõ.

## Bài thực hành và tiêu chí kiểm chứng

Dựng màn danh sách có filter URL, dialog thao tác và trạng thái lỗi. Kiểm tra bàn phím, zoom, dữ liệu đến sai thứ tự và mất mạng. Đo một interaction trước và sau tối ưu, ghi trace hoặc ảnh minh chứng trong đợt phù hợp.

**Đợt rà kỹ thuật:** Chạy trên các trình duyệt mục tiêu, kiểm tra hỗ trợ trợ năng thủ công, đo tải và interaction ở profile thiết bị chậm.

**Đề cương gốc:** [B05 — Frontend web, trình duyệt và trải nghiệm](../outline/b05-web-frontend.md).
