# F01 — Chọn ngôn ngữ, framework và hệ công cụ theo bài toán

## Bài toán mở đầu

Đội chọn stack cho ba việc: API đặt lịch I/O nhiều, CLI import và UI quản trị. Ba nhóm đề xuất công nghệ mình quen. Chương này tạo một bộ so sánh dùng cùng dữ liệu, tiêu chí vận hành và thời gian học.

## Từ cách cũ đến cách hiện đại

Chọn theo cú pháp thuận tay giúp khởi đầu. Khi sản phẩm cần nhiều môi trường và nhiều đội, runtime, công cụ, triển khai, khả năng tích hợp và hỗ trợ dài hạn quyết định chi phí thực.

## F01.01 — Hệ sinh thái web và dịch vụ

Tách runtime, framework, build và môi trường chạy. Đánh giá cùng một use case.

### F01.01.01 — Java/Spring, .NET/ASP.NET Core và runtime được quản lý

Spring Boot và ASP.NET Core cung cấp cấu hình, DI, HTTP và quan sát trong hệ sinh thái riêng. So cách định phạm vi dependency, mô hình concurrency, cấu hình đóng gói và startup. Cùng chạy một API có một lần truy DB, đo CPU, RAM, latency và cách trace lỗi. Runtime được quản lý giúp quản lý bộ nhớ nhưng GC, warm-up và cấu hình vẫn có ảnh hưởng.

[Spring Boot Reference](https://docs.spring.io/spring-boot/index.html) · [ASP.NET Core Fundamentals](https://learn.microsoft.com/en-us/aspnet/core/fundamentals/)

### F01.01.02 — Node.js, Deno, Bun, Express và NestJS

Node.js, Deno và Bun là runtime có hệ công cụ khác nhau. Express hay NestJS cung cấp lớp tổ chức ứng dụng. Tách thao tác event loop, worker, build và package resolution. Với I/O nhiều, dùng workload có delay backend cố định, kiểm latency khi một task CPU nặng nằm chung. Chọn framework theo cấu trúc nhóm, tập plugin, type integration và hỗ trợ deploy.

[Node.js Documentation](https://nodejs.org/docs/latest/api/) · [NestJS Documentation](https://docs.nestjs.com/)

### F01.01.03 — Python, Django/FastAPI, Ruby on Rails và Laravel

Django và Rails ưu tiên convention cho ứng dụng nghiệp vụ, FastAPI cung cấp cách tổ chức API Python theo mô hình của nó, Laravel thuộc hệ PHP. So migrations, admin, validation, web worker và async job. Với hệ ca làm, kiểm một màn CRUD, một báo cáo nặng và một công việc nền. Đánh giá thư viện và kỹ năng trực sự cố cùng tốc độ làm bản đầu.

[Django Documentation](https://docs.djangoproject.com/en/stable/) · [Rails Guides](https://guides.rubyonrails.org/)

### F01.01.04 — React, Vue, Angular, Svelte và meta-framework

React tổ chức UI theo component và state, Vue theo mô hình reactivity và template, Angular cung cấp hệ tích hợp, Svelte chuyển nhiều công việc qua compile theo phiên bản. Meta-framework thêm routing và lựa chọn render. Thử cùng UX có URL filter, dialog và trang công khai. So server rendering, chi phí JavaScript, khả năng kiểm trợ năng và đường tiếp nhận người mới.

[React Learn](https://react.dev/learn) · [Vue Guide](https://vuejs.org/guide/introduction.html)

## F01.02 — Hệ sinh thái chuyên dụng

Stack chuyên dụng có ưu điểm khi nhu cầu phù hợp và đội đủ năng lực giữ hợp đồng với phần còn lại.

### F01.02.01 — C/C++, Rust và Zig cho mã sát phần cứng

C/C++ cung cấp quyền kiểm trực tiếp layout và runtime theo toolchain. Rust đặt ràng buộc ownership. Zig có mô hình quản lý allocator và target. Chạy cùng CLI parse file và thư viện hệ, xem binary, memory, interop và tích hợp SDK. Kết luận cho từng OS và target build, vì lựa chọn có thể đổi khi thiết bị không hỗ trợ đủ công cụ.

[Rust Embedded Book](https://docs.rust-embedded.org/book/) · [Zig Language Reference](https://ziglang.org/documentation/master/)

### F01.02.02 — Go, Erlang/Elixir và hệ concurrent

Go lấy goroutine và channel để tổ chức concurrency theo mô hình của runtime. Erlang/Elixir dùng process và supervision, giữ ranh giới lỗi và phục hồi. Dựng worker pool có lỗi tạm, đặt giới hạn mailbox hoặc queue và hành vi restart. So log, correlation và quyền sở hữu state, rồi chọn theo cách đội cần vận hành.

[Go Pipelines](https://go.dev/blog/pipelines) · [Erlang Design Principles](https://www.erlang.org/doc/system/design_principles.html)

### F01.02.03 — Haskell, OCaml, Scala, Clojure và Prolog

Haskell, OCaml và Scala cung cấp các hướng kiểu và functional khác nhau. Clojure dùng cấu trúc dữ liệu và kiểu động theo hệ sinh thái. Prolog biểu đạt sự kiện và luật. Chọn một quy tắc phân lịch, thử biểu diễn trạng thái hợp lệ, kết quả lỗi và truy vấn. Đánh giá khả năng đọc của đội và công cụ thay đổi khi dữ liệu sản xuất đổi.

[Haskell Language Report](https://www.haskell.org/onlinereport/haskell2010/) · [SWI-Prolog Manual](https://www.swi-prolog.org/pldoc/man?section=quickstart)

### F01.02.04 — R, Julia, MATLAB, Fortran và công cụ khoa học

R và Julia có hệ sinh thái phân tích hoặc tính số, MATLAB có môi trường và toolboxes, Fortran xuất hiện trong mã tính toán khoa học cần duy trì. So thư viện số, môi trường chạy, khả năng FFI và tái lập notebook. Chạy cùng một phép biến đổi ma trận với dữ liệu và tolerance cố định. Tách kết quả số học với chi phí cấu hình trước khi chọn.

[Julia Manual](https://docs.julialang.org/en/v1/manual/getting-started/) · [R Manuals](https://cran.r-project.org/manuals.html)

## Chọn runtime cho một lệnh nhập dữ liệu

Một lệnh chạy mỗi phút mất 800 ms khởi động và 200 ms xử lý. Nếu giữ tiến trình sống qua 60 lượt, tổng thời gian hai bước giảm từ 60 giây xuống 12,8 giây, với giả định dữ liệu và chi phí xử lý mỗi lượt giữ nguyên. Quyết định còn phụ thuộc bộ nhớ giữa các lượt và cách phục hồi khi tiến trình chết giữa tệp. Đưa cả hai chi phí vào bảng thử nghiệm trước khi chọn runtime.

## Bài thực hành và tiêu chí kiểm chứng

Lập ma trận ứng viên cho API, CLI và UI. Mỗi ứng viên giữ cùng fixture, lưu version, build, đường observability và ràng buộc bàn giao. Báo một điều kiện đổi quyết định.

**Đợt rà kỹ thuật:** Mở tài liệu đúng phiên bản của các stack được chọn và chạy cùng workload trước khi công bố chênh lệch.

**Đề cương gốc:** [F01 — Chọn ngôn ngữ, framework và hệ công cụ theo bài toán](../outline/f01-language-field-guide.md).
