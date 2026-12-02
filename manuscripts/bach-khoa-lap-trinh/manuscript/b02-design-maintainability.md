# B02 — Thiết kế mã, mô hình miền và bảo trì

## Bài toán mở đầu

Một cửa hàng cho phép hủy đơn. Hàm `cancel_order` hiện đổi trạng thái, gửi email, gọi kho và hoàn tiền trong cùng một luồng. Thay quy tắc hoàn tiền làm hỏng email. Khi kho chưa trả lời trước thời hạn, trạng thái hủy đơn ở Sales và trạng thái giải phóng hàng ở kho có thể khác nhau. Chương này lần từ đường thực thi đó đến thiết kế đủ giữ hành vi khi từng phần thay đổi.

## Từ cách cũ đến cách hiện đại

Cách đầu tiên thường dồn nhánh nghiệp vụ vào một hàm để đưa tính năng vào chạy nhanh. Khi có thêm điều kiện, các trách nhiệm có nhịp thay đổi khác nhau buộc sửa cùng tệp và test qua nhiều hệ thống. Bước cải thiện là tách phần quyết định với phần gọi ra ngoài, đặt tên các khái niệm theo nghiệp vụ và định nghĩa đầu vào ra rõ ràng. Khi quy mô tổ chức tăng, ta có thể đặt ranh giới cho chính từ ngữ và ý nghĩa, rồi chọn cách deploy theo nhu cầu.

## B02.01 — Modularity và thay đổi an toàn

Bắt đầu từ các thay đổi thực tế. Gom những điều cần sửa cùng nhau và cắt phụ thuộc ở nơi hiệu ứng có thể đổi hoặc lỗi.

### B02.01.01 — Cohesion, coupling, information hiding và dependency inversion

Cohesion mô tả mức độ các thành phần trong module cùng phục vụ một lý do. Coupling mô tả điều một module cần biết và trông cậy vào module khác. Chính sách hủy cần biết trạng thái đơn, thời hạn, và quyền người hủy. Nó không cần biết URL kho hoặc cấu trúc JSON của nhà cung cấp. Che giấu quyết định gọi kho sau cổng `release_reservation`, đặt giao diện cổng theo nhu cầu của luồng hủy và để adapter triển khai. Dependency inversion đổi hướng phụ thuộc mã nguồn để phần cơ chế phụ thuộc vào hợp đồng gần phần chính sách. Khi nhà cung cấp đổi, mô hình miền giữ nguyên nếu hợp đồng còn đủ nghĩa.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)

### B02.01.02 — SOLID, composition và design patterns

Single responsibility hữu ích khi xét chủ thể và lý do thay đổi. Interface segregation giới hạn nghĩa vụ caller ở thao tác cần dùng. Liskov substitution yêu cầu một triển khai thay thế giữ cam kết hành vi, gồm cả trường hợp lỗi. Dependency inversion tách chính sách khỏi cơ chế, còn open/closed gợi ý điểm mở rộng rõ ràng khi một thay đổi lặp lại. Nếu một đơn có hai cách tính phí hủy theo hợp đồng, Strategy cho hai chính sách cùng đầu vào/ra. Adapter hữu ích khi biến kết quả PSP thành kiểu mà miền hiểu được. Với một quy tắc đơn và ổn định, thêm lớp cho mỗi câu lệnh làm người đọc dò nhiều nơi hơn. Số abstraction cần theo thay đổi quan sát được.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)

### B02.01.03 — Refactoring, legacy seam và nợ kỹ thuật

Trước khi tách luồng cũ, ghi hành vi hiện tại bằng characterization test. Ví dụ đơn đã giao trả mã từ chối hủy và không gọi kho. Test cũng có thể ghi một hành vi đáng ngờ để cần bên nghiệp vụ quyết định, rồi sửa lỗi trong thay đổi riêng. Tạo seam tại điểm gọi, như truyền cổng kho vào handler. Bước nhỏ đầu tiên giữ output và thứ tự tác động, sau đó di chuyển quyết định thuần sang phần dễ test. Nếu bản cũ gọi kho và email giữa các lần ghi DB, mô tả thứ tự thực tế trước khi chuyển. Đo nợ theo chi phí lặp lại, tỷ lệ lỗi và độ khó thay đổi, rồi chọn phần nào cải thiện sớm.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)

