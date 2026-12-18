# A08 — Lý thuyết tính toán, tối ưu và tính toán số

## Bài toán mở đầu

Một nhóm muốn kiểm mọi cấu hình của hệ thống, tìm lịch tối ưu và dự báo thời gian chờ. Có bài toán không giải được tổng quát, có bài toán giải được nhưng quá tốn, và có kết quả tính được nhưng nhạy với sai số. Chương này tách ba ranh giới.

## Từ cách cũ đến cách hiện đại

Máy trạng thái mô tả lớp hành vi đơn giản, ngữ pháp và mô hình máy tổng quát mở rộng khả năng biểu đạt. Phân tích độ khó giúp biết giới hạn tài nguyên. Tính toán số và tối ưu bổ sung cách dùng xấp xỉ và đánh giá sai số.

## A08.01 — Automata, khả năng tính được và độ khó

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

**Đợt rà kỹ thuật:** Kiểm định từng mô hình theo tài liệu gốc, chạy lại mô phỏng và xác nhận giả định thống kê.

**Đề cương gốc:** [A08 — Lý thuyết tính toán, tối ưu và tính toán số](../outline/a08-theory-numerical.md).
