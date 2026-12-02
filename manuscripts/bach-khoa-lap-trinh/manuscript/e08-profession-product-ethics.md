# E08 — Product engineering, đạo đức và vai trò Tech Lead

## Bài toán mở đầu

Đội có ba yêu cầu: giảm bỏ cuộc khi checkout, thay dịch vụ bên thứ ba và bàn giao vận hành API. Tech Lead cần ưu tiên cùng bằng chứng, xem chi phí vòng đời và xem ai có thể chịu tác động ngoài dự kiến.

## Từ cách cũ đến cách hiện đại

Tính số tính năng giúp nắm đầu ra nhưng không cho biết kết quả. Product engineering nối giả thuyết, thử và đo. Ownership, đạo đức và bền vững mở rộng tiêu chí quyết định tới tác động và khả năng bảo trì.

## E08.01 — Kỹ thuật sản phẩm và tổ chức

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

**Đợt rà kỹ thuật:** Rà nguồn license và số liệu tác động theo phạm vi dự án trước khi công bố.

**Đề cương gốc:** [E08 — Product engineering, đạo đức và vai trò Tech Lead](../outline/e08-profession-product-ethics.md).
