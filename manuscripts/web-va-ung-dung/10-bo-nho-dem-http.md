**Đầu ra.** Lập chính sách bộ nhớ đệm theo từng tài nguyên, lần một yêu cầu có điều kiện từ 200 đến 304 và chứng minh nội dung ghi chú không được chia sẻ giữa hai tài khoản.

## W10.01 · Chọn chính sách theo dữ liệu và đường dẫn

Sổ Tay phục vụ ba loại tài nguyên: HTML trỏ tới mã hiện hành, tệp CSS/JS có địa chỉ chứa mã nội dung, và API ghi chú cá nhân. Thử phân loại quyền lưu trước khi chọn độ tươi. HTML thay đường dẫn sau mỗi lần phát hành nên có thể lưu và xác nhận lại. Tệp có URL gắn mã nội dung có thể dùng tuổi tươi dài với điều kiện giữ mỗi URL gắn đúng một nội dung. Với API ghi chú riêng, bài chọn `Cache-Control: no-store` để tránh HTTP cache có chủ ý lưu phản hồi. Kho IndexedDB cho chế độ ngoại tuyến là chính sách ứng dụng riêng, cần [phân phạm vi và xử lý đăng xuất](05-ghi-khi-mat-mang.md). [RFC 9111 về HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html)

| Tài nguyên | Phản hồi giả định | Điều kiện |
|---|---|---|
| Trang HTML công khai | `Cache-Control: no-cache` và `ETag` | Xác nhận lại trước khi dùng bản đã lưu |
| Mã có hash trong đường dẫn | `Cache-Control: public, max-age=31536000` | Người phát hành giữ nội dung bất biến theo URL |
| Ghi chú cá nhân | `Cache-Control: no-store` | Xác thực và phân quyền từng yêu cầu |
| Trang riêng ít nhạy cảm, nếu chính sách cho phép lưu cục bộ | `Cache-Control: private, no-cache` | Cache riêng có thể lưu nhưng phải xác nhận trước khi dùng lại |

`no-cache` cho phép lưu theo quy tắc liên quan nhưng yêu cầu xác nhận thành công trước khi dùng lại cho yêu cầu sau. `private` ở dạng không liệt kê tên trường ngăn bộ nhớ đệm chia sẻ lưu phản hồi. `no-store` yêu cầu bộ nhớ đệm tuân thủ không lưu phản hồi mới. Ứng dụng vẫn phải quản lý service worker, bộ nhớ trong trang, lưu trữ riêng và phiên người dùng. Thêm header này sau sự cố cũng không tự xóa những bản đã lưu ở lớp khác.

## W10.02 · Theo dấu GET có điều kiện

Lượt đầu trả `200 OK`, `ETag: "home-v3"`, `Cache-Control: no-cache` cùng HTML. Với lượt sau, cache có thể gửi `If-None-Match: "home-v3"`. Nếu biểu diễn được chọn còn khớp, máy chủ trả `304 Not Modified` với metadata thích hợp và không có thân nội dung. Cache dùng thân đã lưu, cập nhật metadata rồi phục vụ yêu cầu. Nếu nội dung đã đổi sang v4, máy chủ trả 200 và thân mới. Trình duyệt thường trình bày kết quả đã ghép trong DevTools hoặc cho ứng dụng, nên mã ứng dụng không cần tự suy nội dung từ 304 trống. [RFC 9110, trường If-None-Match](https://www.rfc-editor.org/rfc/rfc9110.html#section-13.1.2) · [RFC 9111, cách cập nhật phản hồi đã lưu](https://www.rfc-editor.org/rfc/rfc9111.html#section-4.3.4)

Nếu một tài liệu có hai ngôn ngữ dưới cùng đường dẫn và máy chủ chọn theo `Accept-Language`, kiểm `Vary: Accept-Language` và validator đúng từng biểu diễn. Tương tự, khi nén tạo các biểu diễn khác nhau, kiểm lựa chọn theo `Accept-Encoding`. Danh sách tiêu đề `Vary` mô tả lựa chọn phản hồi. Với dữ liệu cá nhân, dùng chính sách cache rõ trước khi nghĩ đến cách thêm định danh vào khóa.

## W10.03 · Diễn tập từ trình duyệt đến máy chủ

Dùng trình duyệt, bật Network và tải cùng trang nhiều lần với bộ nhớ đệm hoạt động. Ghi URL, `Cache-Control`, `ETag`, `Age` nếu có và mã trên đường mạng. Nếu phần xem loại request chỉ thấy 200 sau khi ghép, lấy nhật ký máy chủ để xác nhận 304. Sau phát hành, thử hai nhóm: khách đang mở bản cũ và khách mở URL mới. Kiểm tệp có mã nội dung cũ còn dùng được trong thời gian hỗ trợ đã công bố. Chạy cả ca đổi tài khoản cùng trình duyệt và xác nhận không có nội dung A sau khi B đăng nhập.

### Bài W10-E1 · Cùng địa chỉ, mã vẫn chưa đổi

Bạn ghi đè tệp `app.af12.js` bằng mã mới trong lúc định dùng tuổi tươi một năm. Nêu hậu quả và cách phát hành.

<details>
<summary>Lời giải W10-E1</summary>

Trình duyệt đã có bản cũ còn tươi có thể tiếp tục dùng nó. Phát hành mã mới dưới URL mới theo nội dung, ví dụ `app.b31c.js`, rồi cập nhật HTML trỏ tới URL mới. Kiểm HTML xác nhận lại và thử một phiên mở từ trước. Trong thời gian chuyển giao cần phục vụ đường dẫn cũ cho các phiên còn hợp lệ.

</details>

### Bài W10-E2 · ETag hợp lệ cho người đã đăng xuất

A đã mở ghi chú, rồi đăng xuất. Yêu cầu mới mang validator cũ. Trình tự kiểm nào đúng?

<details>
<summary>Lời giải W10-E2</summary>

Xác thực phiên và kiểm quyền trên tài nguyên trước khi xét điều kiện cho biểu diễn. Với phiên đã hết, trả trạng thái xác thực hoặc quyền phù hợp theo hợp đồng. Validator chỉ mô tả biểu diễn, không cấp quyền. Kiểm thêm snapshot UI, kho cục bộ và bộ nhớ service worker khi chuyển tài khoản.

</details>

### Bài W10-E3 · Metadata ngôn ngữ

Một URL trả tiếng Việt hoặc tiếng Anh theo tiêu đề yêu cầu. DevTools cho thấy một lượt tiếng Anh nhận bản Việt đã lưu. Viết ca thử và điều cần kiểm.

<details>
<summary>Lời giải W10-E3</summary>

Gửi hai yêu cầu cùng URL nhưng đổi `Accept-Language`. Kiểm nội dung được chọn, `Vary` và validator của từng biến thể. Lặp qua lớp cache chia sẻ thực tế và kiểm lần xác nhận dùng đúng biến thể. Nếu chọn ngôn ngữ qua đường dẫn riêng, lập ca kiểm cho đường dẫn đó và cho việc điều hướng mặc định.

</details>