## B02.02 — Domain-driven design và workflow

Mô hình miền chỉ có ích nếu ngôn ngữ và ranh giới giải thích được đặt trạng thái nào ở đâu, và vì sao một hành động được phép.

### B02.02.01 — Ubiquitous language, context map và bounded context

Nhân viên bán hàng nói “đơn đã xong” khi khách không còn sửa được giỏ. Kế toán gọi “xong” khi các khoản liên quan đã ghi nhận hoặc đối soát tùy kỳ. Thay vì một enum cho cả công ty, đặt order lifecycle ở Sales và nghĩa vụ tài chính ở Accounting. Mỗi bounded context có mô hình và ngôn ngữ riêng. Context map ghi hướng trao đổi, quyền sở hữu dữ liệu, cơ chế dịch nghĩa và cách quản lý thay đổi. Một accounting adapter có thể nhận `OrderCanceled` và tạo yêu cầu điều chỉnh, thay vì nhập toàn bộ model Sales.

[Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/)

### B02.02.02 — Entity, value object, aggregate và domain event

Entity như đơn giữ danh tính qua nhiều thay đổi. Value object như Money có ý nghĩa qua số lượng và đơn vị. Aggregate gom phần dữ liệu cần giữ nhất quán trong thay đổi cục bộ. Một quy tắc “hủy tối đa một lần” có thể thuộc Order. Việc hoàn tiền đi qua payment context và có thể hoàn thành sau. Domain event ghi điều đã xảy ra trong mô hình nội bộ, ví dụ `OrderCanceled`. Integration event cần schema và cam kết tương thích vì consumer độc lập. Tách chúng để có thể đổi cấu trúc nội bộ mà không buộc mọi consumer phát hành cùng lúc.

[Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/)

### B02.02.03 — State machine, BPMN và thời gian hiệu lực

State machine đặt điều kiện chuyển như `pending → approved`, `pending → canceled`, hoặc `pending → expired`. Một thao tác duyệt đến đúng lúc hết hạn cần quy tắc rõ về mốc nào thắng, thời điểm đánh giá và phiên bản chính sách. Với ủy quyền, ghi ai có quyền gốc, ai hành động và lúc nào ủy quyền hết hạn. BPMN hữu ích để vẽ workflow giữa người yêu cầu, người duyệt và hệ thống, gồm nhánh lỗi và timer. State machine của đối tượng và sơ đồ vận hành trả lời hai câu hỏi khác nhau: trạng thái hợp lệ của bản ghi và ai chịu trách nhiệm làm bước tiếp theo.

[OMG BPMN](https://www.omg.org/spec/BPMN/)

## Hủy đơn khi phản hồi từ kho đến muộn

Đơn O7 có một khoản giữ hàng R3. Lúc 09:00, Sales chấp nhận hủy và ghi ý định giải phóng R3 cùng giao dịch với thay đổi đơn. Kho đã giải phóng nhưng phản hồi thất lạc. Worker gửi lại cùng mã tác vụ và kho trả kết quả đã xử lý. Đơn vẫn hủy một lần, tồn khả dụng chỉ tăng một lần. Nếu đã thu tiền, Payment theo dõi yêu cầu hoàn bằng mã riêng. Nhờ tách ba định danh, nhân viên có thể nói chính xác với khách rằng đơn đã hủy và khoản hoàn đang chờ.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ bản xử lý hủy ban đầu, rồi vẽ mô hình tách Order và Payment. Đưa ra hai luồng cho hủy trước giao và kho hết thời gian chờ. Viết một characterization test ở đường cũ và trace một event sang Accounting. Nêu ranh giới giao dịch, nơi retry và điều kiện hoàn tiền. Giải thích vì sao lựa chọn vẫn phù hợp nếu kho và kế toán cùng deploy trong một tiến trình.

**Đợt rà kỹ thuật:** Kiểm thử invariant của đơn, hành vi gặp timeout và khả năng retry không hoàn tiền hai lần sau khi tách.

**Đề cương gốc:** [B02 — Thiết kế mã, mô hình miền và bảo trì](../outline/b02-design-maintainability.md).
