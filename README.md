# Thư viện sách

[Đọc Bách khoa lập trình](https://vtvy.github.io/books/bach-khoa-lap-trinh/)

Ấn bản ngày 02/12/2026 gồm sáu phần, 62 chương và hai phụ lục. Mỗi chương có địa chỉ riêng. Ví dụ, có thể dẫn trực tiếp tới [D05.02.03](https://vtvy.github.io/books/bach-khoa-lap-trinh/d05.html#d05.02.03).

## Biên tập và đọc thử

Sửa chương trong `manuscripts/bach-khoa-lap-trinh/manuscript/`. Manifest giữ thứ tự và mã tham chiếu. Nguồn cấp mục và chương đến từ `outline/`. Các tệp HTML trong `docs/` được tạo lại từ bản ghép Markdown.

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
