Sáng thứ Ba, trang đăng ký lớp học trả lỗi cho một phần người dùng trong 45 phút. Sự cố đã được khắc phục. Trưởng nhóm cần một báo cáo sau sự cố để quyết định có hoãn tính năng mới hay không. Báo cáo không nhằm tìm người có lỗi. Nó mô tả điều đã xảy ra, ảnh hưởng đo được, nguyên nhân góp phần và các việc sẽ làm, mỗi việc có người phụ trách và hạn. [Google SRE, văn hóa báo cáo sau sự cố](https://sre.google/sre-book/postmortem-culture/)

## Dòng thời gian từ nguồn có dấu giờ

Lấy mốc từ nhật ký triển khai, biểu đồ lỗi và tin nhắn trực ca, ghi cùng một múi giờ. Lúc 10:00, bản phát hành mới thay đổi cấu hình kết nối cơ sở dữ liệu. Lúc 10:02, tỷ lệ lỗi tăng từ mức nền 0,1% lên khoảng 12%. Lúc 10:15, cảnh báo gửi tới người trực. Lúc 10:40, người trực quyết định quay lại bản trước. Lúc 10:47, tỷ lệ lỗi trở về mức nền. Khoảng 10:02 đến 10:15 là thời gian phát hiện. Khoảng 10:15 đến 10:47 là thời gian khắc phục. Hai khoảng ấy cần các biện pháp khác nhau.

## Ảnh hưởng tính bằng số

Lưu lượng trung bình là 400 yêu cầu mỗi phút. Trong 45 phút có 18.000 yêu cầu. Ở tỷ lệ 12% có 2.160 yêu cầu lỗi. Mức nền chỉ tạo khoảng 18 lỗi, nên sự cố gây thêm khoảng 2.142 lỗi. Với mục tiêu 99,9% yêu cầu tốt mỗi 30 ngày, ngân sách lỗi của tháng là 0,1% × 17.280.000 = 17.280 yêu cầu. Ngân sách tính mọi yêu cầu lỗi, nên 45 phút sự cố dùng 2.160 / 17.280 = 12,5% ngân sách. Nêu thêm số người dùng bị ảnh hưởng nếu đếm được từ nhật ký. Ghi rõ số yêu cầu lỗi không bằng số người dùng, vì một người có thể thử lại nhiều lần.

### Bài W22-E1 · Viết việc cần làm

Một dòng hành động ghi “cẩn thận hơn khi đổi cấu hình”. Viết lại thành hai việc có thể kiểm.

<details>
<summary>Lời giải W22-E1</summary>

Thêm bước kiểm kết nối cơ sở dữ liệu vào bài kiểm sau triển khai, người phụ trách là nhóm nền tảng, hạn thứ Sáu. Hạ ngưỡng cảnh báo để báo khi tỷ lệ lỗi vượt 2% trong 3 phút, người phụ trách là người trực tuần này, hạn thứ Năm. Mỗi việc có kết quả kiểm được và một người nhận.

</details>

### Bài W22-E2 · Phát hiện sớm hơn

Nếu cảnh báo đến lúc 10:05 và mọi bước sau diễn ra nhanh như cũ, sự cố tốn bao nhiêu ngân sách lỗi?

<details>
<summary>Lời giải W22-E2</summary>

Từ cảnh báo đến khi trở về mức nền mất 32 phút. Với cảnh báo lúc 10:05, sự cố kết thúc lúc 10:37 và kéo dài 35 phút. Số lỗi là 35 × 400 × 12% = 1.680, tức khoảng 9,7% ngân sách. Phát hiện sớm 10 phút tiết kiệm 480 yêu cầu lỗi.

</details>

### Bài W22-E3 · Câu đổ lỗi

Sửa câu “Bạn H. triển khai sai cấu hình nên hệ thống sập”.

<details>
<summary>Lời giải W22-E3</summary>

Bản phát hành lúc 10:00 chứa cấu hình kết nối sai. Quy trình phát hành chưa có bước kiểm kết nối, nên lỗi không bị chặn trước khi tới người dùng. Câu mới mô tả điều kiện hệ thống cho phép lỗi lọt qua và dẫn thẳng tới việc cần sửa.

</details>
