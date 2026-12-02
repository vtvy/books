# B03 — Kiểm thử, phân tích và xác minh

## Bài toán mở đầu

Hai người cùng xác nhận một chỗ có thể làm hệ thống cấp vượt hạn. Các phép thử đơn vị đều đạt, nhưng phép thử toàn luồng lúc đạt lúc lỗi dù mã nguồn giữ nguyên. Chương này đặt phép kiểm ở đúng lớp và đưa lỗi có trạng thái về mô hình có thể lặp.

## Từ cách cũ đến cách hiện đại

Test tay theo checklist phù hợp để khám phá và quan sát. Tự động hóa kiểm hành vi lặp. Khi trạng thái tăng, property, contract và model checking làm rõ phạm vi mà ví dụ đơn lẻ không đi hết.

## B03.01 — Test theo mức và theo rủi ro

Chọn tầng test có thể bắt sai với chi phí và tín hiệu phù hợp.

### B03.01.01 — Unit, integration, E2E và acceptance

Unit test kiểm quy tắc tính quyền và trạng thái nhỏ. Integration test dùng DB thật hoặc tương đương phù hợp để kiểm transaction quấn nhiều thao tác. E2E mô tả hành vi người dùng qua nhiều lớp và dễ bị môi trường ảnh hưởng. Acceptance xác nhận mong đợi nghiệp vụ theo tiêu chí. Đặt case giao tranh vào integration để thấy isolation và ít E2E cho onboarding hoặc kịch bản trọng yếu.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### B03.01.02 — Fixture, mock, fake, stub và dữ liệu kiểm thử

Fixture tạo dữ liệu thật sự cần. Stub trả response định trước. Fake triển khai hành vi rút gọn. Mock dùng cho xác nhận tương tác theo thư viện. Đưa clock và random qua cổng để test không đợi thật, reset state độc lập và tránh phụ thuộc vào thứ tự. Nếu mock bỏ qua constraint của DB, cần integration để kiểm ràng buộc thật.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### B03.01.03 — Contract, load, stress, soak và chaos có kiểm soát

Contract test xác nhận các bên hiểu schema và hành vi giống nhau. Load test xem tải dự kiến, stress đẩy qua giới hạn, soak kéo dài để phát hiện rò rỉ. Chaos kiểm giả thuyết chịu lỗi trong môi trường và phạm vi được kiểm soát. Mỗi thử nghiệm cần ngưỡng, lưu lượng, dữ liệu, điều kiện dừng và tiêu chí phục hồi. Giữ baseline đủ gần với môi trường so sánh.

[Pact](https://docs.pact.io/) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## B03.02 — Tìm lỗi khó bộc lộ

Sinh dữ liệu và duyệt trạng thái để thấy lỗi thực sự thay vì coi chỉ số test là bảo đảm.

### B03.02.01 — Property-based testing, generators và shrinking

Property-based testing tạo nhiều input để phản bác một tính chất. Với encode/decode, chọn giá trị thuộc miền được hỗ trợ và điều kiện canonicalization. Khi lỗi, shrinking thu nhỏ ví dụ để tìm nguyên nhân. Generator cần phân bố ca rỗng, biên, dạng lồng và dữ liệu dài, không chỉ giá trị bình thường. Một property đúng cần được phát biểu trước.

[Hypothesis](https://hypothesis.readthedocs.io/en/latest/)

### B03.02.02 — Static analysis, sanitizer, coverage và mutation testing

Static analysis xét mã mà không chạy. Sanitizer theo dõi lỗi khi thực thi tùy cơ chế. Coverage nói phần nào được chạy, không nói assertion có phát hiện sai. Mutation testing đổi nhỏ hành vi và xem test thất bại hay không. Nếu bỏ điều kiện `<=` nhưng suite vẫn pass, thêm case biên có kỳ vọng thay vì chạy thêm test vô nghĩa.

[LLVM Sanitizer Coverage](https://clang.llvm.org/docs/SanitizerCoverage.html) · [PIT](https://pitest.org/)

### B03.02.03 — Spec, invariant và model checking

Đặc tả mô tả trạng thái, chuyển và invariant. Model checker duyệt trạng thái trong model đúng phạm vi. Với hai người đặt một chỗ, thêm bước kiểm và bước ghi riêng để thấy lịch xen. Counterexample cho thứ tự gây lỗi. Model không chứa độ trễ hoặc thêm retry thì không tự bao phủ vấn đề đó. Tách safety của không cấp vượt khỏi liveness của xử lý xong.

[TLA+ — Leslie Lamport](https://lamport.azurewebsites.net/tla/tla.html)

## Sáu lịch thực thi của hai người đặt chỗ

Gọi hai thao tác của mỗi người là Đọc và Ghi. Nếu chỉ bảo toàn thứ tự Đọc trước Ghi của mỗi người, có sáu cách xen kẽ hai cặp thao tác. Trong hai cách một người làm xong cả cặp trước, người sau sẽ thấy phòng đã kín. Trong bốn cách còn lại, cả hai đều đọc lúc phòng trống. Nếu lần ghi chỉ dựa vào kết quả đã đọc và hệ lưu hai booking độc lập, cả hai booking đều được nhận. Viết test theo lịch xen kẽ cụ thể giúp tái hiện lỗi mà không cần chờ ngẫu nhiên.

## Bài thực hành và tiêu chí kiểm chứng

Đặt một case cho mỗi tầng, dùng hai phiên DB cho cạnh tranh, viết property round-trip và tìm counterexample của mô hình đặt chỗ.

**Đợt rà kỹ thuật:** Chạy với DB và runtime được chọn. Ghi giới hạn model, coverage và điều kiện dừng của các phép thử có tải.

**Đề cương gốc:** [B03 — Kiểm thử, phân tích và xác minh](../outline/b03-testing-verification.md).
