Thành phố Königsberg, nay là Kaliningrad, nằm hai bên sông Pregel và trên hai đảo lớn, nối nhau bằng bảy cây cầu. Người ta đố nhau: đi dạo sao cho qua mỗi cầu đúng một lần? Năm 1736, Leonhard Euler chứng minh là không thể. Để làm thế, ông vứt gần hết tấm bản đồ. Bài này hỏi: vứt đi cái gì, giữ lại cái gì, và người giao thư được lợi gì? [Bảy cây cầu ở Königsberg, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg)

## Chỉ giữ chỗ nào nối với chỗ nào

Chiều dài cầu, hình dạng đảo, hướng bắc: không quan trọng cho câu đố này. Mỗi vùng đất thành một *điểm*, mỗi cầu thành một *đường nối*. Đếm số cầu ở mỗi điểm:

| Vùng đất | Đảo Kneiphof | Bờ bắc | Bờ nam | Đảo Lomse |
| --- | --- | --- | --- | --- |
| Số cầu | 5 | 3 | 3 | 3 |

## Vào thì phải ra

Khi đi ngang qua một vùng đất, ta dùng một cầu để vào và một cầu để ra: hai cầu mỗi lần. Vậy mọi vùng, trừ nơi bắt đầu và nơi kết thúc, phải có số cầu *chẵn*. Nhiều nhất hai vùng được có số lẻ.

### Bài G60-E1 · Kiểm chứng

Cộng bốn số trong bảng. Vì sao tổng phải gấp đôi số cầu? Giải thích vì sao không đi được. Thêm một cầu giữa hai bờ thì sao?

<details>
<summary>Lời giải G60-E1</summary>

5 + 3 + 3 + 3 = 14 = 2 × 7. Mỗi cầu có hai đầu nên được đếm hai lần. Đây là cách kiểm lỗi nhanh khi đọc bản đồ.

Cả bốn vùng đều lẻ, mà chỉ hai vùng được lẻ. Không cần thử hàng nghìn đường đi: phép đếm loại hết một lượt.

Thêm cầu bắc–nam: hai bờ thành 4, còn hai đảo lẻ (5 và 3). Đi được, nếu bắt đầu ở đảo này và kết thúc ở đảo kia. Muốn về đúng chỗ cũ, phải thêm một cầu nữa giữa hai đảo.

Ngày nay, sau chiến tranh và xây lại, chỉ còn năm cầu ở những chỗ ấy: hai vùng có 2, hai đảo có 3. Vì vậy bây giờ người ta *đi được*, từ đảo này sang đảo kia.

</details>

### Bài G60-E2 · Xe quét đường

Một khu phố giả định có bốn ngã: A, B, C, D. Các đường: AB 300 m, BC 400 m, CD 300 m, DA 400 m và AC 500 m. Xe quét mỗi đường một lần. Có đi được không, bắt đầu ở đâu? Nếu xe phải về lại A thì quãng đường ngắn nhất là bao nhiêu?

<details>
<summary>Lời giải G60-E2</summary>

Số đường: A 3, B 2, C 3, D 2. Hai ngã lẻ: đi được, từ A đến C hoặc ngược lại. Ví dụ A–B–C–D–A–C, dài 300 + 400 + 300 + 400 + 500 = 1.900 m.

Để về A, phải đi lại một đoạn nối C với A. Ngắn nhất là đường AC, 500 m (qua B hay D đều 700 m). Tổng 2.400 m. Xe đi lại 500 m không phải vì người lái kém, mà vì hình dạng khu phố buộc như thế.

</details>

### Bài G60-E3 · Bản đồ nào cho việc nào?

Bản đồ điểm và đường nối bỏ khoảng cách, hướng, dốc. Nêu một việc nó làm rất tốt và hai việc nó làm rất tệ. Hãy vẽ sơ đồ như thế cho nhà bạn: phòng là điểm, cửa là đường nối. Có đi qua mỗi cửa đúng một lần được không?

<details>
<summary>Lời giải G60-E3</summary>

Tốt: biết có đi hết được không, hay nếu một cầu hỏng thì vùng nào bị cắt rời. Tệ: ước tính thời gian đi; chọn đường cho xe lăn, vì sơ đồ không nói về dốc và bậc thềm.

Ví dụ: phòng khách có cửa ra sân, bếp và hai phòng ngủ (4); bếp có cửa ra phòng khách và sân (2); sân 2; mỗi phòng ngủ 1. Kiểm: 4 + 2 + 2 + 1 + 1 = 10 = 2 × 5 cửa. Hai điểm lẻ là hai phòng ngủ: đi được, từ phòng ngủ này đến phòng ngủ kia.

Đừng quên coi “bên ngoài” là một điểm. Đó là lỗi hay gặp nhất.

</details>
