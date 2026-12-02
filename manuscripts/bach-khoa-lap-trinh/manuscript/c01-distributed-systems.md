# C01 — Hệ phân tán và thiết kế hệ thống

## Bài toán mở đầu

Traffic của API đặt hàng thường là 250 yêu cầu/giây, có thể tăng gấp bốn. Một request đến kho hết thời gian chờ đúng lúc giao dịch ghi đã commit. Consumer nhận sự kiện xác nhận, cập nhật bản chiếu rồi rớt mạng trước khi lưu checkpoint. Sau đó một vùng mất kết nối. Chương này phân tích ba lỗi từng phần bằng các câu hỏi: ai biết điều gì, trạng thái nào có thẩm quyền và thao tác nào có thể lặp.

## Từ cách cũ đến cách hiện đại

Một tiến trình và một cơ sở dữ liệu giúp suy luận theo đơn vị giao dịch và đường thực thi ngắn. Khi cần phân vùng, sao chép hoặc phát hành mô-đun độc lập, lời gọi băng qua mạng làm trạng thái quan sát được khác nhau, thời gian chờ trở thành một kết quả không đủ thông tin, và lỗi từng phần trở thành điều phải thiết kế. Chọn thêm node khi nhu cầu chịu lỗi hoặc tải đáng với chi phí điều phối.

## C01.01 — Thời gian, đồng thuận và nhất quán

Máy khác nhau có đồng hồ và góc nhìn khác nhau. Chọn thuộc tính nhất quán trước, sau đó xác định điều mỗi node được phép trả lời khi mất liên lạc.

### C01.01.01 — Đồng hồ vật lý, logical clocks và ordering

Timestamp vật lý hữu ích để đo và điều tra nhưng đồng hồ có thể lệch. Node A xử lý request rồi gửi message cho B. Nếu thời gian ghi tại B nhỏ hơn A do clock skew, quan hệ gửi trước nhận vẫn đúng. Đồng hồ logic Lamport gán số để nếu a xảy ra trước b theo quan hệ nhân quả, L(a) nhỏ hơn L(b). Chiều ngược lại không suy ra nguyên nhân, vì hai sự kiện độc lập vẫn nhận số khác nhau. Đặt ordering theo thực thể khi cần, như version của một đơn, rồi ghi cả thứ tự và thời gian vật lý trong trace khi hữu ích.

[MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)

### C01.01.02 — Partition, replication, quorum và CAP

Replication tạo bản sao và dẫn đến quyết định khi bản sao chưa nhìn thấy cùng một write. Quorum chỉ có nghĩa khi đi kèm giao thức và quy tắc xử lý version, ví dụ hai tập đa số giao nhau trong một cấu hình ổn định. Trong mạng bị chia, hệ thống hướng tới linearizability cần từ chối hoặc trì hoãn một số thao tác ở phía không thể phối hợp. Hệ thống ưu tiên availability trong mô hình CAP có thể tiếp tục trả lời hợp lệ theo hợp đồng yếu hơn và cần quy tắc hòa giải. Đừng suy từ một công thức quorum sang bảo đảm linearizability nếu chưa biết giao thức xử lý write đồng thời, stale replica và thay đổi cấu hình.

[MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)

### C01.01.03 — Consensus, Raft, leader election và split-brain

Trong Raft, node nhận biết nhiệm kỳ, bầu leader theo đa số và sao chép log. Leader cũ trong phía thiểu số có thể vẫn nghĩ mình là leader cho đến khi quan sát nhiệm kỳ mới hoặc nhận ra không thể tiến triển. Nó không thể hoàn tất commit mới theo giao thức đa số ở phía thiểu số. Khi gửi tác động ra ngoài máy trạng thái đồng thuận, tài nguyên đích có thể cần fencing hoặc kiểm tra version để không nhận lệnh từ chủ cũ. Mạch lỗi cần xác định khác nhau giữa đơn vị đồng thuận của log và hệ thống phụ thuộc nằm ngoài log.

