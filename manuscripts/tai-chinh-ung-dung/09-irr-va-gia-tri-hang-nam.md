**Đầu ra.** Giải thích khi tỷ suất và giá trị cho thứ hạng khác nhau, tìm suất đổi thứ hạng và so hai phương án có tuổi thọ khác nhau. Mọi số tiền tính bằng triệu đồng, dòng tiền mỗi kỳ đến cuối kỳ.

## F09.01 · Hai câu hỏi, hai đơn vị

Giá trị hiện tại ròng (NPV) cho số tiền giá trị tăng thêm tại ngày 0 sau khi chiết khấu theo một suất đã chọn. Tỷ suất hoàn vốn nội bộ (IRR) là nghiệm của phương trình NPV bằng 0. Với dòng tiền thông thường gồm chi ban đầu rồi chỉ thu, NPV giảm theo suất chiết khấu và IRR dương, nếu có, thường cho một ngưỡng dễ đọc. Chọn suất so sánh có căn cứ và kiểm lịch tiền, công suất và ngân sách trước khi quyết định. [OpenStax, phương pháp IRR](https://openstax.org/books/principles-finance-2e/pages/16-3-internal-rate-of-return-irr-method)

| Phương án | Chi ngày 0 | Thu cuối năm 1 | IRR | NPV tại 10% |
|---|---:|---:|---:|---:|
| A | 10 | 14 | 40% | 2,73 |
| B | 30 | 38 | 26,67% | 4,55 |

Giả sử hai phương án loại trừ nhau, cùng mức rủi ro và B đáp ứng các ràng buộc. Tại suất 10%, B tạo thêm khoảng 1,82 giá trị hiện tại. Dòng tăng thêm B so với A là −20 ở ngày 0 và +24 cuối năm. Suất làm hai NPV bằng nhau là 24/20 − 1 = 20%. Trên 20%, A đứng trước B theo NPV. Nếu tại suất đã chọn không phương án nào dương, xem xét phương án hiện trạng.

## F09.02 · Khi có hai nghiệm

Một chuỗi dòng tiền có thể đổi dấu nhiều lần. Ví dụ chi 100 ngay, thu 230 cuối năm 1, rồi chi 132 cuối năm 2 để phục hồi mặt bằng. Phương trình NPV bằng 0 là `−100 + 230/(1+r) − 132/(1+r)^2 = 0`. Đặt `x = 1+r`, nhân với `x²` và giải `100x² − 230x + 132 = 0`. Hai nghiệm `x` là 1,10 và 1,20, tương ứng IRR 10% và 20%.

Tính NPV trực tiếp ở các suất phù hợp thay vì chọn một nghiệm theo mặc định trong bảng tính. Ví dụ tại 15%, NPV xấp xỉ 0,19. Tại 0%, NPV bằng −2. Để kiểm, cộng toàn bộ dòng tiền có dấu khi suất bằng 0. Với dòng tiền ghi theo ngày thực, chọn phép chiết khấu theo ngày hoặc hợp đồng tính kỳ đã định và ghi rõ quy ước. Kết quả theo kỳ đều có thể khác kết quả theo ngày.

## F09.03 · Đưa các vòng đời về cùng đơn vị năm

Giả sử một thiết bị 2 năm có NPV 4, thiết bị 3 năm có NPV 5. Cả hai đáp ứng cùng nhu cầu, có thể mua thiết bị tương tự khi hết vòng đời và lặp lại điều kiện kinh tế theo giả định. Tại 10%, giá trị hằng năm tương đương bằng NPV chia cho tổng hệ số chiết khấu của các khoản cuối năm. Kết quả lần lượt khoảng 2,30/năm và 2,01/năm.

Nếu nhu cầu chỉ kéo dài ba năm, hoặc thiết bị 2 năm chẳng thể mua lại với điều kiện cũ, hãy lập dòng tiền trên chân trời quyết định thật. Đưa phần thời gian thiếu, chi phí mua lại, điều kiện thuê ngắn và giá trị còn lại vào đúng kỳ. So sánh giá trị hằng năm hữu ích khi giả định lặp lại có căn cứ. [OpenStax, chọn phương án khác thời gian và quy mô](https://openstax.org/books/principles-finance-2e/pages/16-5-choosing-between-projects)

### Bài F09-E1 · Ngân sách đổi thứ hạng khả thi

Tại 10%, ngân sách chỉ cho chi tối đa 22 ở ngày 0, và chưa có cam kết tài trợ. Chọn trong A, B và hiện trạng.

<details>
<summary>Lời giải F09-E1</summary>

B ngoài ngân sách. A có NPV khoảng 2,73 và là lựa chọn tạo giá trị cao nhất trong tập khả thi theo dữ kiện. Báo riêng lý do B có NPV cao hơn nhưng bị loại bởi ràng buộc chi đầu kỳ. Nếu tài trợ xuất hiện, kiểm lại chi phí và ngày tiền thật sự đến trước khi đưa B vào tập khả thi.

</details>

### Bài F09-E2 · Đọc hai phía của điểm đổi dấu

Tính NPV của chuỗi −100, +230, −132 tại 5% và 25%. Vì sao chỉ biết “IRR trên 5%” chưa đủ?

<details>
<summary>Lời giải F09-E2</summary>

Tại 5% NPV khoảng −0,68, tại 25% khoảng −0,48. Ở cả hai suất, NPV âm dù ví dụ có các nghiệm IRR lớn hơn 5%. Dòng tiền đổi dấu hai lần làm đường NPV có hai giao điểm. Dùng NPV tại suất có căn cứ và một dải suất để thấy độ nhạy.

</details>

### Bài F09-E3 · Đặt lại điều kiện lặp

Nếu vòng đời phải phục vụ đúng ba năm, thiết bị A chỉ chạy hai năm và chi phí thuê năm cuối chưa biết, cần bổ sung những dòng nào?

<details>
<summary>Lời giải F09-E3</summary>

Xếp dòng tiền hai năm của A, giá trị thu hồi cuối năm 2 nếu có, tiền thuê và vận hành năm 3, cùng thay đổi thời điểm và chất lượng phục vụ. So với B trên cùng chân trời ba năm. Ghi khoảng giá thuê đang chờ và tìm mức giá làm hai NPV bằng nhau để biết cần thu thập báo giá chính xác tới đâu.

</details>
