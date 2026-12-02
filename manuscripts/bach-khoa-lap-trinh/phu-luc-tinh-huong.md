# Phụ lục tình huống xuyên chương

Mỗi tình huống nối các chương quanh một bộ dữ liệu giả lập. Ghi lại mã đối tượng, sự kiện, trạng thái sau sự kiện và bằng chứng dùng để kết luận. Thử giải trước khi mở lời giải, rồi đổi một dữ kiện để kiểm tra cách suy luận. [OMG BPMN](https://www.omg.org/spec/BPMN/) · [Google SRE Workbook](https://sre.google/workbook/table-of-contents/)

## T01 — Đơn hàng, kho, thanh toán và bút toán

- **Chương:** B04, B08, C01, D02, D04, D05, D07.
- **Dữ liệu mẫu:** `ORD-01` mua 3 đơn vị `SKU-01`. Kho A giao 2, kho B giao 0. Nhà cung cấp xác nhận khoản thu `C9` là 100.000 đồng, phí 2.000 đồng. Nhật ký nhận `E1`, bản gửi lại của `E1`, rồi `E2`. Cả ba thông báo cùng xác nhận `C9` trên một tài khoản.
- **Tự làm:** Lập ba cột cho lượng còn phải giao, số sự kiện khác mã và số khoản thu được ghi nhận. Tính tiền ròng. Chỉ ra khóa định danh cho từng cột.
- **Thử biến thể:** `E3` xác nhận `C9` trên tài khoản khác. Theo hợp đồng giả lập trong bài, mã capture chỉ duy nhất trong phạm vi một tài khoản của một nhà cung cấp. Hệ thống nên ghi thêm bao nhiêu khoản thu?

<details>
<summary>Lời giải tham khảo</summary>

Đơn còn thiếu 1 đơn vị. Nhật ký có hai mã sự kiện khác nhau và sổ ghi một khoản thu, ròng 98.000 đồng. Tách khóa nhận sự kiện `(nhà cung cấp, tài khoản, mã event)` và khóa ghi nhận khoản thu `(nhà cung cấp, tài khoản, mã capture)`. Nhánh hoàn tiền tạo chứng từ riêng và dẫn về khoản thu gốc. Trong biến thể, khóa khoản thu khác tài khoản nên ghi thêm một khoản.

</details>

[GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [Stripe PaymentIntents](https://docs.stripe.com/payments/payment-intents)

## T02 — Từ ca làm đến bảng lương

- **Chương:** A03, B02, C05, D01, D02, D03.
- **Dữ liệu mẫu:** `SHIFT-01` bắt đầu lúc 22:00 ngày 30/11 và kết thúc lúc 05:00 ngày 01/12, cả hai ở UTC+7. Ca không có giờ nghỉ. Quy tắc giả lập `RULE-01` trả 80.000 đồng mỗi giờ, không có hệ số khác. Sau lúc khóa công, `ADJ-01` được duyệt để trả thêm 30 phút ở kỳ sau.
- **Tự làm:** Tính số trên bản đã khóa và số điều chỉnh, sau đó mô tả dữ kiện cần lưu để kiểm lại cả hai dòng.
- **Thử biến thể:** Hệ thống nhận lại `ADJ-01` sau khi đã ghi thành công. Xác định số tiền cần thêm ở lần nhận này.

<details>
<summary>Lời giải tham khảo</summary>

Ca có 7 giờ được trả, nên bản khóa ghi 560.000 đồng. Điều chỉnh tạo dòng 40.000 đồng ở kỳ sau, liên kết về `SHIFT-01`, `RULE-01` và quyết định duyệt `ADJ-01`. Dùng định danh điều chỉnh để lần gửi lại làm tăng 0 đồng. Kiểm tra bản khóa vẫn ghi 560.000 đồng sau lần ghi điều chỉnh.

</details>

[Odoo Payroll](https://github.com/odoo/documentation/blob/19.0/content/applications/hr/payroll.rst) · [IANA Time Zone Database](https://www.iana.org/time-zones)

## T03 — Giao dịch ngân hàng bị trả kết quả trễ

- **Chương:** B04, C01, C04, C05, D02, D07, D08.
- **Dữ liệu mẫu:** Yêu cầu giải ngân `TX-01` số tiền 60 triệu đồng hết thời gian chờ sau khi bên xử lý đã nhận. Khách gửi lại cùng idempotency key và cùng nội dung. Báo cáo chốt kỳ có một dòng xác nhận `TX-01` đúng số tiền, kèm giờ xử lý muộn hơn giờ gửi phía khách.
- **Tự làm:** Mô tả trạng thái hiển thị lúc timeout và tiêu chí đóng đối soát. Chọn mã, số tiền và phạm vi kỳ làm bằng chứng.
- **Thử biến thể:** Báo cáo đã chốt nhưng thiếu dòng `TX-01`. Hãy đặt trạng thái hồ sơ và nêu bằng chứng còn thiếu.

<details>
<summary>Lời giải tham khảo</summary>

Khi hết thời gian chờ, kênh hiển thị đang xác minh. Trong bộ dữ liệu này, một dòng xác nhận cùng mã và số tiền ở đúng kỳ đủ để đóng đối soát. Giờ gửi và giờ xử lý ghi nhận hai mốc riêng. Nếu thiếu dòng, giữ hồ sơ điều tra cùng mốc chốt và yêu cầu bên xử lý xác minh kết quả theo mã `TX-01`.

</details>

[ISO 20022 Catalogue](https://www.iso20022.org/iso-20022-message-definitions) · [BIAN Service Landscape](https://bian.org/deliverables/service-landscape/)

## T04 — Theo dõi nhiệt độ và truy xuất lô

- **Chương:** C04, C07, D05, D14, E02, E03.
- **Dữ liệu mẫu:** Cùng một ngày và múi giờ, cảm biến cũ của `LOT-01` đo tại A lúc 09:00 và máy chủ nhận lúc 13:00. Sau khi thay, cảm biến mới đo tại B lúc 11:00 và máy chủ nhận lúc 12:00.
- **Tự làm:** Sắp xếp theo giờ đo và giờ nhận. Tính độ trễ từng mẫu. Chọn trường để kiểm lại cảnh báo khi dữ liệu đến muộn.
- **Thử biến thể:** Mẫu đến muộn có giờ đo nằm sau mốc hết hiệu lực của cảm biến cũ. Nêu cách xử lý trước khi dùng mẫu để tính cảnh báo.

<details>
<summary>Lời giải tham khảo</summary>

Hành trình theo giờ đo là A rồi B. Theo giờ nhận là B rồi A. Mẫu A trễ 4 giờ, mẫu B trễ 1 giờ. Giữ cả hai mốc, ID cảm biến và khoảng hiệu lực. Nếu giờ đo nằm ngoài khoảng hiệu lực của thiết bị gửi, giữ mẫu cùng lý do để xác minh nguồn và giờ đo trước khi dùng cho cảnh báo.

</details>

[GS1 EPCIS](https://ref.gs1.org/standards/epcis/) · [OGC SensorThings](https://www.ogc.org/standards/sensorthings/)

## T05 — Tìm kiếm hồ sơ hỗ trợ có trích dẫn

- **Chương:** B05, B09, C05, C08, C09, D17.
- **Dữ liệu mẫu:** Khách thường hỏi “Tôi có bao nhiêu ngày để trả hàng?”. Hướng dẫn công khai `v1` đã hết hiệu lực và ghi 14 ngày. Hướng dẫn công khai `v2` đang hiệu lực, ghi 30 ngày cho hàng tiêu chuẩn và 7 ngày cho hàng đặt riêng. Một tài liệu quản trị ghi 90 ngày và chỉ cấp cho quản trị viên. Khách chưa nêu loại hàng.
- **Tự làm:** Chọn tài liệu đủ điều kiện truy xuất, rồi viết câu trả lời có nguồn hoặc câu hỏi làm rõ. Chấm lựa chọn tài liệu và câu trả lời theo hai tiêu chí riêng.
- **Thử biến thể:** Khách trả lời rằng đây là hàng đặt riêng. Xác định câu trả lời và nguồn cần dẫn.

<details>
<summary>Lời giải tham khảo</summary>

Chỉ `v2` qua cả hai điều kiện hiệu lực và quyền xem. Hỏi loại hàng vì hai mốc khác nhau. Khi xác nhận là hàng đặt riêng, trả lời 7 ngày và dẫn phần tương ứng trong `v2`. Một lần truy xuất đúng nguồn vẫn cần kiểm xem câu trả lời lấy đúng điều khoản.

</details>

[RAG paper](https://arxiv.org/abs/2005.11401) · [NIST GenAI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
