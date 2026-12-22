Năm 1852, Francis Guthrie tô bản đồ các hạt của nước Anh và nhận thấy chỉ cần bốn màu là đủ để hai hạt giáp nhau không trùng màu. Có phải bản đồ nào cũng thế? Câu hỏi nghe như trò trẻ con, nhưng phải đến năm 1976 mới có người chứng minh, và phải nhờ máy tính. Bài này tự tô vài bản đồ, rồi xem khi nào bản đồ thật cần nhiều hơn bốn màu. Các bản đồ trong bài tập là giả định. [Định lí bốn màu, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Four_color_theorem)

## Luật chơi

Hai vùng “giáp nhau” khi chung một *đoạn* biên giới. Chỉ chạm nhau ở một điểm thì không tính; nếu tính, một chiếc bánh cắt thành mười miếng sẽ cần mười màu. Mỗi vùng phải liền một mảnh.

Với luật ấy, định lí nói: bốn màu luôn đủ. Có bản đồ chỉ cần hai màu, như bàn cờ; có bản đồ cần đúng bốn.

## Một chứng minh gây tranh cãi

Kenneth Appel và Wolfgang Haken chia bài toán thành rất nhiều trường hợp và để máy tính kiểm. Con người không thể kiểm hết bằng tay, nên nhiều nhà toán học lúc đầu không chịu. Năm 2005, một phần mềm chứng minh kiểm lại toàn bộ. Bản đồ đã đặt ra một câu hỏi về *niềm tin*: ta tin một chứng minh vì đọc hiểu nó, hay vì nó được kiểm đúng cách?

### Bài G57-E1 · Hồ và các xã quanh hồ

Một hồ ở giữa, bốn xã xếp thành vòng quanh hồ, mỗi xã giáp hồ và hai xã bên cạnh. Cần ít nhất mấy màu? Nếu là năm xã thì sao? Tìm quy tắc.

<details>
<summary>Lời giải G57-E1</summary>

Hồ dùng một màu riêng, vì giáp mọi xã. Bốn xã tô xen kẽ hai màu: 1, 2, 1, 2. Tổng ba màu.

Năm xã: tô xen kẽ 1, 2, 1, 2 thì xã thứ năm giáp cả màu 2 và màu 1, nên cần màu thứ ba. Cộng hồ là bốn màu.

Quy tắc: số xã chẵn cần ba màu, số xã lẻ (từ ba trở lên) cần bốn màu. Số xã nhiều không quan trọng; chẵn hay lẻ mới quan trọng.

</details>

### Bài G57-E2 · Có thể cần năm màu không?

Vẽ bốn vùng mà vùng nào cũng giáp ba vùng kia. Thử thêm vùng thứ năm giáp cả bốn. Thử mười lần thất bại có chứng minh được điều gì không? Một bạn đưa ra bản đồ “cần năm màu”: một nước có một mảnh đất tách rời. Bạn trả lời sao?

<details>
<summary>Lời giải G57-E2</summary>

Bốn vùng: một vùng ở giữa và ba vùng ôm quanh, ba vùng ấy giáp nhau từng đôi. Lúc này vùng ở giữa đã bị bao kín, nên vùng thứ năm bên ngoài không chạm được nó.

Mười lần thất bại không chứng minh gì; có thể ta chưa đủ khéo. Còn chứng minh “không thể có năm vùng giáp nhau từng đôi” vẫn *chưa* phải định lí bốn màu: một bản đồ có thể khó tô vì cách nối toàn thể, như vòng năm xã ở trên.

Mảnh đất tách rời phá luật “liền một mảnh”. Nếu bắt mảnh ấy cùng màu với nước mẹ, có thể cần năm màu hoặc hơn. Định lí không sai; bản đồ ấy nằm ngoài điều kiện của nó.

</details>

### Bài G57-E3 · Từ bản đồ đến thời khóa biểu

Người làm bản đồ thật thường dùng hơn bốn màu. Nêu ba lý do. Rồi giải: năm câu lạc bộ A, B, C, D, E; học sinh chung khiến các cặp A–B, B–C, C–D, D–E, E–A không được họp cùng giờ. Cần ít nhất mấy khung giờ?

<details>
<summary>Lời giải G57-E3</summary>

Biển thường giữ riêng màu xanh; mảnh đất tách rời phải cùng màu với nước mẹ; màu cân đối, dễ in, và người mù màu phân biệt được. Bốn màu là *đủ*, không phải là *đẹp nhất*.

Câu lạc bộ: coi mỗi câu lạc bộ là một vùng, mỗi cặp vướng nhau là một biên giới, mỗi khung giờ là một màu. Đây là vòng năm: cần ba. Chẳng hạn A và C giờ 1, B và D giờ 2, E giờ 3.

Bài toán bản đồ đã thành bài toán xếp lịch. Nhưng ở đây không có gì bảo đảm bốn khung giờ luôn đủ: nếu năm câu lạc bộ đều vướng nhau từng đôi, phải cần năm. Mạng câu lạc bộ không nhất thiết vẽ được thành bản đồ.

</details>
