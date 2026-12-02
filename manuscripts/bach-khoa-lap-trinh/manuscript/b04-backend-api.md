# B04 — Backend, API và tích hợp

## Bài toán mở đầu

Ba client dùng chung dịch vụ đặt lịch. Ứng dụng di động cần tải trang đầu qua mạng chậm, ứng dụng quản trị cần theo dõi trạng thái, còn đối tác nhận webhook. Khi phòng vừa được đặt, một client thấy dữ liệu cũ và client khác nhận sự kiện hai lần. Backend phải nói rõ lệnh nào được chấp nhận, trạng thái nào có thẩm quyền và hợp đồng nào còn dùng được sau lần phát hành kế tiếp.

## Từ cách cũ đến cách hiện đại

CGI và handler độc lập khiến định tuyến, kiểm tra dữ liệu và xử lý lỗi bị lặp. Framework gom các bước dùng chung thành middleware và tổ chức dependency, nhưng một endpoint vẫn có thể thay đổi hành vi ngoài dự kiến. Đặc tả API làm hành vi có thể kiểm thử. Khi đối tác hoạt động độc lập và không thể đợi cùng một request, hợp đồng sự kiện thêm cách truyền trạng thái theo thời gian.

## B04.01 — HTTP service và đồng bộ ứng dụng

Giữ tuyến HTTP đơn giản, rồi định nghĩa tài nguyên, hành vi sai và cơ chế đọc theo lô.

### B04.01.01 — Routing, middleware, DI và lifecycle request

Request tới proxy rồi router xác định phương thức và đường dẫn. Middleware có thể tạo request ID, áp deadline, kiểm tra danh tính hoặc chuyển lỗi sang envelope có cấu trúc. Handler xác thực kiểu và quyền cần thiết, gọi use case rồi chuyển kết quả thành response. Chọn thứ tự rõ, chẳng hạn middleware tạo trace trước nhánh có thể kết thúc sớm. Dependency injection đưa repository hoặc clock vào use case. Đối tượng dùng per-request giữ metadata của request riêng. Không đặt metadata người dùng vào service dùng chung nếu có thể bị quan sát từ request khác.

