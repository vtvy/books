**Đầu ra.** So hai đề xuất phục vụ cùng nhu cầu trong hai năm, tính ngưỡng giá thuê và kiểm ngày nào cần đủ tiền. Đơn vị là triệu đồng giả định, suất danh nghĩa 10%/năm, dòng tiền cuối năm trừ các khoản ghi rõ ngày 0. Đây là bài so tiền tăng thêm, tách khỏi cách ghi kế toán của hợp đồng thuê.

## F14.01 · Làm cho hai đề xuất có phạm vi tương đương

Nhóm cần một máy sử dụng đúng hai năm. Phương án mua trả 120 và lắp 5 ở ngày 0, chi bảo trì 8 cuối mỗi năm và thu ròng 40 khi bán cuối năm 2. Phương án thuê trả 58 cuối mỗi năm đã gồm bảo trì, hết kỳ trả máy. Giả định chất lượng, thời gian có máy và nhu cầu tương đương. Bỏ qua thuế và khoản đã chi trong quá khứ. Trước khi tính, đọc điều khoản về sửa chữa, thời gian gián đoạn, vận chuyển, đặt cọc, thu hồi và giá trị còn lại.

| Chi phí quy ước dương, khoản thu ghi âm | Ngày 0 | Cuối năm 1 | Cuối năm 2 |
|---|---:|---:|---:|
| Mua | 125 | 8 | −32 |
| Thuê | 0 | 58 | 58 |

Chi phí hiện tại của phương án mua là `125 + 8/1,10 − 32/1,10² ≈ 105,83`. Của thuê là `58/1,10 + 58/1,10² ≈ 100,66`. Ở phạm vi cùng lợi ích, thuê có chi phí hiện tại thấp hơn khoảng 5,17. Nếu hai máy cho năng suất khác, thêm dòng giá trị hoặc chi phí phục vụ thiếu và kiểm lại phạm vi. [OpenStax, so sánh dự án theo giá trị hiện tại](https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects)

## F14.02 · Tìm điểm đổi lựa chọn

Nếu giá thuê cuối năm là cùng một số `T`, chi phí hiện tại thuê bằng `T × (1/1,10 + 1/1,10²)`. Cho bằng 105,83 trước sai số làm tròn, được khoảng 60,98 mỗi năm. Giá thuê thấp hơn mức này có lợi thế trong bài cơ sở. Nếu giá bán lại của máy mua tăng từ 40 lên 52, chi phí hiện tại mua giảm khoảng `12/1,10² ≈ 9,92`, xuống 95,91. Khi đó mua thấp hơn thuê 58. Giữ bằng chứng từ báo giá thiết bị tương đương, cùng phí để chuyển nhượng, thay vì dùng giá niêm yết bán máy mới.

## F14.03 · Xem riêng tiền ngày 0 và ngày đến hạn

NPV làm các mốc so được. Lịch tiền vẫn cần số thanh toán thực. Nếu quỹ có 90 sẵn và phải giữ 20, chỉ có 70 cho ngày 0. Mua vượt 55 ở ngày 0. Thuê không có chi ngày 0 trong bài cơ sở, nhưng phải đủ tiền cuối mỗi năm. Một tiền đặt cọc được trả lại vẫn giữ tiền giữa kỳ, có giá trị hiện tại và tác động đệm. [F05, lịch tiền theo ngày](05-von-luu-dong.md) · [F08, quyết định theo giá trị và ràng buộc](08-lab-quyet-dinh.md)

### Bài F14-E1 · Cọc được trả đủ

Thêm tiền cọc 20 phải trả ngày 0 và hoàn đủ cuối năm 2 cho thuê. Tính chi phí hiện tại mới.

<details>
<summary>Lời giải F14-E1</summary>

Chi phí hiện tại của cọc là `20 − 20/1,10² ≈ 3,47`. Thuê có chi phí hiện tại khoảng 104,13. Vẫn thấp hơn mua 105,83 trong giả định, nhưng chênh chỉ khoảng 1,69. Lịch ngày 0 cần bố trí 20 và kiểm điều kiện hoàn cọc.

</details>

### Bài F14-E2 · Bảo trì bị tách ra

Báo giá thuê 58 chưa gồm 4 bảo trì mỗi năm, chi cuối năm. So chi phí hiện tại sau khi chỉnh, không có cọc.

<details>
<summary>Lời giải F14-E2</summary>

Thay 58 bằng 62 mỗi năm. Chi phí hiện tại thuê thành khoảng 107,60, cao hơn mua khoảng 1,78. Kiểm lại dịch vụ bảo trì của hai đề xuất xử lý cùng mức sự cố và thời hạn trước khi dùng chênh nhỏ để quyết định.

</details>

### Bài F14-E3 · Có nguồn tài trợ bất ngờ

Mua thấp nhất về chi phí hiện tại dưới một kịch bản, nhưng quỹ chỉ có 70 dùng được ngày 0. Cần kiểm điều gì để đưa mua vào nhóm khả thi?

<details>
<summary>Lời giải F14-E3</summary>

Cần nguồn bổ sung tối thiểu 55 đúng ngày 0 nếu điều khoản mua giữ nguyên. Kiểm tính chắc chắn, ngày giải ngân và lịch hoàn, rồi tính ảnh hưởng lên quỹ và giá trị phương án theo một mô hình nhất quán. Nếu giá hoặc điều khoản thuê mua đổi trong khi chờ, cập nhật cả hai trên cùng phạm vi.

</details>
