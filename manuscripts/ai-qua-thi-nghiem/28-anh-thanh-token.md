ChatGPT, Claude và Gemini đều đọc được ảnh. Cách làm phổ biến là biến ảnh thành một dãy token để transformer xử lý như văn bản, và dạy mô hình gắn ảnh với chữ. Bài này tính số token của một ảnh theo cách của Vision Transformer, rồi tính tay hàm loss đối chiếu của CLIP, mô hình học ghép ảnh với chú thích. [Bài báo Vision Transformer](https://arxiv.org/abs/2010.11929)

## Ảnh thành các mảnh

Vision Transformer cắt ảnh thành các mảnh vuông 16 × 16 điểm ảnh, như tựa bài báo gốc “một bức ảnh đáng giá 16 × 16 từ”. Ảnh 224 × 224 có 224 / 16 = 14 mảnh mỗi chiều, tức 14 × 14 = 196 mảnh. Mỗi mảnh có 16 × 16 × 3 = 768 số, ứng với ba kênh màu. Mỗi mảnh được nhân với một ma trận để thành vectơ nhúng, cộng thêm vectơ vị trí, rồi đi vào transformer như một token.

Ảnh độ phân giải cao tốn nhiều token hơn. Ảnh 448 × 448 có 28 × 28 = 784 mảnh, gấp 4 lần. Phần attention, theo T16, tốn gấp 16 lần. Vì vậy các trợ lý thường thu nhỏ ảnh lớn, hoặc cắt ảnh thành vài ô. Một ảnh chụp màn hình dày chữ có thể tốn nhiều token hơn đoạn văn bản chứa cùng nội dung.

## Học ghép ảnh với chữ

CLIP của OpenAI học từ 400 triệu cặp ảnh và chú thích lấy từ internet. Một bộ mã hóa ảnh và một bộ mã hóa chữ biến mỗi bên thành vectơ. Trong một lô có N cặp, mô hình tính cosine giữa mọi ảnh và mọi chú thích, được một bảng N × N. Huấn luyện đẩy các ô trên đường chéo, tức cặp đúng, lên cao, và các ô khác xuống thấp. [Bài báo CLIP](https://arxiv.org/abs/2103.00020)

Với một lô ba cặp, giả sử các cosine của ảnh mèo với ba chú thích là 0,9; 0,1 và 0,2. Nhân với hệ số 5 rồi cho qua softmax theo hàng: e^4,5 ≈ 90,0, e^0,5 ≈ 1,65, e^1 ≈ 2,72. Xác suất ghép đúng là 90,0 / 94,4 ≈ 0,954, và loss của hàng là −ln 0,954 ≈ 0,047. Học xong, CLIP phân loại được ảnh mà không cần huấn luyện thêm: so ảnh với các câu “ảnh một con mèo”, “ảnh một con chó” và chọn câu gần nhất. Cách này gọi là zero-shot.

![Bảng nhiệt ba nhân ba. Ảnh mèo ghép với “một con mèo” 0,954. Ảnh chó ghép với “một con chó” 0,899. Ảnh xe ghép với “một chiếc xe” 0,766, và với “một con chó” 0,171.](hinh/t28-clip.svg)

### Bài T28-E1 · Hàng của ảnh xe

Các cosine của ảnh xe với ba chú thích là 0,2; 0,4 và 0,7. Với hệ số 5, tính xác suất ghép đúng và loss của hàng. Vì sao hàng này có loss lớn nhất?

<details>
<summary>Lời giải T28-E1</summary>

Nhân 5 được 1; 2; 3,5. e¹ ≈ 2,72, e² ≈ 7,39, e^3,5 ≈ 33,1. Xác suất đúng là 33,1 / 43,2 ≈ 0,766, loss −ln 0,766 ≈ 0,27. Khoảng cách giữa cosine đúng 0,7 và cosine nhầm lớn nhất 0,4 chỉ là 0,3, nhỏ hơn hai hàng kia. Huấn luyện sẽ đẩy mạnh nhất ở hàng này.

</details>

### Bài T28-E2 · Đếm token ảnh

Một trợ lý chia ảnh chụp màn hình 1.344 × 896 điểm ảnh thành các mảnh 14 × 14. Có bao nhiêu mảnh? Nếu mỗi mảnh là một token, ảnh này tương đương bao nhiêu trang chữ 500 token?

<details>
<summary>Lời giải T28-E2</summary>

1.344 / 14 = 96 và 896 / 14 = 64, nên có 96 × 64 = 6.144 mảnh. Tương đương khoảng 12 trang chữ. Thực tế các hệ thống thường gộp các mảnh lân cận hoặc thu nhỏ ảnh để giảm số token, nên con số cụ thể tùy mô hình.

</details>

### Bài T28-E3 · Zero-shot và chữ trong ảnh

Một người dán nhãn giấy viết chữ “iPod” lên một quả táo, chụp ảnh và cho một mô hình kiểu CLIP phân loại giữa “quả táo” và “máy nghe nhạc”. Mô hình chọn “máy nghe nhạc”. Giải thích vì sao điều này có thể xảy ra.

<details>
<summary>Lời giải T28-E3</summary>

CLIP học từ ảnh trên internet có chú thích, nơi chữ trong ảnh thường trùng với chú thích. Vì vậy chữ đọc được trong ảnh là tín hiệu rất mạnh, có thể mạnh hơn hình dạng của vật. Đây là một lỗ hổng gọi là tấn công bằng chữ in. Bài học chung: mô hình học mối tương quan trong dữ liệu, và kẻ xấu có thể lợi dụng tương quan đó, như ở T22.

</details>
