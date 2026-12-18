Một mô hình doanh thu ba tháng được bàn giao cho người mới. Mô hình có dòng kiểm “tổng theo tháng bằng tổng theo sản phẩm”, và dòng ấy đang báo khớp. Dù vậy, một con số đã bị nhập cứng đè lên công thức. Bài này lập các phép kiểm độc lập để người nhận tự tin dùng mô hình. Đơn vị là nghìn đồng. [Mô hình tài chính, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Financial_modeling)

## Phép kiểm chung nguồn không bắt được lỗi

Sản phẩm P1 bán 100, 120 và 140 đơn vị, giá 50. Sản phẩm P2 bán 80, 80 và 90 đơn vị, giá 70. Doanh thu P1 là 5.000, 6.000 và 7.000. Doanh thu P2 là 5.600, 5.600 và 6.300. Tổng ba tháng là 35.500.

Sau đó, số lượng P2 tháng 3 được sửa thành 100. Ô doanh thu tương ứng lẽ ra thành 7.000. Người lập trước đã gõ tay 6.300 vào ô ấy, nên nó không đổi. Dòng kiểm cộng theo hàng và theo cột vẫn khớp, vì cả hai cách đều cộng cùng những ô doanh thu. Một phép kiểm đi đường khác thì phát hiện được: tổng số lượng P2 là 260, nhân giá 70 được 18.200. Doanh thu P2 trên mô hình chỉ là 17.500. Chênh lệch 700 chỉ ra ô nhập cứng.

## Gói bàn giao

Gói bàn giao gồm ba phần. Phần thứ nhất là trang giả định: mỗi giả định có nguồn, ngày cập nhật và người chịu trách nhiệm. Phần thứ hai là danh sách ô nhập cứng có chủ đích, ngoài danh sách ấy mọi ô tính toán phải là công thức. Phần thứ ba là các phép kiểm độc lập và một bộ kết quả mẫu. Người nhận đổi một giả định đã biết trước kết quả, chẳng hạn tăng giá P1 thêm 10%, rồi so với số dự kiến.

### Bài F21-E1 · Kết quả mẫu

Sau khi sửa ô nhập cứng, tăng giá P1 lên 55. Tổng doanh thu ba tháng phải là bao nhiêu?

<details>
<summary>Lời giải F21-E1</summary>

P1 có 360 đơn vị × 55 = 19.800. P2 có 260 đơn vị × 70 = 18.200. Tổng 38.000. Nếu mô hình cho số khác, tìm ô chưa đọc giá từ trang giả định.

</details>

### Bài F21-E2 · Kiểm dấu

Một phép kiểm khác yêu cầu doanh thu không giảm khi giá tăng và số lượng giữ nguyên. Vì sao phép kiểm này hữu ích dù không cho con số cụ thể?

<details>
<summary>Lời giải F21-E2</summary>

Nó bắt được lỗi dấu hoặc tham chiếu sai mà không cần tính trước. Ví dụ, một công thức trừ nhầm giá sẽ làm doanh thu giảm khi giá tăng. Phép kiểm dấu bổ sung, không thay thế, cho kết quả mẫu.

</details>

### Bài F21-E3 · Giả định không có nguồn

Trang giả định ghi “P2 tăng 12% mỗi tháng từ tháng 4”, không có nguồn. Người nhận nên làm gì trước khi dùng mô hình cho kế hoạch quý sau?

<details>
<summary>Lời giải F21-E3</summary>

Đánh dấu giả định chưa có nguồn, hỏi người lập trước về căn cứ và tính độ nhạy: với 0%, 6% và 12%, doanh thu quý sau thay đổi bao nhiêu. Nếu quyết định không đổi trong khoảng ấy, giả định ít quan trọng. Nếu quyết định đổi, cần nguồn trước khi trình.

</details>
