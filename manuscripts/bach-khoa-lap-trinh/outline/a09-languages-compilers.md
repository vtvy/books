# A09 — Ngôn ngữ, compiler, runtime và hệ sinh thái

- **Bàn giao khi viết:** Một interpreter nhỏ và bản đồ họ ngôn ngữ theo đánh đổi.
- **Mạch cũ → mới:** Assembly gắn với máy → ngôn ngữ cấp cao → IR, VM và tối ưu động.
- **Kiến thức nối sang:** [A04](a04-os-storage.md), [A06](a06-programming-basics.md), [A08](a08-theory-numerical.md).

**Nguồn cấp chương.** [Crafting Interpreters — tác giả](https://craftinginterpreters.com/contents.html) · [LLVM Language Reference](https://llvm.org/docs/LangRef.html)

## A09.01 — Compiler, runtime và kiểu

**Nguồn cấp mục.** [Crafting Interpreters](https://craftinginterpreters.com/contents.html) · [LLVM IR](https://llvm.org/docs/LangRef.html)

- **A09.01.01 Token, parser, AST, semantic analysis và IR.** Trace một biểu thức sai kiểu từ source đến diagnostic. [Crafting Interpreters](https://craftinginterpreters.com/contents.html) · [LLVM IR](https://llvm.org/docs/LangRef.html)
- **A09.01.02 Interpreter, AOT, JIT, linker, ABI và FFI.** Theo dấu một lời gọi qua ranh giới ngôn ngữ. [LLVM ORC v2](https://llvm.org/docs/ORCv2.html) · [Itanium C++ ABI](https://itanium-cxx-abi.github.io/cxx-abi/abi.html)
- **A09.01.03 Static/dynamic typing, generics và variance.** Minh họa vì sao ghi vào container covariant có thể sai. [Java Language Specification](https://docs.oracle.com/javase/specs/) · [TypeScript Handbook](https://www.typescriptlang.org/docs/handbook/intro.html)
- **A09.01.04 Stack, heap, GC, reference counting và ownership.** So sánh vòng đời đối tượng và trường hợp tham chiếu vòng. [Go GC Guide](https://go.dev/doc/gc-guide) · [Rust Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html)

## A09.02 — Họ ngôn ngữ và tình huống chọn

**Nguồn cấp mục.** [ACM CS2023](https://csed.acm.org/knowledge-areas/)

- **A09.02.01 C/C++, Rust và Zig cho systems.** Đối chiếu quản lý bộ nhớ, ABI và khả năng tích hợp. [Rust Ownership](https://doc.rust-lang.org/book/ch04-00-understanding-ownership.html) · [Zig Language Reference](https://ziglang.org/documentation/master/)
- **A09.02.02 Java/Kotlin và C#/F# cho VM.** Đối chiếu bytecode/IL, runtime, thư viện và deployment. [JVM Specification](https://docs.oracle.com/javase/specs/) · [ECMA-335 CLI](https://ecma-international.org/publications-and-standards/standards/ecma-335/)
- **A09.02.03 JavaScript/TypeScript, Python, Ruby và PHP.** So sánh event loop, type checking và cách đóng gói trong ví dụ dịch vụ. [MDN JavaScript Guide](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide) · [Python Packaging](https://packaging.python.org/en/latest/)
- **A09.02.04 Go, Elixir/Erlang, Scala, Haskell, OCaml và DSL.** Đối chiếu mô hình concurrent, functional và chi phí nhận một hệ sinh thái mới. [Go Language Specification](https://go.dev/ref/spec) · [Erlang Processes](https://www.erlang.org/doc/system/ref_man_processes.html)
