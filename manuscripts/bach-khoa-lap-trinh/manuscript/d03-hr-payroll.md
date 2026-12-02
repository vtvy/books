# D03 — HRM, ca làm và payroll

## Bài toán mở đầu

Nhân viên Bình làm ca từ 22:00 đến 05:00 hôm sau, tức 7 giờ. Bản công đã khóa thứ hai, nhưng chỉnh sửa được duyệt thứ tư. Phòng lương phải tái hiện dữ liệu đã dùng, đồng thời tính phần điều chỉnh theo chính sách. Để làm được, hệ giữ riêng lịch, sự kiện chấm công, kỳ lương và thời điểm hiệu lực của hợp đồng.

## Từ cách cũ đến cách hiện đại

Hồ sơ giấy và bảng tính đủ linh hoạt cho đội nhỏ. Khi nhân sự chuyển đơn vị, cùng một thay đổi xuất hiện trong nhiều bảng, quyền và trạng thái lệch nhau. HRIS quản lý vòng đời và có ngày hiệu lực. Payroll cần thêm snapshot nguồn, phiên bản quy tắc và lịch sử điều chỉnh để lần tính ở hai thời điểm có thể giải thích.

## D03.01 — Employee lifecycle và quản lý lực lượng lao động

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

**Đợt rà kỹ thuật:** Xác minh fixture theo múi giờ, đối chiếu phiên bản rule và nhờ chuyên gia địa phương duyệt mọi chi tiết luật dùng trong bản xuất bản.

**Đề cương gốc:** [D03 — HRM, ca làm và payroll](../outline/d03-hr-payroll.md).
