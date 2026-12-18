Một ứng dụng ghi chép cho phép đăng nhập bằng mã gửi qua email. Một kịch bản lỗi bấm gửi mã liên tục và làm đầy hộp thư của người dùng. Giới hạn tốc độ quy định mỗi tài khoản được gửi bao nhiêu yêu cầu trong một khoảng thời gian. Nó cũng phải báo cho máy khách lúc nào được thử lại. Bài này dùng thùng token, một cách cho phép dồn một ít yêu cầu nhưng giữ đúng tốc độ trung bình.

## Thùng token tính lười

Thùng chứa tối đa 4 token. Token được nạp lại 0,5 token mỗi giây, tức một token mỗi hai giây. Mỗi yêu cầu lấy một token. Hết token thì từ chối. Thay vì chạy bộ đếm nền, mã chỉ tính lượng token cần nạp khi có yêu cầu đến.

```js
class TokenBucket {
  constructor(capacity, perSecond) {
    this.capacity = capacity;
    this.rate = perSecond;
    this.tokens = capacity;
    this.last = 0;
  }
  take(now) {
    const refill = (now - this.last) * this.rate;
    this.tokens = Math.min(this.capacity, this.tokens + refill);
    this.last = now;
    if (this.tokens >= 1) {
      this.tokens -= 1;
      return { ok: true };
    }
    return { ok: false, retryAfter: Math.ceil((1 - this.tokens) / this.rate) };
  }
}
```

`now` tính bằng giây, lấy từ đồng hồ đơn điệu của máy chủ. Đồng hồ hệ thống có thể bị chỉnh lùi. Sáu yêu cầu ở giây 0 cho bốn lần thành công và hai lần bị từ chối. Ở giây 3, thùng có 1,5 token nên cho qua một yêu cầu và còn 0,5. Ở giây 4, thùng vừa đủ 1 token và một yêu cầu đến lấy token ấy, còn 0. Hai yêu cầu ở giây 5 thấy 0,5 token nên đều bị từ chối, mỗi lần kèm thời gian chờ một giây.

## Trả lời bằng HTTP

Khi từ chối, trả mã 429 Too Many Requests kèm header `Retry-After` tính bằng giây. Máy khách đọc header và chờ, không thử lại ngay. [MDN về mã 429](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/429) Chọn khóa giới hạn theo đối tượng cần bảo vệ. Ví dụ, gửi mã đăng nhập dùng khóa theo địa chỉ email, còn API đọc dùng khóa theo tài khoản. Ghi nhật ký số lần từ chối theo khóa để phát hiện cả lạm dụng lẫn giới hạn đặt quá chặt.

### Bài W20-E1 · Nghỉ lâu rồi gửi dồn

Bắt đầu với thùng đầy. Bốn yêu cầu ở giây 0 dùng hết token. Ở giây 10 có năm yêu cầu liền nhau. Bao nhiêu yêu cầu thành công?

<details>
<summary>Lời giải W20-E1</summary>

Mười giây nạp 5 token nhưng thùng chỉ chứa 4. Bốn yêu cầu đầu thành công. Yêu cầu thứ năm bị từ chối với `Retry-After: 2`. Sức chứa giới hạn số yêu cầu dồn, còn tốc độ nạp giới hạn số yêu cầu trung bình.

</details>

### Bài W20-E2 · Ba máy chủ

Ứng dụng chạy ba bản sau bộ cân bằng tải. Mỗi bản giữ thùng riêng trong bộ nhớ với các tham số trên. Một tài khoản thực sự gửi được bao nhiêu yêu cầu dồn?

<details>
<summary>Lời giải W20-E2</summary>

Có thể lên tới 12 nếu yêu cầu chia đều cho ba bản. Tốc độ trung bình cũng tăng gấp ba. Có thể lưu trạng thái thùng ở một kho chung và cập nhật bằng một thao tác nguyên tử, hoặc chia tham số cho số bản và chấp nhận sai lệch khi bộ cân bằng tải phân phối lệch.

</details>

### Bài W20-E3 · Tính cả yêu cầu bị từ chối?

Một bạn đề xuất trừ token cả khi yêu cầu bị từ chối, để phạt máy khách gửi quá nhanh. Có ảnh hưởng gì?

<details>
<summary>Lời giải W20-E3</summary>

Máy khách gửi lại liên tục sẽ luôn giữ thùng ở mức âm hoặc bằng 0 và không bao giờ được phục vụ. Hành vi này có thể phù hợp với kẻ dò mật khẩu nhưng làm khó người dùng có ứng dụng lỗi. Nếu chọn cách ấy, đặt giới hạn dưới cho số token và ghi rõ trong tài liệu API.

</details>
