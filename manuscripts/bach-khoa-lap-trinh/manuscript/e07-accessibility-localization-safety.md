# E07 — Accessibility, quốc tế hóa và hệ thống có yêu cầu an toàn

## Bài toán mở đầu

Người dùng không nhìn thấy focus khi dùng bàn phím. Bản dịch sang ngôn ngữ RTL làm thứ tự điều khiển khó theo. Cùng lúc, thiết bị có quy trình dừng an toàn khi mất một cảm biến. Ba ca cần yêu cầu kiểm được và bằng chứng tương ứng.

## Từ cách cũ đến cách hiện đại

Thiết kế theo người thử đầu thường bỏ sót khả năng truy cập, locale hoặc trường hợp hệ thống nguy hiểm. Tiêu chuẩn, mô hình hazard và traceability biến hành vi đó thành điều thiết kế và kiểm chứng.

## E07.01 — Khả năng tiếp cận và toàn cầu hóa

Thử bằng nhiều phương thức và locale. Cấu trúc giao diện phải giữ nghĩa trong điều kiện đó.

### E07.01.01 — Assistive technologies, accessible interaction và kiểm tra thực tế

Bàn phím cần focus rõ, thao tác đủ và thứ tự logic. Screen reader đọc tên, vai trò và trạng thái; thay đổi động cần thông báo phù hợp mà tránh làm phiền. Tùy chọn giảm chuyển động ảnh hưởng animation không thiết yếu. Kiểm cả mức zoom, màu, luồng điều hướng và thao tác thực tế. Tự động hóa phát hiện một phần nhưng không thấy mọi lỗi trải nghiệm.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

### E07.01.02 — Locale, plural, collation, RTL và translation pipeline

Locale chi phối số, ngày, đơn vị, plural và collation. RTL cần xử lý thứ tự layout cùng text hỗn hợp và biểu tượng định hướng. Translation pipeline lưu key, ngữ cảnh và version, tránh ghép mảnh câu theo thứ tự cố định. Kiểm text mở rộng và fallback. Sắp xếp hoặc so chuỗi phải theo yêu cầu nghiệp vụ thay vì dùng mặc định binary ở mọi nơi.

[Unicode CLDR](https://cldr.unicode.org/) · [W3C Internationalization](https://www.w3.org/International/)

## E07.02 — Safety-critical, assurance và vòng đời hệ thống

Ở hệ có tác động cao, nối nguy cơ tới yêu cầu, điều kiện kỹ thuật và bằng chứng.

### E07.02.01 — Hazard, fail-safe, fault tree và traceability

Hazard là điều kiện có thể gây tổn hại, không đồng nhất với bug. Fail-safe đặt trạng thái phù hợp khi lỗi theo ngữ cảnh, có thể cần nhiều mức mục tiêu. Fault tree đi từ sự kiện đỉnh đến phối hợp nguyên nhân. Trace hazard tới yêu cầu và phép thử, gồm chậm, lỗi nguồn hoặc dữ liệu cũ. Dùng mô phỏng và quy trình phù hợp khi thay đổi có tác động cao.

[NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

### E07.02.02 — Ô tô, hàng không và thiết bị có kiểm soát cấu hình

Ô tô, hàng không và thiết bị có vòng đời thay đổi và yêu cầu cấu hình theo lĩnh vực. Baseline nối source, tham số, môi trường build và bằng chứng. Khi thay một mô-đun, xem vùng phụ thuộc, các giả định và ca kiểm phải chạy lại. Chọn tài liệu tiêu chuẩn đúng phân loại và phạm vi. Ví dụ chỉ bàn về quy trình và chứng cứ.

[AUTOSAR Standards](https://www.autosar.org/standards) · [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

## Danh sách đổi dưới con trỏ bàn phím

Người dùng mở hộp thoại từ hàng thứ ba rồi thực hiện thao tác khiến hàng đó biến mất. Khi đóng, cố trả focus về nút cũ có thể khiến bàn phím mất điểm định hướng. Chọn nút ở hàng kế tiếp còn tồn tại, hoặc tiêu đề danh sách nếu danh sách trống. Kiểm bằng Tab và screen reader cả hai trường hợp. Nhãn cần mô tả đối tượng mới để người dùng biết thao tác tiếp theo sẽ tác động lên hàng nào.

## Bài thực hành và tiêu chí kiểm chứng

Kiểm một màn hình bằng bàn phím, screen reader và locale RTL. Dựng hazard giả lập về mất dữ liệu cảm biến, nối tới trạng thái kiểm soát và điều kiện kiểm thử.

**Đợt rà kỹ thuật:** Rà mức WCAG, locale và chuẩn assurance áp dụng. Dùng mô hình hoặc simulator cho kiểm thử an toàn.

**Đề cương gốc:** [E07 — Accessibility, quốc tế hóa và hệ thống có yêu cầu an toàn](../outline/e07-accessibility-localization-safety.md).
