Một đơn gộp có ba dòng hàng cùng giá. Cửa hàng giảm 20.000 đồng cho cả đơn và cần ghi phần giảm của từng dòng để sau này hoàn tiền đúng. Chia đều được 6.666,67 đồng mỗi dòng. Làm tròn từng dòng thành 6.667 đồng thì tổng là 20.001 đồng, giảm thừa một đồng so với lời hứa trên hóa đơn. Bài này giữ tiền ở dạng số nguyên đồng và chia sao cho tổng các phần luôn bằng tổng ban đầu. [Phương pháp phần dư lớn nhất, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Largest_remainder_method)

## Vì sao làm tròn từng phần không cộng lại đủ

Mỗi lần làm tròn lệch tối đa nửa đồng. Ba lần làm tròn có thể cộng dồn lệch tới một đồng rưỡi, nên tổng sau làm tròn có thể thừa hoặc thiếu. Số thực dấu phẩy động không giải quyết được việc này. Nó còn thêm sai số nhỏ khi cộng nhiều lần. Hãy lưu tiền bằng số nguyên của đơn vị nhỏ nhất. Với đồng Việt Nam, đó là đồng. Với tiền có xu, đó là xu.

Quy tắc trong bài gồm ba bước. Lấy phần nguyên của mỗi phần chia. Tính số đồng còn thiếu so với tổng. Phát từng đồng thiếu cho các dòng có phần dư lớn nhất. Khi phần dư bằng nhau, ưu tiên mã dòng nhỏ hơn. Mỗi dòng nhận thêm nhiều nhất một đồng, nên không dòng nào lệch quá một đồng so với phần chia chính xác.

## Chia bằng số nguyên và phần dư lớn nhất

```js
function allocate(total, weights) {
  const sum = weights.reduce((a, w) => a + w, 0);
  const shares = weights.map((w) => Math.floor((total * w) / sum));
  const order = weights
    .map((w, i) => ({ i, rest: (total * w) % sum }))
    .sort((a, b) => b.rest - a.rest || a.i - b.i);
  let left = total - shares.reduce((a, s) => a + s, 0);
  for (const { i } of order) {
    if (left === 0) break;
    shares[i] += 1;
    left -= 1;
  }
  return shares;
}
```

Hàm nhận tổng không âm và các trọng số nguyên dương đã sắp theo mã dòng. Trọng số có thể là giá dòng hoặc số lượng. `allocate(20000, [1, 1, 1])` trả `[6667, 6667, 6666]`. Ba phần dư bằng nhau, nên hai dòng đầu nhận thêm một đồng. Phép nhân `total * w` phải nằm dưới `Number.MAX_SAFE_INTEGER`. Với số lớn hơn, dùng `BigInt` hoặc kiểu decimal ở cơ sở dữ liệu.

Viết hai kiểm thử cho mọi đầu vào ngẫu nhiên. Tổng các phần bằng `total`. Mỗi phần lệch so với `total * w / sum` ít hơn một đồng. Sau khi chia, lưu kết quả vào từng dòng đơn. Các thao tác sau như hoàn tiền dùng số đã lưu và không chia lại.

### Bài W19-E1 · Chia theo tỷ lệ

Chia 10.000 đồng cho ba dòng có giá theo tỷ lệ 7 : 5 : 3. Kết quả là gì?

<details>
<summary>Lời giải W19-E1</summary>

Tổng trọng số là 15. Phần nguyên là 4.666, 3.333 và 2.000, cộng được 9.999. Phần dư lần lượt là 10, 5 và 0 trên 15. Đồng còn lại đi vào dòng đầu. Kết quả là 4.667, 3.333 và 2.000, tổng đúng 10.000.

</details>

### Bài W19-E2 · Trả lại một dòng

Đơn đầu bài đã lưu phần giảm 6.667, 6.667 và 6.666. Mỗi dòng giá 50.000 đồng. Khách trả lại dòng thứ ba. Hoàn bao nhiêu tiền?

<details>
<summary>Lời giải W19-E2</summary>

Khách đã trả 50.000 − 6.666 = 43.334 đồng cho dòng ấy, nên hoàn 43.334 đồng. Nếu chạy lại hàm trên đơn chỉ còn hai dòng, mỗi dòng nhận 10.000 đồng tiền giảm. Phần giảm đã ghi trên hai dòng còn giữ sẽ bị đổi, dù hai dòng ấy không có giao dịch nào mới.

</details>

### Bài W19-E3 · Thứ tự trên màn hình

Một lập trình viên truyền các dòng theo thứ tự đang hiển thị, và người dùng có thể kéo đổi thứ tự. Lỗi gì có thể xảy ra?

<details>
<summary>Lời giải W19-E3</summary>

Khi phần dư bằng nhau, đồng lẻ đi theo vị trí trên màn hình. Cùng một đơn có thể được chia khác nhau ở hai lần tính, như ở máy khách và máy chủ. Sắp theo khóa ổn định như mã dòng trước khi chia, chỉ tính ở một nơi và lưu kết quả.

</details>
