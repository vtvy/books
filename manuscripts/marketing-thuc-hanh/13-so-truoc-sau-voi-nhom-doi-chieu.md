**Đầu ra.** Tính chênh lệch của hai mức thay đổi, chỉ ra giả định cần có để gọi đó là tác động và nêu một cách thu dữ liệu bổ sung. Ví dụ dùng ba kỳ ở hai điểm thư viện. Mỗi ô là tỷ lệ trên cùng 100 lượt đủ điều kiện trong kỳ theo giả định bài.

## M13.01 · Hai thay đổi, một phép trừ

Điểm A thêm thông báo nhắc lịch sau kỳ “ngay trước”. Điểm B chưa thêm. Nếu chỉ thấy A tăng từ 30% lên 45%, kết luận mô tả là tăng 15 điểm phần trăm. Kiểm điểm B cùng kỳ để xem có thay đổi chung, chẳng hạn đến mùa thi. Một cách ước lượng là lấy thay đổi A trừ thay đổi B. [World Bank DIME, difference-in-differences](https://dimewiki.worldbank.org/Difference-in-Differences)

| Tỷ lệ đến đúng buổi | Kỳ trước nữa | Ngay trước | Sau |
|---|---:|---:|---:|
| A có thay đổi | 25% | 30% | 45% |
| B đối chiếu | 15% | 20% | 30% |

A tăng 15 điểm; B tăng 10 điểm; chênh của thay đổi là +5 điểm. Dùng B để giả định rằng A, nếu không đổi quy trình, sẽ tăng 10 điểm lên 40%. Kết luận “tác động 5 điểm” phụ thuộc việc giả định đó có hợp lý không. Bài chỉ có hai điểm đơn vị nên phép tính minh họa chênh, không đủ để báo khoảng chính xác đáng tin cho tác động ở các điểm khác.

## M13.02 · Kiểm xu hướng, cơ cấu và ảnh hưởng lan

Trong ví dụ, hai điểm đều tăng 5 điểm giữa hai kỳ trước. Đây là một dấu hiệu ủng hộ, nhưng hai mốc không chứng minh xu hướng sẽ song song sau đó. Nên lấy nhiều kỳ trước, kiểm ngày nghỉ và sự kiện khác. Nếu A cùng lúc đổi giờ mở hoặc chuyển nhánh khách, chênh có thể gộp cả thay đổi đó. Nếu khách của B nhận cùng lời nhắc vì dùng chung tài khoản, nhóm đối chiếu đã bị ảnh hưởng. Khi mẫu số, hành vi ghi nhận hoặc cơ cấu thay đổi, phân tích phù hợp trước khi gọi kết quả là tác động. [World Bank về giới hạn của việc kiểm xu hướng trước](https://blogs.worldbank.org/en/impactevaluations/revisiting-difference-differences-parallel-trends-assumption-part-i-pre-trend)

Ghi tiêu chí chọn nhóm trước khi xem kết quả. So chỉ tiêu qua nhiều kỳ, thử một cửa sổ giả trước thay đổi và ghi các yếu tố bị loại. Nếu có thể phân nhóm ngẫu nhiên ở mức phù hợp, dùng thiết kế đo có đối chứng như [M06](06-tac-dong-tang-them.md) thay cho suy luận dựa vào hai điểm duy nhất.

### Bài M13-E1 · Một phép trừ với tỷ lệ thấp hơn

Giữ các số trước, nhưng sau thay đổi B là 33%. Tính chênh của hai thay đổi.

<details>
<summary>Lời giải M13-E1</summary>

A tăng 15 điểm, B tăng 13 điểm. Chênh ước +2 điểm. Theo giả định đối chiếu, mốc A không thay đổi ước là 30 + 13 = 43%. Nhắc rõ đây là kết quả phụ thuộc vào lựa chọn nhóm, thời gian và điều kiện đo.

</details>

### Bài M13-E2 · Xu hướng trước lệch

Nếu kỳ trước nữa ở B là 19% thay vì 15%, tín hiệu trước khi triển khai ra sao?

<details>
<summary>Lời giải M13-E2</summary>

A tăng từ 25% lên 30%, B từ 19% lên 20%. Một đoạn tăng 5 điểm, một đoạn tăng 1 điểm. Đây là tín hiệu hai xu hướng đang khác trong cửa sổ đã quan sát. Cần lấy thêm kỳ, xem biến cố và thử nhóm khác. Không tự cộng 4 điểm vào kết quả sau để “sửa” nếu chưa định mô hình và căn cứ.

</details>

### Bài M13-E3 · Kết luận thận trọng hai câu

Sau khi đo, phát hiện A còn mở thêm một buổi cuối tuần cùng ngày bắt đầu nhắc, B giữ lịch. Viết lại kết luận cho người phụ trách.

<details>
<summary>Lời giải M13-E3</summary>

“Tỷ lệ đến đúng buổi ở A tăng hơn B 5 điểm sau khi hai thay đổi bắt đầu. Dữ liệu này chưa tách được tác dụng của lời nhắc khỏi buổi mở thêm, nên cần một lần triển khai tách thời điểm hoặc một phép thử có đối chứng phù hợp.” Báo rõ mẫu số và kiểm thay đổi cơ cấu buổi cuối tuần trước khi so.

</details>
