# Quy chuẩn biên soạn

## Đơn vị xuất bản

- `outline/<id>-<slug>.md` giữ phạm vi gốc và các nguồn mở đầu. `manuscript/<id>-<slug>.md` là bản thảo do tác giả tạo, dựa trên tên tệp trong [manifest](manifest.json).
- Mã phần, chương, mục và tiểu mục giữ ổn định. Ví dụ `D07.02.03` chỉ tiểu mục KYC/AML. Dùng mã này khi dẫn chéo. Nếu đổi vị trí hoặc gộp nội dung đã xuất bản, ghi mã chuyển hướng trong phụ lục trước khi đổi liên kết.
- Một chương sở hữu phần giải thích đầy đủ của một cơ chế. Các chương sử dụng lại cơ chế chỉ tóm tắt phần đủ hiểu và dẫn về chương sở hữu. Dùng [bản đồ ranh giới](phu-luc-tra-cuu.md) để xử lý giao nhau.
- Bố cục, bảng, đề mục và hình nằm trong từng tệp. Đặt tài nguyên bên cạnh theo thư mục `assets/<id>/`. Dùng đường dẫn tương đối và định danh hình duy nhất. Công khai mã ví dụ bằng tài nguyên của dự án khi quyền sử dụng đã rõ.

## Giao việc song song

1. Biên tập viên chọn một mã từ manifest, ghi người viết, người review và trạng thái trong bảng công việc của đợt. Một người sửa bản thảo mỗi chương tại một thời điểm. Chương có thể viết khi cơ chế chương kề còn đang được biên soạn nếu các khái niệm dùng chung đã có mã và phạm vi.
2. Giao mỗi tác giả hoặc AI một tệp đề cương, phần ranh giới liên quan, mẫu dưới đây và tình huống chung nếu dùng. Tác giả chỉ thay đổi bản thảo được giao. Báo nhu cầu sửa phạm vi, thuật ngữ hoặc ví dụ dùng chung để biên tập viên xử lý.
3. Tác giả nộp bản thảo và bản tự rà về độ phủ mã, nguồn, ví dụ, sai lệch còn mở và nơi cần người có chuyên môn nghiệp vụ duyệt. Người review kiểm tra nội dung, dẫn nguồn và các giao diện với chương kề. Biên tập viên kiểm tra kết quả sau khi ghép.
4. Khi ghép, lấy thứ tự trong manifest. Thêm trang giới thiệu của từng phần, đổi liên kết nội bộ sang đích xuất bản nếu xuất bản một tệp, dựng mục lục hình và kiểm tra code block, sơ đồ, quyền tài nguyên và liên kết. Tệp theo chương tiếp tục là nguồn biên tập.

