# Thư viện sách

[Mở thư viện trên GitHub Pages](https://www.20012019.xyz/books/)

- [Bách khoa lập trình](https://www.20012019.xyz/books/bach-khoa-lap-trinh/)
- [Xưởng media với AI agents và MCP](https://www.20012019.xyz/books/xuong-media-ai/)
- [Tủ Truyện Quê Em](https://www.20012019.xyz/books/tu-truyen-que-em/)
- [Lộ trình tự học và sáu cuốn theo môn](https://www.20012019.xyz/books/lo-trinh.html)
- [Lịch sử qua nguồn và số liệu](https://www.20012019.xyz/books/lich-su-qua-nguon/)
- [Khoa học qua thí nghiệm và số đo](https://www.20012019.xyz/books/khoa-hoc-qua-thi-nghiem/)
- [Đọc văn học qua văn bản](https://www.20012019.xyz/books/doc-van-hoc/)
- [Địa lí qua bản đồ và số liệu](https://www.20012019.xyz/books/dia-li-qua-ban-do/)
- [AI qua thí nghiệm và phép tính](https://www.20012019.xyz/books/ai-qua-thi-nghiem/)
- English editions of the subject and foundation books, linked from the library home page. Each chapter page links to its Vietnamese original.

Bách khoa lập trình bản ngày 02/12/2026 gồm sáu phần, 62 chương và hai phụ lục. Mỗi chương có địa chỉ riêng. Ví dụ, có thể dẫn trực tiếp tới [D05.02.03](https://vtvy.github.io/books/bach-khoa-lap-trinh/d05.html#d05.02.03).

## Biên tập và đọc thử

[Bản thảo lộ trình tự học](manuscripts/LO-TRINH-BIEN-SOAN.md)

Sửa chương trong `manuscripts/bach-khoa-lap-trinh/manuscript/`. Manifest giữ thứ tự và mã tham chiếu. Nguồn cấp mục và chương đến từ `outline/`. Các tệp HTML trong `docs/` được tạo lại từ bản ghép Markdown.

Các bộ còn lại lấy thứ tự từ `manuscripts/<tên-bộ>/manifest.json`. Bản tiếng Anh là bộ riêng có `"lang": "en"` và `"translation_of"` trong `catalog.json`, giữ nguyên mã chương của bản tiếng Việt để hai trang trỏ được sang nhau. Tạo tệp `<id>.md` cho chương, thêm mã, tên chương và nhóm vào manifest rồi chạy build. Muốn thêm một bộ, tạo thêm `README.md` làm lời mở đầu và đăng ký bộ trong `manuscripts/catalog.json`. Chỉ liệt kê tài sản dành cho bản đọc công khai trong trường `assets`.

Bách khoa lập trình chuyển từ `hr-core/docs/book`. Sổ tay AI media và bản chữ có bìa của Tủ Truyện Quê Em lấy từ workspace `videos`. Các bản dựng nghe nhìn có quy trình phát hành riêng trong dự án nguồn.

Chạy từ gốc repo với Python 3.10 trở lên. Trên macOS, thay `python` bằng `python3` nếu cần.

```sh
python -m pip install -r requirements.txt
python manuscripts/bach-khoa-lap-trinh/ghep-sach.py
python manuscripts/bach-khoa-lap-trinh/kiem-tra.py
python tools/build.py
python -X utf8 tools/check.py
python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

Mở [thư viện trên máy](http://127.0.0.1:8000/). Hai hình trong `web/` là PNG xuất từ khối Mermaid trong B06 và D07 bằng Mermaid CLI 12.2.0 (`-b white -s 2`). Khi sửa sơ đồ, xuất lại hình từ khối tương ứng và cập nhật mô tả ảnh trong `tools/build.py`.

Font Noto Serif được đóng gói tại chỗ dưới dạng WOFF2 có bộ ký tự Latin và tiếng Việt, theo giấy phép SIL OFL 1.1 kèm trong `web/`. [Nguồn font và giấy phép](https://github.com/google/fonts/tree/8b0a1d0f5983c89bc2b93f1b5fb55f9e252744b5/ofl/notoserif)

## GitHub Pages

Pages lấy HTML tĩnh từ `main` → `/docs`. Commit cả bản thảo đã sửa và HTML đã tạo lại. Tệp `docs/.nojekyll` cho Pages phục vụ trực tiếp các tệp tĩnh. Đường dẫn nội bộ tương đối để thư viện chạy dưới `/books/` và trên máy. [Cấu hình nguồn xuất bản GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)
