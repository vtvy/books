# E05 — Blockchain và tính toán lượng tử

## Bài toán mở đầu

Một nhóm muốn chia sẻ sổ giữa nhiều tổ chức, một nhóm khác muốn thử bài tối ưu trên máy lượng tử. Hai quyết định có căn cứ hoàn toàn khác nhau. Ta tìm bảo đảm, chi phí và giới hạn của từng loại bằng ví dụ nhỏ.

## Từ cách cũ đến cách hiện đại

Sổ do một bên duy trì có thể audit được với thiết kế phù hợp. Blockchain phối hợp các bên bằng giao thức và dữ liệu liên kết. Tính toán lượng tử là thay đổi mô hình tính, không phải bước tiếp theo của blockchain.

## E05.01 — Sổ phân tán và hợp đồng thông minh

Kiểm mô hình tin cậy và nguồn giá trị trước khi chọn cơ chế đồng thuận.

### E05.01.01 — Hash chain, consensus, finality và custody

Hash chain nối nội dung với dấu vết trước đó và giúp nhận biết chỉnh sửa trong mô hình tin cậy đã đặt. Consensus xác định thứ tự hoặc state chấp nhận theo giao thức. Finality biểu đạt xác nhận có thể đổi hay đã chốt theo điều kiện. Custody là quản lý khóa và quyền thao tác. Mất khóa, thay đổi quyền và đường khôi phục cần quyết định trước.

[NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

### E05.01.02 — Smart contract, gas, oracle và kiểm soát nâng cấp

Smart contract là chương trình chạy theo cơ chế của nền. Gas đo hoặc giới hạn tài nguyên theo hệ. Oracle đưa dữ kiện ngoài chuỗi, nên đặt quyền cập nhật, nguồn, freshness và cách xử lý khi không có dữ liệu. Với nâng cấp, đặc tả invariant, thẩm quyền, lịch và migration dữ liệu. Mô hình lớp bên ngoài mới có thể cập nhật oracle hoặc custody.

[NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

### E05.01.03 — Public, permissioned và quyền riêng tư

Public và permissioned khác điều kiện tham gia và quản trị. Sổ chia sẻ có thể làm bên tham gia thấy metadata hoặc giữ thông tin lâu hơn thiết kế API tập trung. So hệ thống với DB có audit độc lập theo mục tiêu xác minh, cách quản trị thay đổi và xóa dữ liệu. Nếu tất cả đều tin một chủ thể, chi phí phân tán cần được chứng minh bằng nhu cầu.

[NIST Blockchain Overview](https://csrc.nist.gov/pubs/ir/8202/final) · [Ethereum Documentation](https://ethereum.org/en/developers/docs/)

## E05.02 — Mô hình tính toán lượng tử

Đọc mạch qua trạng thái và xác suất, rồi tách kết quả mô phỏng khỏi khả năng phần cứng.

### E05.02.01 — Qubit, gate, measurement và quantum circuit

Qubit biểu diễn trạng thái lượng tử, gate biến đổi trạng thái, measurement tạo kết quả theo phân phối phụ thuộc cơ sở đo. Mạch hai qubit dùng H trên qubit đầu rồi CNOT có thể chuẩn bị trạng thái cho kết quả tương quan 00 hoặc 11 theo quy ước tiêu chuẩn lý tưởng. Mô phỏng nhiều lần và so số đo, lưu thứ tự bit theo simulator.

[IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en)

### E05.02.02 — Noise, error correction và giới hạn thuật toán

Noise ảnh hưởng fidelity và độ sâu mạch thực hiện được. Error correction mã hóa qubit logic bằng nhiều tài nguyên vật lý theo scheme và ngưỡng. Speedup lý thuyết thường phụ thuộc oracle, cấu trúc input và độ chính xác. Đếm qubit, độ sâu, lượt đo và chi phí chuẩn bị dữ liệu trước khi kết luận có lợi trong ứng dụng.

[IBM Quantum Learning](https://quantum.cloud.ibm.com/learning/en)

## Một phép đo bị bỏ sót trong phép thử mạch

Khởi tạo hai qubit ở trạng thái 00, áp H lên qubit thứ nhất rồi CNOT với qubit thứ hai làm đích. Trong mô hình lý tưởng, phép đo cơ sở tính toán chỉ cho 00 hoặc 11 với xác suất mỗi kết quả bằng 1/2. Nếu chỉ báo tỷ lệ 0/1 của từng qubit riêng lẻ, một bộ sinh hai bit độc lập cũng có thể cho cùng tỷ lệ biên. Cần đếm phân phối đồng thời để kiểm tương quan. Riêng phép đo này vẫn chưa phân biệt trạng thái Bell với hỗn hợp cổ điển của 00 và 11.

## Bài thực hành và tiêu chí kiểm chứng

So hai lựa chọn sổ theo trust và finality. Mô phỏng mạch hai qubit, lập histogram xác suất và lặp với một mô hình noise có giả định.

**Đợt rà kỹ thuật:** Đối chiếu giao thức blockchain và simulator cụ thể. Ghi ordering bit, số lượt đo và nguồn noise.

**Đề cương gốc:** [E05 — Blockchain và tính toán lượng tử](../outline/e05-blockchain-quantum.md).