[Các nguyên tắc quản trị cấu hình trong SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering) · [Pro Git](https://git-scm.com/book/en/v2)

## Sáu đợt biên soạn

1. **Đề cương.** Chốt phạm vi, các câu hỏi chính, thứ tự kiến thức và nguồn khởi đầu.
2. **Bản thô.** Viết trọn mạch giải thích và gắn nguồn cho các khẳng định chính. Đánh dấu phần còn thiếu.
3. **Biên tập nội dung.** Sắp lại lập luận, giải thích các bước bị nhảy và xử lý nội dung lặp giữa các chương.
4. **Chỉnh giọng và bổ sung minh họa.** Thống nhất cách diễn đạt và thuật ngữ. Thêm hình ảnh, sơ đồ hoặc ví dụ theo từng bước ở những chỗ người đọc dễ vấp. Chọn sơ đồ cho luồng xử lý và chuyển trạng thái, ảnh chụp cho thao tác giao diện, ví dụ có đầu vào và kết quả cho thuật toán hoặc quy tắc nghiệp vụ. Hình có chú thích, mô tả thay thế và nguồn hoặc quyền sử dụng khi cần.
5. **Rà kỹ thuật và fact-check.** Mở lại nguồn gốc, chạy ví dụ, đối chiếu sơ đồ với hành vi và xác nhận giả định, trường hợp biên cùng phạm vi áp dụng.
6. **Soát bản ghép.** Dùng thứ tự trong manifest, đi thử các tình huống T01–T05 và kiểm tra mục lục, thuật ngữ, số hình, quyền tái sử dụng và liên kết. Xử lý phản hồi review trước khi chốt bản.

Dùng hai chương mẫu để thử đủ sáu đợt. Các nhóm có thể viết bản thô chương khác song song với việc hoàn thiện chương mẫu. Ưu tiên các chương có nhiều nơi tham chiếu như B04, C01, C05 và D02. Các nhóm frontend/mobile, dữ liệu/AI, ngân hàng và kho có thể viết đồng thời sau khi chốt các khái niệm dùng chung.

[Phụ lục tình huống xuyên chương](phu-luc-tinh-huong.md) · [IEEE SWEBOK](https://www.computer.org/education/bodies-of-knowledge/software-engineering)

## Mẫu nội dung chương

```markdown
# D07 — Tên chương

> Người đọc có thể giải thích, thiết kế hoặc kiểm chứng điều gì khi đọc xong.

## Bài toán mở đầu
Tình huống thật hoặc dữ liệu tổng hợp. Nêu giả định và câu hỏi dự đoán.

## Từ cách cũ đến cách hiện đại
Trace cách cũ, chỉ rõ điểm không còn đáp ứng, rồi giải thích cơ chế mới,
chi phí mới và khi nào cách đơn giản vẫn phù hợp.

## D07.01 — Tên mục
### D07.01.01 — Tên tiểu mục
Mô hình, ví dụ theo dấu, trường hợp biên, 1–2 nguồn sát với tiểu mục.

## Bài thực hành và tiêu chí kiểm chứng
Dữ liệu đầu vào, trạng thái mong đợi, ca lỗi, bằng chứng chạy và đáp án ở cuối.

## Thuật ngữ và chương liên quan
Giải nghĩa ngay lần đầu dùng và dẫn chéo bằng mã chương.
```

Chương nghiệp vụ bổ sung actor, capability, chứng từ, state machine, mô hình dữ liệu, invariant, phân quyền, đối soát, ngoại lệ, tích hợp và phạm vi áp dụng. Chương kỹ thuật bổ sung mô hình thực thi, đánh đổi, kịch bản lỗi, cách đo và kiểm chứng. Dùng pseudocode hoặc ví dụ tối thiểu. Ghi phiên bản, đầu vào và hướng dẫn Windows/macOS khi có thao tác khác nhau.

[CS2023 — mô hình kiến thức](https://csed.acm.org/knowledge-areas/) · [OMG BPMN](https://www.omg.org/spec/BPMN/)

## Nguồn, ngôn ngữ và tiêu chí duyệt

- Viết tiếng Việt chuyên nghiệp. Lần đầu dùng thuật ngữ, giải thích theo ngữ cảnh và giữ dạng tiếng Anh phổ biến để tra cứu. Dùng nhất quán mã lỗi, đơn vị, tiền tệ, múi giờ và tên trạng thái.
- Mỗi mục giữ 1–2 nguồn trực tiếp, ưu tiên đặc tả, tài liệu của dự án, công trình của tác giả gốc hoặc tài liệu từ cơ quan có thẩm quyền. Ghi phiên bản và mục/trang cho khẳng định cụ thể. Tài liệu vendor giúp minh họa một cách triển khai.
- Ví dụ luật, tuân thủ và quy định phải ghi thẩm quyền, pháp nhân, thời gian hiệu lực và cơ chế cập nhật. Ví dụ tính toán dùng dữ liệu tổng hợp và ghi rõ giả định. Với mục đổi nhanh, đọc tài liệu gốc lại ngay trước khi duyệt.
- Reviewer xác nhận mỗi mã được triển khai, đúng tác giả sở hữu cơ chế, ví dụ có thể làm lại, có ca lỗi và nguồn hỗ trợ nội dung. Rà riêng logic chữ ký, tiền, phân quyền hoặc tính đúng trong dữ liệu đến muộn nếu chương có dùng.
- Với chương mới, bổ sung mã và đường dẫn vào manifest, mục lục phần, bản đồ độ phủ nếu liên quan và kiểm tra lại liên kết.

[ACM Code of Ethics](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) · [W3C WCAG 2.2](https://www.w3.org/TR/WCAG22/)
