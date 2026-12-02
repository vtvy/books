# A06 — Lập trình từ chương trình đầu tiên

## Bài toán mở đầu

Bạn nhận một danh sách nhóm chi phí. Mỗi nhóm có thể chứa số tiền hoặc nhóm con. Chương trình cần in tổng các khoản đã nhập bằng đơn vị tiền nhỏ nhất, dừng khi đọc dữ liệu sai và giải thích vị trí lỗi. Từ cùng một bài toán, ta sẽ theo dõi tên và giá trị trong bộ nhớ, đặt điểm dừng đúng chỗ, rồi tách cách nhận dữ liệu khỏi cách tính.

## Từ cách cũ đến cách hiện đại

Để máy cộng hai số, ở mức thấp phải chỉ ra dữ liệu, thanh ghi và lệnh. Ngôn ngữ cấp cao giữ ý nghĩa trong các biểu thức và câu lệnh, rồi bổ sung hàm để gọi lại một quy tắc thay cho chép từng bước. Khi chương trình có nhiều người sửa, module và hợp đồng đầu vào cho phép đổi cách lưu hoặc chạy mà vẫn bảo vệ hành vi. Độ tiện lợi của abstraction có giá: dấu cộng hoặc phép gán đôi khi che cơ chế tham chiếu, chuyển kiểu và lỗi chạy.

## A06.01 — Biểu thức, luồng điều khiển và hàm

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

**Đợt rà kỹ thuật:** Chạy test, ghi phiên bản Python và kiểm tra hệ điều hành không làm thay đổi thông điệp hoặc mã thoát.

**Đề cương gốc:** [A06 — Lập trình từ chương trình đầu tiên](../outline/a06-programming-basics.md).
