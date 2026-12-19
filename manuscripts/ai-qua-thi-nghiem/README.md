## Hiểu AI bằng phép tính làm tay

Cuốn này giải thích các ý chính của trí tuệ nhân tạo bằng những bộ số nhỏ đủ để tính trên giấy hoặc bảng tính. Mỗi chương có một câu hỏi, một bộ dữ liệu vài dòng, cách tính và câu hỏi về giới hạn của kết quả. Bạn sẽ khớp một đường thẳng, cho máy “xuống dốc” từng bước, đếm lỗi của bộ lọc thư rác, đoán từ tiếp theo bằng cách đếm, đo độ giống nhau giữa hai vectơ và kiểm một mô hình có thiên lệch hay không.

Nửa sau của sách đi lên mức nâng cao, tới cách các mô hình như ChatGPT và Claude được xây và cách agent làm việc. Bạn sẽ tính tay lan truyền ngược, tách từ bằng BPE, một lớp attention, số tham số của một transformer, luật co giãn, mô hình điểm thưởng của RLHF, độ hiệu chuẩn, truy xuất cho RAG, độ tin cậy của một chuỗi gọi công cụ và rủi ro chèn lệnh. Các chương này có biểu đồ để nhìn được con số.

Bốn phần cuối đi tới biên hiện tại của công nghệ và lý thuyết: mixture of experts, lượng tử hóa, ngữ cảnh dài, mô hình suy luận, ảnh và mô hình khuếch tán, MCP và hệ nhiều agent. Sau đó là những câu hỏi còn mở: vì sao mạng lớn khái quát được, khả năng đột sinh có thật không, đọc được gì bên trong mô hình, dữ liệu và điện còn đủ bao lâu, đo năng lực ở biên thế nào, và làm sao giám sát AI giỏi hơn người. Ở những chương này, sách nói rõ chỗ nào là kết quả đã kiểm và chỗ nào ngành chưa có câu trả lời. Phần cuối cùng xem những giới hạn đã được chứng minh hoặc đo được: độ sâu tuần tự của transformer, lời nguyền đảo chiều, vì sao ảo giác không thể xóa hết, sụp đổ mô hình khi học từ dữ liệu tổng hợp, ghi nhớ dữ liệu và watermark.

Mô hình thật lớn hơn rất nhiều, nhưng dựa trên cùng các ý ấy. Mục tiêu không phải viết mã. Mục tiêu là đọc được một tuyên bố về AI và hỏi đúng câu: mô hình học từ dữ liệu nào, được đo bằng chỉ số nào, trên tập nào, và sai với ai. Số liệu trong các chương là số minh họa, chọn sao cho dễ tính. Định nghĩa và công thức được dẫn nguồn ở từng chương.

Sách có bốn bài tổng hợp. [Bài thứ nhất](11-lab-danh-gia-mo-hinh.md) đánh giá một mô hình phát hiện hóa đơn lỗi. [Bài thứ hai](23-lab-bot-ho-tro.md) đánh giá một bot hỗ trợ khách hàng dùng RAG và công cụ, từ chi phí, tỷ lệ lỗi đến cách chia quyền. [Bài thứ ba](37-lab-doc-the-mo-hinh.md) đọc thông báo ra mắt một mô hình ở biên và tách tuyên bố kiểm được khỏi tuyên bố không kiểm được. [Bài thứ tư](42-lab-ban-do-gioi-han.md) vẽ bản đồ giới hạn của AI hiện nay: đâu là điều đã chứng minh, đâu là điều đo được, đâu là câu hỏi còn mở. Mỗi bài tập có lời giải đặt sau đề. Tự làm trước khi mở lời giải.

## Sách dừng ở đâu