[Raft paper](https://raft.github.io/raft.pdf)

## C01.02 — Kiến trúc, chịu lỗi và sizing

Mục tiêu phục vụ và ngân sách tài nguyên định hình kiến trúc. Mỗi pattern cần một kịch bản khiến nó có giá trị và một nghĩa vụ vận hành có thể kiểm chứng.

### C01.02.01 — Modular monolith, service boundary và microservices

Modular monolith có thể giữ các ranh giới API nội bộ độc lập và một đơn vị triển khai. Nếu kho cần tăng tài nguyên riêng hoặc đội sở hữu cần phát hành độc lập, service riêng có thể tạo lợi thế. Giá là contract qua mạng, theo dõi lỗi từng phần, điều phối schema, auth giữa dịch vụ và trực vận hành mở rộng. Trước khi tách, đo tốc độ thay đổi, đặc tính tải và các luồng cần nhất quán. Với kho và đơn nhất quán chặt, một DB chung trong giai đoạn ban đầu có thể đơn giản hóa bất biến nếu giữ quyền sở hữu dữ liệu rõ ràng.

[Microsoft Architecture Styles](https://learn.microsoft.com/en-us/azure/architecture/guide/architecture-styles/)

### C01.02.02 — Queue, log, pub/sub, ordering và consumer groups

Queue phân phối công việc. Log lưu sự kiện theo thứ tự trong phạm vi partition và có thể cho consumer đọc lại. Pub/sub mô tả nhiều người đăng ký nhận cùng loại dữ liệu. Trong một consumer group, mỗi consumer xử lý một phần theo quy ước broker. Sau khi ghi bản chiếu thành công mà chưa commit offset, process rơi khiến message có thể được giao lại. Thiết kế cập nhật bằng event ID hoặc version trong cùng transaction với bản chiếu. Ordering theo khóa đơn phù hợp cho nhiều nghiệp vụ, còn total order cho mọi đơn thường ép hợp nhất tải và tăng phối hợp.

[Kafka Design](https://kafka.apache.org/documentation/#design)

### C01.02.03 — Retry, timeout, jitter, circuit breaker và load shedding

Timeout giới hạn thời gian chờ, không xác nhận tác động chưa xảy ra. Retry hữu ích khi lỗi tạm thời và thao tác lặp an toàn. Nếu ba tầng, mỗi tầng tối đa ba lần thử, đường xấu có thể tạo tới 27 cuộc gọi ở phụ thuộc cuối. Đặt budget ở tầng có đủ ngữ cảnh, giới hạn số lần thử và dùng backoff có jitter để tránh nhiều client thử lại cùng lúc. Circuit breaker dừng gọi phụ thuộc đang lỗi trong một thời gian, còn load shedding bỏ công việc khi tài nguyên đã gần quá tải. Thiết kế rõ request nào có ưu tiên và chỉ số nào kích hoạt giảm tải.

[AWS Timeouts, Retries, Backoff and Jitter](https://aws.amazon.com/builders-library/timeouts-retries-and-backoff-with-jitter/)

### C01.02.04 — Outbox, CDC, saga, CQRS và event sourcing

Ghi bản ghi nghiệp vụ và outbox cùng một transaction để việc commit đã tạo dấu vết xuất sự kiện. CDC hoặc publisher chuyển outbox sang kênh, consumer vẫn phải chịu lần gửi lặp. Saga phối hợp các bước cục bộ và dùng hành động bù theo nghiệp vụ khi bước sau thất bại. Sự kiện trả hàng hoặc giải phóng giữ chỗ có thể cần sự đồng ý và audit, khác rollback kỹ thuật. CQRS cho phép tách mô hình đọc với lệnh ghi. Event sourcing lấy chuỗi event làm bản ghi chính. Có thể dùng outbox, saga hoặc CQRS mà vẫn lưu trạng thái hiện tại làm bản ghi chính.

[Debezium Outbox](https://debezium.io/documentation/reference/stable/transformations/outbox-event-router.html) · [Azure Architecture Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/)

### C01.02.05 — Sharding, CDN, hot key và capacity model

Với 1.000 request/giây ở đỉnh và 8 KB response mỗi request, lớp API cần xử lý xấp xỉ 8 MB/s payload chiều ra trước overhead và cache. Traffic trung bình giúp ước tính chi phí theo tháng, còn đỉnh và độ trễ giúp đặt năng lực. Shard theo tenant có thể dễ tách dữ liệu, nhưng tenant lớn sẽ làm một shard nóng. CDN giảm tải nếu tài nguyên cache được với khóa và TTL phù hợp. Khi một vùng mất, mô hình lại tải dồn sang vùng còn lại, cả thời gian warm cache và năng lực dependency. Đo working set, bộ nhớ và queue để tìm giới hạn thật.

[Google SRE Book](https://sre.google/sre-book/table-of-contents/) · [AWS Builders’ Library](https://aws.amazon.com/builders-library/)

## Một lần thử lại đi qua ba tầng

Client gọi API, API gọi dịch vụ đơn và dịch vụ đơn gọi kho. Nếu cả ba tầng đều cho phép tối đa ba lần thử, một thao tác có thể phát sinh tới 3 × 3 × 3 = 27 lần gọi kho. Chọn dịch vụ đơn làm nơi quản lý retry với ngân sách ba lần cho mỗi thao tác, đồng thời giữ một mã giữ chỗ xuyên các lần thử. Khi phản hồi thất lạc sau commit, mã đó giúp kho trả kết quả đã ghi.

## Bài thực hành và tiêu chí kiểm chứng

Viết capacity sheet với 250–1.000 request/giây, kích thước, cache hit rate, độ trễ p95 và năng lực khi mất một vùng. Trace ba kịch bản ở đầu chương. Với mỗi trace, ghi sự kiện mà caller thấy, bằng chứng nguồn và điều kiện thử lại. Tiêu chí đạt là bút toán hoặc giữ chỗ chỉ xảy ra một lần và mọi trạng thái không rõ có đường đối soát.

**Đợt rà kỹ thuật:** Chọn môi trường mô phỏng mất mạng và broker cụ thể, xác nhận lời giải thích về offset, ordering, outbox và retry với hợp đồng của các thành phần.

**Đề cương gốc:** [C01 — Hệ phân tán và thiết kế hệ thống](../outline/c01-distributed-systems.md).
