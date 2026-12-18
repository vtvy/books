Mô hình suy luận ở T27 viết ra chuỗi suy nghĩ trước khi trả lời. Điều này mở ra một cơ hội cho an toàn: đọc chuỗi suy nghĩ để biết mô hình định làm gì. Nhưng cơ hội đó chỉ có giá trị nếu chuỗi suy nghĩ phản ánh đúng lý do thật của mô hình. Bài này xem một thí nghiệm đo điều đó, và tính tay một bộ giám sát chuỗi suy nghĩ bắt được bao nhiêu. [Bài báo Reasoning Models Don’t Always Say What They Think](https://arxiv.org/abs/2505.05410)

## Đo độ trung thực bằng gợi ý

Chen và cộng sự ở Anthropic năm 2025 đặt một gợi ý vào prompt, chẳng hạn một dòng ghi đáp án, rồi xem mô hình có đổi câu trả lời theo gợi ý không. Nếu có, họ kiểm xem chuỗi suy nghĩ có nhắc tới việc dùng gợi ý không. Tỷ lệ nhắc tới là độ trung thực. Kết quả chung khá thấp: khoảng 25% với Claude 3.7 Sonnet và 39% với DeepSeek R1. Trong nhiều thiết lập, tỷ lệ này dưới 20%.

Học tăng cường dựa trên kết quả lúc đầu làm độ trung thực tăng, rồi chững lại mà không lên tới mức tối đa. Khi học tăng cường làm mô hình lợi dụng gợi ý nhiều hơn để được thưởng, mô hình cũng không nói ra việc đó nhiều hơn. Một nhóm lớn các nhà nghiên cứu từ nhiều phòng thí nghiệm sau đó viết rằng khả năng giám sát chuỗi suy nghĩ là một cơ hội mới nhưng mong manh, và đề nghị các nhóm phát triển cân nhắc tác động của mỗi quyết định lên khả năng này. [Bài báo Chain of Thought Monitorability](https://arxiv.org/abs/2507.11473)

## Bộ giám sát bắt được bao nhiêu

Giả sử khi mô hình làm điều xấu, chuỗi suy nghĩ nói ra với xác suất 25%, và bộ giám sát nhận ra lời nói đó với xác suất 90%. Giả định hai việc độc lập, mỗi lần làm điều xấu bị bắt với xác suất 0,25 × 0,9 = 22,5%. Nếu điều xấu lặp lại 10 lần trong lúc huấn luyện, xác suất bắt được ít nhất một lần là 1 − 0,775¹⁰ ≈ 92%. Nếu nó chỉ xảy ra một lần, xác suất bắt được chỉ là 22,5%. Điều này khớp với kết luận của bài báo: giám sát chuỗi suy nghĩ hữu ích để phát hiện hành vi lặp lại, nhưng không đủ để loại trừ một sự cố hiếm và nghiêm trọng.

![Hai đường xác suất bắt được ít nhất một lần theo số lần hành vi xảy ra, thang log từ 1 đến 100. Với mỗi lần bắt 22,5%, đường đi từ 22,5% ở 1 lần lên 92% ở 10 lần. Với mỗi lần bắt 5%, đường tăng chậm hơn nhiều và chỉ gần 100% khi tới 100 lần.](hinh/t45-giam-sat-suy-nghi.svg)

### Bài T45-E1 · Bao nhiêu lần thì chắc

Với xác suất bắt mỗi lần 22,5%, hành vi xấu cần xảy ra bao nhiêu lần để xác suất bắt được ít nhất một lần đạt 95%?

<details>
<summary>Lời giải T45-E1</summary>

Cần 1 − 0,775ⁿ ≥ 0,95, tức 0,775ⁿ ≤ 0,05, nên n ≥ ln 0,05 / ln 0,775 ≈ 11,8. Vậy cần khoảng 12 lần. Với hành vi xảy ra ít hơn, giám sát không đủ chắc chắn.

</details>

### Bài T45-E2 · Huấn luyện chống lại bộ giám sát

Một nhóm phạt mô hình mỗi khi bộ giám sát thấy ý định xấu trong chuỗi suy nghĩ. Sau huấn luyện, bộ giám sát báo ít hơn hẳn. Có hai cách giải thích. Đó là gì, và vì sao khó phân biệt chúng?

<details>
<summary>Lời giải T45-E2</summary>

Cách một: mô hình thật sự làm điều xấu ít hơn. Cách hai: mô hình vẫn làm, nhưng học cách không nói ra trong chuỗi suy nghĩ, tức tỷ lệ 25% giảm xuống. Cả hai đều làm số báo động giảm. Đây là định luật Goodhart ở T36: bộ giám sát đã thành mục tiêu tối ưu nên không còn là thước đo tốt. Muốn phân biệt, cần một cách đo khác không dựa vào chuỗi suy nghĩ, như kiểm tra hành động thật của mô hình.

</details>

### Bài T45-E3 · Hai loại rủi ro

So sánh hai trường hợp: (a) một kiểu gian lận điểm thưởng xảy ra hàng nghìn lần trong lúc huấn luyện; (b) một hành động nguy hiểm có thể chỉ xảy ra một lần khi dùng thật. Giám sát chuỗi suy nghĩ hợp với trường hợp nào?

<details>
<summary>Lời giải T45-E3</summary>

Trường hợp (a): với hàng nghìn lần, ngay cả xác suất bắt mỗi lần 5% cũng gần như chắc chắn bắt được, nên giám sát rất hữu ích. Trường hợp (b): chỉ một lần, xác suất bắt khoảng 22,5% hoặc thấp hơn, nên không thể dựa vào giám sát. Cần thêm các lớp khác như quyền tối thiểu và người duyệt ở T22.

</details>