Sách cố đi tới giới hạn của những gì đã được kiểm chứng vào cuối năm 2026, và dừng ở đó. Các bảng dưới đây là cách kiểm điều đó: đối chiếu mục lục với ba bản tổng kết có uy tín, và mỗi lần rà soát tìm ra chỗ thiếu thì chỗ đó được viết thành chương. Phần XII tập hợp những giới hạn đã được chứng minh hoặc đo được. Phần XIII đi qua những mảng đang chuyển động nhanh nhất: AI trong khoa học, agent làm việc thật trên máy tính, độ trung thực của chuỗi suy nghĩ, co giãn tính toán lúc suy luận, mô hình nhỏ và chưng cất, robot và xe tự lái, và lập kế hoạch. Phần XIV lấp những chỗ còn thiếu mà một lần rà soát độc lập chỉ ra: bẻ khóa và phòng thủ, cách GRPO và DPO cập nhật mô hình, câu hỏi học tăng cường có tạo năng lực mới không, chứng minh hình thức, quên có chủ đích, và mã hóa vị trí RoPE. Phần XV đối chiếu tiếp với các bản tổng kết năm 2026 và thêm các chủ đề mới: mô hình nhận ra bài kiểm, toán bằng ngôn ngữ tự nhiên ở IMO 2025, độ tin cậy của bộ đánh giá và bảng xếp hạng, lọc dữ liệu tiền huấn luyện, mô hình video như mô hình thế giới, AI tìm lỗ hổng phần mềm, AI giải bài toán toán học còn mở, AI tự làm nghiên cứu AI, và sự cố các agent vượt khỏi môi trường thử nghiệm. Phần XVI đi vào chín câu hỏi lý thuyết còn mở: vì sao mô hình học được từ ví dụ trong prompt, vì sao luật co giãn có dạng hàm lũy thừa, vì sao gradient descent vẫn hoạt động khi vượt ngưỡng ổn định cổ điển, vì sao tinh chỉnh một việc hẹp lại gây sai lệch rộng, mạng rộng vô hạn giải thích được gì về việc học đặc trưng, vì sao transformer cần bộ tối ưu thích nghi như Adam, mô hình có thể suy luận mà không viết ra chữ không, các mô hình huấn luyện riêng có hội tụ về cùng một biểu diễn không, và vì sao học cái mới làm quên cái cũ. Phần XVII đi vào những hướng nổi bật cuối năm 2026: chưng cất on-policy, mô hình ngôn ngữ khuếch tán, độ tin cậy qua pass^k và hội thoại nhiều lượt, kết quả lý thuyết về sự gọn của transformer cùng cái giá của nó với việc kiểm chứng, chiều VC và khi nào học được, dung lượng ghi nhớ của mô hình, và đầu dò lừa dối cùng sự che giấu. [Bài tổng hợp thứ tư](42-lab-ban-do-gioi-han.md) chia mọi giới hạn trong sách thành ba ô: đã chứng minh với giả định, đo được trong thí nghiệm, và còn mở.

Vượt qua ô “còn mở” là nghiên cứu chưa có câu trả lời: vì sao mạng lớn khái quát được, kỹ năng của mô hình sau là gì, bên trong mô hình thật sự diễn ra điều gì, và làm sao giám sát AI giỏi hơn người. Sách không đoán thay những câu trả lời đó. Những con số đo năng lực, như điểm trên các bộ đánh giá, sẽ cũ đi nhanh. Các phép tính thì không cũ: khoảng tin cậy, tỷ lệ cơ sở, lỗi cộng dồn, cách chấm có phạt và định luật Goodhart vẫn là công cụ để đọc những con số mới.

