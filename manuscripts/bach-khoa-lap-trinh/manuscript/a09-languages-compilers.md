# A09 — Ngôn ngữ, compiler, runtime và hệ sinh thái

## Bài toán mở đầu

Một plugin gửi số sang thư viện C, mã nguồn chỉ có lời gọi đơn giản nhưng chương trình trả lỗi. Trước khi sửa, theo dấu parse, kiểm kiểu, biểu diễn trung gian, liên kết và ABI. Sau đó chọn đã đến lúc đổi ngôn ngữ hay chỉ đổi biên tích hợp.

## Từ cách cũ đến cách hiện đại

Assembly gần máy và đòi hỏi chăm sóc nhiều chi tiết. Ngôn ngữ cấp cao biểu diễn cấu trúc, kiểu và thông báo lỗi. IR, VM và runtime cho phép dùng chung tối ưu hoặc chọn khi biên dịch, đồng thời thêm các ranh giới vòng đời và công cụ.

## A09.01 — Compiler, runtime và kiểu

Theo dấu chương trình từ văn bản đến runtime và đối chiếu bảo đảm của bộ kiểu.

### A09.01.01 — Token, parser, AST, semantic analysis và IR

Tokenizer tạo token, parser tạo AST theo grammar. Semantic analysis phân giải tên và kiểm quy tắc như kiểu. IR cho phép biểu diễn và tối ưu với dạng thuận cho compiler. Với `price + false`, lỗi ở lexer nếu kí hiệu sai, ở parser nếu không khớp grammar, hoặc ở kiểm kiểu nếu cú pháp hợp lệ mà phép cộng không nhận Boolean. Diagnostic giữ vị trí và vài ngữ cảnh hữu ích.