[Spring MVC](https://docs.spring.io/spring-framework/reference/web/webmvc.html) · [ASP.NET Core middleware](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/middleware/)

### B04.01.02 — REST, resource design, pagination và error response

Mô hình REST xem đơn đặt lịch là tài nguyên với định danh ổn định và hành vi HTTP có nghĩa. Thiết kế list có thứ tự ổn định, ví dụ `(created_at, id)` và cursor cho vị trí trang. Khi dữ liệu bị thay đổi, cursor giảm xáo trộn do offset, nhưng vẫn cần định nghĩa liệu pagination đọc snapshot hay tập dữ liệu đang thay đổi. Trả lỗi có mã máy đọc, mô tả cho người dùng và mã tương quan để điều tra. Một conflict đặt trùng khác với lỗi định dạng. Dùng schema tài liệu hóa và contract tests để ràng buộc cả hai ca.

[RFC 9457](https://www.rfc-editor.org/rfc/rfc9457) · [Google AIP Pagination](https://google.aip.dev/158)

### B04.01.03 — GraphQL, gRPC, streaming và lựa chọn transport

GraphQL cho client chọn trường và có schema kiểu, hữu ích khi nhiều màn hình cần thành phần khác nhau. Backend cần giới hạn chi phí truy vấn và giữ quyền theo tài nguyên. gRPC có stub sinh từ contract và hỗ trợ unary hoặc stream. Web và hệ sinh thái cần xem proxy, tải mẫu, error model và thư viện trước khi chọn. Streaming gửi nhiều kết quả theo thời gian nhưng cần cancellation, giới hạn buffer và quy tắc khi reconnect. Với schema, thay đổi cộng thêm phải được kiểm tra trên client thật, gồm client xử lý enum và trường bắt buộc, trước khi coi là tương thích.

[GraphQL Specification](https://spec.graphql.org/) · [gRPC Core Concepts](https://grpc.io/docs/what-is-grpc/core-concepts/)

## B04.02 — Tích hợp qua sự kiện và biên API

Khi response tức thời khó phối hợp giữa nhiều bên, dùng sự kiện có hợp đồng. Biên kết nối thực hiện kiểm soát tải, còn ứng dụng chịu trách nhiệm về ý nghĩa nghiệp vụ.

### B04.02.01 — Webhook, xác nhận tính toàn vẹn và redelivery

Webhook là request do hệ thống gửi khi sự kiện xảy ra. Bên nhận xác minh nguồn theo hợp đồng, lưu event ID và phản hồi theo quy tắc provider. Có thể xử lý nghiệp vụ sau khi đã ghi công việc bền vững. Khi bên gửi không nhận 2xx hoặc timeout, việc gửi lại có thể mang cùng event ID. Key của tác động cần bám thực thể nghiệp vụ nếu nhiều event có thể biểu diễn cùng một thay đổi. Lưu trạng thái nhận, số lần xử lý và nguyên nhân lỗi để redrive có kiểm soát. Phân quyền và thời hạn lưu giúp tránh biến log webhook thành kho dữ liệu ngoài dự kiến.

[Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks)

### B04.02.02 — Schema evolution, compatibility và hợp đồng sự kiện

Envelope có thể giữ event ID, thời điểm, nguồn và loại. Payload mô tả sự kiện miền theo schema. Thêm trường tùy chọn thường ít gây đứt gãy hơn đổi nghĩa trường cũ, nhưng consumer kiểu nghiêm hoặc logic phân nhánh có thể vẫn bị ảnh hưởng. Giữ fixture của nhà tiêu thụ cũ và mới. Nếu chuyển `status` từ trạng thái đơn sang trạng thái thanh toán, tách trường hoặc đổi contract với kế hoạch tương thích. Ghi cách xử lý bản trùng, thứ tự, event lạc và replay. Khi replay, xem việc gửi lại email hay thay đổi tiền đã ghi có phù hợp với ý định hay không.

[CloudEvents](https://cloudevents.io/) · [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest)

### B04.02.03 — API gateway, quota, rate limiting và tenancy

Gateway có thể định tuyến và áp quota, chẳng hạn mỗi tenant nhận ngân sách request theo giây. Rate limiting giới hạn tốc độ ngắn hạn, quota thường mô tả mức sử dụng theo chu kỳ hoặc chính sách. Khi vượt giới hạn, trả tín hiệu để caller có thể chờ phù hợp. Ứng dụng vẫn phải kiểm quyền với bản ghi cụ thể. Tenant lấy từ danh tính đã xác minh và quan hệ server biết, thay vì mặc định tin một tham số client gửi. Đo riêng traffic bị giới hạn, traffic backend bận và request lỗi quyền để phân biệt ba nguyên nhân.

[Kubernetes Gateway API](https://gateway-api.sigs.k8s.io/) · [Google AIP Quota](https://google.aip.dev/211)

## Trang thứ hai sau khi có đơn mới

API sắp đơn mới trước theo cặp (thời điểm, ID). Trang đầu trả 105 rồi 104. Trước lần gọi thứ hai, đơn 106 được thêm ở đầu. Dùng offset 2 sẽ đọc lại 104, còn cursor chứa khóa của 104 cho phép tìm các hàng đứng sau nó như 103 và 102. Cách này dựa trên khóa sắp xếp ổn định. Nếu thời điểm của đơn cũ còn được sửa, contract cần cho biết client có thể thấy thay đổi giữa hai trang hay cần đọc một snapshot.

## Bài thực hành và tiêu chí kiểm chứng

Thiết kế contract cho `POST /reservations`, `GET /reservations` và webhook `reservation.confirmed`. Viết ca 2 client yêu cầu cùng lịch, phân trang trong lúc có bản ghi mới và gửi webhook lặp. Báo expected status, dữ liệu lưu, log kiểm tra và hợp đồng tương thích.

**Đợt rà kỹ thuật:** Chạy contract tests với client mẫu, kiểm tra timeout và cancellation, xác định policy phân trang và xác minh toàn vẹn theo đúng provider.

**Đề cương gốc:** [B04 — Backend, API và tích hợp](../outline/b04-backend-api.md).
