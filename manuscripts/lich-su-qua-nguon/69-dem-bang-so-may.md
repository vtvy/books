Trong Thế chiến thứ hai, phe Đồng minh muốn biết mỗi tháng nước Đức làm ra bao nhiêu xe tăng. Tin tình báo thông thường nói khoảng 1.400 chiếc. Một nhóm phân tích không hỏi ai cả. Họ đọc những con số đóng trên hộp số của các xe đã bị bắt, rồi tính ra 246. Sau chiến tranh, sổ sách của Đức ghi 245. Bài này xem một con số in trên linh kiện có thể kể điều gì, và khi nào nó nói dối. [German tank problem, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/German_tank_problem)

## Ý tưởng trong một phút

Các vật được đánh số 1, 2, 3… cho đến N. Bạn gặp ngẫu nhiên vài cái. Số lớn nhất bạn thấy gọi là *m*, số vật bạn thấy là *k*. N chắc chắn không nhỏ hơn m, và thường lớn hơn m một chút. Lớn hơn bao nhiêu? Khoảng bằng khoảng cách trung bình giữa các số đã thấy:

N ≈ m + m / k − 1

Ví dụ thấy 19, 40, 42, 60: 60 + 60 / 4 − 1 = 74.

## So với sổ sách

| Tháng | Ước tính từ số sê-ri | Tình báo thông thường | Sổ sách Đức |
| --- | ---: | ---: | ---: |
| 6/1940 | 169 | 1.000 | 122 |
| 6/1941 | 244 | 1.550 | 271 |
| 8/1942 | 327 | 1.550 | 342 |

### Bài H69-E1 · Đọc bảng cho công bằng

Tính sai lệch của cách dùng số sê-ri trong từng tháng, theo số chiếc và theo phần trăm. Con số trung bình 246 so với 245 có làm ta đánh giá phương pháp quá cao không? Cách nào vẫn tốt hơn?

<details>
<summary>Lời giải H69-E1</summary>

Tháng 6/1940: 169 − 122 = +47, tức cao hơn 39%. Tháng 6/1941: −27, thấp hơn 10%. Tháng 8/1942: −15, thấp hơn 4%.

Trung bình 246 so với 245 trông như phép màu, vì có tháng thừa, có tháng thiếu, và chúng bù nhau. Từng tháng thì sai số lớn hơn nhiều. Kể chuyện này mà chỉ kể 246 và 245 là kể phần đẹp nhất.

Dù vậy, tình báo thông thường cao gấp 4 đến 8 lần sổ sách. Sai 39% vẫn hơn hẳn sai tám lần. Câu công bằng: “không hoàn hảo, nhưng tốt hơn rất nhiều.”

</details>

### Bài H69-E2 · Vé hội chợ

Hội chợ trường bán vé đánh số từ 1. Bạn hỏi năm người, số vé là 12, 35, 41, 66, 87. Ước tính số vé đã bán. Rồi bạn biết thêm: tập vé năm nay bắt đầu từ số 1.001, và năm số thật là 1.012, 1.035, 1.041, 1.066, 1.087. Nếu cứ dùng công thức thì ra bao nhiêu? Sửa thế nào?

<details>
<summary>Lời giải H69-E2</summary>

m = 87, k = 5: 87 + 87 / 5 − 1 ≈ 103 vé.

Dùng thẳng với số thật: 1.087 + 1.087 / 5 − 1 ≈ 1.303. Sai hẳn, vì công thức giả định dãy bắt đầu từ 1. Trừ đi 1.000 trước: lại được 103.

Làm sao biết dãy bắt đầu từ đâu khi không ai nói? Nhìn các số: năm vé mà không có số nào dưới 1.000 thì rất đáng ngờ. Nguồn kể rằng các nhà phân tích chọn hộp số vì số của chúng chạy thành hai dãy liền mạch, dễ dùng hơn số trên khung xe.

Còn một giả định nữa: năm người phải được gặp ngẫu nhiên. Nếu bạn hỏi năm người đứng đầu hàng, họ mua sớm, số nhỏ, và bạn sẽ đoán thiếu.

</details>

### Bài H69-E3 · Con số vô tình

Số sê-ri được đóng để quản lí linh kiện, không phải để kể cho ai nghe về sản lượng. Vì sao điều đó làm nó thành nguồn sử liệu tốt? Nêu hai ví dụ khác về bằng chứng vô tình. Nếu nhà máy biết có người đọc số, họ có thể làm gì?

<details>
<summary>Lời giải H69-E3</summary>

Người đóng số không có lí do để khoe hay giấu. Lời khai thì có người nghe, nên có thể bị uốn. Dấu vết vô tình thì thật thà hơn, dù khó đọc hơn.

Ví dụ: vết mòn trên bậc đá cho biết người ta đi lối nào; đống vỏ ốc cho biết bữa ăn, điều ít ai nghĩ đến chuyện ghi lại; hóa đơn chợ cho biết giá gạo, dù người viết chỉ định đòi tiền.

Nhà máy có thể đánh số ngẫu nhiên, hoặc bỏ cách quãng. Khi ấy dấu vết không còn vô tình, và phải đọc nó như đọc một lời khai.

Ngày nay cũng thế: nếu số đơn hàng của một cửa hàng trên mạng tăng đều từng đơn, hai lần mua cách nhau một tuần cho biết họ bán được bao nhiêu. Vì vậy nhiều nơi dùng mã đơn ngẫu nhiên.

</details>
