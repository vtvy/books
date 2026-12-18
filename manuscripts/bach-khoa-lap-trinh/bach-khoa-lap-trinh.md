# Bách khoa lập trình

Một khách hàng bấm thanh toán, màn hình chờ vài giây rồi báo hết giờ. Tiền đã đi chưa? Giao diện biết người dùng đã bấm. Dịch vụ đặt hàng biết đã phát yêu cầu. Ngân hàng và sổ kế toán lại có những bằng chứng riêng. Muốn trả lời khách, người lập trình phải nối được hành vi của mã nguồn với ý nghĩa của giao dịch trong đời thực. Cuốn sách lấy những câu hỏi như vậy làm điểm xuất phát.

Nếu mới bắt đầu, hãy theo một đường ngắn. Đọc [A06](#a06) để viết chương trình nhận đầu vào, [A07](#a07) để chọn cấu trúc dữ liệu, [B04](#b04) để đưa một thao tác ra API rồi [B08](#b08) để lưu kết quả. Quay lại [A03](#a03), [A04](#a04) và [A05](#a05) khi cần giải thích một con số được biểu diễn thế nào, một tệp được ghi ở đâu hoặc một yêu cầu đi qua mạng ra sao.

Nếu đã làm ứng dụng, có thể bắt đầu bằng một sự cố. Với đơn hàng báo lỗi sau khi thanh toán, đọc [D04](#d04) để hiểu cam kết với người mua, [D07](#d07) để phân biệt yêu cầu và khoản tiền thực thu, [C01](#c01) để xét lỗi giữa hai dịch vụ rồi [D02](#d02) để đối soát chứng từ. Với dự án nhân sự, dùng [tình huống T02 trong phụ lục](#tinh-huong) để nối ca làm, quyền duyệt, phiên bản quy tắc và dòng lương.

Các mã như D05.02.03 định danh một tiểu mục cố định. Khi gặp một ví dụ có số, hãy ghi dự đoán và giả định trước khi đọc lời giải. Trong phụ lục tình huống, bạn có thể tập giải bằng cách lập bảng theo từng sự kiện, ghi trạng thái trước và sau, rồi thử biến thể để xem lập luận có còn đúng. Khi gặp một chuẩn, hãy mở tài liệu ở cuối tiểu mục để xem phạm vi áp dụng. Số tiền, chính sách và hồ sơ trong bài tập là dữ liệu giả lập phục vụ việc học.

<a id="muc-luc-sach"></a>

## Mục lục

**[Phần A — Nền tảng tính toán](#phan-a)**

- [A01 — Lịch sử máy tính và tư duy tính toán](#a01)
- [A02 — Toán rời rạc, logic và xác suất](#a02)
- [A03 — Biểu diễn dữ liệu và kiến trúc máy tính](#a03)
- [A04 — Hệ điều hành, Unix và lưu trữ](#a04)
- [A05 — Mạng máy tính và giao thức Internet](#a05)
- [A06 — Lập trình từ chương trình đầu tiên](#a06)
- [A07 — Cấu trúc dữ liệu và thuật toán](#a07)
- [A08 — Lý thuyết tính toán, tối ưu và tính toán số](#a08)
- [A09 — Ngôn ngữ, compiler, runtime và hệ sinh thái](#a09)
- [A10 — Concurrency, parallelism và hiệu năng tính toán](#a10)

**[Phần B — Xây dựng phần mềm ứng dụng](#phan-b)**

- [B01 — Quy trình kỹ thuật phần mềm và cộng tác](#b01)
- [B02 — Thiết kế mã, mô hình miền và bảo trì](#b02)
- [B03 — Kiểm thử, phân tích và xác minh](#b03)
- [B04 — Backend, API và tích hợp](#b04)
- [B05 — Frontend web, trình duyệt và trải nghiệm](#b05)
- [B06 — Mobile native, đa nền tảng và phát hành](#b06)
- [B07 — HCI, desktop, CLI và công cụ cho lập trình viên](#b07)
- [B08 — Cơ sở dữ liệu quan hệ và SQL](#b08)
- [B09 — NoSQL, tìm kiếm và kho dữ liệu chuyên dụng](#b09)

**[Phần C — Hạ tầng, hệ phân tán, bảo mật và dữ liệu](#phan-c)**

- [C01 — Hệ phân tán và thiết kế hệ thống](#c01)
- [C02 — DevOps, CI/CD, hạ tầng dưới dạng mã và platform engineering](#c02)
- [C03 — Cloud, container và vận hành đa vùng](#c03)
- [C04 — SRE, observability và phục hồi sự cố](#c04)
- [C05 — Bảo mật ứng dụng và quản lý danh tính](#c05)
- [C06 — Phòng thủ hạ tầng, an ninh chuỗi cung ứng và quyền riêng tư](#c06)
- [C07 — Data engineering, BI và quản trị dữ liệu](#c07)
- [C08 — AI, khoa học dữ liệu và machine learning engineering](#c08)
- [C09 — LLM, hệ sinh văn bản và ứng dụng AI có công cụ](#c09)

**[Phần D — Nghiệp vụ và các ngành ứng dụng](#phan-d)**

- [D01 — ERP, dữ liệu chủ và quy trình doanh nghiệp](#d01)
- [D02 — Kế toán, treasury và kiểm soát tài chính](#d02)
- [D03 — HRM, ca làm và payroll](#d03)
- [D04 — E-commerce, marketplace, POS và subscription](#d04)
- [D05 — Warehouse, tồn kho và logistics](#d05)
- [D06 — Manufacturing, MES, chất lượng và quản lý tài sản](#d06)
- [D07 — Fintech, thanh toán, ví và đối soát](#d07)
- [D08 — Core banking, tín dụng và open banking](#d08)
- [D09 — Bảo hiểm, chứng khoán và hạ tầng thị trường](#d09)
- [D10 — HealthTech, hồ sơ y tế và liên thông](#d10)
- [D11 — GovTech, pháp lý, giáo dục và thư viện](#d11)
- [D12 — Du lịch, khách sạn, sự kiện và bất động sản](#d12)
- [D13 — Viễn thông, dịch vụ tiện ích và hạ tầng đô thị](#d13)
- [D14 — Nông nghiệp, năng lượng, bảo tồn và các ngành chuyên biệt](#d14)
- [D15 — Xây dựng, dịch vụ hiện trường và bảo trì tài sản](#d15)
- [D16 — Mobility, quản lý đội xe và giao thông công cộng](#d16)
- [D17 — Dịch vụ khách hàng, quản trị nội dung và tự động hóa marketing](#d17)

**[Phần E — Nền tảng chuyên biệt và trách nhiệm nghề nghiệp](#phan-e)**

- [E01 — Đồ họa máy tính, game, mô phỏng và XR](#e01)
- [E02 — Embedded, real-time, IoT và robotics](#e02)
- [E03 — GIS, tính toán khoa học và high-performance computing](#e03)
- [E04 — Media, truyền phát, mạng xã hội và AdTech](#e04)
- [E05 — Blockchain và tính toán lượng tử](#e05)
- [E06 — Tích hợp doanh nghiệp, low-code và tự động hóa nghiệp vụ](#e06)
- [E07 — Accessibility, quốc tế hóa và hệ thống có yêu cầu an toàn](#e07)
- [E08 — Product engineering, đạo đức và vai trò Tech Lead](#e08)

**[Phần F — Chuyên khảo và tra cứu mở rộng](#phan-f)**

- [F01 — Chọn ngôn ngữ, framework và hệ công cụ theo bài toán](#f01)
- [F02 — Debugging, profiling và tối ưu đầu cuối](#f02)
- [F03 — Định dạng, serialization và khả năng tương tác](#f03)
- [F04 — SaaS, enterprise onboarding và quá trình chuyển hệ thống](#f04)
- [F05 — Tin học nghiên cứu, dữ liệu học thuật và khoa học sự sống](#f05)
- [F06 — Nền tảng tính toán chuyên dụng và mô hình triển khai mới](#f06)
- [F07 — Các ngành ứng dụng mở rộng và phương pháp bổ sung ngành mới](#f07)
- [F08 — Thuật toán nâng cao và cấu trúc dữ liệu theo workload](#f08)
- [F09 — Phân phối phần mềm, dependency governance và đa nền tảng](#f09)

[Phụ lục phạm vi, ranh giới và thuật ngữ](#tra-cuu)

[Phụ lục tình huống xuyên chương](#tinh-huong)

<a id="phan-a"></a>

# Phần A — Nền tảng tính toán

Từ bài toán, chứng minh và biểu diễn dữ liệu đến máy tính, hệ điều hành, ngôn ngữ và thuật toán.

**Nguồn định hướng.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [MIT OpenCourseWare — EECS](https://ocw.mit.edu/search/?d=Electrical%20Engineering%20and%20Computer%20Science)

<a id="a01"></a>

# A01 — Lịch sử máy tính và tư duy tính toán

**Nguồn cấp chương.** [Computer History Museum](https://www.computerhistory.org/timeline/)

## Bài toán mở đầu

Bạn cần giải quyết tranh chấp đặt phòng cho một nhóm. Lịch viết tay có thể giải quyết từng trường hợp, nhưng nếu muốn giao việc cho máy, điều gì phải trở thành dữ liệu và điều gì phải trở thành quy tắc? Câu hỏi tương tự đã đi qua nhiều thế hệ máy tính.

## Từ cách cũ đến cách hiện đại

Máy cơ học thực hiện thao tác qua bố trí vật lý. Máy được cấu hình bằng dây hoặc bảng nối có thể đổi công việc nhưng cần thiết lập lại. Chương trình được lưu trong bộ nhớ làm tổ chức lệnh linh hoạt hơn. Chia sẻ thời gian, máy cá nhân và mạng mở rộng người có thể chạy chương trình và cách các máy phối hợp.

## A01.01 — Lịch sử của khả năng lập trình

**Nguồn cấp mục.** [Computer History Museum](https://www.computerhistory.org/timeline/)

Nhìn lịch sử theo việc thay chương trình, phân phối tài nguyên và kết nối người dùng.

### A01.01.01 — Từ máy tính cơ học đến chương trình lưu trữ

Cơ cấu bánh răng hay thanh truyền mô tả một phép tính qua vật lý. Với máy điện tử cấu hình bằng kết nối, chuẩn bị bài mới tốn thời gian đặt lại điều khiển và kiểm tra dây. Kiến trúc chương trình lưu trữ cho phép lệnh được biểu diễn và giữ trong bộ nhớ, rồi bộ xử lý lần lượt nạp và giải mã. Từ đó, việc thay thuật toán thường đổi dữ liệu lệnh thay vì đổi một phần phần cứng. Lịch sử có nhiều thiết kế chồng lấn. Tập trung vào khác biệt nguyên lý, vì mốc “đầu tiên” phụ thuộc thiết bị và tiêu chí.

[Computer History Museum](https://www.computerhistory.org/timeline/)

### A01.01.02 — Time-sharing, PC và Internet

Batch ưu tiên nhiều công việc chạy nối tiếp và người dùng nhận kết quả sau. Time-sharing chia tài nguyên để các phiên tương tác nhận cơ hội xử lý tương đối nhanh. PC đưa quyền chạy và lưu trữ về cá nhân, còn Internet tạo khả năng gửi dữ liệu theo giao thức giữa máy. Mỗi bước đổi chi phí và điểm nghẽn: thiết lập batch, chờ CPU chia sẻ, triển khai trên nhiều thiết bị hoặc độ trễ và ranh giới tin giữa các máy. Nhiều mô hình cùng tồn tại vì batch vẫn phù hợp cho công việc không cần phản hồi ngay.

[Computer History Museum](https://www.computerhistory.org/timeline/)

Một quy tắc đặt phòng có thể chạy bằng tay, trên máy cá nhân hoặc ở dịch vụ mạng. Thử viết quy tắc trước khi chọn máy thực thi nó.

## A01.02 — Mô hình bài toán và thuật toán

**Nguồn cấp mục.** [ACM CS2023](https://csed.acm.org/knowledge-areas/)

Tư duy tính toán chuyển một nhu cầu thành biểu diễn và quy tắc có thể kiểm tra.

### A01.02.01 — Abstraction, decomposition và representation

Abstraction giữ chi tiết đủ cho quyết định. Lịch đặt phòng có thể tách Phòng, Khoảng thời gian, Người được quyền và Booking. Decomposition chia thành kiểm dữ liệu, tìm xung đột và ghi quyết định. Representation chọn khoảng nửa mở `[start, end)` để hai ca nối nhau đúng biên. Nêu rõ giả định như mỗi ca theo một múi giờ và phòng có mã ổn định. Nếu dashboard chỉ cần tỉ lệ sử dụng, phần data có thể dùng phép tổng hợp riêng mà vẫn truy lại lịch gốc.

[ACM CS2023](https://csed.acm.org/knowledge-areas/)

### A01.02.02 — Input, output, invariant và counterexample

Input của hàm kiểm đặt phòng gồm phòng, khoảng và tập các booking đang chiếm chỗ. Output có thể là chấp nhận hoặc một lý do từ chối có cấu trúc. Invariant là hai booking đã xác nhận cùng một phòng không phủ nhau. Counterexample là ca 10–11 cùng phòng với ca 10:30–11:30, nhằm bác quy tắc chỉ kiểm hai giờ bắt đầu trùng. Ca 11–12 cạnh 10–11 kiểm biên hợp lệ. Một chương trình có thể chạy không lỗi và vẫn vi phạm đặc tả, nhất là khi hai lần kiểm xảy ra đồng thời.

[ACM CS2023](https://csed.acm.org/knowledge-areas/)

## Ví dụ có lời giải

Phòng P có lịch 09:00–10:00. Với quy ước khoảng nửa mở, hai khoảng giao nhau khi đầu của mỗi khoảng nhỏ hơn cuối của khoảng kia. Yêu cầu 10:00–10:30 được nhận vì 10:00 < 10:00 sai. Yêu cầu 09:59–10:30 bị từ chối vì cả hai phép so sánh đều đúng. Còn khi hai người cùng đặt lúc 10:00, phép so sánh đúng vẫn cần một cơ chế phối hợp lúc ghi. B08 phân tích tình huống này ở tầng giao dịch.

## Bài thực hành và tiêu chí kiểm chứng

Viết đặc tả 1 trang cho lịch đặt phòng và bốn ví dụ, gồm ca liền nhau, trùng giữa khoảng, hai phòng khác nhau và thời gian không hợp lệ. Dùng timeline ngắn để nối ba thế hệ máy với mức thay đổi ở việc nạp chương trình.

<a id="a02"></a>

# A02 — Toán rời rạc, logic và xác suất

**Nguồn cấp chương.** [MIT Mathematics for Computer Science](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

## Bài toán mở đầu

Một dịch vụ đánh dấu hóa đơn có sai lệch. Quản lý nói “mọi hóa đơn đều có một người kiểm” và “cảnh báo đúng 90%”. Cả hai phát biểu còn thiếu thông tin. Chương này đưa ra cách đọc chính xác điều kiện, định lượng ngẫu nhiên và biểu diễn quan hệ bằng toán.

## Từ cách cũ đến cách hiện đại

Ví dụ hữu hạn giúp gợi ý quy luật, nhưng có thể bỏ sót đầu vào hoặc biên. Logic và chứng minh đặt điều kiện chính xác. Xác suất, thống kê và đại số tuyến tính mô tả cái chưa biết hoặc các đại lượng nhiều chiều.

## A02.01 — Logic, tập hợp và chứng minh

**Nguồn cấp mục.** [MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

Biến câu văn thành mệnh đề, mô hình tập hợp và phần cần chứng minh.

### A02.01.01 — Mệnh đề, vị từ và lượng từ

Mệnh đề có thể đúng hoặc sai. Vị từ như `checks(person, invoice)` nhận tham số. “Mỗi hóa đơn có ai đó kiểm” là với mọi hóa đơn tồn tại một người. “Có một người kiểm mọi hóa đơn” đảo lượng từ và mạnh hơn. Dựng hai hóa đơn do hai người khác nhau kiểm để phản ví dụ cho suy luận thứ nhất kéo theo thứ hai. Phủ định “mọi” là “tồn tại cái không”, hữu ích khi test đặc tả.

[MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

### A02.01.02 — Tập hợp, quan hệ, hàm và đồ thị

Tập hợp giữ phần tử theo khái niệm membership; quan hệ là tập bộ có thứ tự; hàm gán mỗi phần tử miền đúng một giá trị. Đồ thị có thể biểu diễn quan hệ phụ thuộc. Quan hệ thứ tự bộ phận phản xạ, phản đối xứng và bắc cầu; trạng thái không phụ thuộc nhau có thể không so được. Với DAG của build, quan hệ đi tới nếu tính cả đường dài 0 cho một thứ tự bộ phận. Một topological order chỉ là một thứ tự toàn phần phù hợp.

[MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

### A02.01.03 — Quy nạp, bất biến và đếm tổ hợp

Quy nạp có cơ sở và bước duy trì. Thí dụ invariant của vòng cộng là sau k phần tử, accumulator bằng tổng k phần tử đầu. Trước khi chạy k=0 và tổng 0. Khi đưa một phần tử mới vào, mệnh đề vẫn đúng. Kết thúc tại k=n cho kết quả. Khi đếm tổ hợp, xác định thứ tự có quan trọng và có lặp được không. Chọn 2 người từ 4 để làm cặp có 6 cách; chọn trưởng và người kiểm trong cùng nhóm có 12 cách nếu hai vai trò khác người.

[MIT 6.042J](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/)

Một mệnh đề có thể chứng minh từ giả thiết. Với dữ liệu lấy mẫu, ta còn phải xác định mẫu được sinh như thế nào. Cảnh báo hóa đơn ở đầu chương cho thấy khác biệt này.

## A02.02 — Xác suất, thống kê và đại số tuyến tính

**Nguồn cấp mục.** [MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) · [MIT 18.06](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)

Tách xác suất của một biến cố khỏi suy luận dựa vào mẫu. Dùng ma trận khi dữ liệu nhiều chiều.

### A02.02.01 — Xác suất có điều kiện, Bayes và kỳ vọng

Nếu 1% hóa đơn sai, bộ dò phát hiện 90% ca sai và cảnh báo 5% ca đúng, kỳ vọng 9 cảnh báo thật và khoảng 49,5 cảnh báo sai trên 1.000 hóa đơn theo giả định. Xác suất sai khi đã cảnh báo khoảng 15,4%. Đây là xác suất có điều kiện đảo chiều. Bayes cập nhật theo tỷ lệ nền. Kỳ vọng là trung bình có trọng số, không cam kết số quan sát đúng bằng kỳ vọng trong một ngày.

[MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)

### A02.02.02 — Ước lượng, kiểm định và phân phối

Ước lượng từ mẫu có độ bất định. Khoảng tin cậy theo phương pháp tần suất mô tả tính chất của thủ tục lấy mẫu và dựng khoảng, không tự cho xác suất tham số rơi vào một khoảng đã tính. Kiểm định cần giả thuyết gốc, thiết kế và quy tắc trước khi xem kết quả. Với tập lớn, cải thiện 0,1% có thể được phát hiện nhưng không đáng chi phí. Báo effect size và khoảng bất định, xem cách lấy mẫu và tác động thực tế.

[MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)

### A02.02.03 — Vector, ma trận, trị riêng và SVD

Vector biểu diễn các thành phần, còn ma trận có thể biểu diễn phép biến đổi tuyến tính. Chiếu `(2,3)` lên trục x giữ `(2,0)` và mất thành phần y. Trị riêng mô tả hệ số theo hướng giữ phương đối với một biến đổi trong điều kiện phù hợp. SVD tách ma trận thành các phép biến đổi trực giao và các giá trị kỳ dị; hạ rank giữ các thành phần lớn theo tiêu chí nhất định. Giải thích phần thông tin mất tùy dữ liệu và mục tiêu.

[MIT 18.06](https://ocw.mit.edu/courses/18-06-linear-algebra-spring-2010/)

## Ví dụ có lời giải

Lấy 10.000 hóa đơn để tính bằng số nguyên. Nếu có 100 hóa đơn sai, bộ dò tìm được 90. Trong 9.900 hóa đơn đúng, bộ dò báo nhầm 495. Trong 585 hóa đơn bị đánh dấu, 90 hóa đơn thật sự sai. Khi tỷ lệ nền tăng lên 10%, cùng bộ dò cho 900 cảnh báo thật và 450 cảnh báo nhầm. Xác suất sai trong nhóm bị đánh dấu tăng từ khoảng 15,4% lên 66,7% dù bộ dò giữ nguyên.

## Bài thực hành và tiêu chí kiểm chứng

Chứng minh vòng cộng bằng invariant, vẽ DAG ba tác vụ, rồi tính precision ở hai tỷ lệ nền 1% và 10%. Với ma trận chiếu lên x, đưa ra hai vector khác nhau có cùng ảnh.

**Đọc cùng chương này.** [A01](#a01)

<a id="a03"></a>

# A03 — Biểu diễn dữ liệu và kiến trúc máy tính

**Nguồn cấp chương.** [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

## Bài toán mở đầu

Một file lưu số 256, tên “Hòa” và lịch họp 09:00. Máy đọc sai byte, phép so tên bỏ sót trùng và lịch đổi giờ khi qua DST. Đây là ba lỗi biểu diễn. Phần hai nối cách dữ liệu được biểu diễn với cách CPU truy cập nó.

## Từ cách cũ đến cách hiện đại

Cổng logic cho phép xây phép tính và thanh ghi. Lệnh và chương trình che chi tiết phần cứng. Khi CPU nhanh hơn truy cập bộ nhớ và chương trình cần làm nhiều việc, cache, pipeline, vector và nhiều lõi cải thiện công suất với các đánh đổi riêng.

## A03.01 — Số, văn bản và thời gian

**Nguồn cấp mục.** [Goldberg — Floating-point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html) · [Unicode Core Specification](https://www.unicode.org/versions/Unicode17.0.0/)

Tách giá trị và cách mã hóa. Khi chuyển hệ thống, đừng dựa vào giả định mặc định về số, văn bản hay thời gian.

### A03.01.01 — Byte, two’s complement, endianness và overflow

Byte là nhóm bit. Với hai byte `01 00`, thứ tự big-endian biểu diễn 256 và little-endian biểu diễn 1 nếu diễn giải số nguyên không dấu. Two’s complement trên 8 bit mã `11111111` là −1, cùng dãy là 255 nếu không dấu. Giới hạn bề rộng tạo overflow. Kết quả ngôn ngữ tùy kiểu và chế độ kiểm, nên tránh giả định rằng mọi phép cộng số nguyên đều quay vòng.

[MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

### A03.01.02 — IEEE 754, fixed-point và sai số

Floating-point biểu diễn các giá trị theo số mũ và phần định trị, có độ chính xác hữu hạn. 0,1 không được biểu diễn chính xác dưới dạng nhị phân hữu hạn. Phép cộng nhiều lần có thể tích lũy sai số và không luôn kết hợp. Fixed point hoặc đơn vị nhỏ như cent hữu ích khi scale cố định; cần xử lý làm tròn, overflow và tiền tệ. Decimal cũng có độ chính xác và chính sách rounding riêng.

[Goldberg — Floating-point](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html)

### A03.01.03 — Unicode, UTF-8, normalization và grapheme

Unicode xác định code point. UTF-8 mã hóa code point thành một hay nhiều byte. Cùng một dạng chữ tiếng Việt có thể tạo bằng ký tự đã ghép hoặc ký tự và dấu kết hợp. Chọn normalization theo mục đích tra cứu, duy trì dữ liệu gốc khi cần. Grapheme gần với đơn vị người dùng thấy, nên cắt UI theo byte có thể làm tách chuỗi, theo code point cũng có thể tách dấu hoặc emoji tổ hợp.

[Unicode Core Specification](https://www.unicode.org/versions/Unicode17.0.0/)

### A03.01.04 — Instant, múi giờ, lịch địa phương và DST

Instant là điểm thời gian. Ngày và giờ địa phương cần timezone để ánh xạ, và có thể rơi vào khoảng bị bỏ hoặc lặp ở vùng DST. Lịch họp tuần lúc 09:00 cần lưu quy tắc, timezone khu vực và điều kiện khi giờ không tồn tại hoặc trùng. Nếu chỉ lưu offset hiện tại, giờ có thể đổi khi quy tắc vùng thay. Nếu log giao dịch, ghi instant cùng múi giờ liên quan cho phép hiển thị và điều tra.

[IANA Time Zone Database](https://www.iana.org/time-zones) · [RFC 5545](https://www.rfc-editor.org/rfc/rfc5545)

Quy ước biểu diễn cho biết các byte có nghĩa gì. Phần cứng quyết định chi phí di chuyển và xử lý những byte ấy. Ta sẽ lần theo một phép cộng qua cả hai lớp.

## A03.02 — CPU, ISA và bộ nhớ

**Nguồn cấp mục.** [MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

Đọc từ lệnh tới thanh ghi và bộ nhớ, sau đó tìm hạn mức tốc độ theo workload.

### A03.02.01 — Cổng logic, thanh ghi, ISA và assembly

Cổng logic thực hiện phép toán trên bit. Thanh ghi giữ trạng thái có thể đọc và cập nhật theo nhịp. ISA là giao diện kiến trúc nhìn thấy được, gồm lệnh, thanh ghi và hành vi. Assembly biểu đạt chỉ thị ở mức gần ISA. Theo dấu một lệnh nạp, một phép cộng và một lệnh lưu. Cùng ISA có thể có nhiều vi kiến trúc với pipeline khác.

[MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

### A03.02.02 — Pipeline, branch prediction và cache locality

Pipeline chồng giai đoạn lệnh. Phụ thuộc hoặc dự đoán nhánh sai có thể giảm throughput. Cache giữ dữ liệu gần CPU. Locality theo không gian và thời gian giúp truy cập lặp hoặc liên tiếp hiệu quả. Duyệt mảng bố trí theo hàng bằng hàng trước thường làm việc với dữ liệu liền nhau hơn duyệt cột trước, dù cùng số phép tính. Đo trên kích thước vượt cache và pipeline của máy.

[MIT Computation Structures](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/)

### A03.02.03 — Nhiều lõi, SIMD, GPU và DMA

Nhiều lõi thực hiện nhiều luồng, SIMD làm cùng thao tác trên nhiều lane, GPU dùng nhiều phần tử song song theo mô hình nền tảng. DMA giúp thiết bị trao đổi dữ liệu với bộ nhớ mà phần mềm không xử lý từng byte. Khi tăng GPU mà tổng thời gian không giảm, đo truyền host–device, đồng bộ và kernel. Tốc độ cải thiện phụ thuộc cấu trúc dữ liệu và nút thắt.

[NVIDIA CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/) · [Linux DMA API](https://docs.kernel.org/core-api/dma-api-howto.html)

## Ví dụ có lời giải

Một gói ghi số lượng bằng hai byte không dấu theo big-endian. Nhận `01 00`, lấy byte đầu nhân 256 rồi cộng byte sau, được 256. Nếu đọc theo little-endian, cùng gói cho kết quả 1. Cả hai giá trị đều nằm trong miền hợp lệ nên kiểm kiểu và kiểm tràn đều không phát hiện lỗi. Một fixture trao đổi phải ghi cả dãy byte lẫn kết quả mong đợi.

## Bài thực hành và tiêu chí kiểm chứng

Giải mã byte hai cách, so hai biểu diễn của một tên, xác định hai ca DST. Benchmark duyệt hàng/cột trên mảng đủ lớn, ghi layout, kích thước và máy.

**Đọc cùng chương này.** [A01](#a01) · [A02](#a02)

<a id="a04"></a>

# A04 — Hệ điều hành, Unix và lưu trữ

**Nguồn cấp chương.** [OSTEP — tác giả](https://pages.cs.wisc.edu/~remzi/OSTEP/)

## Bài toán mở đầu

Một tiến trình mở file bị từ chối. Tiến trình khác đọc file lần đầu chậm nhưng lần hai nhanh. Ứng dụng lại báo đã ghi thành công trước khi mất điện. Chương này lần từ syscall, bộ nhớ ảo đến ý nghĩa của ghi bền.

## Từ cách cũ đến cách hiện đại

Chương trình chạy trực tiếp dễ truy tài nguyên nhưng không có ranh giới cho nhiều công việc. Kernel thêm quản lý tiến trình, phân quyền và bộ nhớ ảo. Hệ thống tệp và cô lập tài nguyên giúp dùng chung máy, đồng thời có nhiều tầng cache và quy tắc phải hiểu.

## A04.01 — Kernel, tiến trình và bộ nhớ ảo

**Nguồn cấp mục.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

Kernel quản lý các tài nguyên chương trình không trực tiếp điều khiển.

### A04.01.01 — Syscall, user/kernel mode, process và thread

User mode giới hạn lệnh và vùng dữ liệu chương trình đụng tới. Syscall chuyển điều khiển sang kernel để yêu cầu thao tác. Process sở hữu môi trường địa chỉ và tài nguyên theo hệ điều hành. Thread là luồng thực thi chia sẻ nhiều tài nguyên trong process. Khi mở file, kernel phân giải đường dẫn, xem thông tin quyền của tiến trình và trả lỗi phù hợp. Đừng nhầm lỗi tồn tại với chính sách truy cập.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.01.02 — Scheduling, context switch và IPC

Scheduler chọn thread theo chính sách và tài nguyên. Context switch lưu, phục hồi trạng thái và có thể ảnh hưởng cache. Pipe phù hợp truyền luồng giữa tiến trình. Shared memory giảm truyền bản sao ở một số thiết kế nhưng yêu cầu đồng bộ. Socket hỗ trợ trao đổi qua endpoint và có thể đi mạng. Benchmark cần xét kích thước, số lần chuyển ngữ cảnh, luồng khởi động và tình huống phía nhận chậm.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.01.03 — Paging, TLB, page fault và memory mapping

Paging chia vùng ảo và ánh xạ đến trang vật lý. TLB giữ một số ánh xạ gần CPU. Khi chạm địa chỉ mới, page fault có thể khiến kernel cấp trang, nạp dữ liệu tệp hoặc từ chối truy cập. Memory mapping gắn tệp hoặc vùng vào địa chỉ. Độ trễ lần đầu còn phụ thuộc trang đã có trong cache, tệp và cơ chế cấp trang. Queue I/O và page fault không cùng một khái niệm.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

Một tiến trình có thể chờ đĩa khi chạm trang ánh xạ vào tệp. Câu hỏi tiếp theo là khi nó sửa trang hoặc ghi tệp, ai chịu trách nhiệm đưa dữ liệu tới thiết bị?

## A04.02 — Tệp, thiết bị và cách ly tài nguyên

**Nguồn cấp mục.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [Linux cgroups](https://docs.kernel.org/admin-guide/cgroup-v2.html)

Lưu trữ có nhiều lớp đảm bảo khác nhau. Tách hiển thị tài nguyên khỏi cách đo và giới hạn nó.

### A04.02.01 — File descriptor, inode, journaling và fsync

File descriptor là tham chiếu quá trình dùng cho đối tượng mở. Inode là cấu trúc metadata trong nhiều hệ tệp kiểu Unix. Tên và nội dung được quản lý theo quy tắc hệ tệp. Journaling giúp khôi phục cấu trúc hoặc dữ liệu theo chế độ, nhưng write thành công có thể chỉ báo đã vào cache. `fsync` yêu cầu đồng bộ theo contract, còn thiết kế tạo hoặc đổi tên file có thể cần đồng bộ thư mục theo hệ tệp và hệ điều hành.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.02.02 — SSD, block storage, RAID và sao lưu

SSD che các chi tiết flash sau giao diện block. RAID cung cấp một số đảm bảo trước lỗi thiết bị theo mức, không bảo vệ việc xóa logic hoặc hỏng ngoài giả định. Snapshot giúp quay lại mốc nếu còn truy được kho tương ứng. Backup độc lập dùng để restore khi lỗi lan hoặc mất vùng. Chọn ví dụ xóa tệp và mất một đĩa, rồi nói tầng nào phục hồi được từng loại lỗi.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A04.02.03 — Namespaces, cgroups và giới hạn tài nguyên

Namespace tạo góc nhìn khác cho tài nguyên như process hoặc mount theo triển khai. cgroups nhóm và giới hạn hoặc đo sử dụng tài nguyên trên Linux. Khi ứng dụng báo còn RAM host nhưng bị kết thúc vì limit, kiểm thông số trong cgroup, log và hành vi runtime. Namespace không tự giới hạn CPU hoặc memory. Container còn chia sẻ những tài nguyên host ngoài phạm vi được cấu hình.

[Linux cgroups](https://docs.kernel.org/admin-guide/cgroup-v2.html) · [Linux namespaces](https://man7.org/linux/man-pages/man7/namespaces.7.html)

## Ví dụ có lời giải

Một tác vụ tạo tệp báo cáo thay thế. Nó ghi vào tệp tạm cùng thư mục, đồng bộ nội dung theo hợp đồng hệ tệp, rồi đổi tên sang tên chính thức. Tại mốc giữa hai bước đầu, tiến trình đọc tên chính thức vẫn có thể thấy bản cũ. Sau đổi tên, muốn suy luận về mất điện còn phải xét độ bền của cập nhật thư mục. Đọc lại thành công trong cùng phiên chỉ kiểm được góc nhìn hiện tại.

## Bài thực hành và tiêu chí kiểm chứng

Trace mở file bị từ chối, đo lần đọc đầu và sau, giải thích thời điểm dữ liệu đã ghi bền theo giả định. Dựng ca giới hạn bộ nhớ trên Linux hoặc môi trường Linux tương đương, ghi quyền và cấu hình.

**Đọc cùng chương này.** [A03](#a03)

<a id="a05"></a>

# A05 — Mạng máy tính và giao thức Internet

**Nguồn cấp chương.** [IETF Internet Host Requirements](https://www.rfc-editor.org/rfc/rfc1122)

## Bài toán mở đầu

Máy truy cập được website lúc dùng mạng công ty nhưng tải tệp lớn thì đứng. Máy khác nhận địa chỉ server cũ trong lần đổi vùng. Chương này chỉ cách kiểm từng lớp mà không nhầm phân giải tên, đường đi, truyền tải và xác thực.

## Từ cách cũ đến cách hiện đại

Kết nối điểm–điểm giải một liên kết. Chuyển mạch gói, định tuyến và giao thức phân lớp giúp nhiều mạng dùng chung hạ tầng. HTTP đưa contract ứng dụng trên các transport khác nhau, còn TLS và các cơ chế quản lý lưu lượng có trạng thái riêng.

## A05.01 — Link, IP, định tuyến và DNS

**Nguồn cấp mục.** [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122) · [RFC 1034](https://www.rfc-editor.org/rfc/rfc1034)

Trace tên và địa chỉ qua các lớp. Tạo giả thuyết trước khi kết luận tệp lớn gặp lỗi ở ứng dụng.

### A05.01.01 — Ethernet, Wi-Fi, địa chỉ, subnet và NAT

Ethernet hoặc Wi-Fi chuyển frame qua liên kết. Địa chỉ IP giúp định tuyến giữa các subnet. Máy dùng prefix và bảng route để quyết định gửi trực tiếp hay qua gateway. NAT ở biên có thể đổi địa chỉ và port nguồn, theo dõi trạng thái để trả dữ liệu về đúng host. Trace một request ghi IP:port trước và sau gateway, đồng thời tách địa chỉ link thay theo từng chặng.

[RFC 3022](https://www.rfc-editor.org/rfc/rfc3022) · [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122)

### A05.01.02 — IPv4/IPv6, routing và MTU

IPv4 và IPv6 định dạng địa chỉ và có cơ chế định tuyến, phân mảnh khác nhau. MTU giới hạn kích thước gói trên liên kết. Khi gói nhỏ đi qua, gói lớn rơi, xem Path MTU Discovery, thông báo ICMP và đường hầm giảm MTU. Kiểm bằng phép đo có kiểm soát, tránh quy lỗi đường tải cho DNS chỉ vì tìm thấy server vẫn chậm.

[RFC 8200](https://www.rfc-editor.org/rfc/rfc8200) · [RFC 8201](https://www.rfc-editor.org/rfc/rfc8201)

### A05.01.03 — Recursive DNS, TTL và negative cache

Resolver đệ quy hỏi hoặc dùng cache để trả tên. TTL ảnh hưởng thời gian giữ bản ghi. Negative cache có thể lưu kết quả tên không tồn tại. Sau khi đổi vùng, client đi qua các resolver khác có thể nhận địa chỉ khác cho tới lúc cache hết hạn. So kết quả từ authoritative và resolver, theo kèm TTL, thay vì chỉ thử từ một máy.

[RFC 1034](https://www.rfc-editor.org/rfc/rfc1034) · [RFC 2308](https://www.rfc-editor.org/rfc/rfc2308)

Khi đã có địa chỉ IP và đường đi, vẫn còn ba câu hỏi riêng về truyền dữ liệu, danh tính máy bên kia và ý nghĩa của phản hồi ứng dụng.

## A05.02 — Transport, TLS và HTTP

**Nguồn cấp mục.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [RFC 9000](https://www.rfc-editor.org/rfc/rfc9000)

Transport vận chuyển; TLS xác thực và bảo vệ kênh; HTTP mô tả giao tiếp ứng dụng.

### A05.02.01 — TCP, UDP, flow control và congestion control

TCP cung cấp luồng byte có thứ tự và phục hồi truyền theo giao thức. UDP gửi datagram, để ứng dụng thêm cơ chế cần thiết. Flow control tránh làm phía nhận quá tải. Congestion control điều chỉnh tải theo dấu hiệu mạng. Một kết nối chậm có thể do receiver window nhỏ, mất gói, ứng dụng không đọc kịp hoặc network queue. Xác định dấu hiệu theo từng giả thuyết.

[RFC 9293](https://www.rfc-editor.org/rfc/rfc9293) · [RFC 768](https://www.rfc-editor.org/rfc/rfc768)

### A05.02.02 — TLS, chứng chỉ và phân giải sự cố kết nối

TLS thương lượng phiên và khóa, bảo vệ nội dung truyền và xác thực theo cấu hình. Client cần kiểm chuỗi chứng chỉ, tên host, hiệu lực và chính sách tin cậy. Một kết nối đã mã hóa không tự chứng minh endpoint là tên cần gọi nếu kiểm xác thực bị cấu hình sai. Tách lỗi DNS, TCP hoặc QUIC, TLS handshake và lỗi HTTP khi điều tra.

[RFC 8446](https://www.rfc-editor.org/rfc/rfc8446)

### A05.02.03 — HTTP/1.1, HTTP/2, HTTP/3 và QUIC

HTTP/1.1 và HTTP/2 có thể chạy trên TCP, với HTTP/2 phân stream ở lớp HTTP. Một đoạn TCP rơi có thể trì hoãn dữ liệu của nhiều stream dùng cùng kết nối tới khi được phục hồi. HTTP/3 dùng QUIC với stream có chuyển giao riêng, có thể giảm blocking giữa stream do loss, đồng thời chia sẻ congestion control và tài nguyên kết nối. Đo với lưu lượng đại diện thay vì suy rằng mọi trang sẽ nhanh hơn.

[RFC 9000](https://www.rfc-editor.org/rfc/rfc9000) · [RFC 9114](https://www.rfc-editor.org/rfc/rfc9114)

## Ví dụ có lời giải

Sau khi chuyển máy chủ, máy A nhận địa chỉ cũ với TTL còn 45 giây, máy B nhận địa chỉ mới. Ghi lại resolver và thời điểm của mỗi câu trả lời. Nếu A kết nối được tới địa chỉ cũ nhưng bị lỗi chứng chỉ, bằng chứng đó cho thấy ít nhất hai việc khác nhau: cache còn giữ bản ghi và endpoint cũ không đáp ứng yêu cầu xác thực. Xóa cache có thể che mất nguyên nhân thứ hai.

## Bài thực hành và tiêu chí kiểm chứng

Lập bản trace từ Wi-Fi đến gateway, resolver và server. Nêu dữ liệu cần thu nếu tệp lớn bị rơi, chứng chỉ không khớp tên và hai resolver trả địa chỉ khác. Giải thích ranh giới tái truyền giữa HTTP/2 và HTTP/3.

**Đọc cùng chương này.** [A03](#a03) · [A04](#a04)

<a id="a06"></a>

# A06 — Lập trình từ chương trình đầu tiên

**Nguồn cấp chương.** [MIT 6.0001](https://ocw.mit.edu/courses/6-0001-introduction-to-computer-science-and-programming-in-python-fall-2016/)

## Bài toán mở đầu

Bạn nhận một danh sách nhóm chi phí. Mỗi nhóm có thể chứa số tiền hoặc nhóm con. Chương trình cần in tổng các khoản đã nhập bằng đơn vị tiền nhỏ nhất, dừng khi đọc dữ liệu sai và giải thích vị trí lỗi. Từ cùng một bài toán, ta sẽ theo dõi tên và giá trị trong bộ nhớ, đặt điểm dừng đúng chỗ, rồi tách cách nhận dữ liệu khỏi cách tính.

## Từ cách cũ đến cách hiện đại

Để máy cộng hai số, ở mức thấp phải chỉ ra dữ liệu, thanh ghi và lệnh. Ngôn ngữ cấp cao giữ ý nghĩa trong các biểu thức và câu lệnh, rồi bổ sung hàm để gọi lại một quy tắc thay cho chép từng bước. Khi chương trình có nhiều người sửa, module và hợp đồng đầu vào cho phép đổi cách lưu hoặc chạy mà vẫn bảo vệ hành vi. Độ tiện lợi của abstraction có giá: dấu cộng hoặc phép gán đôi khi che cơ chế tham chiếu, chuyển kiểu và lỗi chạy.

## A06.01 — Biểu thức, luồng điều khiển và hàm

**Nguồn cấp mục.** [Python Tutorial](https://docs.python.org/3/tutorial/)

Đọc một đoạn mã theo thứ tự thực thi. Ở mỗi bước, ghi tên đang trỏ đến giá trị nào và thao tác nào làm biến đổi dữ liệu.

### A06.01.01 — Giá trị, binding, tham chiếu và mutation

Giả sử trong Python có `amounts = [100, 200]`, sau đó `audit_view = amounts`. Hai tên giữ tham chiếu đến cùng danh sách. `audit_view.append(300)` thay đổi đối tượng và tổng thấy qua `amounts` thành 600. Nếu `audit_view = audit_view + [300]`, biểu thức tạo danh sách mới rồi đổi binding của `audit_view`. Nếu dùng phép gán này thay cho append, tổng của danh sách ban đầu vẫn là 300. Khi dùng `list(amounts)` để sao chép, bản sao chỉ tách danh sách ngoài. Các danh sách con có thể vẫn là đối tượng dùng chung. Trước khi dùng cấu trúc lồng nhau làm snapshot, chọn chính sách sao chép tại đúng độ sâu hoặc chọn kiểu biểu diễn bất biến.

[Python Tutorial](https://docs.python.org/3/tutorial/)

### A06.01.02 — Điều kiện, vòng lặp, đệ quy và phạm vi

Điều kiện phân biệt khoản số với nhóm. Với cây chi phí, phiên bản đệ quy trả số đối với lá, còn nhóm trả tổng của các lần gọi trên con. Nhóm rỗng có tổng 0. Mỗi lời gọi xử lý cấu trúc nhỏ hơn, đây là lý do đệ quy kết thúc nếu dữ liệu hữu hạn và không có chu trình. Phiên bản vòng lặp giữ một stack tường minh, lấy mỗi phần tử ra, thêm số vào tổng hoặc đẩy các con vào stack. Stack giữ phần việc chưa xử lý. Khi trace `[100, [200, 300], []]`, cùng một khoản phải được cộng đúng một lần. Trong Python, tên gán trong hàm thường là biến cục bộ. Khi một lời gọi ra khỏi scope, đối tượng còn được giữ nếu vẫn có tham chiếu từ nơi khác.

[Python Tutorial](https://docs.python.org/3/tutorial/)

### A06.01.03 — Hàm, module, closure và lỗi

Giữ `sum_cost_tree(data)` chỉ nhận dữ liệu và trả kết quả hoặc nêu cấu trúc sai. Một module CLI xử lý mở tệp, chuyển JSON thành cấu trúc, gọi hàm và định dạng output. Với dữ liệu sai tại phần tử thứ hai của nhóm đầu, báo đường dẫn như `root[0][1]` để sửa được. Khi đổi exception ở ranh giới I/O, giữ nguyên nguyên nhân để người debug còn thấy lỗi đọc file hay lỗi parse. Closure cho phép một hàm dùng binding từ phạm vi bao ngoài. Chẳng hạn `make_limit_checker(limit)` trả về hàm kiểm từng khoản với giới hạn đã nhận. Nếu sinh nhiều hàm trong vòng lặp, xác định khi nào binding được đọc để tránh vô tình dùng cùng giá trị cuối.

[Python Tutorial](https://docs.python.org/3/tutorial/)

Hàm cộng đã có hợp đồng đầu vào và đầu ra. Giữ nguyên hai đầu đó để so cách tổ chức chương trình mà vẫn kiểm được hành vi.

## A06.02 — Paradigm và hợp đồng mã

**Nguồn cấp mục.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [SICP — tác giả](https://mitpress.mit.edu/9780262510875/structure-and-interpretation-of-computer-programs/)

Các paradigm cho ta những cách đặt trách nhiệm khác nhau. Chọn cách đọc tự nhiên cho bài toán và giữ một invariant quan sát được khi đổi cách viết.

### A06.02.01 — Imperative, OOP và composition

Viết imperative trước để thấy luồng: duyệt khoản, kiểm điều kiện, thêm vào tổng. Khi nhiều nơi cùng thêm khoản vào một nhóm, có thể dùng một đối tượng `CostGroup` với thao tác `add()` để cất quy tắc xác thực ở một chỗ. Đối tượng chỉ có ích nếu người dùng API không thể bỏ qua invariant bằng cách sửa trực tiếp danh sách do nó sở hữu. Với hai quy tắc kiểm tra khác nhau, truyền đối tượng hoặc hàm kiểm tra vào nhóm. Composition thay hành vi theo từng trường hợp và tránh phải tạo nhiều lớp con chỉ để kết hợp các quy tắc.

[ACM CS2023](https://csed.acm.org/knowledge-areas/) · [SICP — tác giả](https://mitpress.mit.edu/9780262510875/structure-and-interpretation-of-computer-programs/)

### A06.02.02 — Functional, immutability và higher-order function

Hàm thuần với đầu vào như nhau cho đầu ra như nhau và không gây hiệu ứng ngoài. Có thể đọc cấu trúc, lọc lá hợp lệ, map sang số và cộng, với I/O được gọi bên ngoài. Higher-order function nhận hoặc trả về hàm, chẳng hạn một hàm nhận tiêu chí lọc để dùng cho nhiều báo cáo. Immutability giới hạn việc thay đổi dữ liệu qua alias. Cần cân nhắc chi phí sao chép và điều kiện bất biến của cấu trúc lồng. Nếu pipeline xử lý generator, truy vấn có thể chạy lười và không giữ toàn bộ input trong RAM, nhưng iterator đã cạn thì lần đi qua sau sẽ cho kết quả khác.

[ACM CS2023](https://csed.acm.org/knowledge-areas/) · [SICP — tác giả](https://mitpress.mit.edu/9780262510875/structure-and-interpretation-of-computer-programs/)

### A06.02.03 — Declarative, logic và data-oriented programming

Truy vấn khai báo có thể mô tả kết quả “tổng số tiền theo nhóm cha” bằng phép nhóm, để bộ máy quyết định kế hoạch. Logic programming đặt sự kiện `contains(parent, child)` và luật tổ tiên, rồi tìm đáp án thỏa. Với nhiều bản ghi làm phép cộng và lọc giống nhau, cách data-oriented có thể tách cột `amount` ra khỏi đối tượng nhiều thuộc tính để tải bộ nhớ hiệu quả hơn. Đây là ba hướng khác nhau. Truy vấn mô tả kết quả, luật suy ra quan hệ, còn bố trí dữ liệu giải bài toán truy cập. Cùng đối chiếu grain và kiểm tra tổng để bảo toàn hành vi.

[ACM CS2023](https://csed.acm.org/knowledge-areas/) · [SICP — tác giả](https://mitpress.mit.edu/9780262510875/structure-and-interpretation-of-computer-programs/)

## Ví dụ có lời giải

Với `[2, [3, 4]]`, lời gọi ngoài gặp 2 rồi chuyển nhóm con cho một lời gọi mới. Lời gọi con trả 7, lời gọi cha mới trả 9. Nếu vô tình khởi tạo lại tổng trong mỗi lượt lặp của cùng một nhóm, phần tử đầu bị mất. Một ca chỉ có một phần tử vẫn qua, còn ca có hai phần tử ở cả hai mức như trên sẽ bắt lỗi.

## Bài thực hành và tiêu chí kiểm chứng

Viết CLI nhận JSON `[100, [200, 300], []]`, in đúng một dòng `600` ra stdout. Dữ liệu `[]` cho `0`. Dữ liệu `[100, "x"]` cho mã thoát khác 0 và vị trí lỗi trên stderr. Chốt trong đặc tả cách xử lý số âm, Boolean và vòng tham chiếu nếu hàm được gọi trực tiếp ngoài bộ đọc JSON. Viết test cho lớp tính toán và một ca gọi CLI. So lời giải đệ quy với phiên bản stack trên cùng fixture.

**Đọc cùng chương này.** [A01](#a01) · [A03](#a03)

<a id="a07"></a>

# A07 — Cấu trúc dữ liệu và thuật toán

**Nguồn cấp chương.** [MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

## Bài toán mở đầu

Một công cụ quản lý công việc cần tìm theo mã, lấy việc ưu tiên cao, và sắp phụ thuộc. Tăng kích thước dữ liệu làm chương trình chậm khác nhau ở mỗi thao tác. Ta sẽ đặt câu hỏi về chi phí và chứng minh tính đúng trước khi chọn cấu trúc.

## Từ cách cũ đến cách hiện đại

Duyệt tuyến tính có chi phí khởi động thấp. Index, cây và hashing giảm công việc ở thao tác chủ đạo bằng cách lưu thêm cấu trúc. Chọn kỹ thuật theo giả định về dữ liệu, mô hình chi phí và hợp đồng đầu ra.

## A07.01 — Độ phức tạp và cấu trúc dữ liệu

**Nguồn cấp mục.** [MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

Đếm thao tác trước, đo sau. Chọn cấu trúc theo workload gồm đọc, ghi, bộ nhớ và thứ tự.

### A07.01.01 — Big-O, worst/average/amortized và đo đạc

Big-O mô tả cận trên tiệm cận theo mô hình, không cho số miligiây. Worst-case xét đầu vào xấu nhất, average cần phân bố, amortized xét cả chuỗi. Dynamic array thỉnh thoảng sao chép O(n); nếu tăng sức chứa theo cấp số nhân thì tổng chi phí thêm n phần tử vẫn O(n) trong mô hình chuẩn. Benchmark cần đủ kích thước, warm-up và tách thời gian cấp phát.

[MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

### A07.01.02 — Array, list, stack, queue, deque và hash map

Array hỗ trợ truy cập theo chỉ số và locality tốt khi liền nhau. List liên kết thường đổi một liên kết rẻ khi đã có node, nhưng tìm node vẫn tốn. Stack lấy phần mới nhất, queue lấy phần cũ theo FIFO, deque hỗ trợ hai đầu. Hash map thuận tra theo khóa, phụ thuộc hash, phân bố và resize. Nếu cần đọc có thứ tự hoặc tìm range, chọn cấu trúc hỗ trợ trực tiếp thay vì sort lại ở mỗi lần gọi.

[MIT 6.006](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)

### A07.01.03 — Heap, cây cân bằng, trie, B-tree và union–find

Heap cho lấy phần tử ưu tiên và cập nhật theo quy tắc, không trả thứ tự tất cả phần tử trong O(1). Cây cân bằng hỗ trợ tìm và range có thứ tự. Trie dùng prefix với chi phí theo độ dài và bộ nhớ node. B-tree cho mỗi nút nhiều nhánh, nên cây thấp hơn và mỗi lần đọc một block (trang đĩa) loại được nhiều khóa hơn. Union–find gộp tập và kiểm kết nối, nhưng không tự hỗ trợ xóa cạnh tùy ý. Chọn dựa trên thao tác nào thật sự cần.

[Princeton Algorithms — tác giả](https://algs4.cs.princeton.edu/home/) · [PostgreSQL B-tree](https://www.postgresql.org/docs/current/btree.html)

Cấu trúc dữ liệu quyết định thao tác nào rẻ. Thuật toán phải giải thích vì sao thực hiện những thao tác đó theo thứ tự đã chọn sẽ tìm được đáp án.

## A07.02 — Kỹ thuật thiết kế thuật toán

**Nguồn cấp mục.** [MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

Tính đúng dựa vào invariant và điều kiện. Chọn thuật toán sao cho điều kiện đầu vào thật sự được bảo đảm.

### A07.02.01 — Sắp xếp, tìm kiếm và divide-and-conquer

Với dãy đã sắp tăng dần, điều kiện `a[i] >= x` chuyển từ sai sang đúng nhiều nhất một lần. Khi tìm vị trí đầu tiên thỏa điều kiện, giữ bất biến: mọi chỉ số trước `lo` có giá trị nhỏ hơn `x`, còn mọi chỉ số hợp lệ từ `hi` trở đi có giá trị ít nhất bằng `x`. Nếu `a[mid] >= x`, đặt `hi = mid`. Nếu nhỏ hơn, đặt `lo = mid + 1`. Khi `[lo, hi)` rỗng, trả `lo`. Kết quả bằng độ dài dãy khi không có phần tử nào thỏa điều kiện, kể cả dãy trống. Kiểm thử điểm biên và giá trị trùng. Merge sort chia đôi và ghép. Tính ổn định giữ được thứ tự cũ giữa các phần tử có cùng khóa mới.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/) · [Python — bisect_left](https://docs.python.org/3/library/bisect.html#bisect.bisect_left)

### A07.02.02 — BFS, DFS, topo sort, shortest path và max flow

BFS đi theo lớp, tìm đường ít cạnh nhất trên đồ thị không trọng số hoặc cạnh bằng nhau. DFS phù hợp khám phá và phát hiện cấu trúc. Topo sort tồn tại nếu DAG. Với trọng số không âm, Dijkstra tối ưu tổng trọng số; BFS có thể lấy cạnh đường thẳng tốn 10 thay đường 2 cạnh, mỗi cạnh 1. Max flow thêm capacity và conservation để tối đa lượng truyền giữa nguồn và đích.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

### A07.02.03 — Backtracking, greedy và dynamic programming

Backtracking thử lựa chọn và cắt nhánh khi không thể hoàn thành. Greedy chọn cục bộ, cần chứng minh có thể hoán đổi để không mất tối ưu. Với đồng 1, 3, 4 và mục tiêu 6, greedy chọn 4+1+1 trong khi 3+3 tốt hơn. Dynamic programming lưu lời giải bài con có trạng thái và quan hệ chuyển phù hợp, chẳng hạn ít đồng nhất cho từng tổng đến 6. Đặt base case và hành vi không thể tạo tổng.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

### A07.02.04 — Randomized, approximation và online algorithm

Randomized algorithm dùng ngẫu nhiên, bảo đảm có thể ở kỳ vọng hoặc xác suất. Approximation làm rõ khoảng cách tới tối ưu trong điều kiện đã chứng minh. Online algorithm phải quyết định khi tương lai chưa biết, nên có thể đánh giá theo competitive ratio hoặc regret tùy bài. Một chọn nghịch với đầu vào không nhất thiết sai: cần xem được phép nhìn dữ liệu và chọn chuẩn đối chiếu nào.

[MIT 6.046J](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/)

## Ví dụ có lời giải

Tìm vị trí đầu tiên có giá trị ≥ 4 trong `[1, 4, 4, 9]`. Ban đầu `[lo, hi) = [0, 4)`. Tại chỉ số 2, giá trị 4 cho phép đặt `hi = 2`. Tại 1, lại đặt `hi = 1`. Tại 0, giá trị 1 buộc đặt `lo = 1`. Hai biên gặp ở 1. Trả ngay khi lần đầu nhìn thấy 4 sẽ nhầm chỉ số 2 với vị trí đầu tiên.

## Bài thực hành và tiêu chí kiểm chứng

Implement tìm biên và kiểm bằng brute force trên mảng nhỏ. So BFS với Dijkstra trên đồ thị ví dụ. Chạy benchmark append và mô tả số lần resize, rồi dùng counterexample để bác một greedy.

**Đọc cùng chương này.** [A02](#a02) · [A06](#a06)

<a id="a08"></a>

# A08 — Lý thuyết tính toán, tối ưu và tính toán số

**Nguồn cấp chương.** [MIT Theory of Computation](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/) · [MIT Numerical Analysis](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/)

## Bài toán mở đầu

Một nhóm muốn kiểm mọi cấu hình của hệ thống, tìm lịch tối ưu và dự báo thời gian chờ. Có bài toán không giải được tổng quát, có bài toán giải được nhưng quá tốn, và có kết quả tính được nhưng nhạy với sai số. Chương này tách ba ranh giới.

## Từ cách cũ đến cách hiện đại

Máy trạng thái mô tả lớp hành vi đơn giản, ngữ pháp và mô hình máy tổng quát mở rộng khả năng biểu đạt. Phân tích độ khó giúp biết giới hạn tài nguyên. Tính toán số và tối ưu bổ sung cách dùng xấp xỉ và đánh giá sai số.

## A08.01 — Automata, khả năng tính được và độ khó

**Nguồn cấp mục.** [MIT 18.404J](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)

Xác định ngôn ngữ, mô hình máy và phát biểu quyết định trước khi so khả năng.

### A08.01.01 — DFA/NFA, regex và CFG

DFA có một trạng thái chuyển cho mỗi ký hiệu; NFA cho phép nhiều nhánh, chấp nhận nếu có một đường phù hợp. Hai mô hình nhận cùng lớp ngôn ngữ chính quy. Regular expression theo nghĩa hình thức tương ứng lớp đó, còn một số engine thực tế có phần mở rộng. Dấu ngoặc lồng vô hạn cần nhớ độ sâu; context-free grammar mô tả qua quy tắc đệ quy và có thể parse bằng cơ chế phù hợp.

[MIT 18.404J](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)

### A08.01.02 — Turing machine, reduction và undecidability

Máy Turing là mô hình trừu tượng để phân tích phép tính và giới hạn. Undecidability nghĩa là không có bộ quyết định luôn dừng và đúng cho mọi instance. Để chứng minh B không quyết định, có thể biến một instance của bài toán A đã biết không quyết định thành B. Nếu có lời giải tổng quát B sẽ giải được A, tạo mâu thuẫn. Một tập con thực dụng vẫn có thể kiểm bằng giả định hoặc giới hạn cụ thể.

[MIT 18.404J](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)

### A08.01.03 — P, NP, NP-hard và NP-complete

P chứa bài quyết định có thể giải trong đa thức. NP chứa bài quyết định có chứng nhận kiểm được trong đa thức theo định nghĩa. NP-hard nói mọi bài trong NP giảm về bài đó theo phép giảm phù hợp; NP-complete còn thuộc NP. Chiều giảm đi từ bài đã biết khó sang bài đang xét để truyền độ khó. Với lịch tối ưu, chuyển thành câu hỏi có lịch thỏa điểm tối thiểu rồi thiết kế chứng nhận và phép kiểm.

[MIT 18.404J](https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/)

Một bài toán giải được trong mô hình hình thức vẫn có thể trả kết quả khó sử dụng khi dữ liệu đầu vào có sai số. Ta chuyển từ câu hỏi về sự tồn tại của lời giải sang chất lượng của con số tính được.

## A08.02 — Tính toán khoa học và tối ưu

**Nguồn cấp mục.** [MIT 18.330](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/) · [Boyd–Vandenberghe](https://web.stanford.edu/~boyd/cvxbook/)

Tách đặc tính bài toán khỏi lỗi của phương pháp và mô hình đầu vào.

### A08.02.01 — Sai số, conditioning, hội tụ và stability

Conditioning mô tả mức nhạy của kết quả thật khi input đổi nhỏ. Stability hỏi thuật toán khuếch đại sai số số học ra sao. Một bài nhạy có thể khó dù phương pháp tốt. Hội tụ nói nghiệm xấp xỉ tiến tới đích theo điều kiện. Báo norm, tolerance, thước đo sai số và điều kiện dừng, không suy từ residual nhỏ ra nghiệm gần nếu hệ có condition xấu.

[MIT 18.330](https://ocw.mit.edu/courses/18-330-introduction-to-numerical-analysis-spring-2012/)

### A08.02.02 — Linear programming, convex optimization và constraints

Linear programming có mục tiêu và ràng buộc tuyến tính. Convex optimization tổng quát hơn với cấu trúc lồi và các điều kiện tương ứng. Ví dụ chọn số giờ cho hai máy sao cho chi phí thấp nhất mà đủ sản lượng. Khai rõ biến, đơn vị, giới hạn và mục tiêu. Nếu số giờ phải nguyên, mô hình liên tục có thể trả một nghiệm không dùng được. Làm rõ khác biệt trước khi tròn.

[Boyd–Vandenberghe](https://web.stanford.edu/~boyd/cvxbook/)

### A08.02.03 — Monte Carlo, mô phỏng sự kiện và reproducibility

Monte Carlo lấy mẫu để ước lượng kỳ vọng hoặc xác suất. Mô phỏng sự kiện rời rạc cập nhật khi sự kiện đến, như khách vào hoặc máy xong. Ghi phân bố, seed, thời gian warm-up và số lần lặp. Seed tái lập một run chứ không chứng minh mô hình đúng. Báo khoảng bất định và thử sensitivity khi giả định thời gian phục vụ thay đổi.

[MIT 18.05](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/) · [SimPy](https://simpy.readthedocs.io/en/latest/)

## Ví dụ có lời giải

Cho hai máy đóng gói, mỗi giờ làm lần lượt 3 và 5 kiện với chi phí 4 và 6 đơn vị. Để làm ít nhất 8 kiện, đặt số giờ không âm là `x` và `y`, với điều kiện `3x + 5y ≥ 8`. Giả sử năng suất và giá thuê đều tuyến tính, hai máy sẵn sàng và có thể thuê theo phần giờ. Máy thứ hai rẻ hơn tính trên mỗi kiện (`6/5` so với `4/3`), nên mọi phương án phải trả ít nhất `8 × 6/5 = 9,6`. Chạy máy thứ hai 1,6 giờ đạt đúng cận đó.

Nếu chỉ thuê trọn giờ, xét theo số giờ của máy thứ hai. Không thuê máy thứ hai thì cần ít nhất ba giờ máy thứ nhất và tốn 12. Thuê một giờ máy thứ hai thì còn thiếu 3 kiện, nên thêm một giờ máy thứ nhất và tốn tổng cộng 10. Thuê từ hai giờ máy thứ hai trở lên thì riêng máy đó đã tốn ít nhất 12. Vì vậy phương án nguyên tốt nhất là một giờ mỗi máy.

## Bài thực hành và tiêu chí kiểm chứng

Dựng ngữ pháp dấu ngoặc, viết hướng của một reduction ví dụ, rồi mô phỏng hàng chờ với hai phân bố có cùng trung bình. Báo sai số, seed và yếu tố thay đổi kết quả.

**Đọc cùng chương này.** [A02](#a02) · [A07](#a07)

<a id="a09"></a>

# A09 — Ngôn ngữ, compiler, runtime và hệ sinh thái

**Nguồn cấp chương.** [Crafting Interpreters — tác giả](https://craftinginterpreters.com/contents.html) · [LLVM Language Reference](https://llvm.org/docs/LangRef.html)

## Bài toán mở đầu

Một plugin gửi số sang thư viện C, mã nguồn chỉ có lời gọi đơn giản nhưng chương trình trả lỗi. Trước khi sửa, theo dấu parse, kiểm kiểu, biểu diễn trung gian, liên kết và ABI. Sau đó chọn đã đến lúc đổi ngôn ngữ hay chỉ đổi biên tích hợp.

## Từ cách cũ đến cách hiện đại

Assembly gần máy và đòi hỏi chăm sóc nhiều chi tiết. Ngôn ngữ cấp cao biểu diễn cấu trúc, kiểu và thông báo lỗi. IR, VM và runtime cho phép dùng chung tối ưu hoặc chọn khi biên dịch, đồng thời thêm các ranh giới vòng đời và công cụ.

## A09.01 — Compiler, runtime và kiểu

**Nguồn cấp mục.** [Crafting Interpreters](https://craftinginterpreters.com/contents.html) · [LLVM IR](https://llvm.org/docs/LangRef.html)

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

**Nguồn cấp mục.** [ACM CS2023](https://csed.acm.org/knowledge-areas/)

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

**Đọc cùng chương này.** [A04](#a04) · [A06](#a06) · [A08](#a08)

<a id="a10"></a>

# A10 — Concurrency, parallelism và hiệu năng tính toán

**Nguồn cấp chương.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

## Bài toán mở đầu

Hai luồng tăng cùng bộ đếm đủ 2.000 lần, kết quả nhỏ hơn 2.000. Sau khi thêm mutex, chương trình đúng nhưng throughput giảm. Một request bị hủy vẫn còn worker chạy. Chương này tìm nguyên nhân ở lịch thực thi, phạm vi đồng bộ và độ hữu hạn của tài nguyên.

## Từ cách cũ đến cách hiện đại

Thực thi tuần tự có một thứ tự rõ. Chia việc giữa thread, task hoặc GPU tăng công suất trong điều kiện phù hợp nhưng tạo dữ liệu dùng chung và ranh giới hủy. Từng mô hình giúp đơn giản một phần chi phí và làm một phần khác rõ hơn.

## A10.01 — Chia sẻ trạng thái và đồng bộ

**Nguồn cấp mục.** [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

Đưa lỗi về trace nhỏ. Xác định thao tác nguyên tử, cạnh đồng bộ và điều kiện tiến triển.

### A10.01.01 — Race, atomicity, visibility và happens-before

Hai thread cùng đọc 5, tự tăng rồi cùng ghi 6. Atomicity cho phép xem một thao tác như một bước không xen kẽ theo cơ chế. Visibility hỏi luồng khác thấy dữ liệu nào. Happens-before tạo thứ tự quan sát theo mô hình bộ nhớ, ví dụ qua khóa thích hợp. Việc từng lần đọc và ghi là nguyên tử chưa đủ để cả chuỗi đọc–sửa–ghi đúng.

[Java Memory Model](https://docs.oracle.com/javase/specs/jls/se21/html/jls-17.html) · [Go Memory Model](https://go.dev/ref/mem)

### A10.01.02 — Mutex, semaphore, condition và deadlock

Mutex bảo vệ vùng tới hạn, semaphore giới hạn số quyền đồng thời, condition giúp chờ một predicate. Khi được đánh thức, kiểm lại predicate dưới quy ước phù hợp vì trạng thái có thể đổi. Deadlock có thể phát sinh khi A giữ K1 chờ K2 và B giữ K2 chờ K1. Đặt thứ tự khóa toàn phần và lấy theo thứ tự loại chu trình trong mô hình đã nêu. Vẫn cần kiểm giữ khóa trong I/O dài.

[OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/)

### A10.01.03 — CAS, lock-free và contention

Compare-and-swap cập nhật nếu giá trị đang bằng giá trị kỳ vọng. Nếu cạnh tranh cao, nhiều lần thử lại làm tăng tải. Lock-free nghĩa có tiến triển hệ thống theo bảo đảm cụ thể, còn wait-free có bảo đảm tiến triển từng thao tác theo giới hạn. Cần xem ABA, quản lý bộ nhớ và mô hình memory ordering khi triển khai. Benchmark throughput và tail latency khi số luồng, số khóa nóng thay đổi.

[MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

Khóa bảo vệ trạng thái chung. Khi số tác vụ tăng, ta còn phải quyết định việc nào được chạy, việc nào được chờ và tín hiệu hủy đi tới đâu.

## A10.02 — Async, task và song song dữ liệu

**Nguồn cấp mục.** [MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)

Task và tác vụ song song cần cùng ngân sách, cũng như cách truyền hủy và xử lý khi chậm.

### A10.02.01 — Event loop, coroutine và structured concurrency

Event loop chạy công việc theo lịch của runtime. Coroutine tạm dừng theo điểm suspend; không mặc định chạy trên một lõi riêng. Structured concurrency gắn tác vụ con vào phạm vi cha và quy định hủy hoặc chờ. Khi request bị hủy, truyền tín hiệu xuống bước I/O hoặc kiểm trong vòng lặp. Cancellation hợp tác và cần xử lý cleanup, commit đã có hiệu lực và kết quả đến trễ.

[Kotlin Coroutines](https://kotlinlang.org/docs/coroutines-basics.html) · [Node.js Event Loop](https://nodejs.org/en/learn/asynchronous-work/event-loop-timers-and-nexttick)

### A10.02.02 — Actor, channel, backpressure và worker pool

Actor sở hữu trạng thái và nhận message. Channel truyền giữa tác vụ. Worker pool dùng số worker hữu hạn. Nếu sản xuất 1.000 việc/giây và xử lý được 800, queue vô hạn tăng 200 mỗi giây. Backpressure trì hoãn, loại hoặc đổi chiến lược tạo việc theo hợp đồng. Ghi giới hạn, deadline, thứ tự và ca producer xử lý khi gửi bị từ chối.

[Erlang Processes](https://www.erlang.org/doc/system/ref_man_processes.html) · [Go Pipelines](https://go.dev/blog/pipelines)

### A10.02.03 — Amdahl, locality, vectorization và GPU

Định luật Amdahl xem giới hạn tăng tốc theo phần tuần tự nếu khối lượng cố định. Với 10% tuần tự, trần lý tưởng là 10 lần dù nhiều worker. Locality và vectorization có thể cải thiện tốc độ bên trong mỗi worker. GPU phù hợp công việc song song đủ lớn để bù truyền và đồng bộ. Đo từng pha, thay kích thước và dữ liệu để xác định điểm bão hòa.

[MIT 6.172](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [NVIDIA CUDA](https://docs.nvidia.com/cuda/cuda-programming-guide/)

## Ví dụ có lời giải

Mỗi giây producer gửi 1.000 việc, worker xử lý 800. Với hàng đợi trống chứa tối đa 600 việc, sau khoảng ba giây ở tốc độ đều, hàng đợi đầy. Tăng sức chứa lên 1.200 chỉ dời mốc tới khoảng sáu giây. Muốn chịu tải lâu dài phải thay đổi tốc độ nhận hoặc xử lý, hoặc xác định việc nào có thể từ chối.

## Bài thực hành và tiêu chí kiểm chứng

Dựng lịch race, sửa bằng một primitive rồi đo khi tranh chấp tăng. Giới hạn queue và hủy request có hai subtask. Xác nhận công việc nào có thể còn tác động sau khi cha dừng.

**Đọc cùng chương này.** [A04](#a04) · [A06](#a06) · [A07](#a07)

<a id="phan-b"></a>

# Phần B — Xây dựng phần mềm ứng dụng

Từ yêu cầu và mô hình miền đến ứng dụng Backend, Web, Mobile, desktop và cơ sở dữ liệu.

**Nguồn định hướng.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [ACM CS2023](https://csed.acm.org/knowledge-areas/)

<a id="b01"></a>

# B01 — Quy trình kỹ thuật phần mềm và cộng tác

**Nguồn cấp chương.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Pro Git — tác giả](https://git-scm.com/book/en/v2)

## Bài toán mở đầu

Người quản lý yêu cầu hệ thống duyệt nghỉ “nhanh và linh hoạt”. Hai đội hiểu khác nhau, thay đổi được gộp vào một pull request lớn khiến người duyệt khó nhận ra điểm bất đồng. Ta chuyển yêu cầu thành tình huống có tiêu chí, sau đó tổ chức lịch sử để ý định thay đổi có thể truy lại.

## Từ cách cũ đến cách hiện đại

Bản sao tệp và bàn giao cuối kỳ giúp làm nhanh một lần nhưng mất nguồn gốc và phản hồi. Version control tách lịch sử, review và tích hợp. Nhu cầu và evidence được nối từ đặc tả tới thao tác và kết quả.

## B01.01 — Từ nhu cầu đến đặc tả

**Nguồn cấp mục.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

Discovery xác định ai cần hành vi và tình huống nào chứng minh giá trị.

### B01.01.01 — Discovery, stakeholder và yêu cầu chức năng

Nói chuyện với người yêu cầu, người duyệt và hỗ trợ. Tìm trở ngại thật: người duyệt nghỉ thì yêu cầu mắc cứng. Viết chức năng theo input, quyền, trạng thái và nhánh lỗi. Ví dụ người được ủy quyền xử lý yêu cầu tạo sau ngày bắt đầu trong phạm vi phòng ban. Ghi điều còn chưa biết và kiểm prototype thay vì giải bằng phiếu yêu cầu mơ hồ.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### B01.01.02 — Quality attributes, acceptance criteria và traceability

Quality attributes cung cấp tiêu chí về latency, độ tin cậy hoặc thay đổi. Đặt tình huống có kích thích, môi trường và response, chẳng hạn 95% thao tác đọc dưới 300 ms ở 100 người dùng với dữ liệu mẫu. Giữ mã yêu cầu nối test, log và phạm vi phát hành. Khi số liệu ngoài mục tiêu, biết ai duyệt và tác động tới quyết định.

[IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### B01.01.03 — Agile, feedback loop và quản trị thay đổi

Agile rút ngắn vòng dự đoán, thử, kiểm và chỉnh. Một increment nhỏ cho phép người dùng thử ủy quyền một phòng trước khi thêm cấu hình cả công ty. Ghi giả định, kết quả và thay đổi backlog. Nếu chính sách phê duyệt thay đổi, giữ trace từ yêu cầu được duyệt và xem dữ liệu cũ chịu quy tắc nào.

[Scrum Guide](https://scrumguides.org/scrum-guide.html) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## B01.02 — Git, review và hồ sơ dự án

**Nguồn cấp mục.** [Pro Git](https://git-scm.com/book/en/v2)

Lịch sử tốt giữ được lý do và giúp sửa hoặc khôi phục một thay đổi.

### B01.02.01 — Object, commit graph, branch, merge và rebase

Git giữ các object và commit tham chiếu snapshot cùng parent. Branch là tham chiếu có thể tiến. Merge có thể fast-forward hoặc tạo commit nối nhánh tùy lịch sử và lựa chọn. Rebase thường phát lại thay đổi lên base mới, tạo commit ID mới. Vẽ DAG để dự đoán tác động tới người khác đang dựa trên các commit cũ.

[Pro Git](https://git-scm.com/book/en/v2)

### B01.02.02 — Commit nhỏ, code review và quản lý xung đột

Commit nhỏ gom thay đổi cùng ý định và có thể review độc lập. Review chú ý hợp đồng, test và tác động triển khai. Conflict chỉ ra Git không ghép tự động; conflict ngữ nghĩa vẫn có thể xảy ra khi Git ghép sạch. Khi một nhánh đổi enum còn nhánh kia thêm chính sách, đọc mục tiêu của cả hai và chạy test hành vi sau khi ghép.

[Pro Git](https://git-scm.com/book/en/v2)

### B01.02.03 — README, ADR, RFC và runbook

README giúp tái tạo bối cảnh nhanh. RFC ghi một đề xuất cần phản hồi. ADR ghi quyết định đã chọn, lựa chọn, lý do và điều kiện xét lại. Runbook ghi cách trực vận hành nhận diện và xử lý lỗi. Khi sửa quyết định, liên kết bản thay thế và thay đổi hướng dẫn ở nơi sử dụng.

[ADR — Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## Từ yêu cầu ủy quyền đến một ca nghiệm thu

Lan ủy quyền cho Minh duyệt đơn của tổ Bắc trong khoảng [09:00, 17:00). Hai người duyệt dùng chung giao diện. Để hai đội hiểu cùng một quy tắc, ghi ba kết quả quan sát được: lúc 09:00 Minh duyệt được đơn của tổ Bắc, cùng lúc đó đơn của tổ Nam bị từ chối, và đúng 17:00 quyền hết hiệu lực. Trong cả ba ca, hệ thống lưu danh tính người thực hiện. Khi chủ sản phẩm muốn đổi giờ kết thúc, ba ví dụ cho biết cần sửa hợp đồng nào và giữ nguyên điều kiện nào.

## Bài thực hành và tiêu chí kiểm chứng

Viết ba acceptance criteria cho ủy quyền, thêm một tiêu chí latency có tải và vẽ merge/rebase của DAG nhỏ. Làm một conflict giả lập rồi chứng minh hai ý định còn đúng.

**Đọc cùng chương này.** [A06](#a06)

<a id="b02"></a>

# B02 — Thiết kế mã, mô hình miền và bảo trì

**Nguồn cấp chương.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/)

## Bài toán mở đầu

Một cửa hàng cho phép hủy đơn. Hàm `cancel_order` hiện đổi trạng thái, gửi email, gọi kho và hoàn tiền trong cùng một luồng. Thay quy tắc hoàn tiền làm hỏng email. Khi kho chưa trả lời trước thời hạn, trạng thái hủy đơn ở Sales và trạng thái giải phóng hàng ở kho có thể khác nhau. Chương này lần từ đường thực thi đó đến thiết kế đủ giữ hành vi khi từng phần thay đổi.

## Từ cách cũ đến cách hiện đại

Cách đầu tiên thường dồn nhánh nghiệp vụ vào một hàm để đưa tính năng vào chạy nhanh. Khi có thêm điều kiện, các trách nhiệm có nhịp thay đổi khác nhau buộc sửa cùng tệp và test qua nhiều hệ thống. Bước cải thiện là tách phần quyết định với phần gọi ra ngoài, đặt tên các khái niệm theo nghiệp vụ và định nghĩa đầu vào ra rõ ràng. Khi quy mô tổ chức tăng, ta có thể đặt ranh giới cho chính từ ngữ và ý nghĩa, rồi chọn cách deploy theo nhu cầu.

## B02.01 — Modularity và thay đổi an toàn

**Nguồn cấp mục.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Martin Fowler — Refactoring Catalog](https://refactoring.com/catalog/)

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

**Nguồn cấp mục.** [Eric Evans — DDD Reference](https://www.domainlanguage.com/ddd/reference/) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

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

**Đọc cùng chương này.** [A06](#a06) · [B01](#b01)

<a id="b03"></a>

# B03 — Kiểm thử, phân tích và xác minh

**Nguồn cấp chương.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## Bài toán mở đầu

Hai người cùng xác nhận một chỗ có thể làm hệ thống cấp vượt hạn. Các phép thử đơn vị đều đạt, nhưng phép thử toàn luồng lúc đạt lúc lỗi dù mã nguồn giữ nguyên. Chương này đặt phép kiểm ở đúng lớp và đưa lỗi có trạng thái về mô hình có thể lặp.

## Từ cách cũ đến cách hiện đại

Test tay theo checklist phù hợp để khám phá và quan sát. Tự động hóa kiểm hành vi lặp. Khi trạng thái tăng, property, contract và model checking làm rõ phạm vi mà ví dụ đơn lẻ không đi hết.

## B03.01 — Test theo mức và theo rủi ro

**Nguồn cấp mục.** [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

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

**Nguồn cấp mục.** [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) · [TLA+ — Leslie Lamport](https://lamport.azurewebsites.net/tla/tla.html)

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

**Đọc cùng chương này.** [A06](#a06) · [A08](#a08) · [B01](#b01)

<a id="b04"></a>

# B04 — Backend, API và tích hợp

**Nguồn cấp chương.** [OpenAPI](https://spec.openapis.org/oas/latest.html) · [IETF HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)

## Bài toán mở đầu

Ba client dùng chung dịch vụ đặt lịch. Ứng dụng di động cần tải trang đầu qua mạng chậm, ứng dụng quản trị cần theo dõi trạng thái, còn đối tác nhận webhook. Khi phòng vừa được đặt, một client thấy dữ liệu cũ và client khác nhận sự kiện hai lần. Backend phải nói rõ lệnh nào được chấp nhận, trạng thái nào có thẩm quyền và hợp đồng nào còn dùng được sau lần phát hành kế tiếp.

## Từ cách cũ đến cách hiện đại

CGI và handler độc lập khiến định tuyến, kiểm tra dữ liệu và xử lý lỗi bị lặp. Framework gom các bước dùng chung thành middleware và tổ chức dependency, nhưng một endpoint vẫn có thể thay đổi hành vi ngoài dự kiến. Đặc tả API làm hành vi có thể kiểm thử. Khi đối tác hoạt động độc lập và không thể đợi cùng một request, hợp đồng sự kiện thêm cách truyền trạng thái theo thời gian.

## B04.01 — HTTP service và đồng bộ ứng dụng

**Nguồn cấp mục.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [OpenAPI](https://spec.openapis.org/oas/latest.html)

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

**Nguồn cấp mục.** [AsyncAPI](https://www.asyncapi.com/docs/reference/specification/latest) · [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)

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

**Đọc cùng chương này.** [A05](#a05) · [A06](#a06) · [B02](#b02)

<a id="b05"></a>

# B05 — Frontend web, trình duyệt và trải nghiệm

**Nguồn cấp chương.** [WHATWG HTML](https://html.spec.whatwg.org/) · [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)

## Bài toán mở đầu

Bạn xây trang danh sách đơn hàng. Người dùng lọc theo trạng thái, mở xem nhanh và xử lý một đơn. Khi tải lại trang, người dùng muốn giữ nguyên bộ lọc. Người dùng bàn phím phải vào và trở lại đúng vị trí. Trên điện thoại rẻ, nút lọc phản hồi chậm. Chương này tìm từng nguyên nhân theo mô hình của trình duyệt, kiến trúc state và phân phối ứng dụng.

## Từ cách cũ đến cách hiện đại

HTML gửi tài liệu đã đọc được ngay, nhưng mỗi thay đổi từng cần tải lại trang. JavaScript và DOM cho phép cập nhật cục bộ. Khi các phần phụ thuộc nhau tăng, component và state model giúp thay đổi có cấu trúc. SPA đưa phần lớn công việc sang client. SSR và các cách dựng trước giải một phần chi phí hiển thị và phân phối ở những trang phù hợp, đồng thời yêu cầu hiểu dữ liệu, cache và hydration.

## B05.01 — Nền web và mô hình trình duyệt

**Nguồn cấp mục.** [WHATWG HTML](https://html.spec.whatwg.org/) · [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/)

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

**Nguồn cấp mục.** [React Learn](https://react.dev/learn) · [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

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

**Đọc cùng chương này.** [A05](#a05) · [A06](#a06) · [B04](#b04)

<a id="b06"></a>

# B06 — Mobile native, đa nền tảng và phát hành

**Nguồn cấp chương.** [Android App Architecture](https://developer.android.com/topic/architecture) · [Apple SwiftUI](https://developer.apple.com/documentation/swiftui)

## Bài toán mở đầu

Người dùng sửa hồ sơ trong thang máy và xoay máy khi request còn chạy. Android cũng có thể dừng process khi app ở nền. Phiên bản iOS cần hiển thị cùng hợp đồng nghiệp vụ. Bài học bắt đầu từ một câu hỏi cụ thể: bản nhập dở được lưu ở đâu, ai giữ yêu cầu đang chạy và màn hình nào nhận kết quả sau khi xoay máy?

## Từ cách cũ đến cách hiện đại

Ứng dụng native truyền thống thường trộn view, callback và trạng thái. Khi màn hình được tạo lại, instance giữ callback cũ có thể dẫn đến lỗi. UI declarative mô tả view từ state, thuận lợi nếu phân biệt state ngắn hạn với dữ liệu lưu lâu. Công cụ đa nền tảng chia sẻ UI hoặc logic để giảm lặp, vẫn phải tích hợp vòng đời, tài nguyên và quy trình phân phối của từng hệ điều hành.

## B06.01 — Native Android và iOS

**Nguồn cấp mục.** [Android App Architecture](https://developer.android.com/topic/architecture) · [Apple UIKit](https://developer.apple.com/documentation/uikit)

Trace riêng vòng đời object UI, tác vụ và dữ liệu. Chọn nơi đặt state theo thời gian nó cần tồn tại.

### B06.01.01 — Android Activity, Fragment, ViewModel và Compose

Activity có thể bị hủy và tạo lại khi thay đổi cấu hình. Với Fragment, đời sống view và đời sống Fragment là hai phạm vi khác nhau. ViewModel phù hợp cho state gắn màn qua recreation và công việc theo scope của nó, nhưng không tự tồn tại qua process death. Dữ liệu quan trọng cần được phục hồi qua lưu trữ, còn SavedStateHandle phù hợp cho state cần khôi phục có kích thước hợp lý. Trong Compose, `remember` phụ thuộc composition, `rememberSaveable` dựa trên cơ chế khôi phục state hỗ trợ. Hãy ghi điểm tạo request, cancellation và nơi kết quả được quan sát. UI mới đọc state phù hợp thay vì tác vụ cập nhật một View instance cũ.

[Android Activity Lifecycle](https://developer.android.com/guide/components/activities/activity-lifecycle) · [Android Compose State](https://developer.android.com/develop/ui/compose/state)

### B06.01.02 — UIKit, SwiftUI, data flow và Swift Concurrency

UIKit quản lý các đối tượng view và view controller theo lifecycle. SwiftUI xây giao diện từ state và định danh, rồi đối chiếu để cập nhật. Giá trị mô tả View có thể được tạo lại, còn state liên quan tới identity của phần cây. Khi danh sách dùng định danh không ổn định, state có thể chuyển vị trí hoặc reset. Swift Concurrency có task và cancellation hợp tác. Task gắn với view có thể nhận tín hiệu hủy khi view bỏ, nhưng tác vụ chạy bên dưới cũng cần quan sát hủy và giữ quy tắc cập nhật UI trên phạm vi thích hợp.

[Apple SwiftUI](https://developer.apple.com/documentation/swiftui) · [Swift Concurrency](https://docs.swift.org/swift-book/documentation/the-swift-programming-language/concurrency/)

### B06.01.03 — Permission, deep link, push và background work

Xin quyền khi tác vụ cần, cho phép người dùng từ chối và hiển thị đường thay thế. Deep link cần route hợp lệ, kiểm tra tham số và xác thực quyền trước khi hiển thị dữ liệu. Push mang tín hiệu hoặc dữ liệu đã được cho phép, không nên mặc định là bản ghi cuối hay luôn được giao. Background work có giới hạn năng lượng và lịch của hệ điều hành. Thiết kế nhận đề nghị tác vụ, xem trạng thái có thể trễ, chạy lại được và có đường làm mới khi app quay về foreground.

[Android Background Tasks](https://developer.android.com/develop/background-work/background-tasks) · [Apple Background Tasks](https://developer.apple.com/documentation/backgroundtasks)

## B06.02 — Đa nền tảng, dữ liệu và release

**Nguồn cấp mục.** [React Native Architecture](https://reactnative.dev/architecture/landing-page) · [Flutter Architectural Overview](https://docs.flutter.dev/resources/architectural-overview)

Từ một luồng dữ liệu, đánh giá phần có thể chia sẻ và những contract thuộc riêng Android, iOS hoặc hệ điều phối build.

### B06.02.01 — React Native Bridge, JSI, Fabric, TurboModules và Expo

React Native đời cũ giao tiếp JS–native qua bridge với mô hình lời gọi và dữ liệu truyền qua ranh giới. JSI cung cấp giao diện tích hợp runtime JS với native. Fabric là kiến trúc rendering, TurboModules chuyển cách cung cấp native modules. Khi trace gọi chức năng camera, phân biệt lời gọi module với vòng render mới. Expo bổ sung công cụ, SDK và lựa chọn build. Một development build có thể chứa native code riêng, khác tập module cố định có sẵn trong Expo Go. Kiểm tra nền tảng, native dependencies và quy tắc rebuild trước khi quy lỗi cho JS.

[React Native Architecture](https://reactnative.dev/architecture/landing-page) · [Expo Development Builds](https://docs.expo.dev/develop/development-builds/introduction/)

### B06.02.02 — Flutter, platform channels và Kotlin Multiplatform

Flutter đưa lớp UI dùng chung qua bộ framework và engine, trao đổi API nền qua cơ chế như platform channel. Kotlin Multiplatform cho chia sẻ logic, network và data layer, đồng thời giữ hoặc chia sẻ UI theo lựa chọn. Đánh giá dựa trên module cụ thể. Nếu cần tích hợp scanner native tại kho, đo thời gian truyền dữ liệu, cách hủy tác vụ và công cụ debug ở hai platform. Mức dùng chung nhiều làm giảm một nhóm công việc, nhưng yêu cầu đội hiểu bridge hoặc interface và tự đảm bảo trải nghiệm hai nền.

[Flutter Architectural Overview](https://docs.flutter.dev/resources/architectural-overview) · [Kotlin Multiplatform](https://kotlinlang.org/docs/multiplatform.html)

### B06.02.03 — Offline sync, secure storage, signing và staged rollout

Offline-first thường có cache hoặc kho cục bộ và nhật ký thao tác chờ đồng bộ. Mỗi thay đổi có ID và version phù hợp để xử lý gửi lại, server có chính sách xung đột. Dùng secure storage phù hợp cho token, cùng chính sách đăng xuất và khôi phục. Ký build và staged rollout bảo vệ đường phân phối và giới hạn đối tượng nhận bản mới theo platform. Khôi phục hoặc dừng rollout cần xem client cũ vẫn gọi được API hay không. Không giả định có thể hạ cấp mọi máy ngay khi có sự cố.

[Android Offline-first](https://developer.android.com/topic/architecture/data-layer/offline-first) · [Android App Signing](https://developer.android.com/studio/publish/app-signing)

## Ai nhận kết quả sau khi xoay máy?

Activity A mở màn hình hồ sơ và đăng ký quan sát trạng thái. Trong ví dụ này, ViewModel sở hữu request. Khi xoay máy, A bị hủy, B được tạo và đăng ký quan sát cùng ViewModel. Kết quả đi vào state, rồi B hiển thị khi lifecycle cho phép. Nếu viết callback giữ thẳng View của A thì callback vẫn nhắm tới A. Nếu hệ điều hành kết thúc cả process, ViewModel mất theo. Trường hợp đó cần nguồn dữ liệu bền hoặc thông tin đủ tải lại hồ sơ.

**Hình B06-1. Đường đi của kết quả khi xoay màn hình.** ViewModel giữ yêu cầu trong lần tạo lại Activity do thay đổi cấu hình. Activity B quan sát trạng thái do ViewModel công bố.

```mermaid
sequenceDiagram
    participant A as Activity A
    participant VM as ViewModel
    participant R as Repository
    participant B as Activity B
    A->>VM: Yêu cầu tải hồ sơ
    VM->>R: Bắt đầu đọc
    Note over A,B: A bị hủy khi xoay máy, B được tạo
    B->>VM: Quan sát trạng thái
    R-->>VM: Trả hồ sơ
    VM-->>B: Công bố trạng thái có dữ liệu
```

## Bài thực hành và tiêu chí kiểm chứng

Dựng luồng sửa hồ sơ local-first. Thu lifecycle log khi xoay màn và khi process bị tạo lại. Gửi một thay đổi offline, đăng nhập lại rồi kết nối. Trạng thái kỳ vọng là draft được khôi phục theo chính sách, một update được áp và conflict có thông báo. Ghi scheme ký và điều kiện dừng rollout trong bản thiết kế.

**Đọc cùng chương này.** [A04](#a04) · [A06](#a06) · [B04](#b04)

<a id="b07"></a>

# B07 — HCI, desktop, CLI và công cụ cho lập trình viên

**Nguồn cấp chương.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [POSIX Shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)

## Bài toán mở đầu

Một nhóm vận hành duyệt nhiều yêu cầu. Người mới dùng desktop, người trực muốn CLI tự động và người viết plugin cần diagnostic trong IDE. Chương này cho thấy cách chia một quy trình thành các thao tác nghiệp vụ dùng chung cho nhiều giao diện.

## Từ cách cũ đến cách hiện đại

Batch tự động được nhưng không cho phản hồi trực tiếp. Desktop tăng tương tác; CLI, plugin và protocol giữ khả năng ghép công cụ. Thiết kế giao diện theo công việc để tránh đưa cơ chế nội bộ vào thao tác.

## B07.01 — Tương tác người–máy và giao diện desktop

**Nguồn cấp mục.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [Qt Model/View](https://doc.qt.io/qt-6/model-view-programming.html)

Quan sát luồng người dùng trước khi chọn control hay kiến trúc desktop.

### B07.01.01 — Task analysis, prototype, usability và trợ năng

Task analysis ghi người dùng muốn đạt gì và nơi đang dừng. Prototype đưa một cách làm vào thử sớm. Đo thời gian hoàn thành, lỗi người dùng và khả năng giải thích kết quả. Thử bàn phím, focus, phóng to và công cụ hỗ trợ. Đừng lấy thời gian thao tác của người đã biết hệ thống làm tiêu chí duy nhất.

[ACM CS2023](https://csed.acm.org/knowledge-areas/) · [W3C WAI](https://www.w3.org/WAI/)

### B07.01.02 — Native desktop, model/view, Electron và cập nhật ứng dụng

Native desktop thường gần control và event loop của nền tảng. Model/view tách dữ liệu khỏi cách hiển thị, cần chọn nơi giữ selection và thông báo thay đổi. Electron tách phạm vi main và renderer, với quyền và IPC phải kiểm soát. So footprint, khả năng trợ năng, ký và update theo nơi phân phối. Khi phát hành, giữ khả năng xử lý cấu hình cũ và recovery nếu tải cập nhật hỏng.

[Qt Model/View](https://doc.qt.io/qt-6/model-view-programming.html) · [Electron Process Model](https://www.electronjs.org/docs/latest/tutorial/process-model)

## B07.02 — Shell, automation và IDE tooling

**Nguồn cấp mục.** [POSIX Shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html) · [Microsoft Language Server Protocol](https://microsoft.github.io/language-server-protocol/)

CLI và extension cần hợp đồng mà công cụ khác hiểu và lỗi có thể chẩn đoán.

### B07.02.01 — CLI, pipe, stdin/stdout, mã thoát và cấu hình

CLI nhận option, arg, stdin và config theo thứ tự ưu tiên đã công bố. Gửi dữ liệu máy đọc ra stdout và chẩn đoán ra stderr. Exit code phân biệt thành công, lỗi sử dụng và lỗi thực thi theo contract. Pipe có thể đóng sớm; xử lý cancellation và không in thêm progress vào output có cấu trúc. Thử lệnh ở terminal lẫn pipeline.

[POSIX Shell](https://pubs.opengroup.org/onlinepubs/9799919799/utilities/V3_chap02.html)

### B07.02.02 — IDE extension, LSP, DAP và debugging

IDE extension là lớp tích hợp editor. LSP định nghĩa thông điệp cho khả năng ngôn ngữ như diagnostics và go-to-definition. DAP mô tả giao tiếp debugger. Tách parser hoặc debugger process khỏi editor giúp dùng lại ở nhiều UI, đồng thời cần quy tắc đồng bộ thay đổi, version tài liệu và báo lỗi nếu server khởi động chậm.

[Microsoft LSP](https://microsoft.github.io/language-server-protocol/) · [Microsoft DAP](https://microsoft.github.io/debug-adapter-protocol/)

## Một thao tác, hai cách báo kết quả

Lệnh duyệt đơn R12 thành công trả một dòng JSON trên stdout và mã thoát 0. Với đơn đã đóng, nó trả mã thoát theo hợp đồng và ghi lý do lên stderr. Pipeline downstream nhờ đó có thể đọc JSON mà không lẫn thông báo chẩn đoán. Trên desktop, cùng kết quả nghiệp vụ được thể hiện bằng thông báo có thể đọc qua screen reader, giữ người dùng ở đúng đơn. Hai giao diện dùng chung phép kiểm trạng thái trong tầng nghiệp vụ.

## Bài thực hành và tiêu chí kiểm chứng

Chọn một workflow và làm desktop mock cùng CLI spec. Đo thao tác trên bàn phím và kiểm stdout/stderr bằng công cụ nhận. Vẽ luồng editor–language server khi hai sửa đổi đến liên tiếp.

**Đọc cùng chương này.** [A06](#a06) · [B01](#b01)

<a id="b08"></a>

# B08 — Cơ sở dữ liệu quan hệ và SQL

**Nguồn cấp chương.** [PostgreSQL Documentation](https://www.postgresql.org/docs/current/)

> Sau chương này, bạn có thể thiết kế lược đồ giữ được bất biến nghiệp vụ, truy vết một số liệu bị nhân bản, giải thích lựa chọn của bộ lập kế hoạch truy vấn và dự đoán kết quả khi có hai giao dịch cùng chạy.

## Bài toán mở đầu

Cửa hàng muốn báo cáo số tiền đã thu theo đơn, kể cả đơn chưa thanh toán. Đơn O1 có hai dòng hàng và hai khoản thu là 60 và 40. Đơn O2 có một dòng hàng và chưa có khoản thu. Báo cáo phải có hai dòng, với số đã thu lần lượt là 100 và 0. Một truy vấn nối thẳng cả ba bảng có thể trả O1 bằng 200. Một điều kiện lọc sai vị trí có thể làm O2 biến mất. Một tình huống khác xảy ra khi hai nhân viên cùng xin rời ca. Mỗi người kiểm tra thấy ca còn người khác trực, rồi cả hai đều bỏ ca. Lược đồ, truy vấn và lịch thực thi giải ba vấn đề khác nhau.

## Từ tệp lên dữ liệu có ràng buộc

Khi chỉ một người ghi dữ liệu, mỗi đơn có thể là một hàng trong bảng tính. Tên khách, địa chỉ và mặt hàng được lặp ở mọi dòng. Đến lúc sửa địa chỉ, một số hàng được cập nhật và một số hàng giữ giá trị cũ. Khi hai tác vụ ghi đồng thời, cách ghi đè cả tệp còn có thể đánh mất thay đổi. Cơ sở dữ liệu quan hệ tách các sự kiện và thực thể, mô tả mối quan hệ bằng khóa, dùng ràng buộc để từ chối trạng thái bất hợp lệ và dùng giao dịch để quản lý phần nhìn thấy cũng như các cập nhật chạy đồng thời. Đổi lại, thiết kế quan hệ phải xác định rõ dữ liệu nào cần giữ lịch sử, tiến trình thay đổi lược đồ và chi phí truy vấn.

## B08.01 — Mô hình quan hệ và truy vấn

**Nguồn cấp mục.** [PostgreSQL SQL Language](https://www.postgresql.org/docs/current/sql.html)

### B08.01.01 — ERD, khóa, constraint, normalization và dữ liệu thời gian

Hãy xác định *grain*, tức thứ một hàng đại diện, trước khi vẽ ERD. Một hàng `orders` đại diện một đơn. Một hàng `order_line` đại diện một dòng có số thứ tự trong đơn. Một hàng `payments` đại diện một khoản thanh toán. Từng bảng cần một định danh. Nếu `line_no` chỉ duy nhất trong đơn thì khóa tự nhiên của dòng là cặp `(order_id, line_no)`. Có thể thêm khóa thay thế cho API, đồng thời giữ ràng buộc duy nhất trên cặp nghiệp vụ.

Khóa ngoại từ dòng hàng sang đơn ngăn bản ghi mồ côi. `CHECK (quantity > 0)` từ chối lượng không dương; nếu số lượng bắt buộc, cần thêm `NOT NULL` vì điều kiện `CHECK` không loại giá trị chưa xác định theo logic ba trị. Chuẩn hóa giúp một sự kiện chỉ có một nơi thay đổi. Chẳng hạn, tên hiện tại thuộc hồ sơ khách, trong khi địa chỉ giao lúc cam kết là một snapshot của đơn và có lý do nghiệp vụ để tồn tại riêng.

Với quy tắc có hiệu lực, dùng khoảng `[from, to)` để hai phiên bản liền nhau có thể cùng dùng một mốc biên. Phân biệt lúc dữ kiện có hiệu lực với lúc hệ thống ghi nhận. Khi sửa hồi tố, có thể phải lưu cả hai trục nếu báo cáo cần trả lời “hệ thống đã biết gì hôm đó?”. [PostgreSQL — Constraints](https://www.postgresql.org/docs/19/ddl-constraints.html) · [PostgreSQL — Range Types](https://www.postgresql.org/docs/19/rangetypes.html)

### B08.01.02 — JOIN, NULL, GROUP BY, window và CTE

Truy vấn nối cả dòng hàng lẫn khoản thu qua khóa đơn tạo bốn cặp cho O1. Mỗi khoản thu xuất hiện hai lần. Nếu lọc `WHERE p.status = 'captured'` sau một `LEFT JOIN`, hàng O2 nhận `NULL` ở phía thanh toán và bị loại vì điều kiện không trả `TRUE`. Giải pháp là tổng hợp theo đúng grain trước khi nối.

```sql
WITH captured AS (
    SELECT order_id, sum(amount_minor) AS paid_minor
    FROM payments
    WHERE status = 'captured'
    GROUP BY order_id
)
SELECT o.id, COALESCE(c.paid_minor, 0) AS paid_minor
FROM orders AS o
LEFT JOIN captured AS c ON c.order_id = o.id
ORDER BY o.id;
```

Báo cáo giả định một loại tiền trong phạm vi mỗi đơn. Khi tiền tệ khác nhau, đừng cộng các đơn vị nhỏ vào cùng một tổng. `GROUP BY` thu gọn nhiều hàng thành một hàng theo khóa nhóm. Window function tính giá trị trên tập hàng liên quan nhưng giữ số hàng đầu vào. Dùng `row_number() OVER (PARTITION BY order_id ORDER BY observed_at DESC, id DESC)` nếu cần chọn một bản ghi mới nhất với tie-breaker xác định. CTE đặt tên một bước suy luận. Hiệu năng còn phụ thuộc quy tắc lập kế hoạch và việc bộ máy có thể hợp nhất CTE vào truy vấn chính. [PostgreSQL — Queries](https://www.postgresql.org/docs/19/queries.html) · [PostgreSQL — Window Functions](https://www.postgresql.org/docs/19/tutorial-window.html)

### B08.01.03 — Index, selectivity, query plan và thống kê

Giả sử nhân viên thường truy vấn các đơn mới của một khách. Index B-tree theo `(customer_id, created_at)` hỗ trợ tìm các mục trong miền có cùng khách rồi theo trật tự thời gian. Nếu miền trả về phần lớn bảng, bộ máy có thể chọn quét tuần tự do đọc nhiều hàng qua index và heap tốn hơn. Vì vậy hãy kiểm tra phân bố dữ liệu và nhu cầu sort trước khi thêm index. Mỗi index còn tăng chi phí ghi và dung lượng.

`EXPLAIN` cho thấy kế hoạch ước lượng. `EXPLAIN (ANALYZE, BUFFERS)` chạy câu lệnh để lấy số đo, vì vậy ví dụ thực hành chỉ dùng trên câu `SELECT` và dữ liệu lab. So estimated rows với actual rows ở nút bắt đầu lệch, đọc số vòng lặp và buffer rồi kiểm tra thống kê cũ, phân bố lệch hoặc các cột tương quan. Hai lần chạy có thể chênh nhau do cache. Kết luận cần ghi dữ liệu, index, điều kiện lọc và cách đo. [PostgreSQL — Indexes](https://www.postgresql.org/docs/19/indexes.html) · [PostgreSQL — Using EXPLAIN](https://www.postgresql.org/docs/19/using-explain.html)

## B08.02 — Transaction, vận hành và migration

**Nguồn cấp mục.** [PostgreSQL Concurrency Control](https://www.postgresql.org/docs/current/mvcc.html) · [PostgreSQL Backup and Restore](https://www.postgresql.org/docs/current/backup.html)

### B08.02.01 — ACID, isolation, MVCC, lock và deadlock

Atomicity giúp một nhóm cập nhật cùng được công nhận hoặc cùng bị bỏ. Consistency là việc kết hợp ràng buộc và logic ứng dụng để duy trì bất biến. Isolation quy định giao dịch cùng chạy nhìn thấy và ảnh hưởng nhau ra sao. Durability phụ thuộc cam kết lưu bền của hệ thống và cấu hình đã chọn.

Giả sử ca S có Ana và Bình trực. Giao dịch T1 đọc thấy Bình còn trực và tắt cờ của Ana. T2 đọc thấy Ana còn trực và tắt cờ của Bình. Hai giao dịch sửa hai hàng khác nhau nên ở PostgreSQL `REPEATABLE READ` của tình huống này, cả hai có thể commit. Đây là write skew. MVCC cho mỗi giao dịch thấy một snapshot thích hợp, trong khi bất biến “mỗi ca còn một người” trải qua nhiều hàng. Dùng `SERIALIZABLE` cho tất cả thao tác tham gia bất biến và xử lý lỗi serialization bằng cách thử lại **toàn bộ giao dịch**. Một thiết kế khác là khóa hàng cha của ca bằng cùng một quy ước, kiểm tra lại dưới khóa và cập nhật. Khóa nhiều tài nguyên theo thứ tự nhất quán giúp giảm deadlock. Dự liệu lỗi abort và giữ side effect ngoài DB khỏi bị thực hiện trùng khi retry. [PostgreSQL — Transaction Isolation](https://www.postgresql.org/docs/19/transaction-iso.html) · [PostgreSQL — Explicit Locking](https://www.postgresql.org/docs/19/explicit-locking.html)

### B08.02.02 — WAL, replica, failover và point-in-time recovery

Write-ahead log (WAL) ghi thông tin cần thiết để phục hồi thay đổi trước khi các trang dữ liệu tương ứng cần được ghi bền. Replica dùng luồng WAL để theo kịp primary, với độ trễ phụ thuộc cấu hình và tải. Một lệnh xóa hợp lệ có thể được phát lại trên replica, nên vẫn cần bản sao lưu và quy trình khôi phục độc lập. Khi primary mất, failover chọn nơi tiếp tục ghi. Nếu hệ cũ quay lại và vẫn nhận ghi, hai nhánh có thể phân kỳ, nên cần ngăn primary cũ tiếp tục ghi trước khi chuyển quyền.

Để phục hồi đến một thời điểm, cần base backup phù hợp và chuỗi WAL liên tục đến mốc đích. Chạy restore cô lập, dừng trước transaction sai hoặc tại mốc kiểm chứng phù hợp, kiểm tra bản ghi và các invariant rồi mới quyết định lấy lại dữ liệu. RPO mô tả lượng dữ liệu có thể mất và RTO mô tả thời gian khôi phục chấp nhận được. Diễn tập cần đo hai giá trị này trước khi khẳng định hệ thống đáp ứng. [PostgreSQL — Continuous Archiving and PITR](https://www.postgresql.org/docs/19/continuous-archiving.html) · [PostgreSQL — High Availability](https://www.postgresql.org/docs/19/high-availability.html)

### B08.02.03 — ORM, N+1, migration tương thích và backfill

Nếu ORM lấy N đơn bằng một query rồi lazy-load từng danh sách dòng khi render, số query có thể tăng thành N+1. Có thể cải thiện bằng truy vấn projection, batch fetch hoặc lấy quan hệ cùng query. Khi phân trang đơn, join fetch quan hệ một-nhiều cần chú ý số hàng bị nhân và cách ORM áp giới hạn. Đo bằng số truy vấn, số hàng và dữ liệu trả ra, rồi chọn theo màn hình.

Đổi cột khi hai phiên bản ứng dụng cùng chạy đòi hỏi đường chuyển tương thích. Khi chuyển từ một cột địa chỉ cũ sang mô hình mới, đầu tiên mở rộng lược đồ và triển khai một đường ghi quy định rõ nguồn nào có thẩm quyền. Tiếp theo backfill các hàng cũ bằng từng lô có thể chạy lại, đối chiếu và quan sát độ lệch. Sau đó chuyển bộ đọc, theo dõi số lỗi và độ lệch. Thu hẹp lược đồ khi đã qua thời hạn rollback và đã xác nhận bản cũ không còn cần dữ liệu. [Hibernate ORM — Fetching](https://docs.hibernate.org/orm/current/userguide/html_single/) · [PostgreSQL — ALTER TABLE](https://www.postgresql.org/docs/19/sql-altertable.html)

## Kết quả chạy với hai phiên PostgreSQL

Trên PostgreSQL 16.16, bảng thử có hai người đang trực. Cả hai phiên mở giao dịch, cùng đọc số người đang trực là 2, rồi mỗi phiên tắt cờ của một người khác nhau. Ở mức `REPEATABLE READ`, cả hai lần commit thành công và số người còn trực là 0. Lặp lại từ dữ liệu ban đầu ở mức `SERIALIZABLE`, PostgreSQL từ chối lần commit thứ hai trong lịch chạy này vì phụ thuộc đọc–ghi giữa các giao dịch. Truy vấn cuối thấy còn 1 người trực. Khi chạy lại toàn bộ giao dịch bị hủy, lần đọc mới thấy chỉ còn 1 người. Điều kiện `số người đang trực > 1` giờ sai, nên người cuối cùng tiếp tục trực. Khi viết handler, nhận diện lỗi serialization theo mã `40001` vì lỗi có thể xuất hiện cả lúc chạy câu lệnh. [PostgreSQL 16 — Serialization Failure Handling](https://www.postgresql.org/docs/16/mvcc-serialization-failure-handling.html)

Truy vấn báo cáo đầu chương cũng đã chạy trên hệ này. O1 có hai khoản đã thu 60 và 40. O2 chỉ có một khoản 90 đang chờ. Kết quả lần lượt là 100 và 0. Trên bộ dữ liệu nhỏ này, `EXPLAIN (ANALYZE, BUFFERS)` ghi nhận một Merge Left Join trả hai hàng. Bộ dữ liệu khác có thể dẫn đến kế hoạch khác.

## Tính tổng trước và sau khi nối bảng

Hai dòng hàng L1, L2 và hai khoản thu P1 = 60, P2 = 40 cùng thuộc O1. Nối cả hai tập qua mỗi mã đơn sinh bốn cặp (L1,P1), (L1,P2), (L2,P1), (L2,P2). Tổng tiền sau nối là 200. Gom riêng payments thành một dòng O1 = 100 trước khi nối với danh sách đơn giữ đúng grain. Dùng SUM(DISTINCT amount) sẽ gây lỗi khác nếu khách thực sự thanh toán hai lần cùng số tiền.

## Bài thực hành và tiêu chí kiểm chứng

1. Tạo hai đơn O1, O2 như trên, rồi chạy lần lượt truy vấn sai và truy vấn theo grain. Kết quả kỳ vọng của truy vấn đúng là O1 = 100, O2 = 0. Ghi query và kết quả.
2. Trong hai phiên `psql`, dựng lịch T1/T2. Đọc cả ca trước khi hai phiên cập nhật. So trạng thái cuối giữa `REPEATABLE READ` và `SERIALIZABLE`. Ở lượt sau, ghi lỗi SQLSTATE và kết quả retry theo hành vi thực tế.
3. Thêm index cho truy vấn các đơn gần nhất theo khách, thu plan cho khách ít đơn và khách nhiều đơn. Viết một câu giải thích nút có số hàng ước lượng lệch rõ nhất.

**Đọc cùng chương này.** [A04](#a04) · [A07](#a07) · [B02](#b02)

<a id="b09"></a>

# B09 — NoSQL, tìm kiếm và kho dữ liệu chuyên dụng

**Nguồn cấp chương.** [AWS Database Decision Guide](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/databases-on-aws-how-to-choose.html)

## Bài toán mở đầu

Một trang sản phẩm cần đọc nhanh, tìm từ đồng nghĩa và hiển thị lịch sử cảm biến. Cơ sở dữ liệu quan hệ giữ bản ghi giao dịch có thẩm quyền. Chương này xét tải nào đáng dùng kho chuyên dụng và làm sao quản lý bản sao, độ mới và lỗi.

## Từ cách cũ đến cách hiện đại

Tệp hoặc một DB chung giản lược vận hành, nhưng tải tìm kiếm, bộ nhớ đệm và chuỗi thời gian có đặc tính khác. Kho chuyên dụng chọn data model và index theo workload, cùng trách nhiệm đồng bộ, backup và quản trị quyền mới.

## B09.01 — Key-value, document và wide-column

**Nguồn cấp mục.** [Redis Data Types](https://redis.io/docs/latest/develop/data-types/) · [Apache Cassandra Data Modeling](https://cassandra.apache.org/doc/latest/cassandra/developing/data-modeling/)

Bắt đầu từ access pattern, kích thước, tỷ lệ ghi và mô hình consistency.

### B09.01.01 — Key-value cache, TTL, eviction và invalidation

Key-value truy theo khóa, phù hợp cache khi có nguồn gốc rõ. TTL giới hạn tuổi, eviction giải phóng bộ nhớ, invalidation đồng bộ với thay đổi theo mức. Nhiều request đồng thời sau hết hạn có thể stampede. Thử cache miss với hot key và áp cơ chế gộp làm mới hoặc jitter TTL theo thiết kế. Định nghĩa phục vụ dữ liệu cũ khi nguồn lỗi.

[Redis Eviction](https://redis.io/docs/latest/develop/reference/eviction/)

### B09.01.02 — Document, aggregate embedding và truy vấn

Document embed tiện khi dữ liệu thường đọc và sửa như một aggregate vừa giới hạn kích thước. Reference phù hợp khi có vòng đời độc lập hoặc quan hệ nhiều-nhiều. So lượng đọc và write amplification khi đổi dữ liệu chung. Index truy vấn theo field cần chọn từ workload. Một document phân mảnh sau khi tăng kích thước có thể làm read chậm theo hệ đã chọn.

[MongoDB Data Modeling](https://www.mongodb.com/docs/manual/data-modeling/)

### B09.01.03 — Wide-column, partition key, LSM và compaction

Wide-column chọn partition key theo cách đọc. Nếu một tenant tạo phần lớn dữ liệu, một partition có thể nóng. LSM gom ghi rồi compact các cấu trúc làm tăng số byte ghi hoặc ảnh hưởng read. Theo dõi partition size, skew và compaction. Hệ phù hợp cho append theo khóa còn cần chiến lược sang ngày mới và cleanup.

[Apache Cassandra Storage Engine](https://cassandra.apache.org/doc/latest/cassandra/architecture/storage-engine.html)

## B09.02 — Graph, search, time series và vector

**Nguồn cấp mục.** [Neo4j Cypher Manual](https://neo4j.com/docs/cypher-manual/current/) · [Elasticsearch Reference](https://www.elastic.co/docs/reference/elasticsearch)

Mỗi index phục vụ truy vấn và cách chấm điểm riêng. So với baseline đúng trước khi tối ưu.

### B09.02.01 — Graph model và traversal

Graph model lưu node, cạnh và thuộc tính. Truy đường đi nhiều bước nhanh hay chậm phụ thuộc fan-out và filter. Nếu một node có hàng triệu cạnh, truy không giới hạn có thể không phù hợp. Chọn hướng traversal, độ sâu, loại cạnh và quyền theo nhu cầu. So với truy vấn quan hệ của một đồ thị nhỏ để hiểu giá trị thực.

[Neo4j Cypher Manual](https://neo4j.com/docs/cypher-manual/current/)

### B09.02.02 — Inverted index, BM25, analyzer và relevance

Inverted index nối token tới tài liệu. Analyzer quyết định tách từ, chuẩn hóa và biến thể. BM25 xếp theo khớp từ trong điều kiện cụ thể, khác filter facet hoặc business ranking. Dùng truy vấn có tên tiếng Việt, lỗi gõ và từ đồng nghĩa để so. Chấm relevance trên bộ nhãn thay vì chỉ nhìn điểm do engine sinh.

[Elasticsearch Full Text Queries](https://www.elastic.co/docs/reference/query-languages/query-dsl/full-text-queries)

### B09.02.03 — Time series, retention, downsampling và cardinality

Chuỗi thời gian được lập theo thời điểm và nhãn. Retention giới hạn dữ liệu, downsampling giữ kết quả tóm tắt dùng cho kỳ dài. Label ID thiết bị hoặc request có thể tạo số series cao. Tính số tổ hợp và chọn dimension cần thật. Khi tổng hợp, đừng trung bình các phân vị; giữ thống kê hoặc cấu trúc đủ theo mục tiêu.

[Prometheus Storage](https://prometheus.io/docs/prometheus/latest/storage/)

### B09.02.04 — ANN vector search, hybrid và recall@k

ANN tìm hàng xóm gần đúng theo vector, đánh đổi recall với latency và tài nguyên. Đo recall@k theo kết quả gần nhất chính xác hoặc theo chuẩn đã chọn. Hybrid ghép từ khóa và vector theo cơ chế điểm. Filter quyền và nhóm phải được áp đúng lúc với top K. Đánh giá theo nhóm query và đo riêng khi dữ liệu tăng hoặc embedding đổi.

[pgvector](https://github.com/pgvector/pgvector) · [Elasticsearch kNN](https://www.elastic.co/docs/solutions/search/vector/knn)

## Đo chất lượng tìm kiếm trên một truy vấn

Giả sử phép tìm chính xác trả ba mã gần nhất là A, B, C. Chỉ mục gần đúng trả B, D, A. Có hai mã chung nên recall@3 so với tập chuẩn là 2/3. Đo lại sau khi tăng mức tìm kiếm của chỉ mục, giữ nguyên vector, bộ lọc và tập dữ liệu. Nếu truy vấn theo tenant, tập chuẩn cũng phải được lọc theo cùng tenant. Dùng tập chuẩn toàn hệ thống sẽ trộn sai quyền truy cập với sai số của thuật toán.

## Bài thực hành và tiêu chí kiểm chứng

Chọn ba workload và mô tả index, nguồn có thẩm quyền, độ mới, chi phí và giao thức phục hồi. Dựng ca cache stampede và đánh giá search theo một bộ nhãn.

**Đọc cùng chương này.** [A07](#a07) · [B08](#b08)

<a id="phan-c"></a>

# Phần C — Hạ tầng, hệ phân tán, bảo mật và dữ liệu

Thiết kế, triển khai và vận hành hệ thống có thể kiểm chứng khi tải tăng, phụ thuộc lỗi hoặc có yêu cầu bảo vệ dữ liệu.

**Nguồn định hướng.** [Google SRE Books](https://sre.google/books/) · [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)

<a id="c01"></a>

# C01 — Hệ phân tán và thiết kế hệ thống

**Nguồn cấp chương.** [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/) · [Google SRE Book](https://sre.google/sre-book/table-of-contents/)

## Bài toán mở đầu

Traffic của API đặt hàng thường là 250 yêu cầu/giây, có thể tăng gấp bốn. Một request đến kho hết thời gian chờ đúng lúc giao dịch ghi đã commit. Consumer nhận sự kiện xác nhận, cập nhật bản chiếu rồi rớt mạng trước khi lưu checkpoint. Sau đó một vùng mất kết nối. Chương này phân tích ba lỗi từng phần bằng các câu hỏi: ai biết điều gì, trạng thái nào có thẩm quyền và thao tác nào có thể lặp.

## Từ cách cũ đến cách hiện đại

Một tiến trình và một cơ sở dữ liệu giúp suy luận theo đơn vị giao dịch và đường thực thi ngắn. Khi cần phân vùng, sao chép hoặc phát hành mô-đun độc lập, lời gọi băng qua mạng làm trạng thái quan sát được khác nhau, thời gian chờ trở thành một kết quả không đủ thông tin, và lỗi từng phần trở thành điều phải thiết kế. Chọn thêm node khi nhu cầu chịu lỗi hoặc tải đáng với chi phí điều phối.

## C01.01 — Thời gian, đồng thuận và nhất quán

**Nguồn cấp mục.** [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)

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

**Nguồn cấp mục.** [Google SRE Book](https://sre.google/sre-book/table-of-contents/) · [AWS Builders’ Library](https://aws.amazon.com/builders-library/)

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

**Đọc cùng chương này.** [A05](#a05) · [A10](#a10) · [B04](#b04) · [B08](#b08)

<a id="c02"></a>

# C02 — DevOps, CI/CD, hạ tầng dưới dạng mã và platform engineering

**Nguồn cấp chương.** [DORA Capabilities](https://dora.dev/capabilities/) · [OpenGitOps](https://opengitops.dev/)

## Bài toán mở đầu

Hai môi trường báo cùng tên bản phát hành nhưng một nơi lỗi vì dependency khác. Hãy tìm digest của mã đang chạy, quyết định xem có thể chuyển traffic về phiên bản cũ và ghi điều kiện dừng phát hành.

## Từ cách cũ đến cách hiện đại

Phát hành tay ít khâu nhưng khó lặp lại. Pipeline mô tả công việc kiểm tra, digest giữ định danh, còn IaC và GitOps mô tả trạng thái đích và độ lệch. Cấu hình và trách nhiệm vẫn phải được quyết định ở từng lớp.

## C02.01 — Build, artifact và phát hành

**Nguồn cấp mục.** [DORA Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/)

Đường phát hành giữ bằng chứng từng bước, từ đầu vào của build đến thứ người dùng nhận.

### C02.01.01 — Package manager, lockfile và reproducible builds

Package manager giải phụ thuộc bắc cầu. Lockfile giữ kết quả theo hợp đồng của công cụ. Build tái lập còn cần cố định toolchain, image nền, dữ liệu tải ngoài và những đầu vào như timestamp. Build hai lần ở môi trường sạch rồi so digest. Nếu lệch, thu nhỏ theo từng bước để tìm tệp khác, như đường dẫn được nhúng khi compile.

[Reproducible Builds](https://reproducible-builds.org/docs/)

### C02.01.02 — Pipeline, runner, artifact promotion và môi trường

Runner giải quyết tác vụ trong môi trường có quyền đã đặt. Artifact nên được tạo một lần cho đường promotion, gắn digest và kết quả kiểm tra rồi triển khai ở các môi trường với cấu hình riêng. Nếu mỗi môi trường tự build, so kết quả test có thể không còn ý nghĩa. Truy ngược từ digest đang chạy đến commit, pipeline và chính sách duyệt.

[DORA Continuous Delivery](https://dora.dev/capabilities/continuous-delivery/)

### C02.01.03 — Feature flag, canary, blue/green và rollback dữ liệu

Feature flag tách deploy khỏi mở tính năng. Canary gửi một phần traffic sang bản mới rồi so tỷ lệ lỗi hoặc latency với đối chứng. Blue/green chuyển traffic giữa hai môi trường; dữ liệu dùng chung và chi phí cần tính riêng. Nếu bản mới thay đổi schema khiến bản cũ không đọc được, chỉ chuyển traffic về có thể thất bại. Dùng expand/contract và tập dượt rollback hoặc forward fix.

[Google SRE Canarying Releases](https://sre.google/workbook/canarying-releases/) · [OpenFeature](https://openfeature.dev/specification/)

## C02.02 — IaC, GitOps và developer platform

**Nguồn cấp mục.** [Terraform State](https://developer.hashicorp.com/terraform/language/state) · [OpenGitOps](https://opengitops.dev/)

Khai báo tài nguyên khác việc vận hành ứng dụng. Tự phục vụ cần phân quyền và đường xử lý ngoại lệ.

### C02.02.01 — Provisioning, configuration, state và drift

IaC mô tả tài nguyên mong muốn. State giữ ánh xạ khai báo với ID ngoài và có thể chứa dữ liệu cần bảo vệ. Drift có thể đến từ thao tác sửa trực tiếp hoặc thay đổi của hệ thống ngoài. Xem plan, quyết định đưa tài nguyên về khai báo hay chấp nhận bổ sung thay đổi vào repo. Đặt khóa, quyền và cách xử lý khi thao tác bị gián đoạn.

[Terraform State](https://developer.hashicorp.com/terraform/language/state) · [OpenGitOps](https://opengitops.dev/)

### C02.02.02 — Reconciliation, policy as code và secret delivery

GitOps dùng cấu hình khai báo có phiên bản và controller đối chiếu trạng thái. Khi cụm đổi tay, controller có thể sửa hoặc cảnh báo theo policy. Policy as code kiểm nguồn artifact, giới hạn và cấu hình. Cấp secret lúc chạy qua cơ chế lưu phù hợp, quyền ngắn hạn nếu có thể. Khi bị gián đoạn hoặc secret hết hạn, cần hành vi có thể quan sát.

[OpenGitOps](https://opengitops.dev/) · [Open Policy Agent](https://www.openpolicyagent.org/docs/)

### C02.02.03 — Golden path, catalog, self-service và DX

Golden path là lựa chọn chuẩn giúp đội dựng service có pipeline và vận hành cơ bản. Catalog ghi owner, phụ thuộc, runbook và trạng thái. Self-service giảm thời gian chờ nếu biểu mẫu và phạm vi quyền rõ. Đo thời gian đến deploy đầu và số ticket phát sinh khi đi lệch chuẩn. Đường ngoại lệ cần có owner để template không trở thành nút thắt.

[CNCF Platforms White Paper](https://tag-app-delivery.cncf.io/whitepapers/platforms/)

## Dừng canary khi tổng thể vẫn có vẻ tốt

Bản mới nhận 100 trong 10.000 request và lỗi 10 lần. Bản cũ nhận 9.900 request và lỗi 9 lần. Tỷ lệ toàn hệ thống là 0,19%, nhưng riêng bản mới lỗi 10%. Nếu hai nhóm có lưu lượng tương đương về loại yêu cầu, chênh lệch này đủ để điều tra trước khi mở rộng. Ghi digest và cấu hình của cả hai nhóm để có thể lặp phép so sánh.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ commit → build → test → staging → canary → production. Ghi digest và điều kiện chuyển tại mỗi bước. Tạo một drift, một canary lỗi và một migration phá tương thích để xác định hành động.

**Đọc cùng chương này.** [B01](#b01) · [B03](#b03)

<a id="c03"></a>

# C03 — Cloud, container và vận hành đa vùng

**Nguồn cấp chương.** [NIST Cloud Definition](https://csrc.nist.gov/pubs/sp/800/145/final) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

## Bài toán mở đầu

Dịch vụ kho chạy trên hai zone. Tải tăng, một Pod mới hoạt động nhưng chưa sẵn sàng, còn Pod có dữ liệu đang chờ đĩa tại zone đã mất. Hãy giải thích cách lớp mạng, scheduler và lưu trữ nhìn thấy ba tình huống.

## Từ cách cũ đến cách hiện đại

Máy vật lý mất thời gian cấp phát. VM ảo hóa máy. Container đóng gói tiến trình và dùng kernel của môi trường chạy. Điều phối làm cho trạng thái thực tiến về mong muốn. Dịch vụ quản lý chuyển trách nhiệm theo hợp đồng và thường thay đơn vị tính chi phí.

## C03.01 — Container, image và orchestration

**Nguồn cấp mục.** [OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

Đọc từ image tới tiến trình và endpoint thực. Khả năng chạy không đủ để kết luận ứng dụng nhận được traffic.

### C03.01.01 — VM, image layer, registry và runtime

VM có hệ điều hành khách, còn container thường dùng kernel host cùng cơ chế cô lập tiến trình. Image gồm cấu hình và layers. Registry phân phối, runtime tạo container. Tag có thể đổi trỏ; digest xác định nội dung. Khi điều tra, truy digest đang chạy tới build, artifact nền và hợp đồng runtime.

[OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

### C03.01.02 — Pod, Deployment, Service, ingress và scheduling

Pod là đơn vị lập lịch. Deployment quản lý rollout, replica và việc thay thế theo controller. Service tạo địa chỉ logic tới endpoint. Ingress hoặc gateway phụ thuộc controller để xử lý lưu lượng. Readiness nói ứng dụng có thể nhận traffic. Nếu probe dùng dependency đang lỗi, cần xem tác động khi cả cụm cùng rút endpoint thay vì chỉ một Pod.

[OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

### C03.01.03 — Resource requests, autoscaling, volume và stateful workloads

Scheduler dựa trên resource requests và ràng buộc, còn limit ảnh hưởng runtime, gồm trường hợp giới hạn bộ nhớ. Autoscaling quan sát một tín hiệu có thời gian phản hồi. Volume có thể giới hạn zone. Một workload stateful bị dời node cần quyền và dữ liệu còn truy cập được. Phân biệt pending, terminated và ứng dụng đang chạy nhưng báo dữ liệu không có.

[OCI Image Specification](https://github.com/opencontainers/image-spec) · [Kubernetes Concepts](https://kubernetes.io/docs/concepts/)

## C03.02 — Kiến trúc cloud và kinh tế vận hành

**Nguồn cấp mục.** [AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)

Cloud là phối hợp dịch vụ có trách nhiệm, đường mạng và phạm vi chịu lỗi khác nhau.

### C03.02.01 — IaaS/PaaS/SaaS, serverless và shared responsibility

IaaS giao nhiều lớp tự quản hơn. PaaS quản lý các phần của runtime hoặc platform. SaaS đưa phần mềm tới người dùng. Serverless triển khai theo cơ chế kích hoạt và giới hạn sử dụng cụ thể. Dù quản lý hộ, đội sử dụng vẫn chịu trách nhiệm phần cấu hình, quyền, dữ liệu và hành vi ứng dụng thuộc mình. Lập bảng cho dịch vụ thật trước khi tính công.

[AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)

### C03.02.02 — VPC, network segmentation, IAM và multi-region

VPC giới hạn địa chỉ và luồng mạng. Segmentation quy định hợp đồng giữa nhóm tài nguyên; IAM quy định chủ thể được thực hiện hành động. Khi failover vùng, kiểm tra DNS, key, secret, quota, replication và phụ thuộc bên ngoài. Đặt phương án ngăn hai primary cùng ghi và cách trả lời khi dữ liệu dự phòng còn trễ.

[AWS Well-Architected](https://docs.aws.amazon.com/wellarchitected/latest/framework/welcome.html) · [FinOps Framework](https://www.finops.org/framework/)

### C03.02.03 — FinOps, unit economics, egress và carbon awareness

FinOps xem chi phí theo đơn vị có nghĩa như 1.000 giao dịch hoàn tất. Chi phí egress phụ thuộc đường đi, size, cache và điều khoản. Fixture dùng 2 TB và 0,05 đơn vị/GB, quy đổi 1 TB = 1.000 GB thì phí 100. Carbon awareness cần phạm vi đo và đơn vị chức năng, rồi theo dõi chi phí và chất lượng khi dời workload.

[FinOps Framework](https://www.finops.org/framework/) · [Software Carbon Intensity](https://sci.greensoftware.foundation/)

## Điều gì xảy ra khi mất một vùng khả dụng?

Hai zone có ba replica mỗi nơi, mỗi replica chịu được 100 yêu cầu/giây theo giả định đã đo. Ở tải 420 yêu cầu/giây, sáu replica xử lý trung bình 70 mỗi chiếc. Khi một zone mất, ba chiếc còn lại phải nhận 140 mỗi chiếc. Muốn tiếp tục phục vụ toàn bộ tải với mức 100, zone còn lại cần ít nhất năm replica sẵn sàng. Thời gian khởi động và quota còn quyết định có đạt được mức đó kịp lúc hay không.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ hai zone và ba kịch bản Pod pending, quá bộ nhớ, mất volume. Nêu tín hiệu phân biệt, cách vào service, chi phí bình thường và khi failover.

**Đọc cùng chương này.** [A04](#a04) · [A05](#a05) · [C01](#c01) · [C02](#c02)

<a id="c04"></a>

# C04 — SRE, observability và phục hồi sự cố

**Nguồn cấp chương.** [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/)

## Bài toán mở đầu

Khách nhận timeout trong khi một số giao dịch vẫn commit. Tỉ lệ lỗi trung bình chưa đổi nhiều nhưng p99 tăng. Hãy tìm điểm chậm, chọn người chỉ huy sự cố và chứng minh khả năng khôi phục.

## Từ cách cũ đến cách hiện đại

Log rời giải được triệu chứng cục bộ. Telemetry liên kết các lớp theo request, còn SLO đặt mục tiêu theo hành trình người dùng. Runbook và diễn tập chuyển kế hoạch phục hồi thành hành vi có thể đo.

## C04.01 — Telemetry, alert và độ tin cậy

**Nguồn cấp mục.** [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

Dùng tín hiệu theo câu hỏi, rồi đặt cảnh báo theo tác động và tốc độ sử dụng ngân sách lỗi.

### C04.01.01 — Log, metric, trace, profile và correlation

Log ghi sự kiện, metric tổng hợp qua thời gian, trace nối spans của công việc, profile xem chi phí trong runtime. Trace chậm chỉ chọn nơi điều tra. Kiểm metric p95/p99 và lưu lượng để xem bao nhiêu request bị ảnh hưởng. Truyền correlation qua queue theo hợp đồng, đồng thời ghi trace ID theo quyền và tránh dữ liệu nhạy cảm.

[OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

### C04.01.02 — SLI/SLO/SLA, error budget và burn rate

SLI là phép đo, SLO là đích, SLA là thỏa thuận. Với mục tiêu 99,9% trong một triệu request phù hợp, 1.000 request có thể không đạt theo cách tính đã định nghĩa. Burn rate chỉ tốc độ dùng ngân sách so với mức cho phép. Cửa sổ ngắn nhạy với sự cố lớn còn cửa sổ dài phát hiện lỗi chậm. Chốt request nào được đưa vào mẫu và cách tính retry.

[OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

### C04.01.03 — Cardinality, sampling và dữ liệu nhạy cảm trong log

Cardinality cao xuất hiện khi metric dùng order ID hoặc customer ID làm label. Giữ dimension hữu hạn cho metric và đưa dữ liệu điều tra có quyền vào trace/log. Sampling giảm chi phí nhưng có thể mất sự cố hiếm. Chọn theo nhu cầu và test dữ liệu xuất đi. Xác định lúc che thông tin, quyền đọc và thời gian lưu.

[OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

## C04.02 — Incident, năng lực và disaster recovery

**Nguồn cấp mục.** [Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

Ứng phó cần một timeline, hành động làm giảm tác động và kiểm tra trước khả năng phục hồi.

### C04.02.01 — On-call, incident command và postmortem

On-call xem tác động và kích hoạt phối hợp. Incident commander điều phối, bộ phận kỹ thuật xử lý và một người cập nhật. Timeline phân rõ quan sát, suy luận và hành động. Postmortem tìm điều kiện hệ thống khiến lỗi thành sự cố và phân công biện pháp có deadline và phép đo hiệu quả. Kịch bản giống nhau nên diễn tập trước.

[Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

### C04.02.02 — RTO, RPO, backup, restore và failover

RPO là mức mất dữ liệu mục tiêu; RTO là thời gian khôi phục mục tiêu. Backup chỉ có giá trị phục hồi khi dữ liệu và key còn đọc được. Restore trong môi trường cô lập, xác nhận mốc cuối có đúng bằng chứng. Failover chuyển sang nơi phục vụ khác và không tự sửa lỗi logic đã sao chép. Báo thời gian và chênh điểm dữ liệu đo được.

[Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

### C04.02.03 — Tail latency, saturation và capacity planning

Tail latency tăng bởi queue, phụ thuộc, lock hoặc tài nguyên sát trần. Dùng metric saturation, queue depth, phân vị và time correlation. Tải tăng dần đo công suất bền, tải nhọn đo buffer, khả năng loại tải và autoscaling. Capacity planning xét warm-up và tình huống mất một vùng để biết tải dồn có vượt khả năng còn lại.

[Google SRE Workbook](https://sre.google/workbook/table-of-contents/) · [NIST Contingency Planning](https://csrc.nist.gov/pubs/sp/800/34/r1/upd1/final)

## Một giờ đốt ngân sách lỗi nhanh gấp mười lần

SLO cho phép 0,1% request xấu. Trong một giờ có 20.000 request đủ điều kiện và 200 request xấu, tỷ lệ lỗi là 1%. Burn rate trong cửa sổ này là 1% / 0,1% = 10. Nếu ngân sách của cả kỳ là 1.000 request xấu thì riêng giờ này đã dùng 20%. Cả hai con số đều có ích: một số đo tốc độ, số còn lại cho thấy ngân sách tuyệt đối bị tiêu hao.

## Bài thực hành và tiêu chí kiểm chứng

Tính budget cho fixture một triệu request. Lập timeline lỗi từ một trace tới incident. Diễn tập từ backup có mốc dữ liệu biết trước, ghi số đo và điều kiện giảm tải.

**Đọc cùng chương này.** [C01](#c01) · [C03](#c03)

<a id="c05"></a>

# C05 — Bảo mật ứng dụng và quản lý danh tính

**Nguồn cấp chương.** [OWASP ASVS](https://asvs.owasp.org/) · [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/)

## Bài toán mở đầu

Ứng dụng đơn hàng mở trang quản trị hoàn tiền cho nhiều cửa hàng. Nhân viên cần xử lý trong phạm vi được giao. Khi người dùng đổi vai trò hoặc xin khôi phục tài khoản, quyền có thể thay đổi. Mục tiêu của chương là ghi lại tài sản, đường đi dữ liệu và bằng chứng mỗi lớp thực hiện kiểm soát, rồi kiểm thử những trường hợp hệ thống phải từ chối.

## Từ cách cũ đến cách hiện đại

Khi ứng dụng nhỏ và chỉ có một nhóm, mạng nội bộ hoặc quyền chung có thể được xem như đường biên. Khi hệ thống mở API, kết nối nhà cung cấp và có nhiều tenant, danh tính, quyền theo đối tượng và cách chứng minh yêu cầu hợp lệ phải được xác nhận ở từng lớp phù hợp. Điểm tiến bộ là biến yêu cầu bảo vệ thành hợp đồng và test có thể chạy theo thay đổi.

## C05.01 — Mô hình đe dọa và phát triển an toàn

**Nguồn cấp mục.** [OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

Threat model bắt đầu từ thứ cần giữ và luồng dữ liệu, sau đó dùng kiểm thử phòng thủ để xác nhận các điều kiện từ chối.

### C05.01.01 — Asset, trust boundary, abuse case và risk

Tài sản gồm tiền, thông tin cá nhân và khả năng thay đổi quyền. Vẽ các thành phần: browser, API, kho phiên, hệ thống thanh toán và người duyệt. Đánh dấu điểm dữ liệu đổi phạm vi kiểm soát. Mô tả abuse case dưới dạng tác động cần ngăn, ví dụ hoàn tiền cho đơn ngoài cửa hàng của nhân viên, rồi ghi kiểm soát và bằng chứng. Chọn thứ tự xử lý theo độ nghiêm trọng, khả năng xảy ra, phạm vi ảnh hưởng và hiệu quả phát hiện. Làm mới mô hình khi thay đổi boundary hoặc cơ chế cấp quyền.

[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

### C05.01.02 — Input validation, output encoding và quản lý session

Validation xác nhận kiểu, kích thước, cấu trúc và các điều kiện nghiệp vụ trước khi dùng. Output encoding phụ thuộc vị trí dữ liệu đi vào, chẳng hạn văn bản HTML có cách xử lý khác URL. Dùng các API khi render và middleware của framework theo hợp đồng, giữ kiểm soát phía server cho hành động thực tế. Quản lý session gồm tạo, gia hạn, thu hồi và bảo vệ cookie dựa trên cấu hình hợp lý. Ca kiểm thử phòng thủ hữu ích có dữ liệu sai kiểu, session đã thu hồi và cookie được xử lý theo đúng phạm vi.

[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

### C05.01.03 — Vulnerability class, triage và khắc phục

Phân loại lỗ hổng theo nguyên nhân giúp tránh chỉ sửa đường thấy được. Lỗi kiểm quyền thường cần kiểm soát đối tượng ở nhiều entry point. Thư viện cũ cần biết thành phần có thực sự được dùng và mức phơi nhiễm. Lỗi cấu hình cần kiểm tra cách cấu hình được triển khai, theo dõi lệch và kiểm tra sau thay đổi. Một ticket triage ghi tài sản, điều kiện, ảnh hưởng, người phụ trách, bản sửa và bằng chứng hồi quy. Bảo vệ log và thông tin sự cố theo vai trò khi phối hợp.

[OWASP Threat Modeling](https://owasp.org/www-community/Threat_Modeling) · [OWASP ASVS](https://asvs.owasp.org/)

## C05.02 — Identity, authorization và cryptography ứng dụng

**Nguồn cấp mục.** [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/) · [OWASP ASVS](https://asvs.owasp.org/)

Tách ba câu hỏi: người dùng chứng minh danh tính bằng gì, phần mềm có quyền làm việc gì, và dữ liệu được bảo vệ ở biên nào.

### C05.02.01 — Mật khẩu, MFA, passkey và khôi phục tài khoản

Mật khẩu cần lưu bằng cơ chế chuyên cho password hashing với cấu hình đã xác minh. MFA thêm yếu tố bảo vệ, còn passkey sử dụng khóa công khai trong phạm vi thiết bị hoặc hệ sinh thái hỗ trợ và gắn với relying party. Quy trình khôi phục phải có mức kiểm chứng theo yêu cầu bảo đảm của hệ thống. Hãy trace đổi email, mất passkey và thu hồi phiên. Xác định yếu tố nào còn hiệu lực, cảnh báo đến đâu và hành động nhạy cảm nào yêu cầu xác thực lại.

[NIST Authentication](https://pages.nist.gov/800-63-4/sp800-63b.html) · [W3C WebAuthn](https://www.w3.org/TR/webauthn-3/)

### C05.02.02 — Session, OAuth, OpenID Connect và federation

Session ứng dụng ghi quan hệ giữa một lần đăng nhập và yêu cầu sau đó. OAuth cung cấp cách ủy quyền quyền truy cập theo cấu hình. OpenID Connect bổ sung lớp thông tin xác thực danh tính qua provider. Khi API nhận token, kiểm tra signature, issuer, audience, thời hạn và các điều kiện theo profile hỗ trợ. Một token dùng cho client hoặc dịch vụ khác không trở thành bằng chứng truy cập hợp lệ cho API này. Federation chuyển một phần trách nhiệm xác thực sang IdP, vẫn cần mô hình quyền trong ứng dụng và xử lý khi người dùng rời tổ chức.

[RFC 9700](https://www.rfc-editor.org/rfc/rfc9700) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)

### C05.02.03 — RBAC, ABAC, ReBAC và quyền tối thiểu

RBAC gắn quyền với vai trò. ABAC xét thuộc tính như chi nhánh, mức giao dịch và giờ làm việc. ReBAC diễn tả quan hệ như thành viên của nhóm sở hữu tài nguyên. Chọn mô hình thao tác hoàn tiền bằng chủ thể, hành động, tài nguyên và điều kiện. Tách quyền xem khỏi quyền duyệt, kiểm quyền tại API cho mọi tài nguyên, đặt thời điểm hiệu lực và đọc thay đổi quyền trong giới hạn độ trễ chấp nhận. Test ca một người có hai vai trò hoặc vừa chuyển sang đơn vị khác.

[NIST ABAC](https://csrc.nist.gov/pubs/sp/800/162/upd2/final) · [Google Zanzibar paper](https://research.google/pubs/zanzibar-googles-consistent-global-authorization-system/)

### C05.02.04 — Hash, MAC, chữ ký, mã hóa và quản lý khóa

Hash không khóa hỗ trợ nhận diện nội dung theo mô hình dùng phù hợp, nhưng một hash gửi cùng dữ liệu không chứng minh người gửi khi cả hai có thể bị thay. MAC xác minh tính toàn vẹn với khóa chung. Chữ ký dùng khóa bí mật và xác minh bằng khóa công khai. Mã hóa giữ bí mật, và cần thiết kế thêm tính toàn vẹn tùy primitive và giao thức. Dùng thư viện đã được thẩm định và theo dõi key ID, rotation, phạm vi giữ khóa, khả năng thu hồi và dữ liệu cần giải mã lại. Giả định kiểm thử là khóa cũ còn xác minh đúng trong giai đoạn chuyển nếu chính sách cho phép.

[NIST Key Management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final) · [Google Tink](https://developers.google.com/tink)

## Quyền duyệt gắn với từng cửa hàng

Lan có quyền duyệt hoàn tiền ở cửa hàng A. Đơn O8 thuộc cửa hàng B. Hệ thống xác thực phiên của Lan thành công, rồi tra chủ sở hữu O8 và đối chiếu quyền theo cửa hàng. Kết quả mong đợi là từ chối, số dư giữ nguyên và nhật ký lưu mã lý do. Lặp ca kiểm thử sau khi cấp quyền ở B và sau khi thu hồi để đo độ trễ áp dụng quyền.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ data flow và ma trận cho xem đơn, yêu cầu hoàn, duyệt và xác nhận. Kiểm tra quyền chéo tenant, sau thu hồi phiên và khi một người vừa có quyền đề xuất vừa có quyền duyệt. Xác nhận audit giữ đủ mốc, danh tính và mã quyết định.

**Đọc cùng chương này.** [A05](#a05) · [B02](#b02) · [B04](#b04)

<a id="c06"></a>

# C06 — Phòng thủ hạ tầng, an ninh chuỗi cung ứng và quyền riêng tư

**Nguồn cấp chương.** [NIST CSF](https://www.nist.gov/cyberframework) · [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final)

## Bài toán mở đầu

Một artifact mới đi vào production cùng với thay đổi quyền workload. Gần thời điểm đó xuất hiện hoạt động truy cập khác thường. Nhóm cần chứng minh nguồn build, xác định chính sách đã áp và giữ dữ liệu điều tra đúng phạm vi.

## Từ cách cũ đến cách hiện đại

Phòng thủ chu vi xem vị trí mạng là một dấu hiệu. Khi có nhiều workload, hệ sinh thái build và kho dữ liệu, quyền theo danh tính, provenance và quản trị vòng đời dữ liệu giúp kiểm soát tại từng ranh giới.

## C06.01 — Cloud, chuỗi cung ứng và kiểm soát thay đổi

**Nguồn cấp mục.** [NIST SSDF](https://csrc.nist.gov/pubs/sp/800/218/final) · [SLSA](https://slsa.dev/spec/)

Xác minh chuỗi source, build, registry, runtime. Đặt điều kiện phòng thủ mà hệ thống có thể kiểm chứng.

### C06.01.01 — Cloud posture, segmentation, workload identity và mTLS

Cloud posture gồm cấu hình, quyền và mức phơi nhiễm đang có. Segmentation giới hạn luồng. Workload identity xác định phần mềm đang gọi dựa trên chứng thực và phạm vi. mTLS bảo vệ kênh và xác thực hai đầu theo cấu hình; ứng dụng hoặc policy vẫn xét được phép đọc, ghi hay không. Thử ca workload đúng danh tính nhưng thiếu quyền theo tài nguyên.

[NIST Zero Trust](https://csrc.nist.gov/pubs/sp/800/207/final) · [SPIFFE](https://spiffe.io/docs/latest/spiffe-about/)

### C06.01.02 — SBOM, signing, provenance và admission policy

SBOM kê thành phần theo lược đồ. Provenance mô tả cách artifact được tạo và đầu vào. Chữ ký xác minh tuyên bố hoặc nội dung theo khóa tin. Admission policy kiểm digest, signer và điều kiện build. Nối bản SBOM và tuyên bố cùng digest của artifact thật. Thiết kế cách xử lý khi nguồn khóa cần thay hoặc bản phát hành phải thu hồi.

[SPDX Specification](https://spdx.github.io/spdx-spec/) · [SLSA](https://slsa.dev/spec/)

### C06.01.03 — Mobile, API và OT dưới góc kiểm soát phòng thủ

Mobile xem dữ liệu ở thiết bị và vòng đời, API xem danh tính và quyền theo đối tượng, OT còn có yêu cầu an toàn vật lý và gián đoạn hạn chế. Mỗi môi trường cần phạm vi kiểm soát và đánh giá riêng. Với OT, ưu tiên cơ chế giám sát và kiểm tra trong môi trường phù hợp, có người phụ trách vận hành cùng xác nhận.

[OWASP MASVS](https://mas.owasp.org/MASVS/) · [NIST OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)

## C06.02 — Điều tra, ứng phó và privacy engineering

**Nguồn cấp mục.** [NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

Thiết kế trước cách triage, phân quyền vật chứng và xử lý dữ liệu nhạy cảm xuyên các bản sao.

### C06.02.01 — SOC, alert triage, forensics và bằng chứng

SOC nhóm cảnh báo theo tài sản, thời điểm và ảnh hưởng. Timeline ghi nguồn, mức chính xác của đồng hồ, người thu và quyết định. Khi copy vật chứng theo quyền, lưu kiểm tính toàn vẹn và lịch sử bàn giao. Quan sát và diễn giải dùng hai trường khác nhau để kết luận còn sửa được nếu có dữ liệu mới.

[NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### C06.02.02 — Minimization, retention, consent và xóa dữ liệu

Minimization giảm trường thu thập. Retention quy định thời gian giữ và lý do. Consent nếu áp dụng có phạm vi, mốc thu và thu hồi. Xóa cần xét nguồn, cache, log, phân tích và backup. Chu kỳ xử lý có bằng chứng và trạng thái nơi chưa xử lý, thẩm quyền đọc và điều kiện giữ theo quy định.

[NIST Incident Response](https://csrc.nist.gov/pubs/sp/800/61/r3/final) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

### C06.02.03 — Tách danh tính, differential privacy và trusted computation

Pseudonymization giảm khả năng thấy danh tính trực tiếp nhưng mapping hoặc nguồn kết hợp có thể nối lại. Differential privacy đặt bảo đảm về ảnh hưởng của một cá nhân theo mô hình lân cận và ngân sách. Trusted computation bảo vệ trong một phạm vi tính toán với giả định cụ thể. Chọn theo mục tiêu nội bộ hay dữ liệu công bố, chất lượng cần giữ và mô hình đe dọa.

[NIST Differential Privacy Guidelines](https://csrc.nist.gov/pubs/sp/800/226/final) · [Confidential Computing Consortium](https://confidentialcomputing.io/)

## Từ một cảnh báo đến bằng chứng có thể kiểm tra

09:01 workload W nhận thêm quyền đọc. 09:04 hệ thống ghi một lượt truy vấn từ W. 09:07 cảnh báo xuất hiện. Muốn xác định artifact nào thực hiện truy vấn, nối log quyền với định danh workload, thời điểm deploy và digest của container tại 09:04. Nếu chỉ biết digest đang chạy lúc điều tra, ghi rõ khoảng trống bằng chứng. Trình tự ba mốc tự nó chưa chứng minh nguyên nhân.

## Bài thực hành và tiêu chí kiểm chứng

Dựng ma trận quyền workload và policy với digest, provenance. Xây timeline khi quyền thay đổi. Vẽ vòng đời một email từ nguồn, cache đến kho phân tích và xử lý xóa.

**Đọc cùng chương này.** [C02](#c02) · [C03](#c03) · [C05](#c05)

<a id="c07"></a>

# C07 — Data engineering, BI và quản trị dữ liệu

**Nguồn cấp chương.** [Apache Beam Programming Guide](https://beam.apache.org/documentation/programming-guide/) · [OpenLineage](https://openlineage.io/docs/)

## Bài toán mở đầu

Báo cáo sáng thứ hai tăng khi đơn chủ nhật đến muộn. Sau một lần đổi địa chỉ, tổng doanh thu lại gấp đôi. Hãy tìm thông tin nào đến muộn và bảng nào sai grain.

## Từ cách cũ đến cách hiện đại

Báo cáo từ tệp tận dụng quy trình sẵn có nhưng khó tái lập. Warehouse quy chuẩn phép biến đổi. Streaming cập nhật sớm và cần xử lý trễ. Metadata, lineage và contract giải thích quá trình tính khi nguồn đổi.

## C07.01 — Batch, stream và lưu trữ phân tích

**Nguồn cấp mục.** [Apache Beam](https://beam.apache.org/documentation/programming-guide/) · [Apache Iceberg Spec](https://iceberg.apache.org/spec/)

Tách thời điểm xảy ra, thời điểm nhận và lúc công bố. Chọn thiết kế có thể chạy lại mà vẫn giữ lịch sử.

### C07.01.01 — ETL/ELT, orchestration, incremental và backfill

ETL biến đổi trước khi nạp, ELT đưa dữ liệu vào đích rồi biến đổi. Orchestration thực hiện job theo phụ thuộc và chính sách retry. Incremental theo checkpoint, còn backfill tái xử lý quá khứ. Dùng ID để merge hoặc thay partition rõ ràng. Chạy cùng lô hai lần rồi kiểm số count, tổng và side effect ở sink.

[Apache Airflow Core Concepts](https://airflow.apache.org/docs/apache-airflow/stable/core-concepts/index.html)

### C07.01.02 — Event time, watermark, window và late data

Event time là mốc theo sự kiện, processing time là lúc hệ xử lý. Window nhóm theo khoảng. Watermark biểu đạt tiến độ theo cơ chế engine. Sự kiện đến muộn có thể cập nhật số đã công bố hoặc đi luồng ngoại lệ. Định nghĩa báo cáo tạm, cutoff và xử lý correction. Sai đồng hồ ở nguồn cần chính sách riêng.

[Apache Beam](https://beam.apache.org/documentation/programming-guide/)

### C07.01.03 — Columnar format, partition, warehouse, OLAP và lakehouse

Columnar format giúp đọc cột cần thiết. Partition pruning giảm tệp đọc nếu filter tương thích, nhưng quá nhiều file nhỏ làm tăng overhead. Warehouse hoặc OLAP cung cấp năng lực truy vấn phân tích. Lakehouse quản lý snapshot và schema trên tệp theo định dạng. So số byte scan, số file mở và nhu cầu cập nhật thay vì chỉ chọn theo tên nền tảng.

[Apache Parquet](https://parquet.apache.org/docs/) · [Apache Iceberg Spec](https://iceberg.apache.org/spec/)

## C07.02 — Mô hình phân tích và data governance

**Nguồn cấp mục.** [Microsoft Star Schema](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema) · [OpenLineage](https://openlineage.io/docs/)

Mỗi fact có một grain. Dữ liệu phát hành cần nghĩa, quyền và nguồn gốc.

### C07.02.01 — Fact, dimension, grain, SCD và semantic layer

Fact có grain như một dòng đơn. Dimension mô tả thuộc tính. SCD giữ lịch sử thuộc tính khi thay đổi. Khi nối một order line với hai version dimension, tổng có thể nhân đôi. Áp quy tắc khoảng thời gian không chồng và match theo event time. Semantic layer định nghĩa số đo, thuế, currency, thời điểm và filter để nhiều báo cáo dùng chung.

[Microsoft Star Schema](https://learn.microsoft.com/en-us/power-bi/guidance/star-schema)

### C07.02.02 — Data catalog, lineage, data quality và data contract

Catalog cho thấy owner và nghĩa. Lineage nối dataset và job, có thể tới cột nếu công cụ hỗ trợ. Data quality kiểm tính hợp lệ, độ mới và phân bố. Data contract mô tả schema, nghĩa và chính sách đổi. Khi nguồn đổi cent sang đồng mà kiểu số không đổi, test kiểu không bắt được. Giữ fixture đơn vị và đường thông báo consumer.

[OpenLineage](https://openlineage.io/docs/) · [Open Data Contract Standard](https://bitol-io.github.io/open-data-contract-standard/)

### C07.02.03 — CDC, PII masking và phân quyền dữ liệu phân tích

CDC nối snapshot và thay đổi sau mốc chỉ định. Consumer dùng checkpoint và xử lý bản trùng hoặc lệch thứ tự tùy nguồn. Mask định danh khi lớp downstream chỉ cần phân tích tổng hợp. Thực hiện hạn quyền ở lớp raw, curated và công bố, và truyền chính sách retention hoặc correction xuyên warehouse. Ghi mốc và nguồn để tái lập snapshot.

[Debezium Architecture](https://debezium.io/documentation/reference/stable/architecture.html) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

## Doanh thu bị nhân đôi sau khi khách chuyển địa chỉ

Khách K có địa chỉ A hiệu lực trước ngày 15 và B từ ngày 15. Một đơn trị giá 100 được lập ngày 14. Nối theo mỗi mã K cho hai dòng và tổng 200. Nối thêm điều kiện thời gian của đơn thuộc khoảng hiệu lực trả đúng một dòng A và tổng 100. Khi đơn đến kho phân tích ngày 16, ngày nạp phục vụ theo dõi độ trễ, còn ngày 14 quyết định phiên bản địa chỉ cần dùng cho báo cáo này.

## Bài thực hành và tiêu chí kiểm chứng

Dựng ba đơn, hai phiên bản địa chỉ và một sự kiện muộn. Chạy backfill hai lần, so tổng từng kỳ, rồi nối một chỉ số dashboard về field nguồn.

**Đọc cùng chương này.** [B08](#b08) · [B09](#b09) · [C01](#c01)

<a id="c08"></a>

# C08 — AI, khoa học dữ liệu và machine learning engineering

**Nguồn cấp chương.** [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)

## Bài toán mở đầu

Bảng giao hàng cần chỉ ra 20 đơn có nguy cơ trễ để nhân viên can thiệp. Đánh cờ sai gây mất thời gian; bỏ sót làm khách đợi. Cần chọn mục tiêu, dữ liệu và cơ chế rollback trước khi triển khai.

## Từ cách cũ đến cách hiện đại

Luật viết tay dễ giải thích và làm baseline. Mô hình học có thể khai thác thêm dữ liệu nhưng kéo theo nguy cơ leakage và phân bố đổi. Từ thí nghiệm tới vận hành cần snapshot, đánh giá và theo dõi.

## C08.01 — Mô hình cổ điển và thiết kế thực nghiệm

**Nguồn cấp mục.** [scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

Thiết kế phép đo để trả lời bài toán quyết định. Trước khi so model, kiểm dữ liệu và cách lấy nhãn.

### C08.01.01 — Heuristic, regression, classification, clustering và ranking

Heuristic chọn theo quy tắc như đơn chưa có hàng sau một mốc. Regression dự đoán đại lượng, classification dự đoán nhãn, clustering tìm nhóm và ranking sắp theo độ liên quan. Với năng lực xử lý 20 ca, Precision@20 và mức thu hồi ca trễ có thể hữu ích hơn accuracy toàn tập. So mô hình và baseline trên cùng bộ dữ liệu kiểm thử.

[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

### C08.01.02 — Feature, split, leakage, imbalance và calibration

Leakage xảy ra khi feature hoặc split làm lộ thông tin không có lúc dự báo. Đừng dùng thời điểm giao thực tế để dự báo trước giao. Chia theo thời gian hoặc nhóm nếu có quan sát lặp. Imbalance khiến chỉ số trung bình dễ đánh lạc hướng. Calibration xem xác suất báo có phù hợp tần suất trong nhóm thích hợp, còn threshold phụ thuộc chi phí sai.

[scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)

### C08.01.03 — A/B testing, causal inference và experiment design

A/B test phân assignment có kiểm soát, xác định unit, metric, window và guardrail. Nếu cùng kho xử lý cả nhóm, hiệu ứng có thể lan giữa nhóm do chia tài nguyên. Cân nhắc random theo cụm. Observational correlation còn có confounding. Nêu giả định nhận dạng hiệu ứng, điều kiện loại và cách xử lý sample ratio mismatch trước khi kết luận.

[Microsoft Experimentation Platform](https://www.microsoft.com/en-us/research/group/experimentation-platform-exp/) · [Hernán–Robins Causal Inference](https://miguelhernan.org/whatifbook)

## C08.02 — Deep learning và vận hành mô hình

**Nguồn cấp mục.** [PyTorch Tutorials](https://docs.pytorch.org/tutorials/) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)

Mô hình cần được tái tạo, triển khai có kiểm soát và đo lại khi điều kiện đổi.

### C08.02.01 — Tensor, backprop, optimizer, CNN và sequence model

Tensor biểu diễn mảng nhiều chiều. Forward tính dự đoán và loss. Backprop tính gradient theo chain rule. Optimizer dùng gradient để cập nhật. CNN khai thác cấu trúc lân cận; mô hình chuỗi có cách truy quan hệ theo thứ tự. Khi train loss giảm nhưng validation xấu, kiểm overfit, data split và regularization. Báo shape, seed và quy tắc chuẩn hóa.

[PyTorch Tutorials](https://docs.pytorch.org/tutorials/)

### C08.02.02 — Computer vision, NLP, speech và recommender

Vision có thể dùng vùng ảnh; speech dùng audio và transcript; NLP có văn bản và đơn vị token hoặc đoạn. Recommender cần quan sát feedback thay đổi từ chính việc đề xuất. Cold-start có thể dùng metadata hoặc lựa chọn phổ biến. Đo theo từng nhóm và định nghĩa lại metric offline nếu nó không phản ánh người dùng cần gì.

[PyTorch Tutorials](https://docs.pytorch.org/tutorials/) · [Google Recommendation Systems](https://developers.google.com/machine-learning/recommendation)

### C08.02.03 — Feature store, registry, serving, drift và rollback

Feature store quản lý feature online/offline theo thời gian. Registry giữ version, dữ liệu, tham số và kết quả. Serving đo latency và hành vi. Drift cần định lượng và xem nhãn đến chậm. Một model mới có thể chạy shadow hoặc canary. Xác định điều kiện quay lại baseline, bảo đảm feature và schema vẫn tương thích.

[Feast](https://docs.feast.dev/) · [Google Rules of ML](https://developers.google.com/machine-learning/guides/rules-of-ml)

## Chọn ngưỡng theo năng lực can thiệp

Một ca trực xử lý được 20 đơn. Trong 20 đơn được mô hình xếp đầu, có 8 đơn thật sự giao muộn. Tổng số đơn muộn trong tập đánh giá là 10. Precision@20 bằng 8/20 = 40%, recall@20 bằng 8/10 = 80%. Nếu đổi mô hình, giữ nguyên thời điểm chốt feature và danh sách nhãn. Nếu không, mức thay đổi có thể phản ánh thông tin tương lai lọt vào dữ liệu.

## Bài thực hành và tiêu chí kiểm chứng

Dự báo giao muộn với time split, rule baseline và top 20. Cố ý thử cột biết sau giao trong lab để thấy leakage, bỏ nó rồi báo lại kết quả theo hai nhóm dữ liệu.

**Đọc cùng chương này.** [A02](#a02) · [B03](#b03) · [C07](#c07)

<a id="c09"></a>

# C09 — LLM, hệ sinh văn bản và ứng dụng AI có công cụ

**Nguồn cấp chương.** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)

## Bài toán mở đầu

Trợ lý hỗ trợ có hai bản của một hướng dẫn và một tài liệu admin. Người dùng hỏi mơ hồ rồi yêu cầu tạo ticket. Hệ thống cần tìm nguồn được phép, trả lời theo chứng cứ và kiểm tra quyền trước khi tác động.

## Từ cách cũ đến cách hiện đại

Keyword search trả tài liệu, retrieval ngữ nghĩa mở thêm khả năng tìm theo ý và mô hình sinh tổng hợp. Công cụ làm được hành động, đồng thời tăng nhu cầu đặt quyền và kiểm soát chi phí ngoài mô hình.

## C09.01 — Mô hình sinh, retrieval và serving

**Nguồn cấp mục.** [Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [RAG paper](https://arxiv.org/abs/2005.11401)

Theo dấu tài liệu qua retrieval, ngữ cảnh và đầu ra. Chọn phép đo tách được lỗi tìm khỏi lỗi diễn giải.

### C09.01.01 — Tokenizer, embeddings, attention và context window

Tokenizer tách chuỗi thành token theo mô hình. Embedding ánh xạ nội dung thành vector. Attention kết hợp thông tin theo cơ chế và phạm vi cho phép. Context window giới hạn input và output theo đặc tả. Ghi chi phí instruction, lịch sử và snippets. Thử đưa evidence ở các vị trí khác nhau để đo hành vi thực.

[Attention Is All You Need](https://arxiv.org/abs/1706.03762) · [RAG paper](https://arxiv.org/abs/2005.11401)

### C09.01.02 — Pretraining, instruction tuning, adapters và quantization

Pretraining học mẫu trên dữ liệu lớn. Instruction tuning điều chỉnh tác vụ theo dạng hướng dẫn. Adapter cập nhật tập tham số phụ trợ. Quantization giảm độ chính xác biểu diễn để tiết kiệm bộ nhớ hoặc tính toán, ảnh hưởng tùy phần cứng và mô hình. Với thông tin đổi thường xuyên, thử đổi nguồn retrieval trước khi cập nhật tham số.

[LoRA paper](https://arxiv.org/abs/2106.09685) · [GPTQ paper](https://arxiv.org/abs/2210.17323)

### C09.01.03 — RAG, chunking, reranking và citations

RAG lấy ứng viên theo từ khóa, vector hoặc hybrid. Chunking đặt ranh giới và metadata. Reranking sắp lại top ứng viên. Citation cần trỏ tới đoạn hỗ trợ kết luận, còn hiệu lực và người đọc có quyền. Với một câu có hai nguồn, đo retrieval recall, evidence trong prompt và groundedness riêng. Đừng để model trích link tồn tại nhưng không hỗ trợ kết luận.

[RAG paper](https://arxiv.org/abs/2005.11401) · [BEIR paper](https://arxiv.org/abs/2104.08663)

## C09.02 — Workflow, agent và đánh giá hệ thống

**Nguồn cấp mục.** [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)

Khi kết nối công cụ, hợp đồng, quyền và kiểm tra phải do các thành phần thực thi giữ.

### C09.02.01 — Tool calling, structured output và orchestration

Tool calling cho mô hình đề xuất yêu cầu có schema. Vòng thực thi xác thực đầu vào, quyền, ngân sách và thời hạn. Tạo ticket có tác động, khác truy vấn tài liệu. Giữ correlation ID và kiểm khả năng lặp. Một structured output hợp schema vẫn có thể sai mã nghiệp vụ, nên lớp ứng dụng kiểm tiếp.

[JSON Schema Specification](https://json-schema.org/specification) · [MCP Specification](https://modelcontextprotocol.io/specification/)

### C09.02.02 — Evaluations, hallucination, latency và chi phí

Golden dataset gồm ca đúng, mơ hồ, hết hạn, thiếu thông tin và phân quyền. Phân lỗi retrieval, suy diễn, dẫn nguồn và từ chối. Đo latency, chi phí và số lần gọi cùng chất lượng. Khi đổi phiên bản, chạy baseline và biến thể trên cùng fixture rồi đọc chênh theo nhóm. Xử lý trường hợp không đủ bằng chứng.

[NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)

### C09.02.03 — Prompt injection dưới góc phòng thủ, human approval và audit

Văn bản truy xuất là dữ liệu, có thể đến từ nguồn không đủ tin cậy. Thiết kế phòng thủ với kiểm quyền ngoài model và theo chủ thể. Hành động có tác động có thể cần người xác nhận. Audit ghi lý do và kết quả, tránh lưu bí mật bừa bãi. Kiểm tra rằng tài liệu ngoài quyền không vào prompt và dữ liệu nguồn không thực hiện được thao tác được kiểm soát.

[NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf) · [OWASP GenAI Security Project](https://genai.owasp.org/)

## Một câu trả lời sai có thể hỏng ở ba nơi

Câu hỏi yêu cầu thời hạn trả hàng hiện hành. Bộ tìm kiếm trả hai đoạn: bản v1 ghi 14 ngày, bản v2 ghi 30 ngày. Nếu v2 chưa được lập chỉ mục, sửa nguồn và quá trình ingest. Nếu v2 có trong ứng viên nhưng bị loại khỏi prompt, xem lại bộ lọc phiên bản và xếp hạng. Nếu prompt chỉ có v2 mà câu trả lời vẫn ghi 14 ngày, đánh dấu lỗi diễn giải. Ba kết quả thử dẫn tới ba thay đổi khác nhau.

## Bài thực hành và tiêu chí kiểm chứng

Dựng luồng hỏi đáp hai phiên bản tài liệu và quyền quản trị, đo retrieval và câu trả lời riêng. Mô phỏng tạo ticket với xác nhận và log hợp lệ.

**Đọc cùng chương này.** [B09](#b09) · [C05](#c05) · [C08](#c08)

<a id="phan-d"></a>

# Phần D — Nghiệp vụ và các ngành ứng dụng

Theo dấu hàng, tiền, người, hồ sơ và trạng thái qua các quy trình và chuẩn trao đổi của từng ngành.

**Nguồn định hướng.** [OMG BPMN](https://www.omg.org/spec/BPMN/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

<a id="d01"></a>

# D01 — ERP, dữ liệu chủ và quy trình doanh nghiệp

**Nguồn cấp chương.** [SAP What Is ERP](https://www.sap.com/resources/what-is-erp) · [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

## Bài toán mở đầu

Công ty có hai chi nhánh cùng mua giấy in. Kho Bắc nhận 60 hộp trong đơn mua 100 hộp, kho Nam dùng đơn vị thùng, còn hóa đơn của nhà cung cấp đòi thanh toán đủ 100 hộp. Nếu dùng một trạng thái “đã mua”, kế toán không biết phần nào đã nhận, kho không biết số lượng còn lại và người bán hàng không biết hàng nào có thể hứa cho khách. Ta sẽ theo dấu chứng từ, trạng thái và dữ liệu chủ qua các phân hệ.

## Từ cách cũ đến cách hiện đại

Các bảng tính riêng giúp từng phòng làm việc ngay, nhưng cùng mặt hàng có thể tồn tại nhiều mã và nhiều nghĩa. ERP tích hợp quy trình bằng các dữ liệu chủ và các tham chiếu có kiểm soát. Phần mềm có thể dùng chung một nền hoặc có các mô-đun tích hợp qua hợp đồng. Với cả hai cách, cần xác định ai sở hữu dữ liệu, quy tắc theo pháp nhân và trạng thái nào thuộc chứng từ nào. Tích hợp có giá trị khi số liệu có thể truy ngược đến nghiệp vụ, thay vì chỉ sao chép nhiều bản sang một màn hình.

## D01.01 — Cấu trúc doanh nghiệp và dữ liệu chủ

**Nguồn cấp mục.** [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

Trước khi ghi chứng từ, chuẩn hóa dữ liệu nhận diện và tìm nơi đặt quy tắc theo ngày hiệu lực. Cùng một đối tác có thể đổi địa chỉ hoặc đóng vai trò khác ở từng pháp nhân.

### D01.01.01 — Pháp nhân, chi nhánh, kỳ và tiền tệ

Pháp nhân là ranh giới tổ chức quan trọng cho nghĩa vụ tài chính trong mô hình của chương. Chi nhánh là chiều tổ chức hoặc vận hành, có thể thuộc cùng pháp nhân hoặc khác theo cách doanh nghiệp được tổ chức. Thiết kế giả định kho Bắc và Nam thuộc cùng công ty. Cùng một kho có thể có lịch làm việc riêng, trong khi kỳ và tiền tệ báo cáo thuộc sổ của công ty. Một giao dịch ngoại tệ cần lưu số gốc, đơn vị tiền, tỷ giá theo chính sách và số quy đổi, với nghĩa của từng mốc. Quyền đọc có thể theo chi nhánh, còn quyền khóa kỳ cần theo phạm vi sổ. Khi phát sinh điều chuyển giữa pháp nhân, xem như luồng khác tùy hợp đồng và chính sách.

[Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

### D01.01.02 — Customer, supplier, item, UoM và cutover

Hồ sơ customer và supplier có thể bắt nguồn từ cùng một party, nhưng trạng thái tín dụng của khách và điều khoản trả tiền cho nhà cung cấp thuộc các quan hệ khác nhau. Mã item đại diện hàng được quản lý. Đơn vị mua, bán và lưu kho có thể khác. Với quy ước 1 thùng bằng 12 hộp, ghi số nhập theo đơn vị nguồn và số quy đổi về đơn vị kho, kèm quy tắc làm tròn phù hợp. Khi cutover, tạo bảng ánh xạ mã cũ sang định danh mới, phân loại bản trùng, truy được nguồn và có cách xử lý hồ sơ chưa ghép. Tách quyết định gộp hồ sơ cần người duyệt khỏi việc import có thể lặp lại.

[Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

### D01.01.03 — Quyền theo vai trò, phê duyệt và audit trail

Người nhập nhà cung cấp có thể cần quyền đề xuất tài khoản nhận tiền. Người duyệt thay đổi tài khoản và người duyệt thanh toán có thể là vai trò khác theo quy trình kiểm soát. Ràng buộc phải kiểm cả hành động, đối tượng và phạm vi pháp nhân hoặc đơn vị. Audit trail nên ghi trước/sau, người đề xuất, người phê duyệt, thời điểm, lý do, chứng từ và bản quy tắc, cùng cách chỉnh sai mà vẫn giữ lịch sử. Che hoặc giới hạn trường nhạy cảm tùy vai trò. Tình huống cần kiểm tra là người vừa sửa tài khoản nhà cung cấp có thể tự duyệt hoặc trả tiền cho hồ sơ đó hay không.

[NIST RBAC](https://csrc.nist.gov/projects/role-based-access-control) · [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst)

## D01.02 — Procure-to-pay và order-to-cash

**Nguồn cấp mục.** [Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)

Procure-to-pay theo luồng mua và phải trả. Order-to-cash theo luồng bán và phải thu. Hai luồng gặp nhau ở kho, tài chính và dữ liệu chủ nhưng có chứng từ với mục tiêu riêng.

### D01.02.01 — Requisition, PO, nhận hàng và đối chiếu ba bên

Yêu cầu mua ghi nhu cầu, budget hoặc trung tâm chi phí. Purchase order gửi cam kết hoặc đề nghị mua theo điều khoản đã duyệt. Phiếu nhận ghi số lượng và tình trạng đã nhận. Hóa đơn ghi yêu cầu thanh toán của nhà cung cấp. Đối chiếu ba bên lấy đơn mua, nhận hàng và hóa đơn làm căn cứ. Nếu đơn 100, nhận 60 và hóa đơn 100, luồng mẫu ghi ngoại lệ 40, giữ hóa đơn chờ quyết định hoặc ghi phần đủ điều kiện theo chính sách. Lần nhận tiếp theo bổ sung chứng từ có định danh riêng. Chi phí vận chuyển có thể phân bổ theo lượng, trọng lượng hoặc giá trị. Phải giữ cách tính và nguồn nếu số liệu cần kiểm chứng.

[Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)

### D01.02.02 — Báo giá, đơn bán, giao hàng và công nợ

Báo giá có thời hạn và phiên bản. Đơn bán chốt snapshot giá, địa chỉ và điều khoản. Giao từng phần cập nhật số đã giao độc lập với số đặt và số đã lập hóa đơn. Hãy theo dõi một đơn 10 hàng. Kho giao 6, phần 4 còn lại được hai bên hủy và đơn không thể coi là giao đủ 10. Công nợ phát sinh theo chính sách ghi nhận của giao dịch. Thu tiền có thể gán cho một hoặc nhiều hóa đơn, hoặc giữ dưới dạng khoản nhận chưa phân bổ. Dùng mã chứng từ liên kết điều chỉnh thay cho ghi đè và giữ lý do hủy phần còn lại.

[Odoo Purchase](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/purchase.rst) · [Odoo Sales](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/sales.rst)

### D01.02.03 — CRM, hợp đồng, SLA và dịch vụ sau bán

CRM theo lead và cơ hội đến lúc chốt hoặc thất bại. Hợp đồng có phiên bản, thời hạn và điều kiện phục vụ. Một ticket sau bán cần tham chiếu đúng sản phẩm, hợp đồng, quyền được hỗ trợ và phạm vi. SLA phải nói rõ mốc bắt đầu đo, điều kiện tạm dừng và hành động escalation. Ví dụ khách gửi ticket ngoài giờ, đồng hồ SLA trong bài mẫu bắt đầu ở giờ làm tiếp theo nếu hợp đồng dùng lịch hỗ trợ. Thu hồi quyền dịch vụ khi hết hợp đồng cần giữ những chứng từ lịch sử còn nghĩa vụ lưu.

[Odoo CRM](https://github.com/odoo/documentation/blob/19.0/content/applications/sales/crm.rst) · [Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst)

## Từ đơn mua 100 hộp đến quyết định trả tiền

Đơn PO-01 duyệt 100 hộp với giá giả lập 20.000 đồng/hộp. Phiếu nhận ghi 60 hộp. Hóa đơn đòi 2.000.000 đồng. Theo chính sách mẫu chỉ duyệt phần đã nhận, 1.200.000 đồng đủ điều kiện và 800.000 đồng chờ xác minh. Khi nhận thêm 40 hộp, kho lập phiếu nhận thứ hai. Kế toán ghép hai phiếu với cùng hóa đơn. Nếu gửi lại phiếu thứ hai, đối soát theo mã phiếu phải giữ tổng đã nhận ở 100.

## Bài thực hành và tiêu chí kiểm chứng

Lập context map cho Purchase, Warehouse, Sales, Finance và CRM. Dựng ba chứng từ cho PO 100 hộp, nhận 60, hóa đơn 100. Đổi đơn vị kho sang thùng nhưng bảo toàn tổng bằng đơn vị gốc. Viết hai nhánh giải quyết phần 40 chưa nhận, mỗi nhánh có actor, quyền, trạng thái cuối và chứng từ. Với một nhà cung cấp xuất hiện dưới hai mã cũ, ghi phương án kiểm tra trùng và bộ nhận diện sau cutover.

**Đọc cùng chương này.** [B02](#b02) · [B04](#b04) · [B08](#b08)

<a id="d02"></a>

# D02 — Kế toán, treasury và kiểm soát tài chính

**Nguồn cấp chương.** [OpenStax Financial Accounting — tác giả](https://openstax.org/details/books/principles-financial-accounting) · [IFRS Issued Standards](https://www.ifrs.org/issued-standards/list-of-standards/)

## Bài toán mở đầu

Cửa hàng nhận 60 hộp và có hóa đơn của nhà cung cấp. Vài ngày sau, ngân hàng ghi có doanh thu ròng 98.000 đồng sau khi trừ phí. Chủ cửa hàng muốn biết còn nợ bao nhiêu, đã dùng ngân sách phòng ban đến đâu và số nào được phép sửa sau kỳ khóa. Cần ba loại bằng chứng: chứng từ nguồn, bút toán cân bằng và đối soát với hệ thống bên ngoài.

## Từ cách cũ đến cách hiện đại

Ghi chép tiền thu và trả thường đủ để theo dõi tiền mặt cá nhân. Doanh nghiệp còn cần biết quyền và nghĩa vụ đã phát sinh, tài sản còn lại và lý do mỗi số dư. Double-entry dùng một mô hình cân bằng để theo nhiều tài khoản. Hệ thống hiện đại kết hợp sổ phụ, quy tắc ghi sổ, kỳ và đối soát để số liệu có thể xác minh khi phát sinh ở nhiều mô-đun.

## D02.01 — Ledger, GL và vòng kế toán

**Nguồn cấp mục.** [OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)

Journal ghi thay đổi theo nguồn và thời điểm. Báo cáo dựa trên bút toán đã được công nhận và lược đồ tài khoản có nghĩa.

### D02.01.01 — Chart of accounts, debit/credit và journal posting

Chart of accounts định nghĩa loại tài khoản và cấu trúc báo cáo. Bút toán có thể gồm nhiều dòng Nợ hoặc Có. Giả sử tiền từ PSP về ngân hàng 98.000 và phí 2.000, tổng bên Nợ của ngân hàng và chi phí lên 100.000. Có 100.000 trên tài khoản phải thu từ PSP để tất toán khoản chờ. Thuật ngữ Nợ/Có là quy ước vị trí, ảnh hưởng tăng giảm tùy loại tài khoản. Hệ thống ghi mỗi dòng cùng pháp nhân, sổ, tài khoản, số tiền theo đơn vị tiền đã quy ước, chiều nghiệp vụ và nguồn gốc. Xác nhận tổng Nợ bằng tổng Có trong phạm vi ghi sổ đã định nghĩa, rồi lưu cả bút toán nguyên tử.

[OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)

### D02.01.02 — AP/AR, accrual, kỳ, reversal và trial balance

AP quản lý phải trả theo nhà cung cấp và chứng từ. AR quản lý khoản phải thu theo khách và hạn. Sổ phụ giữ chi tiết, còn GL ghi nhận ở mức thích hợp cho báo cáo. Với accrual, nghĩa vụ có thể phát sinh trước khi chi tiền. Hóa đơn đến muộn có thể tất toán khoản đã trích nếu quy trình cho phép. Kỳ khóa ngăn ghi tự do vào giai đoạn đã lập báo cáo. Sửa sai theo chính sách bằng reversal có tham chiếu và bút toán mới. Trial balance giúp phát hiện lệch tổng; một lựa chọn sai tài khoản vẫn có thể cân, nên còn cần đối chiếu sổ phụ và chứng từ.

[OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)

### D02.01.03 — Revenue recognition, chi phí, tài sản và khấu hao

Thời điểm nhận đơn, giao hàng, xuất hóa đơn và thu tiền có thể khác. Quy định ghi nhận doanh thu và chi phí áp dụng theo chuẩn và hợp đồng, nên ví dụ cần tách các sự kiện này. Với tài sản 12.000.000 đồng, giả định giá trị còn lại bằng 0, khấu hao đường thẳng 12 tháng đủ kỳ thì lịch có thể gồm 12 khoản một triệu. Lịch là kế hoạch tính. Journal entry là việc đăng sổ cho kỳ cụ thể và có quy tắc xử lý bỏ dở, chạy lặp và điều chỉnh. Luật thay đổi phương pháp, thời điểm bắt đầu hoặc giá trị còn lại khác theo trường hợp, hãy mô hình hóa phiên bản và quyết định thay đổi.

[IFRS Issued Standards](https://www.ifrs.org/issued-standards/list-of-standards/)

## D02.02 — Tiền, ngân sách và kiểm soát

**Nguồn cấp mục.** [Odoo Accounting](https://github.com/odoo/documentation/blob/19.0/content/applications/finance/accounting.rst) · [OpenStax Managerial Accounting](https://openstax.org/details/books/principles-managerial-accounting)

Số dư sổ kế toán, số dư ngân hàng và số đã cam kết dùng ngân sách thường khác về mục đích và thời gian.

### D02.02.01 — Bank statement, đối soát, tiền mặt và ngoại tệ

Bank statement chứa chuyển động theo góc nhìn ngân hàng. Đối soát ghép mã và số tiền với ledger và phân biệt phí, thời điểm hoặc giao dịch còn chờ. Nhà cung cấp muốn nhận 100 nhưng ngân hàng ghi 98 vì phí, hoặc hai chuyển động được gom thành một khoản. Mô hình nên hỗ trợ nhiều-nhiều và yêu cầu giải thích khi match dựa vào số tiền hoặc ngày thay vì định danh chắc chắn. Với ngoại tệ, lưu số tiền nguyên tệ, số theo đồng tiền chức năng, tỷ giá và ngày. Chênh tỷ giá giữa lúc ghi nhận và thanh toán được xử lý theo chính sách báo cáo áp dụng.

[Odoo Accounting](https://github.com/odoo/documentation/blob/19.0/content/applications/finance/accounting.rst) · [OpenStax Managerial Accounting](https://openstax.org/details/books/principles-managerial-accounting)

### D02.02.02 — Budget, commitment, cost center và budget-vs-actual

Budget là hạn mức hoặc kế hoạch theo kỳ và chiều như cost center. Commitment là nghĩa vụ đã đặt hoặc giữ ngân sách, actual là khoản đã ghi theo nguồn dữ liệu báo cáo. Với PO 100, nhận và ghi actual 60, nếu commitment ban đầu là 100 và được giải phóng theo phần đã ghi, phần cam kết mở còn 40. Báo cáo cộng actual và cam kết mở theo chính sách để tránh cộng trùng. Khi đổi cost center hoặc giải phóng PO, giữ dữ liệu về thời điểm hiệu lực. Người sử dụng phải biết số nào cập nhật ngay và số nào chỉ chốt khi cuối kỳ.

[Odoo Accounting](https://github.com/odoo/documentation/blob/19.0/content/applications/finance/accounting.rst) · [OpenStax Managerial Accounting](https://openstax.org/details/books/principles-managerial-accounting)

### D02.02.03 — E-invoice, tax code, hiệu lực và audit

Hóa đơn điện tử có định danh, trạng thái phát hành và lịch sử điều chỉnh hoặc hủy riêng. Một tax code nên có phạm vi áp dụng, thời điểm hiệu lực và thông tin làm tròn theo chính sách. Lưu dữ kiện dùng để tính cùng mã phiên bản, để lần tra cứu sau tái hiện đúng kết quả. Quy trình phát hành còn phải biết nơi nhận phản hồi, trạng thái chưa rõ và cách gửi lại tránh tạo chứng từ mới ngoài ý muốn. Chuẩn trao đổi UBL giúp mô tả cấu trúc; yêu cầu pháp lý, nội dung và thủ tục áp dụng cần đọc ở phạm vi luật cụ thể.

[OASIS UBL](https://docs.oasis-open.org/ubl/os-UBL-2.3/UBL-2.3.html) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

## Lần theo 2.000 đồng phí

Bên thu hộ còn nợ cửa hàng 100.000 đồng. Sao kê ghi tăng 98.000 đồng và báo cáo PSP xác nhận phí 2.000 đồng. Bút toán trong ví dụ ghi Nợ tiền gửi 98.000, Nợ chi phí 2.000 và Có phải thu PSP 100.000. Số phải thu được tất toán. Nếu sao kê cũng là 98.000 nhưng chưa có bằng chứng về phí, giữ 2.000 là chênh lệch đang điều tra. Hai phép cộng bằng nhau chưa đủ xác nhận ý nghĩa của từng dòng.

## Bài thực hành và tiêu chí kiểm chứng

Lập bút toán cho tình huống PSP 100.000, phí 2.000 và tiền ròng 98.000. Thử một reversal trong kỳ kế tiếp và kiểm tra tổng Nợ/Có, số dư phải thu PSP, truy vết nguồn. Với PO 100, nhận 60, trình bày commitment mở và actual theo quy ước đã tuyên bố.

**Đọc cùng chương này.** [A03](#a03) · [B08](#b08) · [D01](#d01)

<a id="d03"></a>

# D03 — HRM, ca làm và payroll

**Nguồn cấp chương.** [HR Open Standards](https://www.hropenstandards.org/) · [ILO International Labour Standards](https://www.ilo.org/international-labour-standards)

## Bài toán mở đầu

Nhân viên Bình làm ca từ 22:00 đến 05:00 hôm sau, tức 7 giờ. Bản công đã khóa thứ hai, nhưng chỉnh sửa được duyệt thứ tư. Phòng lương phải tái hiện dữ liệu đã dùng, đồng thời tính phần điều chỉnh theo chính sách. Để làm được, hệ giữ riêng lịch, sự kiện chấm công, kỳ lương và thời điểm hiệu lực của hợp đồng.

## Từ cách cũ đến cách hiện đại

Hồ sơ giấy và bảng tính đủ linh hoạt cho đội nhỏ. Khi nhân sự chuyển đơn vị, cùng một thay đổi xuất hiện trong nhiều bảng, quyền và trạng thái lệch nhau. HRIS quản lý vòng đời và có ngày hiệu lực. Payroll cần thêm snapshot nguồn, phiên bản quy tắc và lịch sử điều chỉnh để lần tính ở hai thời điểm có thể giải thích.

## D03.01 — Employee lifecycle và quản lý lực lượng lao động

**Nguồn cấp mục.** [HR Open Standards](https://www.hropenstandards.org/)

Hồ sơ nhân sự mô tả quan hệ theo thời gian. Lịch và dữ kiện thực tế về công phải có đường truy xuất độc lập.

### D03.01.01 — ATS, employee master, hợp đồng và cơ cấu tổ chức

ATS theo dõi ứng viên, vị trí tuyển và các bước tuyển. Khi nhận việc, tạo employee master hoặc hợp đồng lao động theo quy trình onboarding. Định danh ứng viên và nhân viên có thể tham chiếu nhưng không nên mặc định dùng cùng quyền lưu và xem. Chuyển đơn vị cần bản ghi hiệu lực với ngày bắt đầu và kết thúc rõ. Nếu ngày hiệu lực là đầu tháng sau, báo cáo hôm nay cần xem cấu trúc cũ dù tương lai đã lập kế hoạch. Tách manager, cost center và chức danh nếu chúng đổi độc lập. Hợp đồng và phụ lục giữ bản đã phê duyệt.

[HR Open Standards](https://www.hropenstandards.org/)

### D03.01.02 — Roster, attendance, leave, OT và phê duyệt

Roster là ca dự định. Attendance là sự kiện hoặc khoảng thời gian thực tế, có thể thiếu lượt vào/ra. Leave và OT có đề nghị, thẩm quyền và các phiên bản xét duyệt. Ca qua nửa đêm cần một định danh ca, múi giờ và quy tắc phân bổ ngày. Tránh dùng ngày của mỗi event làm mã ca. Khi chỉnh sau khóa, giữ nguyên snapshot đã phát hành và ghi bản điều chỉnh với nguồn, ngày xác nhận và chính sách lập delta, thay vì sửa dữ liệu mà payroll trước đó đã dùng.

[Odoo Attendances](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/attendances.rst) · [ILO International Labour Standards](https://www.ilo.org/international-labour-standards)

### D03.01.03 — Performance, talent, benefits và offboarding

Performance record và quyền truy cập hồ sơ độ nhạy cao có thời hạn và đối tượng riêng. Talent planning phân tích kỹ năng hoặc vị trí tiềm năng, không phải hồ sơ vai trò được cấp hệ thống. Benefits có điều kiện theo quan hệ lao động và kỳ. Trong offboarding, ngày nghỉ theo hợp đồng, ngày làm cuối và thời điểm thu hồi quyền có thể khác. Lập bảng phụ thuộc cho bàn giao, tài sản, hồ sơ và tài khoản. Xác định quyền nào cần thu hồi sớm, bản ghi nào được lưu do nghĩa vụ và ai có thể đọc sau khi nhân viên rời tổ chức.

[HR Open Standards](https://www.hropenstandards.org/)

## D03.02 — Tính lương và phát hành kết quả

**Nguồn cấp mục.** [Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

Payroll chuyển dữ kiện đã chốt thành dòng thu nhập, khấu trừ và nghĩa vụ. Tách kết quả đã phát hành khỏi lần tính mô phỏng.

### D03.02.01 — Gross-to-net, kỳ lương, earning, deduction và rounding

Gross-to-net bắt đầu từ thu nhập theo hợp đồng và sự kiện đủ điều kiện. Một payslip chứa dòng earning, deduction, khoản đóng và tổng. Mỗi dòng cần công thức hoặc mã rule, giá trị đầu vào, đơn vị và chỗ làm tròn. Với fixture 100 đơn vị, phụ cấp 20 và khấu trừ 17, mô hình đơn giản cho net 103 trước khoản khác. Một phép làm tròn trên từng dòng có thể khác kết quả làm tròn cuối. Chỉ rõ đơn vị tiền, chính sách làm tròn và cách bù phần lẻ nếu từng dòng được đối chiếu.

[Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

### D03.02.02 — Thuế, bảo hiểm và quy tắc lao động theo nơi áp dụng

Thuế, bảo hiểm, lương làm thêm và quy tắc lao động thay đổi theo nơi áp dụng, pháp nhân và ngày. Lưu loại quy tắc, nguồn, ngày hiệu lực, đơn vị, phạm vi và trạng thái phê duyệt. Khi sửa quy tắc, tạo phiên bản mới và dùng fixture ở hai phía ngày biên, chẳng hạn kỳ cuối năm và kỳ đầu năm sau. Khi có ca truy hồi, mô tả quy tắc căn cứ theo ngày làm, ngày thanh toán hay ngày tính theo yêu cầu thực tế. Tình huống trong sách dùng giả định và tách khỏi tư vấn pháp lý.

[Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

### D03.02.03 — Retro-pay, payout, payslip và GL posting

Retro-pay tính lại theo nguồn dữ kiện cập nhật và định nghĩa một delta so với số đã phát hành. Dùng mã kỳ, employee và phiên bản kết quả để chống ghi trùng. Payout là lệnh chi có trạng thái riêng; payslip giải thích điều được tính; GL posting ghi nhận nghĩa vụ theo thiết kế kế toán. Đối soát ba luồng để một lần chạy lại có thể xác nhận số cần trả bổ sung, số đã gửi ngân hàng và số đã hạch toán. Một khoản bị ngân hàng trả lại có thể cần lệnh chi mới mà giữ nguyên trace tới nghĩa vụ ban đầu.

[Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

## Trả phần chênh sau khi đã khóa công

Giả sử ca SHIFT-01 đã ghi nhận 7 giờ với đơn giá giả lập 80.000 đồng/giờ. Sau khóa kỳ, điều chỉnh ADJ-01 xác nhận thêm 30 phút ở cùng đơn giá. Bản đã phát hành vẫn thể hiện 560.000 đồng. Kết quả tính lại là 600.000 đồng, nên kỳ điều chỉnh có dòng bổ sung 40.000 đồng trước các khoản khác. Dùng ADJ-01 làm tham chiếu để hai lần nhập cùng chứng từ chỉ tạo một nghĩa vụ bổ sung.

## Bài thực hành và tiêu chí kiểm chứng

Trace `SHIFT-01` qua schedule, raw punch, timesheet khóa, điều chỉnh và payroll. Tạo một dự toán trước/sau, chỉ ra dòng chênh và quy tắc. Chạy lại cùng bản điều chỉnh và xác nhận delta chỉ được công nhận một lần; đưa dữ kiện qua bút toán cùng mã nguồn.

**Đọc cùng chương này.** [B02](#b02) · [D01](#d01) · [D02](#d02)

<a id="d04"></a>

# D04 — E-commerce, marketplace, POS và subscription

**Nguồn cấp chương.** [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [GS1 Standards](https://ref.gs1.org/standards/)

## Bài toán mở đầu

Khách thấy áo có hai cỡ và mua cỡ M qua web. Hàng được hứa từ hai địa điểm. Sau khi giao phần đầu, khách muốn đổi hàng ở quầy. Cửa hàng cần giữ giá lúc mua, biết đơn nào đang phục vụ và hoàn đúng phần đã thu. Chương này ghép catalog, tồn, thanh toán và phương thức bán qua cùng một đơn.

## Từ cách cũ đến cách hiện đại

POS cục bộ đồng hành với quầy và một kho. Cửa hàng trực tuyến cần thêm tìm kiếm, báo giá và checkout. Khi có nhiều kênh, hệ quản lý đơn phải phân phối lời hứa giao và đối soát tồn. Marketplace và subscription thêm quan hệ tài chính riêng, nhiều bên hoặc nhiều kỳ.

## D04.01 — Catalog, giá và trải nghiệm mua

**Nguồn cấp mục.** [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

Catalog tổ chức thứ có thể tìm, hiển thị hoặc bán. Checkout xác lập cam kết dựa trên phiên bản giá, hạn mức hàng và kết quả thanh toán.

### D04.01.01 — Product, variant, taxonomy, PIM và search

Product biểu diễn một mặt hàng theo cách khách tìm kiếm. Variant biểu diễn cấu hình như cỡ và màu. SKU nhận diện đơn vị có thể quản lý tồn trong mô hình doanh nghiệp. Listing theo kênh có tiêu đề, hình, quốc gia bán hoặc ngôn ngữ khác dù cùng SKU. PIM giữ mô tả và dữ liệu chủ hữu ích cho kênh. Index tìm kiếm có thể tạo từ PIM và giá bán, cập nhật với độ trễ. Trước khi checkout, xác nhận tồn và giá tại nguồn có thẩm quyền thay vì dựa hoàn toàn vào kết quả tìm kiếm.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

### D04.01.02 — Pricing, promotion, cart và tax quote

Giỏ hàng là ý định còn thay đổi trong khi báo giá có giả định và thời hạn. Promotion có thứ tự áp, điều kiện và cách chia ưu đãi theo dòng. Thuế có thể phụ thuộc địa chỉ, nhóm hàng và quy định, nên kết quả quote cần nêu dữ kiện nguồn. Tại thời điểm xác nhận đơn, lưu snapshot số lượng, giá đơn vị, ưu đãi, thuế và đơn vị tiền. Khi khách thay địa chỉ hoặc quote hết hạn, thể hiện giá thay đổi trước khi cam kết. Nếu hoàn một sản phẩm thuộc ưu đãi chung, tính theo cách phân bổ đã ghi để đối soát.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

### D04.01.03 — Checkout, reservation, order và fulfillment

Checkout kiểm thông tin nhận, tạo reservation theo TTL, xác nhận ý định thanh toán và tạo trạng thái đơn phù hợp. Phần việc qua nhiều hệ thống có thể hoàn thành riêng. Nếu PSP đã xác nhận nhưng reservation hết hạn, hệ thống nên vào một nhánh vận hành có rõ người xử lý, kiểm tra lại hàng hoặc hoàn theo chính sách. OMS phân việc fulfillment theo kho, khả năng cấp, chi phí và thời hạn. Dùng định danh khác nhau cho đơn, lần tiếp nhận thanh toán và đợt giao để một phần hoàn thành vẫn giải thích được.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql)

## D04.02 — Vận hành bán lẻ và mô hình thương mại

**Nguồn cấp mục.** [Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [Stripe Billing](https://docs.stripe.com/billing)

Kênh bán tạo khác biệt trải nghiệm. Giữ chuẩn dữ liệu chung cho đơn, trả và nghĩa vụ để lần theo kết quả ở mọi kênh.

### D04.02.01 — POS, omnichannel, return và exchange

POS xử lý quầy, tiền mặt, thiết bị và khả năng giao dịch gián đoạn. Omnichannel cho phép mua và trả qua nhiều kênh nếu chính sách cho phép, đồng thời làm rõ hệ thống nào nhận hàng trả và hệ nào phát refund. Với trả tại quầy đơn online, liên kết dòng gốc, vị trí hàng trả, tình trạng kiểm định và quyết định có đưa lại vào tồn bán hay không. Exchange có thể mô hình thành return cùng đơn mới hoặc quy trình chuyên biệt, nhưng cả chênh tiền và movement cần có hồ sơ.

[Shopify Admin GraphQL](https://shopify.dev/docs/api/admin-graphql) · [Stripe Billing](https://docs.stripe.com/billing)

### D04.02.02 — Marketplace, supplier payout, fee và dispute

Marketplace giữ quan hệ giữa người mua, platform và bên bán. Thu 100.000 không có nghĩa trả toàn bộ 100.000 cho bên bán. Lưu gross, phí, khoản giữ, refund và nghĩa vụ trả theo hợp đồng. Một shipment thất bại có thể hoãn hoặc thay đổi payout, và dispute bổ sung kiểm soát riêng. Bảng đối soát dùng mã đơn, mã người bán, currency, mã payout và kỳ. Nếu có nhiều người bán cùng một giỏ, phân tách dòng và xác định ai chịu phí hoặc refund trước khi chốt trạng thái.

[Stripe Connect](https://docs.stripe.com/connect)

### D04.02.03 — Subscription, proration, usage và dunning

Subscription tách vòng đời gói, hóa đơn và lần thử thanh toán. Với fixture 30 ngày và nâng từ 100 lên 160 tại mốc còn đúng 15 ngày, một quy ước tính theo ngày cho chênh 30, trước thuế và điều chỉnh khác. Hệ thống thật cần chốt thời gian, kỳ, cách làm tròn, discount và khoảnh khắc áp quyền tính năng. Usage-based billing cần event có ID, version và cutoff. Dunning là quy trình theo dõi và thử thu lại, có thể ảnh hưởng entitlement theo chính sách đã công bố.

[Stripe Billing](https://docs.stripe.com/billing)

## Chia một khoản giảm giá khi khách trả một món

Đơn có hai dòng giá 60.000 và 40.000 đồng. Theo chính sách giả lập, voucher 10.000 đồng được phân bổ theo giá trị, thành 6.000 và 4.000 đồng. Khách đã trả 54.000 và 36.000 đồng cho từng dòng. Khi trả dòng thứ hai tại quầy, nhân viên tra snapshot của đơn để đề xuất hoàn 36.000 đồng. Mức giá ở quầy hôm nay và tình trạng hàng nhận lại được ghi riêng.

## Bài thực hành và tiêu chí kiểm chứng

Trace `ORD-01` xuyên catalog, giá, reservation, fulfillment và refund. Tạo ca hàng hết sau thanh toán và đổi tại POS. Ở mỗi bước ghi nguồn trạng thái và trường nào nằm trong snapshot. Tính thử nâng gói giữa kỳ rồi giải thích từng dòng hóa đơn.

**Đọc cùng chương này.** [B04](#b04) · [B05](#b05) · [D01](#d01) · [D02](#d02)

<a id="d05"></a>

# D05 — Warehouse, tồn kho và logistics

**Nguồn cấp chương.** [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/) · [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview)

## Bài toán mở đầu

Kho nhận một lô có 100 hộp, 20 chờ kiểm định, 15 đã giữ cho đơn, và một phần chuẩn bị chuyển kho. Quản lý hỏi lượng thực tế đang ở kho, lượng có thể bán, và khách nào nhận một hộp thuộc lô cần thu hồi. Mỗi câu hỏi dùng các trạng thái và dữ kiện khác nhau.

## Từ cách cũ đến cách hiện đại

Kiểm đếm cuối ca có thể đủ khi một người thay đổi tồn. Khi nhiều đơn dùng cùng lượng hàng, cập nhật vào một cột tổng làm mất thông tin vị trí, thời điểm và nguồn. WMS ghi movement và trạng thái có thể đối soát. Khi cần truy xuất xuyên đối tác, chuẩn chia sẻ sự kiện giúp hiểu cùng một sự chuyển động qua nhiều hệ thống.

## D05.01 — WMS, inventory ledger và truy xuất

**Nguồn cấp mục.** [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

WMS theo vật lý và điều kiện sử dụng của vật tư. Inventory ledger mô tả thay đổi và giữ dấu vết của điều chỉnh.

### D05.01.01 — Warehouse, zone, bin, barcode, lot và serial

Warehouse bao gồm khu vực, zone và bin. SKU cho biết loại vật phẩm; lot nhận diện nhóm có lịch sử chung, serial nhận diện một đơn vị. Barcode là cách mã hóa thông tin, nên rõ mã mang ID sản phẩm, lot, serial hay địa điểm. Tồn vật lý là thứ đang ở phạm vi xét. Với fixture 100 hộp, 20 cách ly và 15 giữ cho đơn trong nhóm đủ điều kiện, còn 65 có thể cấp mới nếu không có ràng buộc khác. Hàng đang vận chuyển có thể nằm ở vị trí logic riêng. Một báo cáo luôn cần scope, thời điểm và công thức.

[Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.01.02 — Receiving, QC, putaway, pick/pack/ship và FEFO

Khi nhận, đối chiếu PO hoặc ASN, số lượng, lot, hạn và tình trạng. QC có thể đưa lô vào quarantine cho đến quyết định. Putaway chuyển hàng sang bin có điều kiện phù hợp. Khi cấp, FEFO chọn hạn hết sớm nhất trong số hàng đủ điều kiện theo chính sách. Hàng cách ly hoặc không đáp ứng số ngày sử dụng còn lại không được phân bổ dù hạn sớm. Pick tách khỏi pack và ship để dễ giải thích một thùng đang ở khu đóng gói nhưng chưa bàn giao. Ghi định danh người hoặc tác vụ và dấu hiệu thiết bị ở các điểm cần.

[Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.01.03 — Cycle count, transfer, adjustment, returns và recall

Cycle count chụp tình trạng tại thời điểm hoặc đặt quy tắc xử lý movement đồng thời. Nếu sổ ghi 12 nhưng kiểm 11, điều chỉnh cần lý do, người duyệt và bằng chứng, đồng thời giữ số cũ. Transfer có xuất, in-transit và nhận, có thể phát sinh chênh. Return cần kiểm lot và chất lượng trước khi đưa hàng lại tồn bán. Để recall, truy ngược nguồn nhận và truy xuôi nơi đã ship, đồng thời ghi phạm vi thiếu dữ liệu. Một sự kiện điều chỉnh có thể tác động số lượng nhưng vẫn cần bảo toàn lịch sử truy xuất.

[Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## D05.02 — Supply chain, carrier và giao nhận

**Nguồn cấp mục.** [ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

Logistics nối kho với vận chuyển, khách và đối tác. Handoff cần dữ liệu đủ xác nhận bàn giao và xử lý ngoại lệ.

### D05.02.01 — Demand/supply planning, lead time và safety stock

Forecast ước tính nhu cầu từ quá khứ và điều kiện tương lai. Đơn đặt là tín hiệu khác với dự báo. Lead time đo khoảng cần để nguồn cung đến và sẵn sàng. Safety stock hấp thụ biến động theo mức dịch vụ và chi phí giữ. Nếu nhu cầu trung bình 10/ngày, lead time 5 ngày và buffer cố định 20 trong bài tập, điểm đặt thêm giả lập là 70. Dữ liệu thực tế cần kiểm tra stockout làm mất tín hiệu, độ lệch dự báo, mùa vụ và thời gian nhận sau kiểm định.

[ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.02.02 — ASN, carrier routing, cross-dock và proof of delivery

ASN cung cấp dự kiến chứa gì và khi nào tới, để kho chuẩn bị cửa nhận và kiểm. Carrier routing dựa trên tải, vị trí, thời gian cam kết và ràng buộc phương tiện. Cross-dock chuyển hàng từ nhận sang bàn giao khác với ít hoặc không có lưu tại bin, nhưng vẫn cần xác nhận nguồn và đích. Proof of delivery là bằng chứng giao theo phạm vi hợp đồng, có thể thiếu hoặc tranh chấp. Khi dữ liệu scan và báo cáo carrier khác nhau, giữ quan sát theo nguồn và dùng quy trình xử lý thay vì ghi đè trực tiếp.

[ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

### D05.02.03 — Last-mile, reverse logistics và exception management

Last-mile nối vận chuyển với người nhận cuối, nơi có nhiều trạng thái thực tế như địa chỉ sai, khách vắng hoặc kiện hỏng. Tạo sự kiện thất bại có mốc, nguyên nhân và hành động kế tiếp. Reverse logistics theo dõi hàng đi ngược, người chịu trách nhiệm, kiểm định và số tồn sau kiểm. Nếu carrier gửi trạng thái giao hai lần, inventory movement hoặc đơn hoàn phải chống tác động lặp. Tách thông báo cho khách khỏi sự kiện nội bộ, có quy tắc đồng bộ khi trạng thái đến muộn.

[ASCM SCOR Digital Standard](https://www.ascm.org/corporate-transformation/standards-tools/scor-ds/) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## Đối soát ba con số trên cùng một kệ

Nhận 100 hộp, giữ 20 hộp chờ kiểm định và dành 15 hộp đạt chuẩn cho đơn A. Tồn khả dụng là 65. Khi giao 10 hộp cho A, tồn vật lý còn 90, lượng dành cho A còn 5 và lượng khả dụng vẫn là 65. Khách trả lại 2 hộp cần kiểm định. Tồn vật lý lên 92, nhóm chờ kiểm lên 22, khả dụng vẫn 65. Dấu vết trả hàng giải thích vì sao số đếm trên kệ tăng mà màn hình bán hàng chưa tăng.

**Bảng D05-1. Số hộp sau từng nghiệp vụ.** Mỗi hộp chỉ thuộc một trong ba nhóm khả dụng, giữ cho đơn hoặc chờ kiểm.

| Sau nghiệp vụ | Vật lý | Chờ kiểm | Giữ cho A | Khả dụng |
| --- | ---: | ---: | ---: | ---: |
| Nhận lô và cách ly 20 | 100 | 20 | 0 | 80 |
| Giữ 15 cho A | 100 | 20 | 15 | 65 |
| Giao 10 từ phần đã giữ | 90 | 20 | 5 | 65 |
| Nhận lại 2 vào nhóm chờ kiểm | 92 | 22 | 5 | 65 |

## Bài thực hành và tiêu chí kiểm chứng

Vẽ ledger cho nhận 100, cách ly 20, đặt giữ 15, giao 10 và trả lại 2 trong nhóm đã giao. Trình bày lượng vật lý, khả dụng và các trạng thái tại từng mốc. Dựng một ca transfer thiếu hàng và một ca recall truy được khách, kho và phiếu nguồn.

**Đọc cùng chương này.** [B08](#b08) · [D01](#d01) · [D04](#d04)

<a id="d06"></a>

# D06 — Manufacturing, MES, chất lượng và quản lý tài sản

**Nguồn cấp chương.** [ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [Odoo Manufacturing](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/manufacturing.rst)

## Bài toán mở đầu

Nhà máy đang chạy lệnh M01, nhưng kỹ sư phát hành BOM mới và công nhân báo một lô đầu vào bị lỗi. Chương này theo dấu từ kế hoạch vật tư đến lệnh thực tế và truy xuất chất lượng.

## Từ cách cũ đến cách hiện đại

Bảng định mức và lịch thủ công giữ được việc ở một dây chuyền nhỏ. MRP quy chiếu nhu cầu với vật tư và thời gian. MES ghi thực tế tại xưởng, tạo khả năng so sai lệch và truy nguồn với ERP.

## D06.01 — Hoạch định và thực thi sản xuất

**Nguồn cấp mục.** [ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [Odoo Manufacturing](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/manufacturing.rst)

Mỗi cấp hoạch định và thực thi giữ phiên bản, số lượng và dấu vết riêng. Đối chiếu các cấp bằng lệnh và mã lô.

### D06.01.01 — BOM, routing, work center, MRP và capacity

BOM liệt kê thành phần và định mức, routing liệt kê chuỗi thao tác, work center biểu diễn nơi và năng lực xử lý. MRP phân rã nhu cầu qua BOM, xét tồn, đơn mua và lead time. Capacity planning kiểm chỗ làm, người và thời gian. Khi BOM phiên bản 2 được phát hành, giữ phiên bản 1 cho những lệnh đã cam kết theo chính sách, hoặc tạo quyết định đổi có kiểm tác động. Nếu mọi lệnh luôn đọc BOM mới nhất thì không còn giải thích được vật liệu đã cấp hôm qua.

[ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [Odoo Manufacturing](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/manufacturing.rst)

### D06.01.02 — Work order, WIP, consumption, scrap và costing

Work order ghi việc phải làm, trạng thái và số thực tế. WIP là khối lượng hoặc giá trị giữa các công đoạn theo mô hình. Nếu kế hoạch 10 kg, cấp 11, thành phẩm dùng 9 và scrap 2, ghi consumption và scrap theo loại, nguồn và ca. Costing so mức chuẩn, lượng lao động hoặc overhead với dữ kiện thực tế theo quy tắc. Lúc điều chỉnh cần giữ số đã báo và deltas để phát hiện nguyên nhân.

[ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [Odoo Manufacturing](https://github.com/odoo/documentation/blob/19.0/content/applications/inventory_and_mrp/manufacturing.rst)

### D06.01.03 — QC, CAPA, maintenance, OEE và genealogy

QC lưu mẫu kiểm và quyết định cách ly. CAPA quản lý sửa nguyên nhân và ngăn lặp theo quy trình. Maintenance ghi lịch và sự cố; OEE thường phân tích availability, performance và quality với công thức, lịch và giả định đã đặt. Genealogy nối lot thành phần, công đoạn và lô sản phẩm. Khi lỗi, khoanh vùng theo movement và lệnh, rồi xác nhận trường hợp không đủ dữ liệu thay vì suy đoán sản phẩm bị ảnh hưởng.

[ISA-95](https://www.isa.org/standards-and-publications/isa-standards/isa-95-standard) · [GS1 EPCIS Standard](https://ref.gs1.org/standards/epcis/)

## Đổi định mức khi lệnh sản xuất đang chạy

M01 được phát hành để sản xuất 10 sản phẩm, dùng BOM v1 cần 2 kg nguyên liệu mỗi sản phẩm. V2 giảm xuống 1,8 kg. Nếu M01 vẫn theo v1 và thực dùng 21 kg, chênh lệch so với kế hoạch đã duyệt là +1 kg. Lấy v2 để hồi tính sẽ báo sai thành +3 kg. Ghi phiên bản trên lệnh cho phép kiểm vì sao hai báo cáo cho hai số, rồi xác định có quyết định thay đổi lệnh hay chưa.

## Bài thực hành và tiêu chí kiểm chứng

Dựng lệnh dùng BOM v1, phát hành v2, nhập sự kiện scrap và tìm đầu ra từ một lot lỗi. Báo planned, actual và variance.

**Đọc cùng chương này.** [D01](#d01) · [D02](#d02) · [D05](#d05)

<a id="d07"></a>

# D07 — Fintech, thanh toán, ví và đối soát

**Nguồn cấp chương.** [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [PCI SSC Document Library](https://www.pcisecuritystandards.org/document_library/)

> Sau chương này, bạn có thể theo dấu một khoản thanh toán từ yêu cầu đến đối soát, lập state machine cho những trạng thái có thể lệch nhau và xác định bằng chứng của mỗi lần ghi nhận tiền.

## Bài toán mở đầu

Đơn `ORD-01` có số phải trả là 100.000 đồng. Ứng dụng gửi yêu cầu thanh toán và hết thời gian chờ. Khách chưa biết tiền có bị giữ hoặc trừ hay chưa. Hệ thống nhận webhook xác nhận sau đó hai lần. Cuối ngày, PSP báo giao dịch 100.000 đồng, phí 2.000 đồng và số tiền ròng là 98.000 đồng. Người trực phải trả lời ba câu khác nhau. Đơn đã hoàn tất thanh toán chưa? Một hiệu ứng kinh tế hay hai đã xảy ra? Khoản ngân hàng ghi có khớp với nghĩa vụ dự kiến hay chưa? Trả lời được cả ba cần phân biệt đối tượng và bằng chứng.

## Từ tiền mặt và batch đến thanh toán có phản hồi liên tục

Với tiền mặt tại quầy, giao hàng và nhận tiền có thể diễn ra gần nhau. Khi bán từ xa, người mua, người bán, ngân hàng và nhà cung cấp dịch vụ cập nhật ở các hệ thống khác nhau. File batch giúp trao đổi và đối soát nhiều giao dịch theo kỳ, nhưng thông tin đến chậm. API giảm thời gian nhận phản hồi, webhook cho hệ thống biết khi trạng thái đổi. Dù dùng giao diện thời gian thực, trạng thái của giao dịch, phần hàng, bút toán và tiền thực về vẫn có thể đến ở những thời điểm khác nhau. Thiết kế hữu ích giữ từng trạng thái và nối chúng bằng định danh đối soát.

## D07.01 — Luồng thanh toán và bảo vệ thông tin

**Nguồn cấp mục.** [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents) · [EMVCo Technologies](https://www.emvco.com/emv-technologies/)

### D07.01.01 — Gateway, PSP, acquirer, issuer, card và QR

Một bên bán thu tiền từ khách. Gateway cung cấp điểm tích hợp nhận yêu cầu thanh toán. PSP (payment service provider) có thể gom nhiều chức năng như tiếp nhận, định tuyến, xử lý và cung cấp báo cáo. Trong luồng thẻ, acquirer phục vụ bên bán hoặc phía chấp nhận thẻ. Issuer là bên phát hành công cụ thanh toán cho khách. Các vai trò logic có thể do cùng một tổ chức hoặc nhiều tổ chức thực hiện. Sơ đồ phải tách vai trò để có thể giải thích ai quyết định, ai nhận thông điệp và ai chịu trách nhiệm đối với số liệu.

QR là một cách chuyển thông tin khởi tạo, chẳng hạn định danh bên nhận và dữ liệu giao dịch, tùy chuẩn hoặc hệ thống. Hãy tách bước quét mã khỏi rail dùng để chuyển tiền và khỏi thời điểm hoàn tất. Khi thiết kế tích hợp, giảm dữ liệu thanh toán nhạy cảm đi qua các bước do ứng dụng kiểm soát, mô tả bên nào lưu hoặc xử lý, rồi xác nhận nghĩa vụ với bên vận hành và tiêu chuẩn áp dụng. [EMVCo — Technologies](https://www.emvco.com/emv-technologies/) · [PCI SSC — Document Library](https://www.pcisecuritystandards.org/document_library/)

### D07.01.02 — Authorize, capture, settle, refund và chargeback

Trong một luồng thẻ có authorize và capture tách biệt, authorization là quyết định cho phép giao dịch theo điều kiện của rail, thường có giữ hạn mức hoặc số tiền. Capture xác nhận khoản cần thu theo điều kiện đã được cho phép. Một số sản phẩm gộp hai bước hoặc có chính sách khác về số lần capture và hạn xử lý. Clearing thiết lập hoặc trao đổi các nghĩa vụ. Settlement hoàn tất việc chuyển tiền giữa các bên theo cơ chế rail. Sau đó, payout có thể chuyển số tiền ròng từ bên cung cấp dịch vụ về tài khoản nhận của merchant.

Refund là một hành động hoàn tiền có tham chiếu đến giao dịch gốc. Chargeback thuộc quy trình tranh chấp và có thể có tác động đến số dư hoặc khoản phải trả. Tùy rail, biểu diễn các nhánh bằng các đối tượng khác nhau. Trong mô hình của chương, payment attempt giữ kết quả authorize/capture, refund là bản ghi có số tiền và trạng thái riêng, còn dispute có timeline và chứng cứ. Một cột `order.status` khó cung cấp đủ thông tin để đối soát các trạng thái này. [Stripe — Payment Intents](https://docs.stripe.com/payments/payment-intents)

### D07.01.03 — Idempotency, duplicate webhook và reconciliation

Khi callback ứng dụng báo timeout, ghi trạng thái “chưa xác định kết quả” và tìm bằng chứng tiếp theo qua truy vấn, webhook hoặc báo cáo. Tạo `payment_attempt_id` cho một ý định nghiệp vụ cụ thể. Nếu phải gửi lại cùng thao tác bên PSP, dùng cùng khóa idempotency theo hợp đồng của PSP và bảo toàn nội dung yêu cầu. Cần phân biệt một lần thử lại do đường truyền lỗi với một lần thanh toán mới theo chủ ý của khách.

Đầu nhận webhook cần kiểm tra chữ ký theo yêu cầu của nhà cung cấp, lưu định danh sự kiện, rồi xử lý có thể chạy lại. Nếu hai event khác mã cùng xác nhận một capture, chỉ chống trùng theo mã event vẫn có thể ghi nhận tiền hai lần. Bảo vệ nghiệp vụ bằng khóa duy nhất hoặc kiểm tra chuyển trạng thái dựa trên mã capture có thẩm quyền, trong cùng transaction với tác động ở DB. Giữ dữ liệu sự kiện đủ để điều tra nhưng giới hạn quyền và thời gian lưu theo chính sách. [Stripe — Idempotent Requests](https://docs.stripe.com/api/idempotent_requests) · [Stripe — Webhooks](https://docs.stripe.com/webhooks)

Trong ca mở đầu, đối chiếu mã tham chiếu, tiền tệ, số gộp, phí, tiền ròng, trạng thái và ngày ghi có. Khoản 98.000 đồng có thể khớp hoàn toàn khi phí 2.000 đồng đã được xác minh. Xếp chênh lệch theo loại, chẳng hạn thiếu bản ghi, sai số tiền, sai tiền tệ, khác kỳ hoặc trạng thái còn chờ. Mỗi chênh lệch cần hành động tiếp theo, người chịu trách nhiệm và bằng chứng đóng.

## D07.02 — Ví, chuyển tiền và kiểm soát rủi ro

**Nguồn cấp mục.** [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [FATF Recommendations](https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html)

### D07.02.01 — Wallet, balance availability, limit và payout

Số dư đã ghi nhận (posted balance) lấy từ các bút toán đã được công nhận theo chính sách sản phẩm. Số dư khả dụng (available balance) dùng để quyết định khách có thể cam kết thêm bao nhiêu. Ví dụ giả lập có 120.000 đồng đã ghi nhận, 30.000 đang giữ và 10.000 chưa khả dụng. Nếu hai khoản giảm khả dụng này thuộc hai nhóm không chồng lấp, số khả dụng là 80.000 đồng. Khi khoản giữ được dùng để ghi nợ, hệ thống cập nhật khoản giữ và số dư theo một quy trình nhất quán để tránh tính giảm hai lần. Dữ liệu mỗi sản phẩm nên kèm định nghĩa công thức và nguồn số liệu.

Giới hạn giao dịch có thể phụ thuộc khách, phương thức, chu kỳ và luật áp dụng. Hạn mức cùng số tiền giữ phải được kiểm tra và cập nhật trong ranh giới ghi phù hợp để hai yêu cầu đồng thời không cùng tiêu một khoản tiền. Sau khi payout được yêu cầu, còn cần theo dõi xác nhận, khoản trả lại và mã bên ngoài. Dùng bút toán bù cho thay đổi đã ghi nhận để giữ đường kiểm tra lịch sử. [Stripe — Connect](https://docs.stripe.com/connect) · [ISO 20022 — Message Definitions](https://www.iso20022.org/iso-20022-message-definitions)

### D07.02.02 — Thanh toán tức thời, clearing và settlement

Một lệnh chuyển tiền nội bộ có mã `transfer_id`. Khi gửi qua rail, nó có thể phát sinh nhiều message với vòng đời riêng. Lưu mã message, mã liên kết, mốc thời gian và loại phản hồi để xác định thông điệp nào là nhận yêu cầu, xác nhận xử lý hoặc thông báo kết quả. ISO 20022 cung cấp mô hình và các định nghĩa thông điệp theo miền. Profile của từng rail quy định thông điệp nào dùng, trường nào bắt buộc, trạng thái nào có ý nghĩa và cách xử lý thời điểm không rõ kết quả.

Một rail tức thời giảm thời gian xử lý trong phạm vi dịch vụ. Các bước kiểm soát, thông báo và đối soát của ứng dụng vẫn có lịch riêng. Nếu cửa hàng dựa vào phản hồi để giao hàng, cần ghi rõ phản hồi nào đủ bằng chứng, chính sách khi lỗi liên lạc và cách xử lý khi báo cáo sau đó khác dự kiến. FedNow minh họa một hệ thống cụ thể và không đại diện cho cơ chế pháp lý hoặc hợp đồng của mọi rail. [ISO 20022 — Message Definitions](https://www.iso20022.org/iso-20022-message-definitions) · [Federal Reserve — FedNow](https://www.frbservices.org/financial-services/fednow-service/)

### D07.02.03 — KYC/AML, fraud screening và human review

Quy trình KYC xác minh danh tính hoặc thông tin cần thiết trong phạm vi áp dụng. Kiểm soát AML theo dõi rủi ro tài chính bất hợp pháp theo chính sách của tổ chức và khung pháp lý. Fraud screening đánh giá rủi ro gian lận của hoạt động cụ thể. Một giao dịch có thể cần điều tra vì thông tin thiếu dù hệ thống chưa thấy thiệt hại. Luồng có người duyệt cần cho thấy lý do chuyển ca, dữ kiện và phiên bản quy tắc có tại thời điểm tính điểm, người quyết định và trạng thái xử lý. Dữ liệu hồ sơ nên có quyền theo vai trò, giới hạn xuất dữ liệu và thời hạn lưu theo quy định áp dụng.

Với ví dụ giả lập, chọn chính sách cho phép, tạm giữ để duyệt hoặc từ chối, rồi xác định yêu cầu phối hợp giữa ca rủi ro và payment attempt. Ghi lý do nội bộ theo mã có thể phân tích. Tách nội dung gửi cho khách theo quy định và chính sách. Yêu cầu cụ thể nào đến từ luật cần được đối chiếu với thẩm quyền, pháp nhân, sản phẩm và thời gian hiệu lực trong đợt rà kỹ thuật. [FATF — Recommendations](https://www.fatf-gafi.org/en/publications/Fatfrecommendations/Fatf-recommendations.html)

## Hai webhook, một lần nhận tiền

Lần nhận thứ nhất mang event E1 và capture C9 cho 100.000 đồng. Lần thứ hai mang E2 nhưng cũng mô tả C9. Lưu cả hai sự kiện giúp điều tra lịch gửi. Ở ranh giới ghi nhận khoản thu, khóa theo nhà cung cấp, tài khoản và mã C9 chỉ cho một tác động. Bảng đối soát kỳ này có một khoản gross 100.000, phí 2.000 và net 98.000. Nếu chỉ chống trùng bằng E1/E2, sổ có thể ghi gross 200.000 dù báo cáo provider chỉ ghi một khoản. [Stripe — Reports](https://docs.stripe.com/stripe-reports)

**Hình D07-1. Hai thông báo cùng xác nhận một khoản thu.** Nhật ký giữ cả E1 và E2. Sổ ghi một tác động theo khóa của C9. Báo cáo phía nhà cung cấp cung cấp số tiền dùng để đối soát.

```mermaid
flowchart LR
    E1["E1 xác nhận C9"] --> J["Nhật ký thông báo"]
    E2["E2 xác nhận C9"] --> J
    J --> K["Kiểm khóa khoản thu C9"]
    K --> L["Ghi nhận 100.000 đồng một lần"]
    L --> R["Đối soát"]
    P["Báo cáo: phí 2.000, ròng 98.000"] --> R
```

## Bài thực hành và tiêu chí kiểm chứng

1. Với `ORD-01`, tạo một attempt bị timeout, gửi lại với cùng idempotency key, rồi phát hai event trùng mã và một event khác mã cũng chỉ cùng capture. Kết quả kỳ vọng là một capture được ghi nhận.
2. Lập bảng đối soát gồm mã attempt, mã PSP, gross, fee, net, tiền tệ và ngày. Chứng minh vì sao 98.000 đồng tiền ròng khớp khoản thu 100.000 đồng trong fixture. Thử thiếu phí hoặc sai tiền tệ và ghi loại chênh lệch.
3. Bổ sung yêu cầu refund 25.000 đồng. Giữ lịch sử khoản thu gốc, lưu tham chiếu refund và mô tả cách phân biệt refund được yêu cầu, refund xác nhận và refund xuất hiện trong báo cáo.

**Đọc cùng chương này.** [C01](#c01) · [C05](#c05) · [D02](#d02) · [D04](#d04)

<a id="d08"></a>

# D08 — Core banking, tín dụng và open banking

**Nguồn cấp chương.** [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/) · [Open Banking UK Standards](https://standards.openbanking.org.uk/)

## Bài toán mở đầu

Khách nhận hạn mức 100 triệu, dự kiến giải ngân 60 triệu. Kênh ngân hàng trả timeout khi thực hiện lệnh. Một ngày sau, khách cho bên thứ ba quyền xem số dư. Để bảo vệ tiền và dữ liệu, hệ thống lưu riêng mốc phê duyệt, giải ngân, tác động kế toán, hợp đồng và vòng đời consent.

## Từ cách cũ đến cách hiện đại

Core banking theo batch ưu tiên xử lý theo kỳ. Khi qua nhiều kênh, cần hợp đồng online, thông tin tài khoản cập nhật theo trạng thái và quyền chia sẻ rõ. Bản đồ capability giúp tách sổ và hệ thống quyết định khỏi kênh. Chuyển đổi còn phải giữ định danh nguồn và thời điểm tính số.

## D08.01 — Tài khoản, tiền gửi và cho vay

**Nguồn cấp mục.** [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

Mô hình sản phẩm mô tả điều được phép. Core ghi trạng thái tài khoản và thực hiện lịch và bút toán đã được xác nhận.

### D08.01.01 — Customer, account, product, deposit và interest

Customer là người hoặc tổ chức có quan hệ với ngân hàng. Product mô tả điều khoản mẫu, còn account giữ quan hệ theo hợp đồng với khách và phiên bản điều khoản áp dụng. Deposit có khoản tiền, ngày giá trị, ngày đáo hạn nếu có và lãi theo quy tắc. Dữ liệu ước tính lãi khác bút toán lãi đã phát sinh. Với tài khoản có giữ tiền, số dư khả dụng khác số trên sổ theo chính sách. Nếu điều khoản lãi đổi, tài khoản cũ có thể tiếp tục theo phiên bản cũ hoặc chuyển theo hợp đồng. Mọi sai khác cần truy tới sự kiện và tài liệu áp dụng.

[BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

### D08.01.02 — Origination, underwriting, disbursement và repayment

Origination nhận hồ sơ và mục đích. Underwriting xem dữ liệu chỉ đủ theo quyền, đánh giá theo chính sách, rồi lưu quyết định và giới hạn. Phê duyệt 100 triệu có thể đi kèm điều kiện. Disbursement 60 triệu là giao dịch riêng, với kiểm trước giải ngân, khoá thao tác lặp và bằng chứng. Lịch repayment tách gốc, lãi, phí và ngày theo hợp đồng. Khi khách trả tiền, cần mô hình thứ tự phân bổ và tình huống trả trước hoặc trả thiếu, dùng một fixture công bố chính sách thay vì suy từ ví dụ sang mọi khoản vay.

[BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

### D08.01.03 — Delinquency, collections, restructuring và write-off

Delinquency dựa vào ngày chốt, khoản đến hạn, số đã phân bổ và quy tắc tolerance hoặc ngày nghỉ nếu có. Collections theo dõi hành động, cam kết trả và các ràng buộc bảo vệ khách. Restructuring có thể đổi lịch và điều khoản từ một mốc, nên giữ lịch cũ cùng lý do. Write-off là xử lý tài chính theo chính sách, các nghĩa vụ liên quan còn tùy luật và hợp đồng. Khi tính báo cáo, đừng suy từ việc xóa khỏi một số dư sang việc xóa toàn bộ lịch sử khoản vay.

[BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

## D08.02 — Liên thông ngân hàng và quản trị báo cáo

**Nguồn cấp mục.** [Open Banking UK Standards](https://standards.openbanking.org.uk/) · [Basel Committee Standards](https://www.bis.org/committees/bcbs/standards)

Mở API và báo cáo cần ranh giới dữ liệu, nguồn gốc và trách nhiệm. Cơ chế chuẩn của từng thị trường có phạm vi riêng.

### D08.02.01 — Consent, account information và payment initiation

Open banking có thể cho phép truy vấn thông tin hoặc khởi tạo thanh toán theo quyền. Một consent lưu chủ thể, bên được cấp, phạm vi, tài khoản, mục đích, hiệu lực và sự kiện thu hồi. Kênh phải kiểm tra quyền truy cập ở thời điểm dùng theo profile. Khi thu hồi, định nghĩa thời điểm ngừng dữ liệu mới, dữ liệu đã chuyển và audit. Với payment initiation, quyền tạo lệnh và bằng chứng tiến trình của rail là các đối tượng riêng. Chuẩn UK đưa ví dụ về một hệ sinh thái, còn triển khai thật phải chọn đúng jurisdiction và phiên bản.

[Open Banking UK Standards](https://standards.openbanking.org.uk/)

### D08.02.02 — Regulatory reporting, liquidity và operational resilience

Báo cáo cần định nghĩa ngày hiệu lực, nguồn, biến đổi và người duyệt. Thanh khoản xem dòng tiền và tài sản khả dụng theo phạm vi và kỳ hạn phân tích. Khi báo cáo đổi định nghĩa, lưu phiên bản và cách đối chiếu với kỳ trước. Operational resilience xét dịch vụ trọng yếu, các phụ thuộc và cách phục hồi trong ca gián đoạn. Tạo kịch bản DR cho kênh chuyển tiền và theo dõi ảnh hưởng tới lệnh chưa rõ. Quy tắc số liệu và nghĩa vụ báo cáo chỉ có thể kết luận sau khi đối chiếu cơ quan quản lý và chính sách áp dụng.

[Basel Committee Standards](https://www.bis.org/committees/bcbs/standards)

## Duyệt hạn mức và giải ngân có hai thời điểm

Hồ sơ L1 được duyệt hạn mức 100 triệu, nhưng chỉ nhận một yêu cầu giải ngân 60 triệu. Kênh mất phản hồi sau khi core đã ghi nhận. Khi khách thử lại, kênh truy theo mã giải ngân cũ để xác định khoản 60 triệu, thay vì lập khoản mới. Trong ví dụ chưa có giao dịch khác, tổng gốc đã giải ngân là 60 triệu. Việc còn được rút thêm bao nhiêu cần kiểm điều kiện hợp đồng và các khoản giữ đang hiệu lực.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ hồ sơ vay `L-01` và timeline duyệt 100, giải ngân 60, một khoản trả và một lần tái cơ cấu. Cho biết mỗi lần cập nhật đi vào lịch khoản vay, sổ và report nào. Mô phỏng timeout giải ngân và dựng ca consent vừa bị thu hồi trong lúc ứng dụng đang đọc.

**Đọc cùng chương này.** [C05](#c05) · [D02](#d02) · [D07](#d07)

<a id="d09"></a>

# D09 — Bảo hiểm, chứng khoán và hạ tầng thị trường

**Nguồn cấp chương.** [ACORD Standards](https://www.acord.org/standards-architecture) · [FIX Trading Community](https://www.fixtrading.org/standards/)

## Bài toán mở đầu

Hợp đồng bảo hiểm đổi mức bảo vệ giữa kỳ. Trong hệ khác, lệnh chứng khoán 100 đơn vị chỉ được khớp 40. Cả hai đều cần tách ý định, quyền hoặc nghĩa vụ có hiệu lực, tài liệu bằng chứng và tác động tiền.

## Từ cách cũ đến cách hiện đại

Giấy và tệp lô lưu tốt từng hồ sơ nhưng khó theo thay đổi và đối soát liên tục. Workflow, sổ trạng thái và chuẩn thông điệp giúp các bên hiểu cùng một nghiệp vụ theo mã, thời điểm và phạm vi.

## D09.01 — InsurTech và quản lý hợp đồng

**Nguồn cấp mục.** [ACORD Standards](https://www.acord.org/standards-architecture)

Theo hợp đồng và claim bằng phiên bản, thời điểm và chứng cứ.

### D09.01.01 — Quote, underwriting, policy, renewal và premium

Quote là đề xuất với giả định và hạn. Underwriting quyết định có nhận bảo hiểm, điều kiện và phí. Policy giữ quyền lợi đã hiệu lực. Endorsement thay đổi quyền hoặc điều khoản từ một mốc, khác renewal cho kỳ mới. Premium có lịch thu và có thể điều chỉnh tùy điều khoản. Tạo snapshot quyền lợi tại ngày xảy ra sự kiện thay vì chỉ đọc loại policy hiện tại.

[ACORD Standards](https://www.acord.org/standards-architecture)

### D09.01.02 — Claim, evidence, reserve, settlement và reinsurance

Claim nhận báo, chứng cứ và xác minh theo hợp đồng. Reserve là ước lượng nghĩa vụ theo cơ chế tài chính của bên bảo hiểm, có lịch sử thay đổi. Settlement chi theo quyết định và chứng từ. Reinsurance chia một phần rủi ro theo hợp đồng riêng, với khả năng báo cáo và đối soát. Dữ liệu claim cần audit, phạm vi truy cập và lý do thay đổi.

[ACORD Standards](https://www.acord.org/standards-architecture)

## D09.02 — Thị trường, đầu tư và hậu giao dịch

**Nguồn cấp mục.** [FIX Standards](https://www.fixtrading.org/standards/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)

Theo lệnh đến từng lần khớp, nghĩa vụ hậu giao dịch và định giá.

### D09.02.01 — Order book, execution, trade capture và market data

Order book chứa lệnh theo quy tắc thị trường. Một order 100 có thể có fill 40 rồi 35, còn 25 mở hoặc bị hủy. Execution mang ID và giá của lần khớp. Trade capture giữ dữ liệu giao dịch đã xác nhận. Market data quan sát giá, lệnh hoặc mức theo sản phẩm. Khi xử lý lại message, chứng minh mỗi execution chỉ tác động position một lần theo ID đúng.

[FIX Standards](https://www.fixtrading.org/standards/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)

### D09.02.02 — Clearing, settlement, custody và corporate actions

Clearing xác định nghĩa vụ hoặc xác nhận theo cơ chế thị trường. Settlement trao đổi tiền/chứng khoán, custody quản lý giữ và quyền. Corporate actions như cổ tức dùng ngày và điều kiện entitlement riêng. Đối soát kết quả theo mã giao dịch, mã công cụ, quantity, currency và effective date, đồng thời lưu trường hợp settlement chưa hoàn tất.

[FIX Standards](https://www.fixtrading.org/standards/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)

### D09.02.03 — Position, valuation, risk và reconciliation

Position là số nắm giữ tại phạm vi và mốc. Valuation áp giá và tỷ giá từ nguồn chọn. Risk xem biến động, concentration và giả định. Hai hệ có thể báo số khác vì một hệ dùng giá đóng cửa, hệ kia dùng giá cuối trước cutoff. Đối soát trước khi chỉnh số: xác nhận phiên bản giá, ngày giao dịch, ngày settle và currency.

[CPMI-IOSCO PFMI](https://www.bis.org/publications/principles-financial-market-infrastructures)

## Một lệnh được khớp hai lần

Lệnh mua 100 đơn vị có hai execution độc lập: X1 mua 40 ở mức 10, X2 mua 35 ở mức 12. Trước phí, lượng đã khớp là 75 và giá trị là 820, còn mở 25. Khi X1 được gửi lại, nhóm vận hành vẫn thấy hai mã execution và cùng giá trị 820. Đến ngày thanh toán, đối chiếu nghĩa vụ trên 75 đơn vị đã khớp. Phần 25 còn mở có thể hủy theo quy trình của thị trường.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ quote–policy–claim–payment, rồi order–execution–settlement cho ca 40/100. Liệt kê bất biến về quyền lợi hiệu lực, lệnh còn mở và settlement chưa đến.

**Đọc cùng chương này.** [D02](#d02) · [D07](#d07) · [D08](#d08)

<a id="d10"></a>

# D10 — HealthTech, hồ sơ y tế và liên thông

**Nguồn cấp chương.** [HL7 FHIR](https://hl7.org/fhir/) · [DICOM Standard](https://www.dicomstandard.org/current)

## Bài toán mở đầu

Hệ gửi kết quả gặp hai mã bệnh nhân gần giống và một bản kết quả đã sửa. Mục tiêu kỹ thuật là nối đúng định danh, phiên bản và quyền đọc trong khi giữ dấu vết, bằng dữ liệu tổng hợp.

## Từ cách cũ đến cách hiện đại

Hồ sơ giấy và mã cục bộ thích hợp trong một đơn vị. Khi chuyển giữa hệ EHR, phòng xét nghiệm và bên chi trả, cần chuẩn resource, terminology, profile và quy định truy cập. Trao đổi đúng cú pháp vẫn cần nghĩa chung.

## D10.01 — HIS/EHR, liên thông và nghĩa dữ liệu

**Nguồn cấp mục.** [HL7 FHIR](https://hl7.org/fhir/)

Dùng resource và profile theo trường hợp triển khai. Định danh, trạng thái và từ vựng hệ thống có vòng đời riêng.

### D10.01.01 — Patient identity, encounter, observation và order

Patient identity giữ định danh có nguồn cấp. Encounter ghi lượt chăm sóc, order ghi yêu cầu, observation ghi kết quả hoặc phép đo theo mô hình. Mã cục bộ có thể va chạm giữa cơ sở. Ghép hồ sơ theo chính sách và người có quyền, lưu lý do, hỗ trợ sửa gộp sai. Đặt ca giả lập hai bệnh nhân cùng tên và một lượt khám bị gắn nhầm.

[HL7 FHIR](https://hl7.org/fhir/)

### D10.01.02 — FHIR resource, profile, bundle và terminology binding

FHIR resource cho khái niệm có cấu trúc. Profile ràng buộc field, cardinality, extension và terminology theo use case. Bundle gom resource theo loại và ý nghĩa giao dịch. Một Observation đúng JSON có thể sai đơn vị hoặc hệ mã, hoặc dùng subject không hợp profile. Chọn release và implementation guide rồi kiểm cả cú pháp, các ràng buộc và fixture có nghĩa.

[HL7 FHIR](https://hl7.org/fhir/)

### D10.01.03 — ICD, SNOMED CT, LOINC và hình ảnh y khoa

ICD phục vụ phân loại và thống kê theo phiên bản. SNOMED CT mô tả thuật ngữ lâm sàng. LOINC nhận diện quan sát và xét nghiệm theo phạm vi. DICOM cung cấp chuẩn dữ liệu và trao đổi ảnh y khoa. Mapping nhiều hệ mã cần mục đích, phiên bản và trường hợp chỉ gần đúng. Giữ nguồn mapping và không thay một mã bằng một nhãn trông giống nhau khi chưa có tiêu chí.

[HL7 FHIR Terminologies](https://hl7.org/fhir/terminologies.html) · [DICOM Standard](https://www.dicomstandard.org/current)

## D10.02 — Điều phối hệ thống và bảo vệ dữ liệu

**Nguồn cấp mục.** [HL7 FHIR Security](https://hl7.org/fhir/security.html)

Audit, consent và provenance trả lời những câu hỏi khác nhau về quyền và nguồn của dữ liệu.

### D10.02.01 — Consent, provenance, audit và quyền theo ngữ cảnh

Consent biểu diễn điều kiện nếu áp dụng. Provenance ghi dữ kiện được tạo hoặc sửa bằng cách nào. Audit ghi ai truy cập và làm gì. Quyền còn có thể theo vai trò, quan hệ điều trị và mục đích. Dựng ca người phụ trách truy được kết quả, người ngoài phạm vi bị từ chối. Log chứa mã và mốc cần thiết, tránh sao thông tin nhạy cảm vượt nhu cầu.

[HL7 FHIR Security](https://hl7.org/fhir/security.html)

### D10.02.02 — Laboratory, pharmacy, claims và nguồn gốc kết quả

Lab có quy trình yêu cầu, lấy mẫu, kết quả sơ bộ và kết quả xác nhận hoặc sửa. Pharmacy và claims có quyết định, định danh và trạng thái riêng. Theo kết quả bằng mã nguồn và version rồi chuyển bản cập nhật, không ghi đè sao cho người đọc hiểu kết quả chưa bao giờ khác. Khi external system chậm, xác định trạng thái còn chờ và cách thông báo.

[FHIR Workflow](https://hl7.org/fhir/workflow.html) · [FHIR Financial Module](https://hl7.org/fhir/financial-module.html)

## Kết quả được sửa sau khi đã gửi

Trong dữ liệu tổng hợp, phòng xét nghiệm phát kết quả K7 phiên bản 1 đến hệ hồ sơ rồi gửi bản sửa phiên bản 2. Một bản sao v1 đến muộn sau v2. Lớp tiếp nhận lưu lịch sử và đối chiếu thứ tự phiên bản theo hợp đồng nguồn, nên màn hình hiện bản sửa. Khi audit, có thể xác định lúc nào hệ còn hiển thị bản đầu. Phân quyền xem lịch sử được xét cùng chủ thể và bối cảnh truy cập.

## Bài thực hành và tiêu chí kiểm chứng

Trace đặt hẹn, order, kết quả và bản điều chỉnh với Patient tổng hợp. Kiểm theo profile và tạo hai ca truy cập trái phép hoặc trùng định danh.

**Đọc cùng chương này.** [B04](#b04) · [B08](#b08) · [C05](#c05) · [C06](#c06)

<a id="d11"></a>

# D11 — GovTech, pháp lý, giáo dục và thư viện

**Nguồn cấp chương.** [OECD Digital Government](https://www.oecd.org/en/topics/digital-government.html) · [1EdTech Standards](https://www.1edtech.org/standards)

## Bài toán mở đầu

Một người nộp hồ sơ công, cần kiểm bản đã ký sau khi sửa một trường. Cùng lúc trường học muốn nối công cụ bài tập bên ngoài với sổ điểm, còn thư viện cần công bố metadata. Các hệ đều trao đổi hồ sơ nhưng có thẩm quyền và vòng đời khác nhau.

## Từ cách cũ đến cách hiện đại

Quầy giấy và sổ nội bộ xử lý trực tiếp được nhưng khó audit và liên thông. Dịch vụ số giữ bản theo phiên bản, dùng chuẩn trao đổi và catalog, đồng thời cần quyền và chính sách lưu.

## D11.01 — Dịch vụ công, hồ sơ và dữ liệu mở

**Nguồn cấp mục.** [OECD Digital Government](https://www.oecd.org/en/topics/digital-government.html) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

Dịch vụ công và legal systems phải liên kết chứng cứ với quy trình hiện hành.

### D11.01.01 — Định danh, hồ sơ, chữ ký và phê duyệt

Định danh gắn hồ sơ với người hoặc tổ chức và quyền. Khi nộp, giữ phiên bản, giờ nhận và mã theo dõi. Sửa sau nộp có thể tạo phiên bản mới hoặc yêu cầu bổ sung theo quy trình. Chữ ký gắn với nội dung và bằng chứng, còn phê duyệt là quyết định có thẩm quyền. Thu hồi cần lý do, chủ thể và mốc rõ.

[OECD Digital Government](https://www.oecd.org/en/topics/digital-government.html) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

### D11.01.02 — Open data, licensing và lưu trữ bản ghi

Open data có thể chia sẻ nếu phân loại và điều khoản cho phép. Catalog ghi nguồn, bản cập nhật, chu kỳ và license. Lưu trữ bản ghi xác định retention, phiên bản và khả năng truy. Dataset đã sửa schema cần changelog để consumer hiểu biến động. Đánh giá khả năng tái định danh trước khi công bố thông tin tổng hợp nhạy cảm.

[OECD Digital Government](https://www.oecd.org/en/topics/digital-government.html) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

### D11.01.03 — LegalTech, evidence, retention và hợp đồng điện tử

Luồng ký giữ ai được mời, ai đã ký và kết quả. Bộ chứng cứ cần nội dung, mốc, chứng thực và lịch sử đủ xác minh theo phạm vi áp dụng. Retention xác định nơi lưu, quyền, thời điểm và yêu cầu giữ liên quan tranh chấp. Tách trạng thái hợp đồng khỏi trạng thái ký, vì còn điều kiện có hiệu lực khác ở từng trường hợp.

[UNCITRAL Electronic Commerce](https://uncitral.un.org/en/texts/ecommerce)

## D11.02 — EdTech, thư viện và xuất bản tri thức

**Nguồn cấp mục.** [1EdTech Standards](https://www.1edtech.org/standards) · [Library of Congress MARC](https://www.loc.gov/marc/)

Giáo dục và thư viện cần phân biệt bản ghi chính thức, telemetry học tập và quyền nội dung.

### D11.02.01 — SIS, LMS, roster và assessment

SIS giữ hồ sơ học viên, lớp, đăng ký và điểm chính thức theo thiết kế. LMS điều phối bài học, bài nộp và hoạt động. Roster đồng bộ dữ liệu lớp, assessment có lần làm, rubric và quyền cập nhật điểm. Điểm tự chấm có thể vào hàng chờ duyệt trước khi ghi sổ. Tách dữ liệu dùng học tập khỏi hồi cứu hành vi theo chính sách riêng tư.

[1EdTech Standards](https://www.1edtech.org/standards)

### D11.02.02 — LTI, xAPI, credential và liên thông học tập

LTI hỗ trợ tích hợp công cụ học với launch và ngữ cảnh theo phiên bản. xAPI biểu diễn sự kiện trải nghiệm theo cấu trúc. Credential mô tả thành tích theo issuer và bằng chứng. Trace launch, chấm bài và truyền kết quả, rồi kiểm một lần gửi lại. Đặt cách xử lý khi roster hoặc ứng dụng ngoài dùng ID khác.

[1EdTech LTI](https://www.1edtech.org/standards/lti) · [ADL xAPI](https://github.com/adlnet/xAPI-Spec)

### D11.02.03 — Catalog, metadata, quyền mượn và lưu trữ số

Catalog thư viện có metadata như tác giả, ấn bản và chủ đề. Bản số có quyền đọc hoặc mượn theo license và thông tin thời hạn. Ingest kiểm định dạng, metadata và khả năng truy. Thu hồi quyền mượn theo hợp đồng nhưng lưu provenance về phép truy cập. Với bản có sửa, giữ định danh ấn bản và phiên bản file để trích dẫn.

[Library of Congress MARC](https://www.loc.gov/marc/) · [W3C EPUB](https://www.w3.org/TR/epub-33/)

## Tách bản đã ký khỏi bản đang sửa

Hồ sơ H6 được nộp với tài liệu v1 và bằng chứng ký gắn nội dung v1. Người nộp bổ sung một trang thành v2. Hệ thống lưu quan hệ thay thế và áp quy trình phê duyệt cho phiên bản cần xét. Người duyệt mở v2 thấy trạng thái ký tương ứng của v2. Kiểm tra ngược từ chữ ký cũ phải tìm được đúng nội dung v1. Yêu cầu hiệu lực thực tế phụ thuộc loại hồ sơ và cơ quan tiếp nhận.

## Bài thực hành và tiêu chí kiểm chứng

Thiết kế vòng đời hồ sơ công có sửa và ký lại. Thêm ví dụ LTI launch và báo điểm, rồi thiết kế metadata cho tập dữ liệu công khai.

**Đọc cùng chương này.** [B02](#b02) · [B04](#b04) · [C05](#c05) · [C06](#c06)

<a id="d12"></a>

# D12 — Du lịch, khách sạn, sự kiện và bất động sản

**Nguồn cấp chương.** [OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

## Bài toán mở đầu

Khách giữ phòng lúc 10:00 nhưng hoàn tất sau thời hạn. Một kênh còn bán phòng đó và gửi booking muộn. Tương tự, giá vé có thể đổi giữa tạo offer và xác nhận order. Chương này làm rõ quyền hứa chỗ, thời điểm và điều kiện trả lại.

## Từ cách cũ đến cách hiện đại

Lịch giấy qua đại lý đồng bộ chậm. Inventory theo thời gian và channel manager giảm lệch, nhưng vẫn phải dùng hold, reconciliation và chính sách cancellation. Với bất động sản, hồ sơ còn tồn tại qua xây dựng, bàn giao và bảo trì.

## D12.01 — Travel, hospitality và ticketing

**Nguồn cấp mục.** [OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

Một booking có trạng thái riêng với hàng tồn theo thời điểm, hợp đồng và thanh toán.

### D12.01.01 — Availability, hold, pricing, booking và cancellation

Availability là khả năng bán theo ngày, loại và chính sách. Hold giữ chỗ trong khoảng có TTL. Booking xác nhận theo dữ kiện đã chốt, cancellation có thời điểm và hậu quả. Hai giao dịch cùng giữ chỗ cuối phải có chỗ kiểm và cập nhật nguyên tử trong phạm vi authoritative. Hết hạn khi thanh toán đã xử lý cần nhánh xác minh hoặc bù, không suy trực tiếp thành mất tiền.

[OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

### D12.01.02 — PMS, channel manager, room inventory và overbooking

PMS quản trị phòng, lưu trú và trạng thái phục vụ. Channel manager phân phối availability và giá. Phân biệt số phòng vật lý, phòng đang bảo trì, quota theo kênh và số được phép oversell. Nếu một kênh chậm đồng bộ, triage theo chính sách ưu tiên thay vì ghi đè mọi nguồn. Đối chiếu định danh kênh và thay đổi qua thời điểm.

[OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

### D12.01.03 — Flight offers, orders, ticketing và check-in

Offer mô tả phương án và giá với thời hạn. Order ghi cam kết theo điều kiện đã xác nhận. Ticketing, nếu cơ chế dùng vé, xử lý chứng từ vận chuyển. Check-in diễn ra gần thời điểm dịch vụ và có dữ liệu riêng. Khi offer hết hạn, lấy lại dữ liệu và báo khách về điều kiện thay đổi; không áp giá mới vào yêu cầu cũ như đã được duyệt.

[OpenTravel Specifications](https://opentravel.org/specifications/) · [IATA NDC](https://www.iata.org/en/programs/airline-distribution/retailing/ndc/)

## D12.02 — PropTech, xây dựng và dịch vụ tòa nhà

**Nguồn cấp mục.** [buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [RESO Data Dictionary](https://www.reso.org/data-dictionary/)

Quản lý tòa nhà nối hồ sơ thương mại với asset và dữ liệu kỹ thuật.

### D12.02.01 — Listing, lease, occupancy và property management

Listing công bố thông tin tài sản, lease ghi quan hệ thuê theo thời hiệu. Occupancy chỉ ra tình trạng sử dụng có thể khác cả hai. Khi tái đăng, dùng snapshot mô tả mới, không làm mất điều khoản đã ký. Quản lý property cần điều phối tiền, khiếu nại và quyền ra vào theo hợp đồng và local rules.

[buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [RESO Data Dictionary](https://www.reso.org/data-dictionary/)

### D12.02.02 — BIM, bản giao tài sản và facility maintenance

BIM chứa đối tượng thiết kế và thuộc tính có liên kết. Bàn giao sản phẩm thật cần asset ID và dữ liệu phù hợp, có thể dùng IFC theo luồng tương thích. Gắn asset với công việc bảo trì, lịch, phụ tùng và lịch sử thay thế. Một máy mới cùng vị trí có thể là asset mới chứ không phải đổi tên asset cũ. Ghi provenance ở bàn giao.

[buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [RESO Data Dictionary](https://www.reso.org/data-dictionary/)

## Giữ phòng đến đúng 10:15

Hệ thống giữ phòng cuối cho A trong khoảng [10:00, 10:15). Giả sử mốc đánh giá là đồng hồ của dịch vụ giữ chỗ. B xin giữ lúc 10:14:59 thì bị từ chối. Lúc 10:15:00, hold cũ hết hiệu lực nếu A chưa xác nhận. Nếu nhà cung cấp thanh toán báo đã thu của A sau khi B giữ thành công, mở luồng đối soát A trước khi giao phòng. Khóa ghi nhận phòng và tham chiếu thu tiền có nhiệm vụ riêng.

## Bài thực hành và tiêu chí kiểm chứng

Trace hai booking giành phòng cuối và một offer bay hết hạn. Lập ánh xạ IFC–asset–work order cho một thiết bị.

**Đọc cùng chương này.** [B04](#b04) · [C01](#c01) · [D04](#d04)

<a id="d13"></a>

# D13 — Viễn thông, dịch vụ tiện ích và hạ tầng đô thị

**Nguồn cấp chương.** [TM Forum Open APIs](https://www.tmforum.org/oda/open-apis/) · [Green Button Alliance](https://www.greenbuttonalliance.org/)

## Bài toán mở đầu

Khách đổi gói mạng giữa kỳ, một sự kiện usage đến muộn và thiết bị điện bên khác bị mất số đo. Cả hai dịch vụ phải giải thích được số tiền và phản ứng với sự cố bằng dữ liệu nguồn.

## Từ cách cũ đến cách hiện đại

Tính cước lô giảm chi phí nhập tay nhưng kết quả đến chậm. Telemetry, mediation và rating cho phép nhận dữ kiện liên tục. Quản trị ngữ cảnh và phiên bản giá giúp đối soát khi dữ kiện đến sai thứ tự.

## D13.01 — Telecom BSS/OSS và vòng đời subscriber

**Nguồn cấp mục.** [TM Forum Open APIs](https://www.tmforum.org/oda/open-apis/) · [3GPP Specifications](https://www.3gpp.org/specifications-technologies)

Phân biệt thứ khách mua, dịch vụ được cấp và tài nguyên mạng thực tế.

### D13.01.01 — Product catalog, activation, SIM/eSIM và inventory

Product catalog mô tả gói và điều kiện. Order ghi yêu cầu. Activation tạo dịch vụ và ánh xạ SIM/eSIM hoặc tài nguyên mạng theo phạm vi. Một order thành công ở kênh chưa chắc mạng đã cấp. Resource inventory ghi phân bổ thực tế; khi đổi SIM, cập nhật vòng đời và quyền riêng, giữ nguồn từng thao tác.

[TM Forum Open APIs](https://www.tmforum.org/oda/open-apis/) · [3GPP Specifications](https://www.3gpp.org/specifications-technologies)

### D13.01.02 — Mediation, usage rating, charging và service assurance

Mediation thu, chuẩn hóa và dedup usage. Rating áp phiên bản tariff. Charging hoặc billing ghi tác động trả trước hay lập hóa đơn theo quy trình. Nếu record cuối tháng đến vào tháng sau, chính sách có thể điều chỉnh kỳ theo event time hoặc xử lý khác. Giữ bản ghi nguồn, quy tắc và lý do correction. Service assurance theo chất lượng, ticket và trạng thái mạng.

[TM Forum Open APIs](https://www.tmforum.org/oda/open-apis/) · [3GPP Specifications](https://www.3gpp.org/specifications-technologies)

## D13.02 — Smart meter, utility billing và smart city

**Nguồn cấp mục.** [Green Button Alliance](https://www.greenbuttonalliance.org/) · [OGC SensorThings](https://www.ogc.org/standard/sensorthings/)

Đo tiện ích theo khoảng và phát hiện sự cố theo dữ kiện tại từng điểm.

### D13.02.01 — Meter, tariff, interval usage và ước lượng

Meter gửi số đo hoặc chỉ số tích lũy theo interval. Khi mất dữ liệu, giá trị ước tính cần cờ nguồn, thuật toán và phiên bản. Biểu giá có thể khác mùa, giờ hoặc mức sử dụng. Dữ kiện thay thế cần lịch sử và điều chỉnh hóa đơn nếu áp dụng. Chốt timezone, clock skew, reset công tơ và cách tính khác nếu đoạn qua mốc biểu giá.

[Green Button Alliance](https://www.greenbuttonalliance.org/) · [OGC SensorThings](https://www.ogc.org/standard/sensorthings/)

### D13.02.02 — Outage, dispatch, asset và chuỗi sự kiện đô thị

Khi nhiều cảm biến báo mất, tổng hợp outage theo phạm vi và độ tin cậy. Dispatch gửi công việc với vị trí, asset và ưu tiên. Thiết bị hoạt động lại có thể phát nhiều sự kiện; link vào incident và ghi bằng chứng kết thúc theo quy trình. Tách dữ liệu công bố của thành phố khỏi chi tiết định vị hoặc vai trò nội bộ.

[Green Button Alliance](https://www.greenbuttonalliance.org/) · [OGC SensorThings](https://www.ogc.org/standard/sensorthings/)

## Chọn biểu giá theo thời điểm dùng

Gói giả lập đổi từ 2 lên 3 đơn vị cước mỗi phút lúc 00:00. Record R1 mô tả 4 phút sử dụng hoàn toàn trước mốc đổi nhưng đến lúc 00:05. Theo hợp đồng tính theo thời điểm sử dụng, số cước là 8. Dùng thời điểm nhận sẽ tính 12. Lưu cả hai mốc và ID R1 để có thể giải thích độ trễ, chạy lại phép tính và bỏ tác động của lần gửi trùng.

## Bài thực hành và tiêu chí kiểm chứng

Lập fixture usage lặp, đến muộn và tariff đổi giữa kỳ. Dựng trace từ anomaly meter tới outage và phiếu xử lý.

**Đọc cùng chương này.** [A05](#a05) · [C07](#c07) · [D02](#d02)

<a id="d14"></a>

# D14 — Nông nghiệp, năng lượng, bảo tồn và các ngành chuyên biệt

**Nguồn cấp chương.** [OGC SensorThings](https://www.ogc.org/standard/sensorthings/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

## Bài toán mở đầu

Một lô thực phẩm mất dữ liệu nhiệt độ trong lúc vận chuyển. Cùng nhóm phân tích nhận ảnh viễn thám với vùng phủ rộng nhưng ít mốc thời gian. Ta cần định danh nguồn, tọa độ, thời gian và mức bất định trước khi quyết định.

## Từ cách cũ đến cách hiện đại

Nhật ký cục bộ giữ dữ kiện theo đơn vị. Cảm biến và ảnh mở rộng phủ nhưng tạo dữ liệu thiếu và khác chuẩn. Mô hình không gian, sự kiện truy xuất và trao đổi có quyền cho phép đối tác phối hợp mà giữ provenance.

## D14.01 — AgriTech, FoodTech và năng lượng

**Nguồn cấp mục.** [OGC SensorThings](https://www.ogc.org/standard/sensorthings/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

Dùng dữ liệu theo điều kiện môi trường và giới hạn quan sát. Doanh nghiệp cần biết khi nào dữ liệu đủ để quyết định.

### D14.01.01 — Precision agriculture, lab sample và nhật ký canh tác

Nhật ký canh tác giữ thửa, thời gian, hoạt động, phương pháp và người ghi. Mẫu kiểm hoặc đo tại hiện trường có vị trí, thiết bị và chất lượng. Bản đồ quan sát không tự là quyết định. Nếu hai cảm biến báo khác, kiểm hiệu chuẩn, độ sâu, thời gian và vùng đại diện, rồi ghi nguồn và lý do chọn dữ liệu dùng.

[OGC SensorThings](https://www.ogc.org/standard/sensorthings/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

### D14.01.02 — Food safety, cold chain và truy xuất sản phẩm

Cold chain theo lot, thiết bị, vị trí, actor và mốc bàn giao. Mất telemetry là chưa biết, không xác nhận vẫn đạt điều kiện. Khoanh phạm vi truy xuất bằng lot và lô vận chuyển rồi chuyển người chịu trách nhiệm đánh giá. Log lưu đoạn thiếu, điều kiện giả định và chứng cứ bổ sung. Thu hồi xét lot nguồn và hàng đã tách hoặc ghép.

[OGC SensorThings](https://www.ogc.org/standard/sensorthings/) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)

### D14.01.03 — Lưới điện, renewables, forecast và dispatch

Dự báo năng lượng tái tạo phụ thuộc thời tiết và trạng thái tài sản. Dispatch chọn lịch theo công suất, nhu cầu và giới hạn đã mô hình. Đối chiếu kế hoạch với số thực tế và ghi cùng thời điểm. Tách sai dự báo khỏi công suất không khả dụng hoặc telemetry lỗi. Ví dụ sách dùng dữ liệu tổng hợp và mô hình quyết định giả lập.

[U.S. EIA Open Data](https://www.eia.gov/opendata/) · [OpenADR Specifications](https://www.openadr.org/specification)

## D14.02 — ClimateTech, bảo tồn và humanitarian data

**Nguồn cấp mục.** [OGC API — Features](https://ogcapi.ogc.org/features/) · [OCHA — hướng dẫn trách nhiệm dữ liệu](https://centre.humdata.org/data-responsibility/)

Dữ liệu vùng lớn hoặc nhạy cảm cần kiểm độ phủ, quyền và mức tổng hợp trước khi công bố.

### D14.02.01 — Remote sensing, quan sát môi trường và địa lý rủi ro

Ảnh remote sensing có CRS, footprint, độ phân giải, thời điểm và chất lượng. Một lớp phủ rộng nhưng ít ảnh dùng được có thể không đủ quan sát biến động ngắn. So cửa sổ thời gian và phạm vi trước khi ghép. Metadata cho phép người khác đọc đúng, nhất là khi dữ liệu kết hợp nhiều cảm biến và ngày.

[STAC](https://stacspec.org/) · [OGC API — Features](https://ogcapi.ogc.org/features/)

### D14.02.02 — Humanitarian registry, tổng hợp và quyền truy cập

Registry hỗ trợ điều phối nhân đạo có mục tiêu, phạm vi thu thập và quyền. Dữ liệu thiếu có thể do nơi không có khảo sát, không nên suy thành không có nhu cầu. Tổng hợp theo vùng và mốc để chia sẻ trong mức cho phép, xem nguy cơ nhận diện nhóm nhỏ. Giữ nguồn, ngày và giới hạn độ tin cậy trong bản công bố.

[OCHA — hướng dẫn trách nhiệm dữ liệu](https://centre.humdata.org/data-responsibility/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)

## Khoảng trống giữa hai số đo

Thiết bị trong lô L3 báo 4°C lúc 09:00 và 4°C lúc 10:00. Gateway mất kết nối trong khoảng giữa. Hai điểm đầu cuối chưa đủ để kết luận nhiệt độ luôn bằng 4°C trong một giờ. Ghi đoạn thiếu dữ liệu và xác định những kiện đã đi cùng thiết bị trong đoạn đó. Khi thiết bị đồng bộ dữ liệu lưu cục bộ, đối chiếu thời điểm đo và lịch thay cảm biến trước khi cập nhật hồ sơ lô.

## Bài thực hành và tiêu chí kiểm chứng

Gắn một lô vào hai vị trí và ba phép đo; chỉ ra khoảng không đủ bằng chứng. So hai ảnh theo coverage và thời điểm. Tạo bản công bố vùng đã tổng hợp.

**Đọc cùng chương này.** [C07](#c07) · [D05](#d05) · [D13](#d13)

<a id="d15"></a>

# D15 — Xây dựng, dịch vụ hiện trường và bảo trì tài sản

**Nguồn cấp chương.** [buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

## Bài toán mở đầu

Dự án bàn giao thiết bị theo bản vẽ v3, nhưng kỹ thuật hiện trường gặp thiết bị thay thế và khách đổi lịch. Hệ phải nối thiết kế, nghiệm thu, phiếu việc và hồ sơ tài sản qua các thay đổi.

## Từ cách cũ đến cách hiện đại

Phiếu giấy hoạt động khi ít đội. BIM, mobile và asset registry đưa nhiều bên lên cùng một trace. Mỗi bản ghi vẫn cần ranh giới chỉnh sửa và người quyết định.

## D15.01 — Dự án, bàn giao và công việc tại hiện trường

**Nguồn cấp mục.** [buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

Work breakdown phân việc, hồ sơ bàn giao và bảo trì giữ biến động sau khi công trình hoạt động.

### D15.01.01 — Work breakdown, tiến độ, change order và nghiệm thu

Work breakdown chia dự án thành hạng mục có trách nhiệm, tiến độ và sản phẩm bàn giao. Change order ghi điều chỉnh phạm vi, giá và lịch theo thủ tục. Nghiệm thu ghi phần thỏa tiêu chí và bằng chứng, có thể một phần. Gắn tài liệu thiết kế theo phiên bản và ngày phê duyệt. Tiến độ đã báo không tự chứng minh khối lượng đã nghiệm thu.

[buildingSMART IFC](https://technical.buildingsmart.org/standards/ifc/) · [Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

### D15.01.02 — Dispatch, danh mục kỹ năng, lịch hẹn và SLA

Dispatch chọn kỹ thuật viên theo kỹ năng, vị trí, vật tư và lịch. Lịch hẹn có cửa sổ, nguồn xác nhận và thời điểm đổi. Nếu thiếu phụ tùng, chuyển trạng thái chờ và chọn thông báo, dời việc hoặc cử người phù hợp theo policy. SLA định nghĩa giờ tính, dừng, ưu tiên và escalation, ghi timeline để khách và nhóm nhìn cùng dữ kiện.

[Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

### D15.01.03 — Asset registry, work order, preventive maintenance và phụ tùng

Asset registry giữ ID cho thiết bị, vị trí và hồ sơ lắp. Work order ghi công việc, vật tư sử dụng và kết quả. Preventive maintenance đặt lịch hoặc điều kiện theo thông số. Phiếu offline có ID, version và cách đồng bộ xung đột. Khi thiết bị thay, giữ asset cũ và nối quan hệ thay thế để bảo toàn lịch sử và phân tích hao mòn.

[Microsoft Field Service](https://learn.microsoft.com/en-us/dynamics365/field-service/overview)

## Hai phiếu cùng nhắc đến một vị trí lắp

Bơm P1 được thay bằng bơm P2 tại cùng vị trí L. Kỹ thuật viên offline đang giữ phiếu bảo trì P1, trong khi người điều phối đã tạo lịch mới cho P2. Khi đồng bộ, gắn báo cáo cũ vào P1 và cảnh báo xung đột nếu hành động định cập nhật thiết bị đang sử dụng. Nếu chỉ khóa theo vị trí L, giờ vận hành hoặc lịch sử sửa của bơm cũ có thể bị nhập nhầm vào bơm mới.

## Bài thực hành và tiêu chí kiểm chứng

Trace yêu cầu đổi thiết kế đến nghiệm thu và một phiếu bảo trì offline. Mô phỏng thiếu phụ tùng và hai người chỉnh cùng một phiếu.

**Đọc cùng chương này.** [B06](#b06) · [D06](#d06) · [D12](#d12)

<a id="d16"></a>

# D16 — Mobility, quản lý đội xe và giao thông công cộng

**Nguồn cấp chương.** [GTFS Documentation](https://gtfs.org/documentation/overview/) · [MobilityData GBFS](https://gbfs.org/)

## Bài toán mở đầu

Xe hiện tại tới trễ mười phút, chuyến kế tiếp theo lịch vẫn công bố bình thường, còn đội điều phối muốn đổi tuyến để kịp giờ phục vụ. Người dùng cần dữ liệu dự kiến và ước lượng thực tế có mốc.

## Từ cách cũ đến cách hiện đại

Lịch tĩnh lên kế hoạch. Dòng telemetry bổ sung dự đoán, và tối ưu dùng các ràng buộc đội xe. Mỗi lớp cần ID chung, mức mới của dữ liệu và trách nhiệm.

## D16.01 — Lập kế hoạch, telemetry và điều phối

**Nguồn cấp mục.** [GTFS Documentation](https://gtfs.org/documentation/overview/) · [MobilityData GBFS](https://gbfs.org/)

Giữ lịch dự kiến và realtime riêng, kiểm freshness trước khi công bố hoặc điều phối.

### D16.01.01 — Route, stop, trip, lịch và thông báo thay đổi

Route là tuyến, stop là điểm và trip là lần vận hành cụ thể theo lịch. Cập nhật realtime liên kết đúng trip và có timestamp. Một báo chậm đến sau khi chuyến đã qua có thể không còn giá trị. Giữ lịch gốc làm baseline và hiển thị thời điểm cập nhật; nếu không có realtime, nêu rõ đang dựa vào lịch.

[GTFS Documentation](https://gtfs.org/documentation/overview/)

### D16.01.02 — Shared mobility, availability và định vị tài sản

Shared mobility cung cấp thông tin như phương tiện hoặc chỗ có thể dùng. Feed công khai cần trường phù hợp và độ mới. Dữ liệu nội bộ có vị trí chi tiết, bảo trì và bằng chứng vận hành cần phạm vi quyền riêng. Một xe báo ở trạm nhưng đang bảo trì có thể thuộc lượng vật lý mà không thuộc lượng công bố có sẵn.

[MobilityData GBFS](https://gbfs.org/)

### D16.01.03 — Vehicle routing, time window và fleet dispatch

Vehicle routing tối ưu theo số xe, thời gian, tải và time windows. Đi đường ít km hơn có thể vi phạm giờ phục vụ. Ghi mục tiêu và constraint cứng, penalty mềm và cách tính thời gian. So kịch bản xe hỏng hoặc điểm khách đổi giờ, đánh giá lượng công việc chưa phục vụ và công bằng phân bổ.

[Google OR-Tools Vehicle Routing](https://developers.google.com/optimization/routing)

## Một tuyến ngắn nhưng trễ hẹn

Xe rời kho lúc 08:00. Tuyến qua A rồi B mất 10 phút đến A, phục vụ A 20 phút và đi tiếp 10 phút đến B. B chỉ nhận trước 08:30, nên tới 08:40 đã trễ. Tuyến qua B trước mất 18 phút và đáp ứng cửa sổ. Nếu A nhận suốt buổi sáng và lượt còn lại đủ thời gian, phương án thứ hai khả thi. Kiểm điều kiện cứng trước khi so quãng đường.

## Bài thực hành và tiêu chí kiểm chứng

Lập một lịch, một bản cập nhật trễ và ba điểm có cửa sổ thời gian. So phương án ít km với phương án đúng giờ.

**Đọc cùng chương này.** [D05](#d05) · [D13](#d13) · [E03](#e03)

<a id="d17"></a>

# D17 — Dịch vụ khách hàng, quản trị nội dung và tự động hóa marketing

**Nguồn cấp chương.** [Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst) · [Drupal User Guide](https://www.drupal.org/docs/user_guide/en/index.html)

## Bài toán mở đầu

Khách gửi yêu cầu lúc cuối tuần, người trực gắn bài hướng dẫn đang nháp, còn hệ marketing chuẩn bị gửi chiến dịch cho khách vừa hủy đăng ký. Ba luồng cần chốt state và bằng chứng ở thời điểm quyết định.

## Từ cách cũ đến cách hiện đại

Hộp thư và trang nội dung tĩnh ít bước, nhưng quyền, phân công và lịch sử dễ bị nhầm. Ticket, CMS và marketing automation giữ vòng đời và ghi để kiểm dữ liệu theo thời gian.

## D17.01 — Support, content lifecycle và marketing operations

**Nguồn cấp mục.** [Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst) · [Drupal User Guide](https://www.drupal.org/docs/user_guide/en/index.html)

Tách ticket, nội dung và thông điệp gửi. Dùng phiên bản và consent có thẩm quyền để điều phối.

### D17.01.01 — Ticket, triage, SLA, escalation và knowledge base

Ticket ghi sự việc, bằng chứng, trạng thái, owner và ưu tiên. Triage xét tác động. SLA nêu mốc bắt đầu, lịch và trạng thái tạm dừng, như chờ khách nếu hợp đồng cho phép. Escalation xác định người nhận và hành động. Knowledge base cần bài hiện hành, từ khóa và chủ sở hữu để áp đúng trường hợp.

[Odoo Helpdesk](https://github.com/odoo/documentation/blob/19.0/content/applications/services/helpdesk.rst)

### D17.01.02 — CMS/DAM, revision, preview, approval và publish

CMS quản lý cấu trúc và revision. DAM quản lý tệp, quyền, metadata và biến thể. Preview hiển thị bản được chọn, cần giới hạn truy cập. Approval duyệt phiên bản cụ thể, publish đổi bản phục vụ. Khi sửa nháp sau duyệt, không tự public bản mới. Cache invalidation và rollback giữ khả năng đưa lại bản hợp lệ có dấu vết.

[Drupal User Guide](https://www.drupal.org/docs/user_guide/en/index.html)

### D17.01.03 — Segment, workflow campaign, unsubscribe và attribution

Segment là tập khách theo điều kiện tại lúc chọn. Workflow tính bước follow-up. Trước lúc gửi, kiểm lại consent hoặc suppression theo quy tắc và kênh. Unsubscribe cần có hiệu lực theo phạm vi áp dụng và audit. Attribution đặt mốc, cửa sổ và quyền dữ liệu; số chuyển đổi theo mô hình gán nguồn có thể khác số thực nếu thiếu nhận diện.

[Odoo Marketing Automation](https://github.com/odoo/documentation/blob/19.0/content/applications/marketing/marketing_automation.rst) · [RFC 8058](https://www.rfc-editor.org/rfc/rfc8058)

## Khách rời danh sách sau khi chiến dịch đã xếp hàng

09:00 chiến dịch chọn 500 địa chỉ đủ điều kiện. 09:10 có 7 người hủy đăng ký. Nếu chưa phát thư, 09:15 hệ kiểm suppression mới nhất trước khi gửi. Giả sử không có thay đổi nào khác, tối đa 493 địa chỉ còn đủ điều kiện. Ghi số được chọn, số bị loại và số gửi thành công thành ba chỉ số; lỗi giao thư có thể khiến số cuối còn nhỏ hơn 493.

## Bài thực hành và tiêu chí kiểm chứng

Trace SLA qua cuối tuần và thời gian chờ khách; thử hai revision khi publish; xác nhận khách unsubscribe sau lúc vào segment bị loại trước khi gửi.

**Đọc cùng chương này.** [B05](#b05) · [C07](#c07) · [D01](#d01) · [E04](#e04)

<a id="phan-e"></a>

# Phần E — Nền tảng chuyên biệt và trách nhiệm nghề nghiệp

Tổ chức kiến thức về realtime, đồ họa, thiết bị, nghiên cứu, tích hợp và những quyết định cần bằng chứng kỹ thuật hoặc xã hội.

**Nguồn định hướng.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf)

<a id="e01"></a>

# E01 — Đồ họa máy tính, game, mô phỏng và XR

**Nguồn cấp chương.** [Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/) · [Godot Documentation](https://docs.godotengine.org/en/stable/)

## Bài toán mở đầu

Một cảnh 3D có vật đi qua sàn, camera quay và âm thanh bị giật khi tải texture. Khi chơi qua mạng, hai máy thấy nhân vật cách nhau một chút. Chương này tách frame hiển thị, trạng thái mô phỏng, truyền mạng và input.

## Từ cách cũ đến cách hiện đại

Điểm ảnh tính bằng CPU và cách vẽ cố định phù hợp cảnh đơn giản. GPU và shader mở nhiều giai đoạn có thể lập trình. Engine nối rendering với asset, vật lý, audio và mạng. Mỗi lớp có tốc độ và chi phí riêng.

## E01.01 — Geometry, rendering và GPU

**Nguồn cấp mục.** [Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/)

Theo dấu hình học đến pixel và xác định dữ liệu đi qua các tầng.

### E01.01.01 — Vector 2D/3D, transform, camera và projection

Vector biểu diễn vị trí hoặc hướng. Model transform đặt vật từ hệ địa phương sang thế giới. View transform đưa điểm về hệ camera. Projection đổi sang clip space; sau chia phối cảnh và viewport, ta có tọa độ màn hình theo quy ước nền. Giữ thứ tự nhân, handedness và đơn vị. Một camera quay có thể làm object di chuyển trên màn dù tọa độ world không đổi.

[Khronos glTF Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

### E01.01.02 — Rasterization, shader, texture, lighting và ray tracing

Rasterization chuyển primitive thành ứng viên fragment; shader tính phần dữ liệu theo pipeline. Texture lấy mẫu vật liệu hoặc dữ liệu khác, lighting dùng tham số môi trường và bề mặt theo mô hình. Ray tracing lần tương tác qua tia và cấu trúc tăng tốc. So độ trung thực cùng chi phí dựng cảnh, số mẫu, noise và frame time. Nhiều hệ kết hợp các phương pháp.

[Khronos Vulkan Guide](https://docs.vulkan.org/guide/latest/)

### E01.01.03 — Asset pipeline, animation, audio và profiling frame

Asset pipeline nhập, chuyển đổi, nén và phân phối dữ liệu. Animation nội suy pose hoặc điều khiển trạng thái; audio có cadence và buffer riêng. Khi load texture bắt đầu frame chậm, tách thời gian đọc, giải nén, upload và đợi GPU. Profile CPU/GPU có thể chỉ những vùng khác nhau; đo lúc warm cache và lúc asset mới.

[Godot Documentation](https://docs.godotengine.org/en/stable/) · [Khronos glTF Specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html)

## E01.02 — Game engine, multiplayer và XR

**Nguồn cấp mục.** [Godot Documentation](https://docs.godotengine.org/en/stable/) · [Khronos OpenXR](https://www.khronos.org/openxr/)

Nhịp mô phỏng, nhịp hình và nhịp cập nhật mạng có thể khác. Chọn mô hình để sai lệch có thể kiểm soát.

### E01.02.01 — Game loop, fixed timestep, collision và ECS

Game loop đọc input, cập nhật mô phỏng và dựng hình. Fixed timestep giúp vật lý nhận bước thời gian ổn định; render có thể nội suy giữa trạng thái mô phỏng. Collision làm việc với hình đại diện và broad/narrow phase tùy engine. ECS tổ chức state và logic theo component/system để tách cách lưu và xử lý. Kiểm hành vi khi frame mất lâu và số bước catch-up bị giới hạn.

[Godot Idle and Physics Processing](https://docs.godotengine.org/en/stable/tutorials/scripting/idle_and_physics_processing.html) · [Unity Entities](https://docs.unity3d.com/Packages/com.unity.entities@1.0/manual/index.html)

### E01.02.02 — Replication, prediction, reconciliation và matchmaking

Server authoritative quyết định state chung theo mô hình. Client prediction có thể phản hồi trước khi nhận server. Reconciliation áp kết quả xác nhận rồi tái thực hiện input còn chờ theo thiết kế. Replication chọn state, rate và phạm vi quan tâm. Matchmaking chọn điều kiện phiên như độ trễ, kỹ năng và chờ. Dựng ví dụ server trả state cũ để thấy vì sao phải giữ thứ tự input.

[Unreal Engine Networking Overview](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine)

### E01.02.03 — AR/VR, spatial tracking, input và comfort

AR/VR dùng tracking đầu, tay hoặc môi trường ở nhiều hệ tọa độ. Giữ ngân sách frame phù hợp với thiết bị và giảm hành vi có thể gây khó chịu. Khi mất tracking, dừng hoặc hạ trải nghiệm ở mức an toàn theo ứng dụng, cho trạng thái rõ. Input cần xem thiết bị, thao tác thay thế và quyền truy cập cảm biến.

[Khronos OpenXR](https://www.khronos.org/openxr/)

## Tách nhịp mô phỏng khỏi nhịp vẽ

Một vật di chuyển đều 6 m/s. Mô phỏng chạy 60 bước/giây, mỗi bước tăng 0,1 m. Nếu ứng dụng chỉ vẽ được 30 khung/giây nhưng vẫn thực hiện đủ hai bước mô phỏng giữa hai khung, sau một giây vật đi 6 m. Nếu vô tình cập nhật đúng một bước trên mỗi lần vẽ, vật chỉ đi 3 m. Lỗi nhìn giống vấn đề tốc độ đồ họa, nhưng bắt nguồn từ nơi đặt phép cập nhật trạng thái.

## Bài thực hành và tiêu chí kiểm chứng

Theo dấu một điểm từ model space đến màn hình. Thu frame profile có tải asset, bật fixed timestep và mô phỏng mạng trễ. Ghi bước bị vượt budget và kịch bản mất tracking.

**Đọc cùng chương này.** [A02](#a02) · [A03](#a03) · [A10](#a10) · [B07](#b07)

<a id="e02"></a>

# E02 — Embedded, real-time, IoT và robotics

**Nguồn cấp chương.** [FreeRTOS Docs](https://docs.freertos.org/) · [ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html)

## Bài toán mở đầu

Một thiết bị lạnh đo nhiệt độ, gửi dữ liệu lên hệ thống và vẫn điều khiển tại chỗ khi mạng mất. Trong lúc cập nhật firmware thì mất điện. Chương này tách thời gian thực, trạng thái thiết bị và telemetry.

## Từ cách cũ đến cách hiện đại

Polling trên MCU dễ triển khai nhưng dùng thời gian CPU và có độ trễ. Interrupt và RTOS giúp đáp ứng theo điều kiện. Network và robotics đưa dữ liệu qua nhiều thành phần có deadline và safety assumptions khác nhau.

## E02.01 — Firmware và hệ thời gian thực

**Nguồn cấp mục.** [FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)

Thiết kế đường dữ liệu và deadline trước khi chọn driver, scheduler hoặc cập nhật từ xa.

### E02.01.01 — MCU, GPIO, UART, SPI, I²C, interrupt và DMA

MCU có CPU, RAM, flash và ngoại vi. GPIO xử lý tín hiệu mức logic. UART là giao tiếp nối tiếp theo framing, SPI và I²C có cơ chế clock, địa chỉ hoặc chip select khác. Interrupt báo dữ kiện cần phục vụ; DMA chuyển block giảm việc CPU theo byte. Tính sample rate và đầu việc trong handler. Chuyển phần nặng sang task, giữ buffer và cảnh báo khi tràn.

[FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)

### E02.01.02 — RTOS, deadline, priority inversion và watchdog

RTOS đặt lịch theo policy và ưu tiên, deadline là mốc hoàn thành có nghĩa. Priority inversion xảy ra khi tác vụ cao chờ khóa tác vụ thấp, còn task trung gian ngăn tác vụ thấp chạy. Giảm vùng giữ khóa hoặc dùng cơ chế như priority inheritance theo nền. Watchdog phát hiện tiến trình điều khiển không báo sống, cần kiểm trạng thái sau reset và điều kiện không tạo vòng reset.

[FreeRTOS Docs](https://docs.freertos.org/) · [Zephyr Documentation](https://docs.zephyrproject.org/latest/)

### E02.01.03 — Bootloader, OTA, device identity và power budget

Bootloader chọn và xác minh image theo thiết kế. OTA tải và chuyển phiên bản qua nhiều bước. Dùng phân vùng hoặc đường phục hồi phù hợp và điều kiện xác nhận boot. Khi mất điện giữa chừng, hệ thống phải xác định bản còn khởi động được. Device identity giữ quyền của từng thiết bị. Đo pin ở chế độ ngủ, truyền và cập nhật để quyết định nhịp gửi.

[MCUboot Design](https://docs.mcuboot.com/design.html) · [Zephyr Power Management](https://docs.zephyrproject.org/latest/services/pm/index.html)

## E02.02 — IoT, công nghiệp và robotics

**Nguồn cấp mục.** [OASIS MQTT](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html) · [ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html)

Giữ điều khiển tại nơi đáp ứng được deadline; dùng mạng để báo, điều phối và quản trị khi phù hợp.

### E02.02.01 — Edge, MQTT, QoS, provisioning và fleet management

Edge xử lý tại chỗ, giữ queue khi mất mạng. MQTT truyền qua broker, QoS có bảo đảm theo phiên và giữa endpoint theo spec. Ứng dụng vẫn cần ID và thời gian để chống ảnh hưởng lặp, lưu đủ dữ liệu khi offline. Provisioning gắn identity và cấu hình; fleet management theo dõi version, heartbeat và rollout từng nhóm.

[OASIS MQTT](https://docs.oasis-open.org/mqtt/mqtt/v5.0/mqtt-v5.0.html)

### E02.02.02 — PLC/SCADA, OPC UA, historian và giám sát OT

PLC xử lý điều khiển cục bộ; SCADA quan sát và điều phối ở phạm vi tương ứng. OPC UA có mô hình thông tin và cơ chế giao tiếp dùng trong công nghiệp. Historian lưu chuỗi thời gian. Giữ telemetry và đường điều khiển tách theo quyền, deadline và đánh giá rủi ro. Nếu kết nối trung tâm mất, xác định phần chức năng tại chỗ còn chạy và cách ghi sự cố.

[OPC Foundation Online Reference](https://reference.opcfoundation.org/) · [NIST OT Security](https://csrc.nist.gov/pubs/sp/800/82/r3/final)

### E02.02.03 — ROS 2, perception, localization, planning và control

ROS 2 nối node qua topic, service và action theo cơ chế. Perception giải dữ kiện cảm biến, localization ước tính pose, planning chọn đường hoặc hành vi, control theo các lệnh. Nếu robot lệch tuyến, phân biệt pose estimate sai với controller không bám. Dùng simulator, ghi timestamp, frame và trạng thái ở mỗi tầng trước khi thử phần cứng.

[ROS 2 Concepts](https://docs.ros.org/en/rolling/Concepts.html) · [Nav2 Concepts](https://docs.nav2.org/jazzy/getting_started/navigation_concepts/)

## Bộ đệm đủ dùng được bao lâu?

Thiết bị ghi một mẫu mỗi giây, mỗi mẫu sau mã hóa chiếm 32 byte. Bộ đệm dành riêng cho payload có 64 KiB nên giữ được 2.048 mẫu, tương đương 34 phút 8 giây. Nếu offline lâu hơn, firmware phải có chính sách khi đầy. Khi nối mạng lại, gửi từng mẫu với ID ổn định. Header, metadata và hao phí lưu trữ sẽ làm thời lượng thực tế ngắn hơn nếu chúng dùng chung vùng nhớ này.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ đường sensor→buffer→control→MQTT. Lập trace mất mạng và mất nguồn lúc OTA. Trong mô phỏng, sai một tín hiệu pose rồi xác định phần chịu trách nhiệm.

**Đọc cùng chương này.** [A03](#a03) · [A04](#a04) · [A05](#a05) · [A10](#a10) · [C06](#c06)

<a id="e03"></a>

# E03 — GIS, tính toán khoa học và high-performance computing

**Nguồn cấp chương.** [OGC Standards and Resources](https://www.ogc.org/standards/) · [MPI Forum Documents](https://www.mpi-forum.org/docs/)

## Bài toán mở đầu

Người phân tích cần tính diện tích vùng ngập và so ảnh theo ngày, còn pipeline xử lý trên nhiều node cho kết quả chậm hơn dự đoán. Chương nối đơn vị không gian, định dạng khoa học và chi phí giao tiếp song song.

## Từ cách cũ đến cách hiện đại

Dữ liệu cục bộ trong tệp có thể đủ cho khu vực nhỏ. Chuẩn không gian hỗ trợ trao đổi và biết tọa độ nào có nghĩa. Khi dữ liệu lớn, song song liên máy tăng tài nguyên, nhưng truyền và I/O có thể trở thành nút thắt.

## E03.01 — Không gian, tọa độ và dịch vụ bản đồ

**Nguồn cấp mục.** [OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)

Xác định CRS, unit, footprint và truy vấn trước khi chọn index hoặc hiển thị.

### E03.01.01 — CRS, phép chiếu, vector, raster và sai đơn vị

CRS mô tả cách diễn giải tọa độ. Dùng hệ phù hợp cho phép tính diện tích hoặc khoảng cách; độ kinh/vĩ không trực tiếp là mét. Vector giữ điểm, đường và vùng; raster giữ lưới giá trị theo ô. Khi resample ảnh và chiếu lại, ghi độ phân giải và phương pháp, bởi giá trị và diện tích vùng có thể đổi.

[OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)

### E03.01.02 — Spatial index, geofencing, routing và map tiles

Spatial index giảm ứng viên dựa trên vị trí hoặc hộp bao trước kiểm hình học chính xác. Geofencing xét điểm vào vùng theo chính sách biên. Routing xét mạng đường, trọng số và ràng buộc, không chỉ khoảng cách thẳng. Map tiles phân không gian theo zoom và ô; mảnh tile đúng không tự bảo đảm CRS hoặc quyền dữ liệu đúng.

[OGC API — Features](https://ogcapi.ogc.org/features/) · [PostGIS Manual](https://postgis.net/docs/)

### E03.01.03 — GeoJSON, imagery, STAC và phát hành dữ liệu

GeoJSON chuẩn hóa biểu diễn geometry và thuộc tính theo quy ước. Ảnh có extent, nhiều band, thời điểm và độ phân giải. STAC mô tả item và asset để truy theo nơi và thời gian. Catalog cần coverage, phiên bản và nguồn. Khi dữ liệu cũ hoặc mây che, giữ thuộc tính chất lượng thay vì hiển thị như quan sát hoàn chỉnh.

[RFC 7946](https://www.rfc-editor.org/rfc/rfc7946) · [STAC](https://stacspec.org/)

## E03.02 — Tính toán song song và tái lập khoa học

**Nguồn cấp mục.** [MPI Forum Documents](https://www.mpi-forum.org/docs/) · [HDF5 Documentation](https://portal.hdfgroup.org/documentation/hdf5/latest/index.html)

Đo tính đúng và khả năng tái lập cùng scaling, checkpoint và nguồn dữ liệu.

### E03.02.01 — MPI, OpenMP và HPC scheduling

MPI giao tiếp giữa process, OpenMP hỗ trợ song song bộ nhớ chia sẻ, scheduler cấp node và tài nguyên theo job. Strong scaling tăng tài nguyên với bài toán cố định; weak scaling giữ xấp xỉ phần việc mỗi worker. Đo compute, giao tiếp và I/O. Bài toán nhiều trao đổi biên có thể không tăng tốc như lượng lõi thô.

[MPI Forum](https://www.mpi-forum.org/docs/) · [OpenMP Specs](https://www.openmp.org/specifications/)

### E03.02.02 — Scientific data, checkpoint/restart và provenance

Định dạng như HDF5 lưu dữ liệu và metadata cấu trúc. Checkpoint cần trạng thái, tham số và mốc nhất quán. Restart thử biết kết quả khác bao nhiêu theo tolerance. Provenance lưu nguồn, seed, compiler hoặc thư viện và điều kiện chạy. So hash cho đầu ra xác định, còn phép tính song song dấu phẩy động có thể cần tiêu chí sai số.

[HDF5 Documentation](https://portal.hdfgroup.org/documentation/hdf5/latest/index.html) · [W3C PROV Overview](https://www.w3.org/TR/prov-overview/)

## So hai raster có cùng số ô

Hai ảnh đều có 100 × 100 ô. Ở ảnh thứ nhất mỗi ô vuông cạnh 10 m, ở ảnh thứ hai cạnh 20 m trong hệ tọa độ phẳng dùng cho ví dụ. Nếu toàn bộ ô hợp lệ, diện tích tương ứng là 1 và 4 km². Chỉ so số ô bị ngập sẽ đánh giá sai độ phủ. Đổi về đơn vị diện tích và kiểm mặt nạ ô thiếu dữ liệu trước khi so giữa hai ngày.

## Bài thực hành và tiêu chí kiểm chứng

Dùng hai lớp tọa độ cho cùng khu vực, đổi về CRS phù hợp, tính diện tích và chọn ảnh theo coverage. So strong/weak scaling của pipeline và chạy lại từ checkpoint.

**Đọc cùng chương này.** [A08](#a08) · [A10](#a10) · [C07](#c07)

<a id="e04"></a>

# E04 — Media, truyền phát, mạng xã hội và AdTech

**Nguồn cấp chương.** [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [ActivityPub](https://www.w3.org/TR/activitypub/)

## Bài toán mở đầu

Người xem ở mạng di động muốn chuyển chất lượng mà không đứng hình. Cùng lúc feed có nội dung bị báo cáo ở một máy chủ khác và hệ quảng cáo chỉ được đo theo quyền. Chương này nối media delivery với vòng đời nội dung và tín hiệu đo.

## Từ cách cũ đến cách hiện đại

Tải cả tệp và feed theo thời gian đơn giản. Media streaming tách encode, định dạng phân phối và lựa chọn chất lượng. Social feeds và AdTech tách xếp hạng, quản trị và consent để có thể giải thích quyết định.

## E04.01 — Audio, video và phân phối

**Nguồn cấp mục.** [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)

Đo quality of experience và trace dữ liệu từ nội dung gốc đến người xem.

### E04.01.01 — Codec, container, transcoding và adaptive bitrate

Codec mã hóa audio/video, container gộp luồng và metadata. Transcoding tạo rendition khác về bitrate hoặc kích thước. Adaptive bitrate chọn phiên bản theo mạng và buffer. Chọn chiều dài segment và khả năng đổi loại stream. Khi người dùng đứng hình, tách thời gian tải manifest, segment, decode và buffer.

[RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)

### E04.01.02 — Live, WebRTC, latency và QoE

Live có độ trễ từ capture tới playback. WebRTC phù hợp nhiều luồng tương tác cần delay thấp với hợp đồng mạng theo spec. Streaming phân đoạn thường dễ dùng cache hơn, với độ trễ tùy thiết kế. QoE gồm thời gian bắt đầu, stall, hình và âm. Tăng buffer giảm giật lúc mạng yếu nhưng làm phản hồi trễ, nên chọn theo mục đích.

[RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216) · [W3C WebRTC](https://www.w3.org/TR/webrtc/)

### E04.01.03 — Metadata, phụ đề, quyền nội dung và CDN

Metadata giữ tiêu đề, ngôn ngữ, quyền và phiên bản. Phụ đề có timing, định dạng và khả năng trợ năng. CDN giúp cache theo đường dẫn và policy. Nếu quyền thay theo vùng hoặc ngày, xác định điểm kiểm quyền, tín hiệu cache và trường hợp đổi sau khi phát hành. Test nhiều ngôn ngữ với cùng nội dung và thời điểm.

[W3C WebVTT](https://www.w3.org/TR/webvtt1/) · [RFC 8216 HLS](https://www.rfc-editor.org/rfc/rfc8216)

## E04.02 — Social graph, quảng cáo và quản trị nội dung

**Nguồn cấp mục.** [ActivityPub](https://www.w3.org/TR/activitypub/) · [IAB Tech Lab OpenRTB](https://iabtechlab.com/standards/openrtb/)

Feed và AdTech cần policy theo dữ liệu, quyền và đích phát.

### E04.02.01 — Feed, social graph, federation và moderation

Social graph giữ quan hệ và quyền thấy. Feed chọn ứng viên và xếp theo thời gian hoặc tín hiệu. Federation gửi hoạt động qua miền có chính sách khác nhau. Khi báo cáo, ghi nội dung, mốc và quyết định trong phạm vi quyền; xử lý ẩn ở miền mình khác yêu cầu phía khác gỡ. Có đường khiếu nại và rà quyền chia sẻ.

[ActivityPub](https://www.w3.org/TR/activitypub/) · [W3C ActivityStreams](https://www.w3.org/TR/activitystreams-core/)

### E04.02.02 — Ad auction, ad server, consent và attribution

Ad auction chọn ứng viên theo bid và quy tắc. Ad server phân phối theo điều kiện chiến dịch. Event impression hoặc click là kết quả quan sát có thời điểm. Consent và cấu hình hạn chế dữ liệu nào đi qua, attribution chọn cửa sổ và cách gán. Báo cáo cùng một giao dịch có thể khác tùy gán nguồn; giữ định nghĩa và xem trùng.

[IAB Tech Lab OpenRTB](https://iabtechlab.com/standards/openrtb/) · [W3C Privacy Principles](https://www.w3.org/TR/privacy-principles/)

## Buffer mua được bao nhiêu thời gian?

Trình phát có sẵn 12 giây video mã hóa ở 4 Mbit/s. Mạng chỉ tải thêm được 2 Mbit/s. Bỏ qua overhead và giả sử bitrate đều, mỗi giây phát tiêu hao ròng nửa giây buffer. Sau 24 giây bộ đệm sẽ cạn. Chuyển sớm sang rendition thấp hơn có thể duy trì phát liên tục. Với video trực tiếp cần tương tác, tăng buffer cũng làm người xem chậm hơn sự kiện thật.

## Bài thực hành và tiêu chí kiểm chứng

Vẽ pipeline video với ba rendition, một mạng đổi bitrate và hai ngôn ngữ. Trace một báo cáo nội dung federation và một campaign có hạn chế đo.

**Đọc cùng chương này.** [A05](#a05) · [B09](#b09) · [C07](#c07) · [C08](#c08)

<a id="e05"></a>

# E05 — Blockchain và tính toán lượng tử

**Nguồn cấp chương.** [NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en)

## Bài toán mở đầu

Một nhóm muốn chia sẻ sổ giữa nhiều tổ chức, một nhóm khác muốn thử bài tối ưu trên máy lượng tử. Hai quyết định có căn cứ hoàn toàn khác nhau. Ta tìm bảo đảm, chi phí và giới hạn của từng loại bằng ví dụ nhỏ.

## Từ cách cũ đến cách hiện đại

Sổ do một bên duy trì có thể audit được với thiết kế phù hợp. Blockchain phối hợp các bên bằng giao thức và dữ liệu liên kết. Tính toán lượng tử là thay đổi mô hình tính, không phải bước tiếp theo của blockchain.

## E05.01 — Sổ phân tán và hợp đồng thông minh

**Nguồn cấp mục.** [NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

Kiểm mô hình tin cậy và nguồn giá trị trước khi chọn cơ chế đồng thuận.

### E05.01.01 — Hash chain, consensus, finality và custody

Hash chain nối nội dung với dấu vết trước đó và giúp nhận biết chỉnh sửa trong mô hình tin cậy đã đặt. Consensus xác định thứ tự hoặc state chấp nhận theo giao thức. Finality biểu đạt xác nhận có thể đổi hay đã chốt theo điều kiện. Custody là quản lý khóa và quyền thao tác. Mất khóa, thay đổi quyền và đường khôi phục cần quyết định trước.

[NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

### E05.01.02 — Smart contract, gas, oracle và kiểm soát nâng cấp

Smart contract là chương trình chạy theo cơ chế của nền. Gas đo hoặc giới hạn tài nguyên theo hệ. Oracle đưa dữ kiện ngoài chuỗi, nên đặt quyền cập nhật, nguồn, freshness và cách xử lý khi không có dữ liệu. Với nâng cấp, đặc tả invariant, thẩm quyền, lịch và migration dữ liệu. Mô hình lớp bên ngoài mới có thể cập nhật oracle hoặc custody.

[NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

### E05.01.03 — Public, permissioned và quyền riêng tư

Public và permissioned khác điều kiện tham gia và quản trị. Sổ chia sẻ có thể làm bên tham gia thấy metadata hoặc giữ thông tin lâu hơn thiết kế API tập trung. So hệ thống với DB có audit độc lập theo mục tiêu xác minh, cách quản trị thay đổi và xóa dữ liệu. Nếu tất cả đều tin một chủ thể, chi phí phân tán cần được chứng minh bằng nhu cầu.

[NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

## E05.02 — Mô hình tính toán lượng tử

**Nguồn cấp mục.** [IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en)

Đọc mạch qua trạng thái và xác suất, rồi tách kết quả mô phỏng khỏi khả năng phần cứng.

### E05.02.01 — Qubit, gate, measurement và quantum circuit

Qubit biểu diễn trạng thái lượng tử, gate biến đổi trạng thái, measurement tạo kết quả theo phân phối phụ thuộc cơ sở đo. Mạch hai qubit dùng H trên qubit đầu rồi CNOT có thể chuẩn bị trạng thái cho kết quả tương quan 00 hoặc 11 theo quy ước tiêu chuẩn lý tưởng. Mô phỏng nhiều lần và so số đo, lưu thứ tự bit theo simulator.

[IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en)

### E05.02.02 — Noise, error correction và giới hạn thuật toán

Noise ảnh hưởng fidelity và độ sâu mạch thực hiện được. Error correction mã hóa qubit logic bằng nhiều tài nguyên vật lý theo scheme và ngưỡng. Speedup lý thuyết thường phụ thuộc oracle, cấu trúc input và độ chính xác. Đếm qubit, độ sâu, lượt đo và chi phí chuẩn bị dữ liệu trước khi kết luận có lợi trong ứng dụng.

[IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en)

## Một phép đo bị bỏ sót trong phép thử mạch

Khởi tạo hai qubit ở trạng thái 00, áp H lên qubit thứ nhất rồi CNOT với qubit thứ hai làm đích. Trong mô hình lý tưởng, phép đo cơ sở tính toán chỉ cho 00 hoặc 11 với xác suất mỗi kết quả bằng 1/2. Nếu chỉ báo tỷ lệ 0/1 của từng qubit riêng lẻ, một bộ sinh hai bit độc lập cũng có thể cho cùng tỷ lệ biên. Cần đếm phân phối đồng thời để kiểm tương quan. Riêng phép đo này vẫn chưa phân biệt trạng thái Bell với hỗn hợp cổ điển của 00 và 11.

## Bài thực hành và tiêu chí kiểm chứng

So hai lựa chọn sổ theo trust và finality. Mô phỏng mạch hai qubit, lập histogram xác suất và lặp với một mô hình noise có giả định.

**Đọc cùng chương này.** [A08](#a08) · [C01](#c01) · [C05](#c05)

<a id="e06"></a>

# E06 — Tích hợp doanh nghiệp, low-code và tự động hóa nghiệp vụ

**Nguồn cấp chương.** [UNECE UN/EDIFACT](https://service.unece.org/trade/untdid/texts/d426_d.htm) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

## Bài toán mở đầu

Đối tác gửi một tệp đặt hàng trễ và gửi lại theo mã khác. Quy trình RPA còn gặp màn hình đổi nút. Hệ phải xác định input nào đã nhận, bước nào có thể lặp và khi nào cần người quyết định.

## Từ cách cũ đến cách hiện đại

Import file và macro tăng tốc ngay nhưng phụ thuộc định dạng và giao diện. EDI và contract cải thiện tương tác. ESB, iPaaS hoặc workflow đưa mapping, quyền và ngoại lệ vào quản trị rõ hơn.

## E06.01 — Trao đổi dữ liệu và điều phối quy trình

**Nguồn cấp mục.** [UNECE UN/EDIFACT](https://service.unece.org/trade/untdid/texts/d426_d.htm) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

Xác định ranh giới nơi dữ liệu đổi nghĩa. Lưu dấu lần nhận và chính sách xử lý phần việc chưa hoàn tất.

### E06.01.01 — File batch, EDI, canonical model và mapping

File batch cần quy ước tên, mốc, encoding, mã lô và checksum nếu phù hợp. EDI đặt cấu trúc thông điệp theo standard và profile đối tác. Canonical model giúp nhiều nguồn gặp nhau, nhưng mapping phải bảo toàn đơn vị và dữ liệu bắt buộc. Tệp thiếu cần alert, trễ cần policy, gửi lại cần key nghiệp vụ hoặc bảng vi phạm. Giữ dữ liệu lỗi để sửa có kiểm duyệt.

[UNECE UN/EDIFACT](https://service.unece.org/trade/untdid/texts/d426_d.htm) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

### E06.01.02 — ESB, iPaaS, choreography và orchestration

ESB và iPaaS cung cấp tích hợp hoặc điều phối theo nền tảng. Choreography để thành phần phản ứng với event, orchestration đặt luồng điều phối ở một nơi. Chọn nơi retry phải biết lỗi đã tác động chưa, audit cảnh báo và liên kết mã. Khi không thể hoàn nguyên kỹ thuật, dùng hành động bù nghiệp vụ có quyền và chứng từ. Đừng giấu logic chủ đạo trong quá nhiều connector.

[Azure Architecture Patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

### E06.01.03 — Low-code, RPA, workflow có người và quản trị connector

Low-code hỗ trợ dựng workflow, RPA thao tác UI khi hệ khác không có interface phù hợp. UI đổi có thể làm bot dừng hoặc chọn sai. Kiểm state trước khi thao tác, lưu bằng chứng và chuyển người xử lý khi không chắc chắn. Connector dùng quyền tối thiểu và có lịch rotation. Workflow có người cần ca chờ, ủy quyền, hạn xử lý và lịch sử.

[Microsoft Power Platform CoE](https://learn.microsoft.com/en-us/power-platform/guidance/coe/starter-kit) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

## Một tệp mới chứa đơn cũ

Tệp B2 đến sau B1, có checksum khác vì đối tác thêm một dòng. B1 chứa đơn O1 và O2, B2 chứa O2 và O3. Chống trùng theo checksum sẽ nhận cả hai tệp. Ở bước ghi nghiệp vụ, khóa theo đối tác và mã đơn cho phép nhận mới O3 và đối chiếu O2. Nếu O2 có số lượng khác, đưa sang luồng sửa đổi theo hợp đồng thay vì bỏ qua mọi bản ghi trùng mã.

## Bài thực hành và tiêu chí kiểm chứng

Viết hợp đồng tệp đặt hàng có ca trễ, đổi mã và gửi lặp. So choreography và orchestration cho cùng workflow rồi mô phỏng lỗi connector sau rotation.

**Đọc cùng chương này.** [B02](#b02) · [B04](#b04) · [C01](#c01) · [D01](#d01)

<a id="e07"></a>

# E07 — Accessibility, quốc tế hóa và hệ thống có yêu cầu an toàn

**Nguồn cấp chương.** [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

## Bài toán mở đầu

Người dùng không nhìn thấy focus khi dùng bàn phím. Bản dịch sang ngôn ngữ RTL làm thứ tự điều khiển khó theo. Cùng lúc, thiết bị có quy trình dừng an toàn khi mất một cảm biến. Ba ca cần yêu cầu kiểm được và bằng chứng tương ứng.

## Từ cách cũ đến cách hiện đại

Thiết kế theo người thử đầu thường bỏ sót khả năng truy cập, locale hoặc trường hợp hệ thống nguy hiểm. Tiêu chuẩn, mô hình hazard và traceability biến hành vi đó thành điều thiết kế và kiểm chứng.

## E07.01 — Khả năng tiếp cận và toàn cầu hóa

**Nguồn cấp mục.** [WCAG 2.2](https://www.w3.org/TR/WCAG22/) · [Unicode CLDR](https://cldr.unicode.org/)

Thử bằng nhiều phương thức và locale. Cấu trúc giao diện phải giữ nghĩa trong điều kiện đó.

### E07.01.01 — Assistive technologies, accessible interaction và kiểm tra thực tế

Bàn phím cần focus rõ, thao tác đủ và thứ tự logic. Screen reader đọc tên, vai trò và trạng thái; thay đổi động cần thông báo phù hợp mà tránh làm phiền. Tùy chọn giảm chuyển động ảnh hưởng animation không thiết yếu. Kiểm cả mức zoom, màu, luồng điều hướng và thao tác thực tế. Tự động hóa phát hiện một phần nhưng không thấy mọi lỗi trải nghiệm.

[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

### E07.01.02 — Locale, plural, collation, RTL và translation pipeline

Locale chi phối số, ngày, đơn vị, plural và collation. RTL cần xử lý thứ tự layout cùng text hỗn hợp và biểu tượng định hướng. Translation pipeline lưu key, ngữ cảnh và version, tránh ghép mảnh câu theo thứ tự cố định. Kiểm text mở rộng và fallback. Sắp xếp hoặc so chuỗi phải theo yêu cầu nghiệp vụ thay vì dùng mặc định binary ở mọi nơi.

[Unicode CLDR](https://cldr.unicode.org/) · [W3C Internationalization](https://www.w3.org/International/)

## E07.02 — Safety-critical, assurance và vòng đời hệ thống

**Nguồn cấp mục.** [NASA Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)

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

**Đọc cùng chương này.** [A03](#a03) · [B03](#b03) · [B05](#b05) · [C06](#c06)

<a id="e08"></a>

# E08 — Product engineering, đạo đức và vai trò Tech Lead

**Nguồn cấp chương.** [ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## Bài toán mở đầu

Đội có ba yêu cầu: giảm bỏ cuộc khi checkout, thay dịch vụ bên thứ ba và bàn giao vận hành API. Tech Lead cần ưu tiên cùng bằng chứng, xem chi phí vòng đời và xem ai có thể chịu tác động ngoài dự kiến.

## Từ cách cũ đến cách hiện đại

Tính số tính năng giúp nắm đầu ra nhưng không cho biết kết quả. Product engineering nối giả thuyết, thử và đo. Ownership, đạo đức và bền vững mở rộng tiêu chí quyết định tới tác động và khả năng bảo trì.

## E08.01 — Kỹ thuật sản phẩm và tổ chức

**Nguồn cấp mục.** [DORA Capabilities](https://dora.dev/capabilities/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

Ra quyết định theo outcome, giả định và thời điểm xem lại. Đặt trách nhiệm cùng khả năng vận hành.

### E08.01.01 — Product outcome, roadmapping và đo giá trị

Outcome là thay đổi có ích trong hành vi hoặc kết quả, chẳng hạn giảm lỗi checkout sau khi người dùng bắt đầu. Roadmap mô tả giả thuyết và ưu tiên. Đặt metric, baseline và guardrail như tỷ lệ hoàn tiền. Nếu thêm retry làm tăng tỷ lệ thành công nhưng tăng khoản trùng, sửa thiết kế trước khi coi là đạt.

[DORA Capabilities](https://dora.dev/capabilities/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### E08.01.02 — Estimation, build vs buy, vendor lock-in và TCO

Estimation ghi phạm vi, khoảng và điều chưa biết. Build vs buy xét thời gian, quyền, tích hợp và khả năng đổi nhà cung cấp. TCO gồm phí, nhân lực, đào tạo, sự cố, dữ liệu và đường rời. Ghi điều kiện revisit như chi phí qua ngưỡng hoặc API không còn đáp ứng. Tránh dùng số đơn lẻ che giả định khuất.

[DORA Capabilities](https://dora.dev/capabilities/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

### E08.01.03 — Ownership, mentoring, feedback và ranh giới đội nhóm

Ownership xác định đội chịu trách nhiệm trạng thái, sự cố và thay đổi. Mentoring dùng bài thật với phạm vi và phản hồi cụ thể. Bàn giao cần runbook, alert, quyền trực và ca diễn tập. Đội mới cần chứng minh xử lý được lỗi thường và biết gọi ai khi mất phụ thuộc, còn đội cũ cung cấp hỗ trợ trong giai đoạn chuyển.

[DORA Capabilities](https://dora.dev/capabilities/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## E08.02 — Trách nhiệm nghề nghiệp, phần mềm mở và tính bền vững

**Nguồn cấp mục.** [ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) · [Open Source Initiative Licenses](https://opensource.org/licenses)

Nghĩa vụ đối với người sử dụng, cộng đồng và môi trường cần được gắn vào lựa chọn kỹ thuật cụ thể.

### E08.02.01 — License, copyright, open-source contribution và governance

License chỉ ra điều kiện sử dụng, sửa và phân phối theo văn bản. Copyright và attribution tách khỏi việc mã công khai. Lập inventory thành phần, license, thay đổi và cách phân phối. Open-source contribution cần theo quy trình dự án, quyền với nội dung và quyền duy trì. Khi không rõ nghĩa vụ, lấy nội dung gốc và review theo bối cảnh.

[ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) · [Open Source Initiative Licenses](https://opensource.org/licenses)

### E08.02.02 — Bias, privacy, lạm dụng và accessibility trong quyết định sản phẩm

Bias xét chênh tác động giữa nhóm, privacy xét mục đích và phạm vi dữ liệu, accessibility xét khả năng dùng. Mô tả abuse case theo tác động cần ngăn. Thử riêng hành trình nhóm bị ảnh hưởng, ghi nguy cơ và trade-off. Đưa điều kiện ngừng thử nghiệm nếu có tín hiệu tổn hại ngoài giả định.

[ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) · [Open Source Initiative Licenses](https://opensource.org/licenses)

### E08.02.03 — Chi phí năng lượng, vòng đời thiết bị và phát thải phần mềm

Năng lượng và phát thải cần phạm vi, thời điểm và đơn vị chức năng. So hai phương án theo cùng lượng giao dịch đúng và độ tin cậy. Xét vòng đời thiết bị và phần tài nguyên dùng chung theo phương pháp. Một cache giảm CPU nhưng tăng chi phí RAM hay dữ liệu lưu. Ghi giả định để người khác kiểm lại.

[Software Carbon Intensity](https://sci.greensoftware.foundation/)

## Giá trị của việc giảm thao tác lặp

Một công cụ tự động tiết kiệm trung bình 4 phút trên mỗi lượt xử lý. Với 300 lượt/tháng, thời gian gộp là 20 giờ/tháng. Nếu phát triển cần 60 giờ và bảo trì 5 giờ/tháng, lợi ích ròng theo giả định là 15 giờ/tháng và điểm hòa vốn sau 4 tháng. Trước khi duyệt, kiểm số lượt thật, lỗi cần xử lý lại và liệu thời gian tiết kiệm có chuyển được sang công việc khác.

## Bài thực hành và tiêu chí kiểm chứng

Viết decision memo cho thay provider với tiêu chí thành công, chi phí thoát, plan bàn giao và tác động người dùng. Chọn một thay đổi cần thí nghiệm và đặt guardrail.

**Đọc cùng chương này.** [B01](#b01) · [B02](#b02) · [C04](#c04) · [C06](#c06)

<a id="phan-f"></a>

# Phần F — Chuyên khảo và tra cứu mở rộng

Đào sâu hệ sinh thái, công cụ, hiệu năng, định dạng, phân phối và các ngành bổ sung.

**Nguồn định hướng.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

<a id="f01"></a>

# F01 — Chọn ngôn ngữ, framework và hệ công cụ theo bài toán

**Nguồn cấp chương.** [ACM CS2023](https://csed.acm.org/knowledge-areas/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## Bài toán mở đầu

Đội chọn stack cho ba việc: API đặt lịch I/O nhiều, CLI import và UI quản trị. Ba nhóm đề xuất công nghệ mình quen. Chương này tạo một bộ so sánh dùng cùng dữ liệu, tiêu chí vận hành và thời gian học.

## Từ cách cũ đến cách hiện đại

Chọn theo cú pháp thuận tay giúp khởi đầu. Khi sản phẩm cần nhiều môi trường và nhiều đội, runtime, công cụ, triển khai, khả năng tích hợp và hỗ trợ dài hạn quyết định chi phí thực.

## F01.01 — Hệ sinh thái web và dịch vụ

**Nguồn cấp mục.** [MDN Curriculum](https://developer.mozilla.org/en-US/curriculum/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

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

**Nguồn cấp mục.** [ACM CS2023](https://csed.acm.org/knowledge-areas/)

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

**Đọc cùng chương này.** [A09](#a09) · [B04](#b04) · [B05](#b05) · [B06](#b06)

<a id="f02"></a>

# F02 — Debugging, profiling và tối ưu đầu cuối

**Nguồn cấp chương.** [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [Brendan Gregg — USE Method](https://www.brendangregg.com/usemethod.html)

## Bài toán mở đầu

Trang xử lý đơn bị chậm sau một lần deploy. Một nhóm cho rằng DB, nhóm khác cho rằng frontend. Chương này xây baseline, cô lập một giả thuyết và đo lại để biết sửa ở đâu.

## Từ cách cũ đến cách hiện đại

Đo tổng thời gian cho một triệu chứng, nhưng tối ưu theo phỏng đoán có thể chỉ dời chi phí. Debugger, benchmark và trace giúp chia theo lớp và lặp phép đo.

## F02.01 — Chẩn đoán và thí nghiệm có kiểm soát

**Nguồn cấp mục.** [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/) · [Brendan Gregg — USE Method](https://www.brendangregg.com/usemethod.html)

Chọn câu hỏi, công cụ và đoạn dữ liệu đại diện. Đo lại với điều kiện nhất quán.

### F02.01.01 — Reproduction, bisect và debugger

Reproduction tối thiểu giữ kích thước, trạng thái và bước gây lỗi. Git bisect tìm commit theo một predicate có thể chạy lại. Debugger kiểm call stack, biến và breakpoint, nhưng có thể đổi timing trong lỗi đồng thời. Ghi ca không ổn định thay vì gán pass/fail tùy lần. Nếu commit không chạy, dùng hành vi skip có phân tích.

[Git Bisect](https://git-scm.com/docs/git-bisect) · [GDB Manual](https://sourceware.org/gdb/current/onlinedocs/gdb.html/)

### F02.01.02 — Benchmark, warm-up, phân vị và coordinated omission

Benchmark ghi tải phát, tải nhận, warm-up, thời gian lấy mẫu và phân vị. Coordinated omission có thể xảy ra khi công cụ chờ response trước khi phát việc kế tiếp, nên đo ít request trong đúng lúc dịch vụ chậm. So với mô hình arrival phù hợp. Cần đo cùng trạng thái cache và xem p50, p95, p99 thay vì đọc trung bình.

[HdrHistogram](https://github.com/HdrHistogram/HdrHistogram) · [OpenJDK JMH](https://openjdk.org/projects/code-tools/jmh/)

### F02.01.03 — CPU profile, flame graph, GC và memory leak

CPU profile chỉ ra phần chạy CPU. Off-CPU hoặc lock profile cho phần đợi. Flame graph trực quan hóa stack theo mẫu và chiều rộng phản ánh tỷ trọng, không phải trình tự. GC có thể tạo pause hoặc tốn CPU. Heap profile kiểm giữ tham chiếu và phân bố theo tuổi. So tăng ổn định sau warm-up với rò tăng không giới hạn.

[Brendan Gregg — Flame Graphs](https://www.brendangregg.com/flamegraphs.html) · [Go Diagnostics](https://go.dev/doc/diagnostics)

### F02.01.04 — Web/mobile jank, DB plan và end-to-end trace

Jank có thể do input, main thread, layout, render hoặc ảnh. DB plan mô tả query và tài nguyên. End-to-end trace liên kết các pha qua deadline, latency và các nhánh song song. Tách span chồng nhau khi cộng, chọn budget từ người dùng đến truy vấn. Thử đổi một bottleneck, rồi đo cả tail và mức sử dụng tài nguyên.

[Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/) · [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/)

## Đọc phân vị khi một yêu cầu bị treo

Sắp 100 thời gian phản hồi theo thứ tự tăng dần. Với 99 lần ở 10 ms và một lần ở 2.010 ms, trung bình là 30 ms. Theo cách lấy hạng gần nhất, p99 vẫn là 10 ms. Nếu hợp đồng yêu cầu mọi lượt hoàn thành dưới một giây, lượt cuối đã vi phạm. Khi báo cáo hãy kèm số mẫu, cách tính phân vị, số timeout và cửa sổ đo.

## Bài thực hành và tiêu chí kiểm chứng

Dựng baseline và phép thử cho một trang hoặc API. Thu trace, CPU profile và execution plan phù hợp. Đưa ra kết luận được hỗ trợ bởi hai tín hiệu và chạy lại sau thay đổi.

**Đọc cùng chương này.** [A10](#a10) · [B05](#b05) · [B06](#b06) · [B08](#b08) · [C04](#c04)

<a id="f03"></a>

# F03 — Định dạng, serialization và khả năng tương tác

**Nguồn cấp chương.** [JSON Schema](https://json-schema.org/specification) · [Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/)

## Bài toán mở đầu

Một đối tác gửi tệp CSV có dấu phẩy trong tên, một ứng dụng cũ đọc payload khác version, và hai hệ tính checksum khác dù dữ liệu nhìn giống nhau. Ta sẽ biến định dạng thành contract có fixture.

## Từ cách cũ đến cách hiện đại

Bố cục ngầm dễ bắt đầu nhưng gây sai khi bên gửi và bên nhận đổi độc lập. Schema, mã hóa có đặc tả và canonicalization đặt quy tắc có thể kiểm thử.

## F03.01 — Dữ liệu văn bản, nhị phân và artifact

**Nguồn cấp mục.** [RFC 8259 JSON](https://www.rfc-editor.org/rfc/rfc8259) · [Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/)

Đặt cú pháp, ngữ nghĩa và cách evolution riêng. Chọn truyền dòng hay truy cập ngẫu nhiên theo workload.

### F03.01.01 — CSV, JSON, XML, YAML và schema validation

CSV dùng quy ước delimiter, quoting, dòng và encoding theo hợp đồng. JSON có kiểu và cấu trúc nhưng vẫn cần schema. XML có cấu trúc và namespace. YAML có quy tắc style và type theo version/loader. Test dấu phân cách trong chuỗi, dòng mới, trường trống, BOM và kiểu ngầm. Chốt cách xử lý tên field trùng hoặc dữ liệu thừa theo định dạng.

[RFC 4180 CSV](https://www.rfc-editor.org/rfc/rfc4180) · [JSON Schema](https://json-schema.org/specification)

### F03.01.02 — Protobuf, Avro, CBOR và evolution

Protobuf giữ field number và quy tắc tương thích của wire. Avro có writer schema và reader schema với cơ chế resolution. CBOR là biểu diễn nhị phân cho dữ liệu có cấu trúc, với profile riêng khi cần canonical. Dựng cặp schema cũ/mới thêm field và thử đọc hai chiều. Không đổi nghĩa hoặc tái dùng mã field cũ mà bỏ qua reader hiện có.

[Protocol Buffers Programming Guides](https://protobuf.dev/programming-guides/) · [Apache Avro Specification](https://avro.apache.org/docs/current/specification/)

### F03.01.03 — Compression, checksum, canonicalization và streaming

Nén giảm byte nhưng tăng CPU và ảnh hưởng truy cập ngẫu nhiên theo cấu trúc khối. Checksum kiểm lỗi hoặc tính toàn vẹn theo cơ chế và giả định. Canonicalization tạo biểu diễn quyết định khi cần ký hoặc so byte. Streaming đọc theo block hoặc record và yêu cầu giới hạn tài nguyên. Tách validate schema với xác minh nguồn và quyền đọc.

[RFC 1952 Gzip](https://www.rfc-editor.org/rfc/rfc1952) · [RFC 8785 JSON Canonicalization](https://www.rfc-editor.org/rfc/rfc8785)

## Một mã nhân viên mất hai số 0

Nguồn xuất mã nhân viên `00127`. Nếu bên nhận ép mã sang số nguyên rồi ghi lại dưới dạng chuỗi, kết quả thành `127`. Hai giá trị có thể dẫn tới hai hồ sơ khác nhau. Đặc tả trường là chuỗi, giữ nguyên độ dài nếu nghiệp vụ yêu cầu và thêm ca đọc → ghi → đọc với giá trị kỳ vọng `00127`. Áp dụng cùng ca kiểm tra cho cả CSV lẫn JSON.

## Bài thực hành và tiêu chí kiểm chứng

Tạo fixture có Unicode, dấu phẩy, dòng mới và field mới. Viết hai reader rồi so kết quả. Đo đọc tuần tự và một phần dữ liệu. Xác minh cùng canonical bytes trước khi so checksum.

**Đọc cùng chương này.** [A03](#a03) · [B04](#b04) · [B08](#b08)

<a id="f04"></a>

# F04 — SaaS, enterprise onboarding và quá trình chuyển hệ thống

**Nguồn cấp chương.** [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html) · [RFC 7644 SCIM](https://www.rfc-editor.org/rfc/rfc7644)

## Bài toán mở đầu

Khách enterprise cần SSO, nhập dữ liệu lớn và dùng gói riêng. Dịch vụ đã có tenant khác. Chương này xem quyền cách ly, tùy biến, ghi phí và cutover khi chuyển từ hệ cũ.

## Từ cách cũ đến cách hiện đại

Cài riêng mỗi khách dễ phân ranh, nhưng tốn vận hành. SaaS dùng chung cần tenant model, entitlement và chuyển đổi có kiểm soát. Một số khách có thể vẫn dành riêng tầng dữ liệu hoặc ring.

## F04.01 — Kiến trúc sản phẩm nhiều khách hàng

**Nguồn cấp mục.** [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)

Onboarding là chuỗi trạng thái của tenant, dữ liệu, danh tính, quyền và cơ chế thanh toán.

### F04.01.01 — Tenant isolation, customization và deployment rings

Pool chia sẻ tài nguyên, silo dành riêng, hybrid phối hợp hai cách. Tenant isolation là yêu cầu chạy, không phải tên deployment. Kiểm từ identity tới truy vấn, cache và log. Tùy biến qua cấu hình có schema. Ring đưa thay đổi theo nhóm có thể quan sát, với chính sách dừng. Test bằng hai tenant dùng cùng mã cục bộ và cùng API.

[AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)

### F04.01.02 — Entitlement, metering và billing theo mức dùng

Entitlement quyết định chức năng, metering thu lượng, billing biến lượng thành khoản theo gói và kỳ. Giữ ID, event time và đơn vị. Nếu event trùng hoặc đến muộn, policy xác định hợp nhất hoặc điều chỉnh kỳ. Đối chiếu hóa đơn về dữ liệu đã công nhận, giữ độ trễ và nguồn version pricing.

[Stripe Billing](https://docs.stripe.com/billing) · [AWS SaaS Lens](https://docs.aws.amazon.com/wellarchitected/latest/saas-lens/saas-lens.html)

### F04.01.03 — SSO, SCIM, import và lifecycle khách hàng

SSO cho phép dùng IdP theo contract; SCIM hỗ trợ quản lý vòng đời danh tính. Mapping nhóm cần version và cách xử lý khi tên đổi. Import dữ liệu có validation, báo lỗi, staging và chứng cứ retry. Khi nhân viên rời tổ chức, thu hồi quyền mới theo profile, xác định session cũ và audit. Thiết kế tenant offboarding gồm export và retention khi áp dụng.

[RFC 7644 SCIM](https://www.rfc-editor.org/rfc/rfc7644) · [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)

### F04.01.04 — Legacy coexistence, reconciliation, cutover và rollback

Coexistence cho hệ cũ và mới vận hành cùng lúc theo nguồn có thẩm quyền. Đối soát record, tổng và ngoại lệ; chốt cutoff và điều kiện chuyển theo tenant. Rollback xét dữ kiện đã ghi ở hệ mới, tránh mất thay đổi sau thời điểm chuyển. Chọn đồng bộ tạm, forward fix hoặc chuyển lại dựa trên contract và bài diễn tập.

[Azure Strangler Fig](https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig)

## Hai khách hàng cùng có hóa đơn số 42

Khách hàng A và B đều có hóa đơn 42. Một bộ nhớ đệm dùng riêng số hóa đơn làm khóa có thể trả dữ liệu của A cho B. Lấy định danh khách hàng từ ngữ cảnh phiên đã xác thực, kiểm quyền đọc và tạo khóa theo cặp (khách hàng, hóa đơn). Trong kiểm thử, nạp hóa đơn của A trước rồi đọc hóa đơn của B trong phiên riêng. Kết quả phải chứa đúng số tiền của B.

## Bài thực hành và tiêu chí kiểm chứng

Thiết kế onboarding hai tenant, import có record trùng, cấu hình IdP, log metering và mock cutover. Chứng minh quyền chéo bị chặn và xác định nguồn sau rollback.

**Đọc cùng chương này.** [B02](#b02) · [C03](#c03) · [C06](#c06) · [D01](#d01)

<a id="f05"></a>

# F05 — Tin học nghiên cứu, dữ liệu học thuật và khoa học sự sống

**Nguồn cấp chương.** [NIH Data Sharing](https://www.grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms) · [Common Workflow Language](https://www.commonwl.org/v1.2/)

## Bài toán mở đầu

Một nhóm khác muốn chạy lại phân tích từ bộ dữ liệu công bố nhưng file đã đổi và notebook không ghi phiên bản thư viện. Chương này bảo toàn đầu vào, phương pháp, metadata và khả năng diễn giải bằng dữ liệu tổng hợp.

## Từ cách cũ đến cách hiện đại

Tệp cá nhân và notebook hỗ trợ khám phá. Workflow và repository cho phép tái chạy với phiên bản cố định và biết kết quả nào dựa trên dữ liệu nào. Tái lập cũng cần hiểu giả định đo.

## F05.01 — Dữ liệu nghiên cứu và phép tính tái lập

**Nguồn cấp mục.** [Common Workflow Language](https://www.commonwl.org/v1.2/) · [DataCite Metadata Schema](https://schema.datacite.org/)

Ghi vừa đủ để chạy lại, đối chiếu dữ liệu và tuân thủ điều khoản chia sẻ.

### F05.01.01 — Workflow, container, provenance và dataset versioning

Workflow mô tả job, đầu vào, đầu ra và dependency. Container có thể đóng gói môi trường, nhưng dữ liệu và tham số vẫn cần định danh. Dataset versioning giữ snapshot hoặc digest. Provenance lưu nguồn, biến đổi, công cụ và thời điểm. Chạy lại trên máy khác kiểm hash khi deterministic, hoặc tolerance với số học khác platform.

[Common Workflow Language](https://www.commonwl.org/v1.2/) · [DataCite Metadata Schema](https://schema.datacite.org/)

### F05.01.02 — Metadata, DOI, repository và điều khoản chia sẻ

Metadata mô tả tác giả, thời điểm, phương pháp, định dạng, phiên bản và license. DOI giúp trỏ đối tượng theo cơ chế, vẫn cần xem DOI dẫn phiên bản cụ thể hay landing page tổng. Repository áp quyền, embargo và thông tin cách trích. Kiểm một người đọc độc lập có tìm được đơn vị đo và điều kiện sử dụng.

[Common Workflow Language](https://www.commonwl.org/v1.2/) · [DataCite Metadata Schema](https://schema.datacite.org/)

### F05.01.03 — Dữ liệu tham chiếu, định dạng và phân tích thống kê

Dữ liệu tham chiếu có phiên bản và điều kiện ứng dụng. Kiểm field, đơn vị, mã thiếu, nguồn và phương pháp thu trước khi chọn phân tích. Ví dụ dùng dữ liệu tổng hợp để thử thống kê với nhóm khác nhau và missingness, ghi giả định độc lập hoặc phân phối. Chính sách chia sẻ tách thông tin công khai khỏi những gì chỉ dùng nội bộ.

[NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/) · [NIH Data Sharing](https://www.grants.nih.gov/policy-and-compliance/policy-topics/sharing-policies/dms)

## Tái lập trung bình sau một lần thay dữ liệu

Ba lần đo cho kết quả 4, 5 và 9 mg. Trung bình là 6 mg. Khi phòng thí nghiệm sửa lần cuối thành 6 mg, trung bình mới là 5 mg. Lưu phiên bản bảng đầu vào, đơn vị, quy tắc làm tròn và mã tính cho từng lần công bố. Người đọc có thể tái tạo cả hai kết quả và truy nguyên chênh lệch về đúng phép đo.

## Bài thực hành và tiêu chí kiểm chứng

Tạo workflow hai bước với dữ liệu giả lập, manifest phiên bản và metadata. Chạy lại và ghi tiêu chí kết quả. Đưa cho một người khác thử tìm đơn vị và phép biến đổi.

**Đọc cùng chương này.** [C07](#c07) · [E03](#e03)

<a id="f06"></a>

# F06 — Nền tảng tính toán chuyên dụng và mô hình triển khai mới

**Nguồn cấp chương.** [WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [RISC-V Specifications](https://riscv.org/specifications/)

## Bài toán mở đầu

Một ứng dụng muốn chạy plugin từ nhiều nền và tìm nguyên nhân kernel nhận I/O chậm. Một thành phần khác có deadline thấp. Ba nhu cầu dùng ba cách tính, cô lập hoặc offload khác nhau.

## Từ cách cũ đến cách hiện đại

Binary trực tiếp dễ dùng với môi trường đã biết. Sandbox tăng tính khả chuyển, kernel telemetry đưa tín hiệu gần hệ thống, còn logic khả trình thay đổi phần thực hiện ở phần cứng. Mỗi lớp cần đối chiếu tài nguyên và biên quyền.

## F06.01 — Sandbox, kernel instrumentation và thiết kế phần cứng

**Nguồn cấp mục.** [WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [RISC-V Specifications](https://riscv.org/specifications/)

Chọn cơ chế theo biên thực thi, phần cứng và điều kiện kiểm chứng.

### F06.01.01 — WebAssembly, WASI và plugin isolation

WebAssembly định nghĩa mô hình module và thực thi có ranh giới. WASI đưa các interface hệ thống phù hợp với host, tùy phiên bản. Khi plugin chỉ cần đọc một thư mục, khai báo capability cần và giới hạn CPU, memory, deadline. Xác định host nào hỗ trợ cùng spec. Sandbox có hiệu quả theo runtime, cấu hình và interface được phơi.

[WebAssembly Core Specification](https://webassembly.github.io/spec/core/) · [WASI](https://wasi.dev/)

### F06.01.02 — eBPF, verifier và telemetry kernel

eBPF cho phép thực thi chương trình được kiểm theo verifier và loại hook phù hợp. Dùng telemetry để đo thời gian hoặc đếm sự kiện. Chọn kích thước map, quyền attach và dữ liệu xuất phù hợp. Cảnh giác overhead nếu hook chạy rất thường. Diễn tập phòng thủ trong môi trường lab, không dựa vào tín hiệu đó để khẳng định mọi tầng không còn lỗi.

[Linux BPF Documentation](https://docs.kernel.org/bpf/)

### F06.01.03 — FPGA, HDL, ISA mở và acceleration

HDL mô tả mạch và FPGA cho cấu hình logic theo target. Pipeline phần cứng có thể tăng throughput sau khi dữ liệu vào đủ, đồng thời cần timing closure, giao tiếp và xác minh. ISA mở xác định giao diện lệnh, không tự định cách triển khai. So với xử lý song song phần mềm theo latency đầu tiên, throughput ổn định và chi phí tích hợp.

[AMD Vivado Design Flows](https://docs.amd.com/r/en-US/ug892-vivado-design-flows-overview) · [RISC-V Specifications](https://riscv.org/specifications/)

## Một bộ đếm mất sự kiện

Bộ thu chuyển 980 bản ghi ra khỏi vùng đệm trong lúc nguồn ghi nhận 1.000 sự kiện. Nếu hai bộ đếm cùng phạm vi thời gian, bắt đầu với vùng đệm rỗng và cuối kỳ còn 12 bản ghi, còn 8 sự kiện phải giải thích. So với bộ đếm rơi sự kiện, kiểm ranh giới thời gian rồi mới dùng số liệu để suy ra hành vi của hệ thống.

## Bài thực hành và tiêu chí kiểm chứng

Đặt quyền và ngân sách cho plugin, chọn hai metric kernel để chẩn đoán và tính độ trễ–throughput của một pipeline ba giai đoạn.

**Đọc cùng chương này.** [A03](#a03) · [A04](#a04) · [A09](#a09) · [A10](#a10) · [C03](#c03)

<a id="f07"></a>

# F07 — Các ngành ứng dụng mở rộng và phương pháp bổ sung ngành mới

**Nguồn cấp chương.** [OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

## Bài toán mở đầu

Một nhóm muốn áp mô hình sách vào hệ quản lý giải đấu, kênh viện trợ và lưu trữ tòa soạn. Mỗi ngành có định danh, bằng chứng và nghĩa vụ công bố khác nhau. Chương này đưa mẫu khảo sát có thể lặp.

## Từ cách cũ đến cách hiện đại

Tự động hóa một nhiệm vụ giúp thấy lợi ích cục bộ. Mô hình ngành nối actor, quy trình và chuẩn trao đổi để tác giả không nhầm tài liệu vendor với luật hoặc mọi cách triển khai.

## F07.01 — Ngành dịch vụ, hoạt động cộng đồng và nội dung

**Nguồn cấp mục.** [OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C ActivityStreams](https://www.w3.org/TR/activitystreams-core/)

Chọn tình huống, nguồn dữ liệu và lý do lưu theo từng ngành.

### F07.01.01 — Thể thao, giải đấu và wearable

Giải đấu có đội, lịch đấu, kết quả tạm và kết quả xác nhận. Wearable tạo mẫu đo có phương pháp, thiết bị và timestamp. Khi sửa tỷ số, phát sự kiện cập nhật thay vì làm mất bản ghi công bố trước. Định nghĩa độ trễ và quyền dữ liệu cá nhân, phân biệt dữ liệu theo dõi vận động và kết quả chính thức.

[Garmin FIT Protocol](https://developer.garmin.com/fit/protocol/) · [IPTC SportsML](https://iptc.org/standards/sportsml-g2/)

### F07.01.02 — Quyên góp, phi lợi nhuận và viện trợ

Phi lợi nhuận có cam kết tài trợ, điều kiện giải ngân, hoạt động và báo cáo. Một cam kết không đồng nghĩa đã chuyển tiền. Ghi nguồn, loại tiền, thời điểm và mục đích giới hạn. Báo cáo công khai có thể công bố tổng hợp và số đã đối soát, tránh chia quá mức chi tiết người nhận hỗ trợ.

[IATI Standard](https://iatistandard.org/en/iati-standard/)

### F07.01.03 — Báo chí, xuất bản, quyền nội dung và văn hóa

Tòa soạn và kho văn hóa có tác phẩm, edition, revision, ảnh và quyền sử dụng. Bản sửa có lý do, nguồn và thời điểm. Quyền phát hành khác theo vùng, kênh và thời gian. Trace khi ảnh bị thay, đâu là asset mới, bài hiện tại và bản đã được trích. Metadata hỗ trợ liên thông giữa kho và trình xem.

[IPTC NewsML-G2](https://iptc.org/standards/newsml-g2/) · [IIIF Presentation API](https://iiif.io/api/presentation/3.0/)

## F07.02 — Phương pháp lập hồ sơ ngành

**Nguồn cấp mục.** [OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

Khi thêm ngành, mô tả ranh giới và điều kiện trước khi đặt mã chương.

### F07.02.01 — Actor, capability, process, document và invariant

Actor là bên hành động. Capability là khả năng nghiệp vụ. Process mô tả phối hợp, document giữ bằng chứng, invariant xác định điều cần luôn đúng. Ví dụ giải đấu, trọng tài xác nhận kết quả theo quy định, hệ công bố theo thời điểm, một trận chỉ có một kết quả chính thức hiệu lực. Viết ngoại lệ và nguồn dữ liệu có thẩm quyền trước khi vẽ sơ đồ.

[OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

### F07.02.02 — Chuẩn ngành, phạm vi pháp lý và dữ liệu thật–giả

Chuẩn trao đổi mô tả định dạng hoặc giao thức. Tài liệu minh họa cho một cách làm. Văn bản quy phạm có phạm vi, thẩm quyền và hiệu lực. Khi ví dụ cần dữ liệu, dùng fixture tổng hợp với giả định công khai, tránh sao thông tin cá nhân thật. Nếu luật hoặc thuật ngữ chưa xác định, gắn điểm chờ review theo địa phương.

[OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)

## Đặc tả sức chứa cho một lớp học cộng đồng

Phòng có 20 ghế và 19 người đã xác nhận. Khi hai người đăng ký cùng lúc, quy tắc phân bổ cho phép một người nhận ghế cuối, người còn lại vào danh sách chờ. Hỏi người điều phối quyền ưu tiên, thời hạn giữ chỗ và cách xử lý hủy đăng ký. Các câu trả lời xác định trạng thái và thứ tự xét duyệt mà tác giả cần đưa vào hồ sơ ngành.

## Bài thực hành và tiêu chí kiểm chứng

Chọn ngành địa phương, mô tả 5 actor, 3 chứng từ, 2 invariant và một ngoại lệ. Tạo danh mục nguồn tách luật, chuẩn trao đổi và vendor.

**Đọc cùng chương này.** [D01](#d01) · [D11](#d11) · [D14](#d14) · [E04](#e04) · [E06](#e06)

<a id="f08"></a>

# F08 — Thuật toán nâng cao và cấu trúc dữ liệu theo workload

**Nguồn cấp chương.** [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/) · [Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

## Bài toán mở đầu

Tập log lớn hơn RAM. Nhóm cần tính tổng theo khoảng, tìm chuỗi và kiểm xem khóa có xuất hiện mà không lưu toàn bộ. Ta sẽ so lời giải chính xác, gần đúng và theo chi phí block.

## Từ cách cũ đến cách hiện đại

Cấu trúc trong RAM giả định truy cập đủ rẻ. Với nhiều version, dữ liệu ngoài bộ nhớ hoặc stream, chi phí I/O và loại sai số quan trọng. Chọn cơ chế bằng workload đã biết và baseline.

## F08.01 — Cây, chuỗi và cấu trúc chuyên dụng

**Nguồn cấp mục.** [MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

Xác định loại cập nhật, phạm vi query, yêu cầu version và mô hình truy cập.

### F08.01.01 — Fenwick tree, segment tree và range query

Fenwick tree hỗ trợ tổng prefix và point update trong nhiều bài cộng, dùng bố cục mảng và thao tác theo bit. Segment tree giữ aggregate trên các đoạn, tiện cho phép kết hợp rộng hơn và range update khi có cơ chế lazy phù hợp. Đo thời gian và bộ nhớ dưới hai kiểu workload. Chốt interval gồm hay không gồm điểm cuối.

[MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

### F08.01.02 — String matching, suffix array và rolling hash

Tìm chuỗi mẫu đơn có nhiều thuật toán tuyến tính theo mô hình. Suffix array sắp các hậu tố để truy nhiều mẫu sau xây. Rolling hash tính dấu vết cửa sổ nhanh nhưng có thể đụng hash, cần đối chiếu nội dung hoặc nói rõ xác suất sai. So chi phí xây, số truy vấn và bộ nhớ đối với corpus cụ thể, gồm Unicode và normalization.

[MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

### F08.01.03 — Persistent structure, external memory và cache-oblivious

Persistent structure giữ được version, thường nhờ chia sẻ phần không đổi và sao đường thay đổi. External-memory algorithm tối ưu truy cập block. Cache-oblivious bố trí hoặc chia việc để tận dụng nhiều cấp mà không cần kích thước block làm tham số trong mô hình. Đếm số block đọc, lượng version còn giữ và ảnh hưởng xóa lịch sử.

[MIT Advanced Data Structures](https://ocw.mit.edu/courses/6-851-advanced-data-structures-spring-2012/)

## F08.02 — Luồng dữ liệu, sketch và thuật toán quy mô lớn

**Nguồn cấp mục.** [Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

Đo sai số theo loại câu hỏi, kích thước, phân bố và bộ nhớ.

### F08.02.01 — Bloom filter, Count-Min Sketch và HyperLogLog

Bloom filter trả membership gần đúng, có false positive ở cấu hình chuẩn và không false negative nếu chỉ insert và dùng đúng. Count-Min Sketch ước lượng tần suất với thiên lệch theo điều kiện mô hình append và hash. HyperLogLog ước lượng số phân biệt, không trả membership. Chọn theo query, tham số bộ nhớ và kiểm sai số trên luồng lệch.

[Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

### F08.02.02 — Reservoir sampling, locality-sensitive hashing và gần đúng

Reservoir sampling giữ mẫu kích thước k của luồng không biết trước độ dài, với quy tắc để mỗi phần tử có cơ hội phù hợp. Locality-sensitive hashing tăng khả năng điểm gần rơi vào cùng bucket theo thước đo. Báo recall, chi phí xây, bộ nhớ và so exact baseline trên tập vừa đủ. Khi dữ liệu thay, đánh giá lại và gắn seed cho run.

[Stanford Mining of Massive Datasets](https://www.cambridge.org/core/books/mining-of-massive-datasets/9CFE54DDEC0DA5F9558597816E5848C3)

## Ước lượng tần suất khi hai khóa trùng ô

Trong Count-Min Sketch dùng bộ đếm không âm và chỉ tăng, khóa A xuất hiện ba lần. Do va chạm với các khóa khác, hai hàng ở vị trí của A lần lượt chứa 5 và 3. Lấy giá trị nhỏ nhất cho ước lượng 3. Nếu cả hai hàng cùng bị cộng thêm hai lượt từ khóa khác, ước lượng thành 5. Trường hợp thứ hai giải thích vì sao ứng dụng cần giới hạn sai số khi xếp hạng.

## Bài thực hành và tiêu chí kiểm chứng

Đo hai cấu trúc range trên input cố định. Dựng stream có phân bố lệch, tính distinct chính xác và gần đúng, kiểm tỷ lệ false positive. Lưu seed và sai số.

**Đọc cùng chương này.** [A07](#a07) · [A08](#a08) · [B09](#b09)

<a id="f09"></a>

# F09 — Phân phối phần mềm, dependency governance và đa nền tảng

**Nguồn cấp chương.** [Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

## Bài toán mở đầu

Hai ứng dụng cùng dùng một thư viện. Bản mới bỏ field và làm client cũ lỗi; một thiết bị kiến trúc khác lại tải binary sai. Chương này đi từ đồ thị phụ thuộc đến tương thích và đường cập nhật.

## Từ cách cũ đến cách hiện đại

Trao binary trực tiếp phù hợp số ít máy, nhưng khó truy provenance và hợp đồng. Registry, versioning và công cụ cập nhật giúp giữ đường phân phối có thể kiểm.

## F09.01 — Package, compatibility và phân phối

**Nguồn cấp mục.** [Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

Phân phối sản phẩm là hợp đồng theo version, target, nguồn và khả năng trở về trạng thái dùng được.

### F09.01.01 — Dependency graph, lockfile, registry và cache

Dependency graph phân trực tiếp và bắc cầu, có runtime, build hoặc test. Lockfile ghi cách giải theo hệ sinh thái. Registry phân phối và giữ metadata. Cache tăng tốc nhưng cần key từ cấu hình và source có nghĩa. Lập inventory phần thực sự đi vào artifact, kiểm sự khác nhau giữa tệp được lock, package cài và binary phát hành.

[Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

### F09.01.02 — SemVer, deprecation, API/ABI compatibility và LTS

SemVer dùng version phụ thuộc khái niệm public API và quy ước. ABI compatibility xét binary đã build, khác source API. Deprecation công bố đường chuyển, mốc và metric sử dụng. Một bản LTS có hỗ trợ theo chính sách riêng. Đặt contract test cho client cũ, gửi cảnh báo thích hợp và có điều kiện ngừng hỗ trợ theo dữ kiện.

[Semantic Versioning](https://semver.org/) · [Reproducible Builds](https://reproducible-builds.org/docs/)

### F09.01.03 — Cross-compilation, artifact signing và auto-update

Cross-compilation chọn target OS/arch, toolchain và dependency native. Artifact signing xác minh nguồn theo chính sách. Auto-update kiểm version, kênh, target, toàn vẹn, quyền và dữ liệu cũ. Đặt cơ chế thử có thể dừng, lưu trạng thái cập nhật và đường recovery nếu tải hỏng. Phân biệt cập nhật lại bản cũ với hạ version trái chính sách.

[The Update Framework Specification](https://theupdateframework.github.io/specification/latest/) · [Go Build Documentation](https://pkg.go.dev/cmd/go)

## Giữ cho phiên bản cũ đọc được sự kiện mới

Bản 1 nhận sự kiện gồm mã đơn và số tiền. Bản 2 thêm đơn vị tiền tệ. Nếu dữ liệu cũ từng dùng nhiều loại tiền, tự điền VND sẽ làm sai lịch sử. Thử bốn cặp giữa hai phiên bản bên ghi và hai phiên bản bên đọc. Với bản ghi thiếu đơn vị, dùng thông tin có thể truy nguyên từ đơn gốc hoặc đưa vào hàng chờ xử lý. Ghi điều kiện nâng cấp và hạ phiên bản vào quyết định phát hành.

## Bài thực hành và tiêu chí kiểm chứng

Tạo ma trận target và phiên bản. Thử client cũ với cả hai API và kiểm cho thiết bị mẫu chỉ nhận được bản phù hợp. Mô phỏng cập nhật hỏng.

**Đọc cùng chương này.** [A09](#a09) · [B01](#b01) · [C02](#c02) · [C06](#c06)

<a id="tra-cuu"></a>

# Phụ lục phạm vi, ranh giới và thuật ngữ

## Đối chiếu độ phủ với CS2023 và SWEBOK

Ký hiệu chương trỏ đến [mục lục](README.md) và [manifest](manifest.json). Đây là bản đồ phạm vi biên tập. Các chương có thể tham chiếu nhiều vùng kiến thức.

[ACM CS2023 Knowledge Areas](https://csed.acm.org/knowledge-areas/) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

- **AL, MSF, FPL, SDF:** thuật toán, cấu trúc dữ liệu, toán, lập trình và ngôn ngữ ở [A02](#a02), [A06](#a06)–[A10](#a10), [F01](#f01) và F08. [MIT Algorithms](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/) · [ACM CS2023](https://csed.acm.org/knowledge-areas/)
- **AR, OS, SF, NC, PDC:** phần cứng, hệ thống, mạng, song song và phân tán ở [A03](#a03)–[A05](#a05), [A10](#a10), [C01](#c01), [E02](#e02), [E03](#e03) và F06. [OSTEP](https://pages.cs.wisc.edu/~remzi/OSTEP/) · [MIT Distributed Systems](https://pdos.csail.mit.edu/6.824/)
- **DM, AI:** mô hình dữ liệu, SQL, tìm kiếm, phân tích và mô hình học ở [B08](#b08)–[B09](#b09), [C07](#c07)–[C09](#c09) và F03. [PostgreSQL](https://www.postgresql.org/docs/current/) · [ACM CS2023](https://csed.acm.org/knowledge-areas/)
- **HCI, GIT, SPD:** tương tác, đồ họa và nền tảng chuyên biệt ở [B05](#b05)–[B07](#b07), [E01](#e01)–[E07](#e07) và [F05](#f05)–F06. [ACM CS2023](https://csed.acm.org/knowledge-areas/)
- **SEC:** kỹ thuật bảo mật và an toàn vận hành ở [C05](#c05)–[C06](#c06), cùng các ví dụ áp dụng trong [D07](#d07), [D08](#d08), [D10](#d10) và F04. [OWASP ASVS](https://asvs.owasp.org/) · [NIST CSF](https://www.nist.gov/cyberframework)
- **SE, SEP và các nhóm SWEBOK:** yêu cầu, kiến trúc, thiết kế, xây dựng, test, chất lượng, bảo trì và cấu hình ở [B01](#b01)–[B04](#b04), [C01](#c01)–[C02](#c02), [C04](#c04) và F09. Quản lý, quy trình, kinh tế, nghề nghiệp và đạo đức ở [E08](#e08) và C03. Nền tảng toán và tính toán ở phần A. [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf)

## Bản đồ nghiệp vụ

- **Hàng, tiền, người:** [D01](#d01) ERP, [D02](#d02) kế toán, [D03](#d03) HRM, [D04](#d04) thương mại, [D05](#d05) kho và [D06](#d06) sản xuất. [Odoo ERP Documentation](https://raw.githubusercontent.com/odoo/documentation/19.0/content/applications.rst) · [GS1 EPCIS](https://ref.gs1.org/standards/epcis/)
- **Tài chính có kiểm soát:** [D07](#d07) thanh toán, [D08](#d08) ngân hàng và [D09](#d09) bảo hiểm/chứng khoán. [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/) · [ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions)
- **Dịch vụ và ngành công nghiệp:** [D10](#d10) y tế, [D11](#d11) chính phủ/giáo dục, [D12](#d12) du lịch/bất động sản, [D13](#d13) viễn thông/tiện ích, [D14](#d14) nông nghiệp/năng lượng, [D15](#d15) xây dựng, [D16](#d16) giao thông và [D17](#d17) hỗ trợ/nội dung. [OMG BPMN](https://www.omg.org/spec/BPMN/) · [W3C DCAT](https://www.w3.org/TR/vocab-dcat-3/)
- **Chuyên ngành giao thoa:** [E04](#e04) media và AdTech, [F04](#f04) SaaS, [F05](#f05) tin học nghiên cứu và [F07](#f07) thể thao, viện trợ, xuất bản. [W3C ActivityStreams](https://www.w3.org/TR/activitystreams-core/) · [DataCite Metadata Schema](https://schema.datacite.org/)

## Ranh giới để tránh lặp

- **Idempotency và trạng thái.** [B04](#b04) sở hữu hợp đồng API, [C01](#c01) sở hữu cơ chế retry và hành vi khi có lỗi từng phần. [D07](#d07) mô tả nghĩa nghiệp vụ của một lần ủy quyền hoặc ghi tiền. [D02](#d02) sở hữu invariant ghi sổ. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [Stripe Idempotent Requests](https://docs.stripe.com/api/idempotent_requests)
- **Hàng hóa và tiền.** [D04](#d04) sở hữu đơn và lời hứa giao. [D05](#d05) sở hữu movement vật lý. [D06](#d06) sở hữu consumption và sản xuất. [D02](#d02) sở hữu bút toán định giá và công nợ. [GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)
- **Danh tính, quyền và hồ sơ.** [C05](#c05) sở hữu cơ chế xác thực/phân quyền. [C06](#c06) sở hữu vòng đời dữ liệu và ứng phó. [D03](#d03) và [D10](#d10) mô tả luật truy cập và chủ thể trong nghiệp vụ. [F04](#f04) sở hữu tenant onboarding. [NIST Digital Identity Guidelines](https://pages.nist.gov/800-63-4/) · [NIST Privacy Framework](https://www.nist.gov/privacy-framework)
- **Độ trễ.** [A10](#a10) sở hữu mô hình concurrent và song song. [C04](#c04) sở hữu SLO và incident. [F02](#f02) sở hữu phương pháp đo tối ưu xuyên tầng. [B05](#b05) và [B06](#b06) áp dụng vào trình duyệt và thiết bị. [OpenTelemetry Concepts](https://opentelemetry.io/docs/concepts/) · [MIT Performance Engineering](https://ocw.mit.edu/courses/6-172-performance-engineering-of-software-systems-fall-2018/)
- **API, dữ liệu và liên thông.** [B04](#b04) sở hữu contract ứng dụng, [F03](#f03) sở hữu encoding và tương thích schema, [E06](#e06) sở hữu điều phối tích hợp doanh nghiệp. [C07](#c07) sở hữu pipeline phân tích, thao tác backfill và lineage. [OpenAPI](https://spec.openapis.org/oas/latest.html) · [OpenLineage](https://openlineage.io/docs/)

## Từ khóa nên tra theo ngữ cảnh

- **Sổ cái, payment rail, số dư khả dụng:** [D02](#d02), [D07](#d07), D08. Sổ cái (ledger) giữ bản ghi biến động. Số dư khả dụng phụ thuộc mô hình giữ tiền và thời điểm thanh toán. [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/) · [OpenStax Financial Accounting](https://openstax.org/details/books/principles-financial-accounting)
- **SKU, lot, serial, tồn khả dụng:** [D04](#d04)–D06. SKU nhận diện đơn vị kinh doanh, lot nhận diện nhóm, serial nhận diện đơn vị cụ thể. [GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [Microsoft Warehouse Management](https://learn.microsoft.com/en-us/dynamics365/supply-chain/warehousing/warehouse-management-overview)
- **Idempotency, event time, effective date:** [B04](#b04), [C07](#c07), D01. Ba khái niệm trả lời ba câu hỏi khác nhau về lặp thao tác, thời điểm xảy ra và thời điểm quy tắc có hiệu lực. [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) · [Apache Beam](https://beam.apache.org/documentation/programming-guide/)
- **SLI, SLO, SLA:** C04. SLI là chỉ số đo, SLO là mục tiêu của chỉ số và SLA là thỏa thuận có nghĩa vụ khi điều kiện cam kết bị vi phạm. [Google SRE Service Level Objectives](https://sre.google/sre-book/service-level-objectives/)

<a id="tinh-huong"></a>

# Phụ lục tình huống xuyên chương

Mỗi tình huống nối các chương quanh một bộ dữ liệu giả lập. Ghi lại mã đối tượng, sự kiện, trạng thái sau sự kiện và bằng chứng dùng để kết luận. Thử giải trước khi mở lời giải, rồi đổi một dữ kiện để kiểm tra cách suy luận. [OMG BPMN](https://www.omg.org/spec/BPMN/) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## T01 — Đơn hàng, kho, thanh toán và bút toán

- **Chương:** [B04](#b04), [B08](#b08), [C01](#c01), [D02](#d02), [D04](#d04), [D05](#d05), D07.
- **Dữ liệu mẫu:** `ORD-01` mua 3 đơn vị `SKU-01`. Kho A giao 2, kho B giao 0. Nhà cung cấp xác nhận khoản thu `C9` là 100.000 đồng, phí 2.000 đồng. Nhật ký nhận `E1`, bản gửi lại của `E1`, rồi `E2`. Cả ba thông báo cùng xác nhận `C9` trên một tài khoản.
- **Tự làm:** Lập ba cột cho lượng còn phải giao, số sự kiện khác mã và số khoản thu được ghi nhận. Tính tiền ròng. Chỉ ra khóa định danh cho từng cột.
- **Thử biến thể:** `E3` xác nhận `C9` trên tài khoản khác. Theo hợp đồng giả lập trong bài, mã capture chỉ duy nhất trong phạm vi một tài khoản của một nhà cung cấp. Hệ thống nên ghi thêm bao nhiêu khoản thu?

<details>
<summary>Lời giải tham khảo</summary>

Đơn còn thiếu 1 đơn vị. Nhật ký có hai mã sự kiện khác nhau và sổ ghi một khoản thu, ròng 98.000 đồng. Tách khóa nhận sự kiện `(nhà cung cấp, tài khoản, mã event)` và khóa ghi nhận khoản thu `(nhà cung cấp, tài khoản, mã capture)`. Nhánh hoàn tiền tạo chứng từ riêng và dẫn về khoản thu gốc. Trong biến thể, khóa khoản thu khác tài khoản nên ghi thêm một khoản.

</details>

[GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents)

## T02 — Từ ca làm đến bảng lương

- **Chương:** [A03](#a03), [B02](#b02), [C05](#c05), [D01](#d01), [D02](#d02), D03.
- **Dữ liệu mẫu:** `SHIFT-01` bắt đầu lúc 22:00 ngày 30/11 và kết thúc lúc 05:00 ngày 01/12, cả hai ở UTC+7. Ca không có giờ nghỉ. Quy tắc giả lập `RULE-01` trả 80.000 đồng mỗi giờ, không có hệ số khác. Sau lúc khóa công, `ADJ-01` được duyệt để trả thêm 30 phút ở kỳ sau.
- **Tự làm:** Tính số trên bản đã khóa và số điều chỉnh, sau đó mô tả dữ kiện cần lưu để kiểm lại cả hai dòng.
- **Thử biến thể:** Hệ thống nhận lại `ADJ-01` sau khi đã ghi thành công. Xác định số tiền cần thêm ở lần nhận này.

<details>
<summary>Lời giải tham khảo</summary>

Ca có 7 giờ được trả, nên bản khóa ghi 560.000 đồng. Điều chỉnh tạo dòng 40.000 đồng ở kỳ sau, liên kết về `SHIFT-01`, `RULE-01` và quyết định duyệt `ADJ-01`. Dùng định danh điều chỉnh để lần gửi lại làm tăng 0 đồng. Kiểm tra bản khóa vẫn ghi 560.000 đồng sau lần ghi điều chỉnh.

</details>

[Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [IANA Time Zone Database](https://www.iana.org/time-zones)

## T03 — Giao dịch ngân hàng bị trả kết quả trễ

- **Chương:** [B04](#b04), [C01](#c01), [C04](#c04), [C05](#c05), [D02](#d02), [D07](#d07), D08.
- **Dữ liệu mẫu:** Yêu cầu giải ngân `TX-01` số tiền 60 triệu đồng hết thời gian chờ sau khi bên xử lý đã nhận. Khách gửi lại cùng idempotency key và cùng nội dung. Báo cáo chốt kỳ có một dòng xác nhận `TX-01` đúng số tiền, kèm giờ xử lý muộn hơn giờ gửi phía khách.
- **Tự làm:** Mô tả trạng thái hiển thị lúc timeout và tiêu chí đóng đối soát. Chọn mã, số tiền và phạm vi kỳ làm bằng chứng.
- **Thử biến thể:** Báo cáo đã chốt nhưng thiếu dòng `TX-01`. Hãy đặt trạng thái hồ sơ và nêu bằng chứng còn thiếu.

<details>
<summary>Lời giải tham khảo</summary>

Khi hết thời gian chờ, kênh hiển thị đang xác minh. Trong bộ dữ liệu này, một dòng xác nhận cùng mã và số tiền ở đúng kỳ đủ để đóng đối soát. Giờ gửi và giờ xử lý ghi nhận hai mốc riêng. Nếu thiếu dòng, giữ hồ sơ điều tra cùng mốc chốt và yêu cầu bên xử lý xác minh kết quả theo mã `TX-01`.

</details>

[ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

## T04 — Theo dõi nhiệt độ và truy xuất lô

- **Chương:** [C04](#c04), [C07](#c07), [D05](#d05), [D14](#d14), [E02](#e02), E03.
- **Dữ liệu mẫu:** Cùng một ngày và múi giờ, cảm biến cũ của `LOT-01` đo tại A lúc 09:00 và máy chủ nhận lúc 13:00. Sau khi thay, cảm biến mới đo tại B lúc 11:00 và máy chủ nhận lúc 12:00.
- **Tự làm:** Sắp xếp theo giờ đo và giờ nhận. Tính độ trễ từng mẫu. Chọn trường để kiểm lại cảnh báo khi dữ liệu đến muộn.
- **Thử biến thể:** Mẫu đến muộn có giờ đo nằm sau mốc hết hiệu lực của cảm biến cũ. Nêu cách xử lý trước khi dùng mẫu để tính cảnh báo.

<details>
<summary>Lời giải tham khảo</summary>

Hành trình theo giờ đo là A rồi B. Theo giờ nhận là B rồi A. Mẫu A trễ 4 giờ, mẫu B trễ 1 giờ. Giữ cả hai mốc, ID cảm biến và khoảng hiệu lực. Nếu giờ đo nằm ngoài khoảng hiệu lực của thiết bị gửi, giữ mẫu cùng lý do để xác minh nguồn và giờ đo trước khi dùng cho cảnh báo.

</details>

[GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [OGC SensorThings](https://www.ogc.org/standards/sensorthings/)

## T05 — Tìm kiếm hồ sơ hỗ trợ có trích dẫn

- **Chương:** [B05](#b05), [B09](#b09), [C05](#c05), [C08](#c08), [C09](#c09), D17.
- **Dữ liệu mẫu:** Khách thường hỏi “Tôi có bao nhiêu ngày để trả hàng?”. Hướng dẫn công khai `v1` đã hết hiệu lực và ghi 14 ngày. Hướng dẫn công khai `v2` đang hiệu lực, ghi 30 ngày cho hàng tiêu chuẩn và 7 ngày cho hàng đặt riêng. Một tài liệu quản trị ghi 90 ngày và chỉ cấp cho quản trị viên. Khách chưa nêu loại hàng.
- **Tự làm:** Chọn tài liệu đủ điều kiện truy xuất, rồi viết câu trả lời có nguồn hoặc câu hỏi làm rõ. Chấm lựa chọn tài liệu và câu trả lời theo hai tiêu chí riêng.
- **Thử biến thể:** Khách trả lời rằng đây là hàng đặt riêng. Xác định câu trả lời và nguồn cần dẫn.

<details>
<summary>Lời giải tham khảo</summary>

Chỉ `v2` qua cả hai điều kiện hiệu lực và quyền xem. Hỏi loại hàng vì hai mốc khác nhau. Khi xác nhận là hàng đặt riêng, trả lời 7 ngày và dẫn phần tương ứng trong `v2`. Một lần truy xuất đúng nguồn vẫn cần kiểm xem câu trả lời lấy đúng điều khoản.

</details>

[RAG paper](https://arxiv.org/abs/2005.11401) · [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
