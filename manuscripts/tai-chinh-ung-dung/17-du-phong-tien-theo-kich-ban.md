**Đầu ra.** Tính tổn thất kỳ vọng, tìm mức tiền bao phủ theo một ngưỡng và so phí bảo trì với đuôi rủi ro. Đây là bài tiền vận hành giả định, không phải thuật ngữ dự phòng ghi sổ kế toán. Đơn vị là triệu đồng. Xem [F10](10-gia-tri-ky-vong-va-rui-ro.md) để phân biệt kỳ vọng với ràng buộc ngày chi.

## F17.01 · Hai câu hỏi khác nhau

Tổn thất kỳ vọng dùng trọng số xác suất. Mức tiền bao phủ là số tiền mà mô hình cho thấy đủ chi trong một tỷ lệ kịch bản. Giả sử bốn kịch bản bao phủ kỳ, thời gian chi giống nhau, và lớp vận hành thường ngày đã được cấp riêng.

| Chi thêm | Xác suất giả định | Xác suất chi không vượt mức |
|---:|---:|---:|
| 0 | 55% | 55% |
| 10 | 30% | 85% |
| 25 | 10% | 95% |
| 80 | 5% | 100% |

Kỳ vọng là `0×0,55 + 10×0,30 + 25×0,10 + 80×0,05 = 9,5`. Mức chi trung bình chưa cho biết ngày hoặc số tiền cần có trong ca xấu. Phân vị trong bài là **mức thấp nhất có xác suất lũy kế đạt ngưỡng**. Với ngưỡng 95%, mức đó là 25. Ở ca 80, nếu dự trữ 25 thì thiếu 55. Với ngưỡng 99%, mức nhảy lên 80 vì dữ liệu rời rạc. [OpenStax, giá trị kỳ vọng của biến rời rạc](https://openstax.org/books/introductory-statistics-2e/pages/4-2-mean-or-expected-value-and-standard-deviation)

## F17.02 · So một phương án giảm chi lớn

Một đề xuất bảo trì tốn chắc chắn 3 và trong giả định giảm ca lớn từ 80 xuống 50; các ca khác giữ nguyên. Nếu tính cả phí trong tổng chi, bốn mức trở thành 3, 13, 28 và 53. Kỳ vọng là 3 + 3 + 2,5 + 2,5 = 11. Ngưỡng 95% là 28, ngưỡng 99% là 53. Phương án này tốn kỳ vọng thêm 1,5 nhưng giảm tổng tiền ca lớn từ 80 xuống 53. Kiểm phí trả lúc nào, điều kiện được hỗ trợ, việc có phải ứng tiền trước và điều khoản loại trừ.

## F17.03 · Dùng nhật ký để sửa giả định

Mỗi sự cố cần ngày, loại chi, đã thanh toán hay đang chờ, trách nhiệm và phần trùng. Với ca lớn hiếm, kết hợp số quan sát và kịch bản có căn cứ. Đừng chọn xác suất chính xác tới nhiều chữ số nếu không có bằng chứng. Chạy lại khi lịch thay đổi, nhất là lúc hai khoản có thể cùng cần tiền trước khi hoàn. [F11 về mức đệm theo lịch](11-dong-tien-khi-ra-mat.md)

### Bài F17-E1 · Mức dự trữ bằng kỳ vọng

Để riêng 9,5 theo kỳ vọng. Có bao nhiêu xác suất mô hình nói số đó đủ?

<details>
<summary>Lời giải F17-E1</summary>

9,5 thấp hơn 10, nên chỉ đủ cho ca 0, tức 55% trong bảng. Không có ca nào đúng 9,5. Kiểm mục tiêu trước: nếu yêu cầu đủ 95%, dùng mức 25 trong giả định bài và lập đường dự phòng cho ca 80.

</details>

### Bài F17-E2 · Xác suất đuôi xấu tăng

Chuyển 5 điểm xác suất từ ca 0 sang ca 80. Tính kỳ vọng và mức thấp nhất đạt 95%.

<details>
<summary>Lời giải F17-E2</summary>

Xác suất mới là 50%, 30%, 10%, 10%. Kỳ vọng tăng 5% × 80 = 4, thành 13,5. Lũy kế ở 25 chỉ còn 90%, nên để đạt 95% phải lên 80. Vì kết quả nhạy ở đuôi, ghi giả định này cạnh kế hoạch.

</details>

### Bài F17-E3 · Phí phải trả trước

Nếu dùng phương án bảo trì và trả phí 3 sớm từ quỹ khác, quỹ dự trữ chi sự cố còn phải bao phủ mức nào tại ngưỡng 99%?

<details>
<summary>Lời giải F17-E3</summary>

Nếu quỹ khác đã trả và không cần bù lại trong giai đoạn, phần chi sự cố cần 50 ở ngưỡng 99% trong giả định. Kế hoạch tổng vẫn có 3 lúc sớm và tối đa 50 sau. Ghi cả mốc và người giữ quỹ, để một bên không lấy lại phí khỏi tiền dự trữ đã tính.

</details>
