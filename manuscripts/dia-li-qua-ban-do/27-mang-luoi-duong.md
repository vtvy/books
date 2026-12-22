Hai huyện có tổng chiều dài đường như nhau, nhưng ở một huyện chỉ cần một cây cầu hỏng là nhiều xã bị cô lập. Khác biệt nằm ở cách các con đường nối với nhau. Bài này biến bản đồ đường thành các điểm và đoạn nối, tính ba chỉ số đơn giản rồi dùng chúng để chọn nơi nên xây thêm đường. Các huyện trong bài là giả định. [Các chỉ số mạng lưới, The Geography of Transport Systems (tiếng Anh)](https://transportgeography.org/contents/methods/graph-theory-measures-indices/)

## Từ bản đồ đến mạng lưới

Mỗi xã là một nút, mỗi đoạn đường nối thẳng hai xã là một cạnh. Gọi v là số nút, e là số cạnh. Chỉ số beta là β = e / v, số cạnh trung bình trên mỗi nút. Chỉ số gamma là γ = e / (3 × (v − 2)), tức số cạnh hiện có so với số cạnh tối đa của một mạng phẳng, trong đó đường không cắt nhau ngoài các nút.

Huyện Đông có 6 xã và 5 đoạn đường: xã Trung tâm nối với năm xã còn lại như nan hoa. β = 5 / 6 ≈ 0,83 và γ = 5 / 12 ≈ 42%. Mạng này nối được mọi xã với ít đường nhất, nhưng không có đường vòng. Hỏng bất kỳ đoạn nào thì có một xã bị cắt rời.

Huyện Tây cũng có 6 xã nhưng 6 đoạn đường xếp thành vòng tròn. β = 1,00 và γ = 6 / 12 = 50%. Hỏng một đoạn bất kỳ, mọi xã vẫn đến được nhau, dù phải đi vòng. Chỉ thêm một đoạn so với huyện Đông, mạng đã chịu được một sự cố.

## Đường vòng và giới hạn của chỉ số

Chỉ số đường vòng so quãng đường đi thật với đường chim bay: quãng đường thật / đường thẳng × 100%. Xã A ở tọa độ (0; 0), xã B ở (30; 40), tính bằng km. Đường chim bay là √(30² + 40²) = 50 km. Nếu phải đi qua xã C ở (30; 0), quãng đường là 30 + 40 = 70 km và chỉ số là 140%. Càng gần 100%, đường càng thẳng. Trang nguồn dẫn ở đầu bài định nghĩa ngược lại, lấy đường thẳng chia cho quãng đường thật, nên cùng ví dụ này cho 50 / 70 ≈ 0,71. Khi đọc một chỉ số đường vòng, xem trước nó lấy cái gì chia cho cái gì.

Các chỉ số này coi mọi cạnh như nhau. Chúng không phân biệt đường nhựa với đường đất, cầu lớn với ngầm tràn, xã đông dân với xã ít dân. Một mạng có β cao vẫn có thể tắc nghẽn hoặc ngập vào mùa mưa. Dùng chỉ số để đặt câu hỏi, rồi kiểm bằng khảo sát.

### Bài G27-E1 · Thêm hai đoạn

Huyện Đông xây thêm hai đoạn nối các xã ngoài với nhau. Tính lại β và γ. Bây giờ có chắc mọi đoạn đường đều hỏng được mà không xã nào bị cô lập không?

<details>
<summary>Lời giải G27-E1</summary>

e = 7: β = 7 / 6 ≈ 1,17 và γ = 7 / 12 ≈ 58%. Vẫn chưa chắc. Có năm xã ngoài. Hai đoạn mới nối nhiều nhất bốn xã nếu không chung đầu, nên còn ít nhất một xã chỉ có đúng một đường ra Trung tâm. Đoạn ấy hỏng thì xã đó bị cắt rời. Muốn mọi xã ngoài có ít nhất hai đường, cần ít nhất ba đoạn mới. Chỉ số tăng chưa nói được chỗ yếu nằm ở đâu.

</details>

### Bài G27-E2 · Làm đường thẳng

Trong ví dụ có xã A, B và C, người ta định làm đường thẳng từ A đến B dài 52 km. Chỉ số đường vòng mới là bao nhiêu? Mỗi chuyến tiết kiệm bao nhiêu kilômét? Cần biết thêm gì trước khi quyết định?

<details>
<summary>Lời giải G27-E2</summary>

52 / 50 = 104%. Mỗi chuyến bớt 70 − 52 = 18 km. Trước khi quyết định cần biết: mỗi ngày có bao nhiêu chuyến đi giữa A và B, địa hình và chi phí, đường mới có đi qua rừng, ruộng hay khu dân cư không, và xã C có mất khách qua đường không. Chỉ số cho biết đường thẳng hơn bao nhiêu, không cho biết có đáng làm hay không.

</details>

### Bài G27-E3 · Mùa lũ

Huyện Tây có vòng các xã theo thứ tự 1–2–3–4–5–6–1, mỗi đoạn dài 10 km. Bệnh viện ở xã 1. Lũ cắt đoạn 1–2. Quãng đường từ xã 2 đến bệnh viện đổi thế nào? Nếu lũ cắt thêm đoạn 4–5 thì những xã nào không đến được bệnh viện?

<details>
<summary>Lời giải G27-E3</summary>

Bình thường xã 2 cách bệnh viện 10 km. Khi mất đoạn 1–2, phải đi 2–3–4–5–6–1, dài 50 km, gấp 5 lần. Mạng vẫn liền, nhưng với người bệnh cấp cứu, “đến được” và “đến kịp” là hai việc khác nhau. Mất thêm đoạn 4–5 thì vòng vỡ thành hai mảnh: xã 5, 6, 1 còn nối với nhau, còn xã 2, 3, 4 không đến được bệnh viện. Vòng tròn chịu được một chỗ hỏng, không chịu được hai chỗ. Nên đặt sẵn một trạm y tế hoặc xuồng cứu hộ ở phía xã 3.

</details>