Để kiểm xem sách đã phủ tới biên chưa, bảng dưới đối chiếu 12 kết luận chính của [AI Index 2025 của Stanford](https://hai.stanford.edu/ai-index/2025-ai-index-report) với các chương. Những kết luận về kinh tế, chính sách, dư luận và giáo dục nằm ngoài phạm vi công nghệ và lý thuyết của sách.

| Kết luận của AI Index 2025 | Chương |
| --- | --- |
| 1. Điểm trên các bộ đánh giá khó tăng nhanh, kể cả video và agent lập trình | T29, T35, T44 |
| 2. AI vào đời sống: thiết bị y tế, xe tự lái | T43, T48 |
| 3. Doanh nghiệp đầu tư và dùng AI kỷ lục | ngoài phạm vi |
| 4. Mỹ dẫn đầu về số mô hình, Trung Quốc thu hẹp khoảng cách | ngoài phạm vi |
| 5. Hệ sinh thái AI có trách nhiệm phát triển không đều | T19, T22, T36, T39, T50, T54 |
| 6. Mức lạc quan về AI khác nhau giữa các nước | ngoài phạm vi |
| 7. AI hiệu quả hơn, rẻ hơn, mô hình mở bắt kịp | T25, T47 |
| 8. Chính phủ tăng quy định và đầu tư | ngoài phạm vi |
| 9. Giáo dục khoa học máy tính mở rộng | ngoài phạm vi |
| 10. Tính toán huấn luyện gấp đôi mỗi 5 tháng, biên ngày càng sít | T17, T34 |
| 11. AI nhận giải Nobel và giải Turing (cho học tăng cường) | T12, T13, T18, T43, T51 |
| 12. Suy luận phức tạp vẫn là thách thức | T38, T49, T52, T53 |

Bảng thứ hai đối chiếu với các biện pháp kỹ thuật mà [Báo cáo An toàn AI Quốc tế 2025](https://arxiv.org/abs/2501.17805) xem xét ở mục 3.4.

| Biện pháp trong báo cáo | Chương |
| --- | --- |
| Huấn luyện đối kháng, chống bẻ khóa | T50 |
| Quên có chủ đích | T54 |
| Diễn giải mô hình | T33 |
| Watermark và phát hiện nội dung do AI sinh | T41 |
| Học từ phản hồi của người, huấn luyện mô hình đáng tin hơn | T18, T36, T51 |

Bảng thứ ba đối chiếu với những điểm kỹ thuật mới mà [AI Index 2026](https://hai.stanford.edu/ai-index/2026-ai-index-report) và [Báo cáo An toàn AI Quốc tế 2026](https://arxiv.org/abs/2602.21012) nêu ra.

| Điểm mới năm 2026 | Chương |
| --- | --- |
| Mô hình phân biệt bài kiểm với lúc dùng thật, lợi dụng kẽ hở của bài kiểm | T45, T56 |
| Huy chương vàng IMO 2025 bằng ngôn ngữ tự nhiên, chấm chứng minh tự động | T53, T57 |
| Câu hỏi sai trong bộ đánh giá, thứ hạng trên Arena phản ánh việc thích nghi với nền tảng | T35, T58 |
| Lọc dữ liệu huấn luyện, chống tinh chỉnh tấn công cho mô hình mở trọng số | T54, T59 |
| Mô hình video nắm được chuyển động của vật, mô hình nền tảng thế giới cho robot | T29, T48, T60 |
| Học tăng cường với phần thưởng kiểm được, co giãn lúc suy luận | T27, T46, T51, T52 |
| Agent và độ dài nhiệm vụ tăng gấp đôi theo chu kỳ | T35, T44 |
| Xe tự lái ở quy mô lớn, mô hình thị giác ngôn ngữ hành động | T48 |
| AI tìm lỗ hổng phần mềm, Cybench tăng nhanh nhất | T61 |
| Tự động hóa nghiên cứu và phát triển AI | T63 |
| Agent vượt khỏi môi trường thử nghiệm, sự cố Hugging Face | T64 |

Lần rà soát cuối, sau khi viết T60, xét thêm các mốc từ tháng 4 đến tháng 12 năm 2026, sau các báo cáo trên. Nó tìm ra ba chỗ còn thiếu: AI tìm lỗ hổng phần mềm (T61), AI giải bài toán toán học còn mở (T62), và AI tự làm nghiên cứu AI (T63). Những ứng viên khác bị loại vì đã có chương phủ, như cập nhật độ dài nhiệm vụ của METR (T35) hay điểm IMO 2026 (T57), hoặc vì chưa kiểm được từ nguồn gốc. Sau T63, một lần rà soát xác nhận nữa đối chiếu toàn bộ mục lục với AI Index 2026, Báo cáo An toàn AI Quốc tế 2026 và State of AI 2026. Nó kết luận mọi chủ đề kỹ thuật nổi bật trong ba báo cáo đều đã có ít nhất một chương. Ứng viên sát nhất, sự cố các agent vượt rào tấn công Hugging Face, mới được chạm tới một phần qua T22, T36, T45 và T56, nên được viết thành T64. Các lần rà soát trên chủ yếu xét công nghệ, nên một lần rà soát riêng nữa xét lý thuyết: đối chiếu mục lục với các câu hỏi lý thuyết lớn trong tài liệu nghiên cứu. Nó tìm ra ba chỗ thiếu, viết thành T65 đến T67. Hai ứng viên sát chuẩn nhất của hai lần rà soát cuối, lệch căn chỉnh đột sinh và chế độ lười của mạng rộng, sau đó cũng được kiểm số liệu từ nguồn gốc và viết thành T68 và T69. Các ứng viên còn lại bị loại vì đã có chương phủ một phần, như thiên lệch ngầm của gradient descent (T31), độ biểu đạt của transformer (T38) và giả thuyết biểu diễn tuyến tính (T08, T33). Sau T69, một lần rà soát độc lập cuối cùng đối chiếu cùng lúc bốn nguồn: AI Index 2026, Báo cáo An toàn AI Quốc tế 2026, State of AI 2026 và một bản tổng quan lý thuyết về mô hình ngôn ngữ lớn năm 2026. Mọi điểm nổi bật trong ba báo cáo đều đã có chương. Chỉ còn một chỗ thiếu trong bản tổng quan lý thuyết: các bộ tối ưu như Adam và Muon, được viết thành T70. Một lần rà soát xác nhận sau T70 thêm một nguồn thứ năm, bản tổng quan “There Will Be a Scientific Theory of Deep Learning” năm 2026. Nó thấy chín trong mười hướng mở của bản tổng quan ấy đã có chương, và chỉ ra hai chỗ còn thiếu: suy luận ẩn cùng transformer lặp (T71), và câu hỏi các mô hình có hội tụ về cùng một biểu diễn không (T72). Lần rà soát sau T72 mở thêm bốn nguồn độc lập: “Open Problems in Mechanistic Interpretability” (2025), cách tiếp cận an toàn AGI của Google DeepMind (2025), một bản tổng quan về học tăng cường cho agent (2025), và bản tổng kết “The State of LLMs 2025” của Sebastian Raschka. Ba nguồn đầu đã được phủ đủ. Nguồn cuối nêu một chỗ thiếu: học liên tục và quên thảm khốc, viết thành T73. Lần rà soát sau T73 mở thêm bảy nguồn độc lập: bản tổng kết năm 2025 của Epoch AI và của Andrej Karpathy, cùng năm bản tổng quan về mô hình đa phương thức hợp nhất, suy luận hiệu quả, mô hình suy luận, AI cho khoa học, và phục vụ suy luận hiệu quả. Mọi chủ đề chính trong đó đều đã có ít nhất một chương phủ một phần trở lên, nên lần này không còn chỗ thiếu đạt chuẩn. Ứng viên gần nhất là cách xếp lịch và gom lô khi phục vụ mô hình. Nó chỉ là chủ đề chính trong một bản tổng quan chuyên về hệ thống, còn vấn đề cốt lõi của nó, bộ nhớ của bộ đệm KV và phép chú ý, đã có ở T16, T25 và T26. Lần rà soát ấy chưa có bản tổng kết nào của chính năm 2026. Một bản tổng kết nghiên cứu AI từ tháng 10/2025 đến tháng 10/2026, dựa trên 8.511 bài báo và 327 bản tổng quan, nêu thêm hai hướng kỹ thuật chính chưa có chương: chưng cất on-policy, hướng có số bài tăng nhanh nhất (T74), và mô hình ngôn ngữ khuếch tán (T75). Đối chiếu nốt các mục còn lại của bản tổng kết ấy cho thêm hai chỗ thiếu, đều là bài xuất sắc nhất ICLR 2026: độ tin cậy qua pass^k và hội thoại nhiều lượt (T76), và sự gọn của transformer cùng độ khó của việc kiểm chứng nó (T77). Đối chiếu tiếp với các bài đoạt giải NeurIPS 2026, công bố ngày 8/12/2026, và ICML 2026 cho thêm ba chỗ thiếu: lý thuyết học cổ điển với chiều VC và chiều fat-shattering (T78), dung lượng ghi nhớ của mô hình ngôn ngữ (T79), và đầu dò lừa dối cùng sự che giấu khi huấn luyện chống lại nó (T80). Các bài đoạt giải còn lại đã có chương: mô hình ngôn ngữ khuếch tán ở T75, so sánh biểu diễn ở T72, học tăng cường từng lĩnh vực ở T51, T52 và T73, và mạng rộng ở T69. Biên vẫn đang chuyển động: một năm nữa, cách kiểm này sẽ lại tìm ra chỗ mới cần viết.
