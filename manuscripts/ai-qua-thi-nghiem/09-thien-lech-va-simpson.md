Một công ty dùng mô hình sàng lọc hồ sơ xin việc. Tỷ lệ hồ sơ được chọn khác nhau giữa hai nhóm ứng viên. Đó là thiên lệch của mô hình, hay có lý do khác? Bài này tính tỷ lệ chọn, áp quy tắc bốn phần năm, rồi tách số liệu theo phòng ban và gặp nghịch lý Simpson. [Nghịch lý Simpson, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Simpson%27s_paradox)

## Tỷ lệ chọn và quy tắc bốn phần năm

Nhóm A có 200 hồ sơ, mô hình chọn 60, tỷ lệ 30%. Nhóm B có 150 hồ sơ, mô hình chọn 27, tỷ lệ 18%. Tỷ số giữa hai tỷ lệ là 18 / 30 = 0,6. Hướng dẫn tuyển dụng năm 1978 của các cơ quan liên bang Mỹ dùng một quy tắc thực hành. Nếu tỷ lệ chọn của một nhóm dưới bốn phần năm, tức 80%, tỷ lệ của nhóm cao nhất, thì thường coi đó là dấu hiệu tác động bất lợi cần xem xét. 0,6 thấp hơn 0,8, nên kết quả này phải được kiểm tiếp. [Tác động bất lợi, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Disparate_impact)

Quy tắc bốn phần năm là ngưỡng để bắt đầu hỏi, không phải phép kiểm thống kê và không phải bằng chứng phân biệt đối xử. Với nhóm nhỏ, tỷ số có thể dao động mạnh chỉ do ngẫu nhiên. Với nhóm lớn, một chênh lệch nhỏ hơn ngưỡng vẫn có thể đáng lo.

## Tách theo phòng ban

Hồ sơ nộp vào hai phòng có mức cạnh tranh khác nhau. Phòng X: nhóm A 150 hồ sơ, chọn 54 (36%), nhóm B 30 hồ sơ, chọn 12 (40%). Phòng Y: nhóm A 50 hồ sơ, chọn 6 (12%), nhóm B 120 hồ sơ, chọn 15 (12,5%). Trong từng phòng, nhóm B được chọn với tỷ lệ bằng hoặc cao hơn nhóm A. Cộng lại, nhóm B lại thấp hơn hẳn.

Đó là nghịch lý Simpson. Nhóm B nộp phần lớn vào phòng Y, nơi ai cũng khó được chọn. Nhóm A nộp phần lớn vào phòng X, nơi dễ hơn. Con số tổng trộn hai việc: mô hình chấm từng hồ sơ thế nào, và ứng viên nộp vào đâu. Tách theo phòng cho thấy mô hình không chấm nhóm B khắt khe hơn trong cùng một phòng. Nhưng câu hỏi chưa xong: vì sao nhóm B dồn vào phòng Y, và quảng cáo tuyển dụng có đến được với họ như nhau không?

### Bài T09-E1 · Tính tỷ số

Tính tỷ số tỷ lệ chọn B / A trong từng phòng. Áp quy tắc bốn phần năm.

<details>
<summary>Lời giải T09-E1</summary>

Phòng X: 40% / 36% ≈ 1,11. Phòng Y: 12,5% / 12% ≈ 1,04. Cả hai lớn hơn 0,8, và lớn hơn 1, nên trong từng phòng không có dấu hiệu bất lợi cho nhóm B. Tỷ số tổng 0,6 đến từ cách hồ sơ phân bố giữa hai phòng.

</details>

### Bài T09-E2 · Kiểm phép cộng

Chứng tỏ các số theo phòng cộng lại đúng bằng số tổng.

<details>
<summary>Lời giải T09-E2</summary>

Nhóm A: 150 + 50 = 200 hồ sơ, 54 + 6 = 60 được chọn. Nhóm B: 30 + 120 = 150 hồ sơ, 12 + 15 = 27 được chọn. Khớp với 30% và 18%. Luôn kiểm phép cộng trước khi diễn giải bảng tách nhóm, vì sai một ô có thể tạo ra nghịch lý giả.

</details>

### Bài T09-E3 · Viết kết luận

Viết một đoạn kết luận ngắn cho báo cáo gửi phòng nhân sự.

<details>
<summary>Lời giải T09-E3</summary>

“Tính chung, tỷ lệ chọn của nhóm B chỉ bằng 0,6 lần nhóm A, dưới ngưỡng bốn phần năm. Khi tách theo phòng ban, tỷ lệ của nhóm B bằng hoặc cao hơn nhóm A trong từng phòng, nên chênh lệch đến từ việc nhóm B nộp nhiều hơn vào phòng Y. Cần tìm hiểu vì sao có sự phân bố đó trước khi kết luận quy trình là công bằng.”

</details>
