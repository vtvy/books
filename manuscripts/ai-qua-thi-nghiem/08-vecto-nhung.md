Để máy so được nghĩa của hai từ hay hai câu, người ta biểu diễn mỗi thứ bằng một dãy số, gọi là vectơ nhúng. Hai nghĩa gần nhau thì hai vectơ chỉ về gần cùng một hướng. Độ tương đồng cosine đo điều đó. Bài này dùng vectơ ba chiều tự đặt để tính bằng tay, rồi nêu khác biệt với vectơ thật. [Độ tương đồng cosine, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Cosine_similarity)

## Độ tương đồng cosine

Với hai vectơ a và b, cos(a, b) = (a · b) / (|a| × |b|), trong đó a · b là tổng các tích từng thành phần và |a| là độ dài vectơ. Kết quả nằm từ −1 đến 1. Bằng 1 nghĩa là cùng hướng, bằng 0 nghĩa là vuông góc.

Giả sử ba từ có vectơ: mèo = (0,8; 0,6; 0,1), chó = (0,7; 0,7; 0,2), ô tô = (0,1; 0,2; 0,9). Tích mèo · chó = 0,56 + 0,42 + 0,02 = 1,00. Độ dài |mèo| = √(0,64 + 0,36 + 0,01) ≈ 1,005, |chó| = √(0,49 + 0,49 + 0,04) ≈ 1,010. Vậy cos(mèo, chó) ≈ 1,00 / (1,005 × 1,010) ≈ 0,985. Tính tương tự, cos(mèo, ô tô) ≈ 0,311. Mèo gần chó hơn nhiều so với ô tô.

## Phép cộng trừ nghĩa và giới hạn

Trong ví dụ quen thuộc, vectơ “vua” trừ “đàn ông” cộng “phụ nữ” ra gần “hoàng hậu”. Thử với vectơ ba chiều tự đặt: vua = (0,9; 0,9; 0,1), đàn ông = (0,1; 0,9; 0,1), phụ nữ = (0,1; 0,1; 0,9), hoàng hậu = (0,9; 0,1; 0,9). Phép tính vua − đàn ông + phụ nữ = (0,9; 0,1; 0,9), trùng hoàng hậu. Ví dụ này khớp hoàn hảo vì các con số được đặt cho khớp.

Vectơ thật có hàng trăm đến hàng nghìn chiều, được học từ cách các từ xuất hiện cạnh nhau trong văn bản. Không chiều nào có sẵn một nghĩa dễ đặt tên như “hoàng gia” hay “giống cái”. Vì học từ văn bản thật, vectơ cũng học cả định kiến trong văn bản. Ví dụ, một nghề có thể nằm gần “nam” hơn “nữ” chỉ vì báo chí hay viết như vậy. Tìm kiếm theo nghĩa, gợi ý tài liệu và trợ lý trả lời từ tài liệu đều dựa trên phép so cosine này.

### Bài T08-E1 · Chó và ô tô

Tính cos(chó, ô tô) với các vectơ trên.

<details>
<summary>Lời giải T08-E1</summary>

Tích chó · ô tô = 0,07 + 0,14 + 0,18 = 0,39. |ô tô| = √(0,01 + 0,04 + 0,81) ≈ 0,927. cos ≈ 0,39 / (1,010 × 0,927) ≈ 0,416. Chó gần ô tô hơn mèo một chút, vì thành phần thứ ba của chó lớn hơn.

</details>

### Bài T08-E2 · Vua gần ai hơn

Với các vectơ tự đặt, tính cos(vua, hoàng hậu) và cos(vua, đàn ông). Kết quả có lạ không?

<details>
<summary>Lời giải T08-E2</summary>

vua · hoàng hậu = 0,81 + 0,09 + 0,09 = 0,99. |vua| = |hoàng hậu| = √1,63 ≈ 1,277, nên cos ≈ 0,99 / 1,63 ≈ 0,607. vua · đàn ông = 0,09 + 0,81 + 0,01 = 0,91. |đàn ông| = √0,83 ≈ 0,911, nên cos ≈ 0,91 / (1,277 × 0,911) ≈ 0,782. Theo các vectơ này, vua gần đàn ông hơn hoàng hậu. “Gần nghĩa” phụ thuộc vào chiều nào được tính, và một số cosine không nói nó đo khía cạnh nào.

</details>

### Bài T08-E3 · Độ dài không quan trọng

Nhân vectơ mèo với 2 thành (1,6; 1,2; 0,2). cos với chó thay đổi thế nào? Vì sao điều này có ích?

<details>
<summary>Lời giải T08-E3</summary>

Tích và độ dài của mèo cùng nhân 2, nên cos giữ nguyên ≈ 0,985. Cosine chỉ đo hướng, không đo độ dài. Nhờ vậy, một đoạn văn dài và một đoạn ngắn cùng chủ đề vẫn được coi là gần nhau, dù vectơ của chúng có thể dài ngắn khác nhau.

</details>
