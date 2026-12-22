Hai xã có diện tích ruộng trung bình mỗi hộ bằng nhau. Ở xã này, hộ nào cũng gần như hộ nào; ở xã kia, vài hộ giữ một nửa số ruộng. Số trung bình không phân biệt được hai xã. Đường cong Lorenz và hệ số Gini thì có, đến một mức nào đó. Bài này vẽ đường cong, tính hệ số và chỉ ra điều mà cả hai vẫn giấu. Số liệu về xã là giả định. [Hệ số Gini, Wikipedia tiếng Anh](https://en.wikipedia.org/wiki/Gini_coefficient) · [Chỉ số Gini của Việt Nam, Ngân hàng Thế giới (tiếng Anh)](https://data.worldbank.org/indicator/SI.POV.GINI?locations=VN)

## Xếp hàng rồi cộng dồn

Xếp các hộ từ ít ruộng đến nhiều ruộng, chia thành năm nhóm đông bằng nhau, rồi cộng dồn phần ruộng. Ở xã A:

| Nhóm hộ | Phần ruộng | Cộng dồn |
| --- | --- | --- |
| 20% ít nhất | 5% | 5% |
| 20% kế tiếp | 10% | 15% |
| 20% giữa | 15% | 30% |
| 20% kế tiếp | 20% | 50% |
| 20% nhiều nhất | 50% | 100% |

Vẽ phần trăm số hộ trên trục ngang, phần ruộng cộng dồn trên trục đứng. Đó là đường cong Lorenz. Nếu mọi hộ bằng nhau, đường ấy là đường chéo. Càng võng xuống, ruộng càng tập trung.

## Từ đường cong đến một con số

Hệ số Gini bằng phần diện tích nằm giữa đường chéo và đường cong, chia cho toàn bộ diện tích dưới đường chéo. Nó đi từ 0 (bằng nhau hoàn toàn) đến 1 (một hộ giữ tất cả). Với năm nhóm bằng nhau:

Gini = 1 − (tổng của [mức cộng dồn đầu nhóm + mức cộng dồn cuối nhóm]) / 5

Xã A: (0 + 0,05) + (0,05 + 0,15) + (0,15 + 0,30) + (0,30 + 0,50) + (0,50 + 1) = 3,00. Gini = 1 − 3,00 / 5 = 0,40.

Ngân hàng Thế giới công bố hệ số cho cả nước dưới dạng số từ 0 đến 100. Năm 2022, Việt Nam là 36,1, Brazil 51,9, Thụy Điển 31,6. Những số này đo mức sống của người dân, không đo ruộng đất. Có nước khảo sát thu nhập, có nước khảo sát chi tiêu, nên khi so phải xem ghi chú.

### Bài G36-E1 · Xã B

Phần ruộng của năm nhóm ở xã B lần lượt là 10, 15, 20, 25 và 30%. Tính các mức cộng dồn và hệ số Gini. So với xã A.

<details>
<summary>Lời giải G36-E1</summary>

Cộng dồn: 10, 25, 45, 70, 100%. Tổng: 0,10 + 0,35 + 0,70 + 1,15 + 1,70 = 4,00. Gini = 1 − 4,00 / 5 = 0,20. Ruộng ở xã B chia đều hơn nhiều so với xã A. Con số này tính từ năm nhóm nên thấp hơn hệ số tính từ từng hộ một chút: nó coi mọi hộ trong một nhóm là như nhau.

</details>

### Bài G36-E2 · Cùng một con số, hai xã khác nhau

Xã P: 5, 10, 15, 30, 40%. Xã Q: 8, 8, 8, 38, 38%. Tính hai hệ số. Nên giúp nhóm nào ở mỗi xã?

<details>
<summary>Lời giải G36-E2</summary>

Xã P: cộng dồn 5, 15, 30, 60, 100. Tổng 0,05 + 0,20 + 0,45 + 0,90 + 1,60 = 3,20, Gini = 0,36. Xã Q: cộng dồn 8, 16, 24, 62, 100. Tổng 0,08 + 0,24 + 0,40 + 0,86 + 1,62 = 3,20, Gini = 0,36.

Hai hệ số bằng nhau, nhưng hai đường cong khác hình. Ở P, nhóm nghèo nhất chỉ có 5%, nên cần chú ý riêng nhóm ấy. Ở Q, 60% số hộ cùng ở mức thấp như nhau, nên một chương trình chỉ nhắm vào 20% nghèo nhất sẽ bỏ sót 40% số hộ có hoàn cảnh giống hệt. Hệ số cho biết *mức* chênh lệch, đường cong cho biết chênh lệch *nằm ở đâu*.

</details>

### Bài G36-E3 · Gini giảm là tốt?

Sau một trận lũ lớn, hệ số Gini về ruộng canh tác được của xã A giảm từ 0,40 xuống 0,30. Báo cáo viết: “Đời sống người dân đã công bằng hơn.” Nêu một cách khiến Gini giảm mà không ai khá lên. Cần thêm số liệu gì?

<details>
<summary>Lời giải G36-E3</summary>

Lũ có thể đã làm hỏng ruộng ven sông của những hộ nhiều ruộng nhất. Họ mất nhiều, hộ ít ruộng không được thêm gì, và Gini vẫn giảm. Mọi người có thể đều nghèo đi mà bằng nhau hơn.

Hệ số chỉ nói về cách chia, không nói về cái bánh to hay nhỏ. Cần thêm diện tích canh tác trung bình trước và sau lũ, thu nhập của nhóm nghèo nhất, và số hộ mất hết ruộng. Ruộng cũng không phải là toàn bộ đời sống: có hộ sống bằng nghề khác. Viết đúng: “Diện tích canh tác được chia đều hơn, chủ yếu vì các hộ nhiều ruộng bị mất đất.”

</details>