[Crafting Interpreters](https://craftinginterpreters.com/contents.html) · [LLVM IR](https://llvm.org/docs/LangRef.html)

### A09.01.02 — Interpreter, AOT, JIT, linker, ABI và FFI

Interpreter thực hiện biểu diễn trực tiếp hoặc qua bytecode. AOT biên dịch trước khi chạy. JIT biên dịch trong lúc chạy, có thể dùng profile và cần warm-up. Linker nối ký hiệu và phần mã. ABI quy định cách truyền tham số, trả kết quả, layout và quy ước khác. FFI phải thống nhất kiểu, quyền sở hữu buffer và cách báo lỗi. Khi lời gọi qua ngôn ngữ bị lỗi, xác minh cả version binary và cả cách giữ vùng nhớ.

[LLVM ORC v2](https://llvm.org/docs/ORCv2.html) · [Itanium C++ ABI](https://itanium-cxx-abi.github.io/cxx-abi/abi.html)

### A09.01.03 — Static/dynamic typing, generics và variance

Static typing kiểm nhiều điều trước lúc chạy. Dynamic typing áp kiểm theo runtime. Generic biểu diễn một cấu trúc làm việc với nhiều kiểu. Variance hỏi quan hệ kiểu của container khi kiểu phần tử thay đổi. Nếu cho xem container ghi được của Mèo như container ghi được của Động vật, caller có thể chèn Chó và làm hỏng cam kết. API chỉ đọc có nhiều khả năng cho covariance theo hệ kiểu, tùy đặc tả.

[Java Language Specification](https://docs.oracle.com/javase/specs/) · [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)

### A09.01.04 — Stack, heap, GC, reference counting và ownership

Stack thường giữ frame lời gọi. Heap cung cấp vùng cấp phát với vòng đời linh hoạt. GC có thể theo khả năng truy cập từ roots, còn reference counting thu khi số tham chiếu về 0 và cần cơ chế bổ sung cho chu trình. Ownership đặt quy tắc quyền sở hữu và mượn. Khi thiết kế FFI, chỉ rõ bên nào giải phóng bộ nhớ và dữ liệu còn tồn tại tới callback nào.

[Go GC Guide](https://go.dev/doc/gc-guide) · [Rust Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)

Các bước dịch, liên kết và quản lý vòng đời trở thành tiêu chí lựa chọn ngôn ngữ khi một chương trình phải gọi thư viện do đội khác cung cấp.

## A09.02 — Họ ngôn ngữ và tình huống chọn

Đánh giá ngôn ngữ theo cách triển khai, thư viện, vận hành và năng lực nhóm.

### A09.02.01 — C/C++, Rust và Zig cho systems

C và C++ có khả năng kiểm layout và liên thông rộng, đi kèm trách nhiệm quản lý an toàn nhiều hơn ở các phần mã liên quan. Rust áp ownership và borrowing với giới hạn công cụ. Zig có cách quản lý cấp phát và build hướng systems. Để chọn, đánh giá platform mục tiêu, khả năng tích hợp C ABI, công cụ chẩn đoán và ranh giới với mã không an toàn. Đừng suy kết quả hiệu năng từ tên ngôn ngữ.

[Rust Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) · [Zig Language Reference](https://ziglang.org/documentation/master/)

### A09.02.02 — Java/Kotlin và C#/F# cho VM

Java/Kotlin có thể đi vào JVM; C#/F# vào hệ .NET trong các cấu hình thông dụng. Bytecode hoặc IL đi qua runtime, cùng với thư viện, GC và công cụ triển khai của nền. Một số hệ có AOT hoặc mục tiêu ngoài VM. Chạy cùng ví dụ I/O với các điều kiện khởi động, footprint và observability. Tính tương thích runtime và packaging quan trọng như cú pháp.

[JVM Specification](https://docs.oracle.com/javase/specs/) · [ECMA-335 CLI](https://ecma-international.org/publications-and-standards/standards/ecma-335/)

### A09.02.03 — JavaScript/TypeScript, Python, Ruby và PHP

JavaScript có mô hình task và event loop theo runtime. TypeScript bổ sung kiểm kiểu trước khi chạy. Python, Ruby và PHP dùng các cơ chế đóng gói, môi trường thực thi và mô hình server khác nhau. Chọn dựa trên concurrency theo framework, thư viện miền, dependency, khả năng kiểm thử và quản trị phiên bản. Đề bài I/O và tính toán có thể cho hai kết luận riêng.

[MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [Python Packaging](https://packaging.python.org/en/latest/)

### A09.02.04 — Go, Elixir/Erlang, Scala, Haskell, OCaml và DSL

Go dùng goroutine và channel trong thiết kế concurrent. Erlang/Elixir sử dụng process và supervision theo nền. Scala, Haskell và OCaml có các định hướng functional và thực thi khác nhau. DSL giới hạn ngôn ngữ theo miền, có thể dễ kiểm hơn nếu phạm vi gọn. Lập prototype cùng một luật rồi so biểu diễn kiểu, cơ chế lỗi, khả năng kiểm đúng và chi phí vận hành.

[Go Language Specification](https://go.dev/ref/spec) · [Erlang Processes](https://www.erlang.org/doc/system/ref_man_processes.html)

## Ví dụ có lời giải

Một hàm native trả con trỏ tới buffer dùng lại ở mỗi lần gọi. Plugin giữ con trỏ để hiển thị sau đó. Lần gọi thứ hai ghi nội dung mới vào cùng vùng nhớ, khiến kết quả lần đầu đổi dù plugin không sửa. Chữ ký hàm có thể hoàn toàn khớp ABI. Hợp đồng còn phải quy định hiệu lực của con trỏ và lúc caller cần sao chép.

## Bài thực hành và tiêu chí kiểm chứng

Viết interpreter cho biểu thức số và một lỗi kiểu có vị trí. Trace một lời gọi qua C ABI ở mức thành phần. Lập quyết định công nghệ cho plugin theo vòng đời, chi phí khởi động và tích hợp.

**Đợt rà kỹ thuật:** Chạy mẫu compiler theo target và phiên bản được chọn. Kiểm báo cáo trải nghiệm bằng workload thực thay vì so sánh chung.

**Đề cương gốc:** [A09 — Ngôn ngữ, compiler, runtime và hệ sinh thái](../outline/a09-languages-compilers.md).
