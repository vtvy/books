# D03 — HRM, ca làm và payroll

- **Bàn giao khi viết:** Bộ trạng thái từ tuyển dụng đến nghỉ việc cùng một kỳ payroll có giải trình.
- **Mạch cũ → mới:** Hồ sơ giấy và bảng chấm công → HRIS → khóa dữ liệu theo kỳ, tính lương và điều chỉnh có lịch sử.
- **Kiến thức nối sang:** [B02](b02-design-maintainability.md), [D01](d01-erp-foundations.md), [D02](d02-finance-accounting.md).

**Nguồn cấp chương.** [HR Open Standards](https://www.hropenstandards.org/) · [ILO International Labour Standards](https://www.ilo.org/international-labour-standards)

## D03.01 — Employee lifecycle và quản lý lực lượng lao động

**Nguồn cấp mục.** [HR Open Standards](https://www.hropenstandards.org/)

- **D03.01.01 ATS, employee master, hợp đồng và cơ cấu tổ chức.** Mô hình hóa chuyển đơn vị, thay đổi quản lý và hợp đồng theo ngày hiệu lực. [HR Open Standards](https://www.hropenstandards.org/)
- **D03.01.02 Roster, attendance, leave, OT và phê duyệt.** Trace ca qua nửa đêm, chỉnh công muộn và thay ca có audit. [Odoo Attendances](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/attendances.rst) · [ILO International Labour Standards](https://www.ilo.org/international-labour-standards)
- **D03.01.03 Performance, talent, benefits và offboarding.** Chuyển trạng thái nhân sự và quyền truy cập theo các mốc độc lập. [HR Open Standards](https://www.hropenstandards.org/)

## D03.02 — Tính lương và phát hành kết quả

**Nguồn cấp mục.** [Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)

- **D03.02.01 Gross-to-net, kỳ lương, earning, deduction và rounding.** Thiết kế payslip giải thích được từng dòng theo phiên bản rule. [Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)
- **D03.02.02 Thuế, bảo hiểm và quy tắc lao động theo nơi áp dụng.** Dùng fixtures theo kỳ hiệu lực và hiệu chỉnh có kiểm duyệt. [Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)
- **D03.02.03 Retro-pay, payout, payslip và GL posting.** Chạy lại kỳ với delta và giữ báo cáo đối soát. [Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [Cổng văn bản Chính phủ Việt Nam](https://vanban.chinhphu.vn/)
