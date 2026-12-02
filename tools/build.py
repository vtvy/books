"""Build the static reading edition from the assembled Markdown."""

import json
import re
from html import escape
from pathlib import Path
from shutil import copyfile

from markdown_it import MarkdownIt


ROOT = Path(__file__).resolve().parents[1]
SLUG = "bach-khoa-lap-trinh"
TITLE = "Bách khoa lập trình"
SOURCE = ROOT / "manuscripts" / SLUG
PUBLIC = ROOT / "docs"
BOOK = PUBLIC / SLUG
EDITION = "02/12/2026"
MD = MarkdownIt("commonmark", {"html": True}).enable("table")
DIAGRAMS = {
    "b06": "Activity A yêu cầu tải hồ sơ qua ViewModel. Khi xoay máy, Activity A bị hủy và Activity B quan sát ViewModel. Repository trả hồ sơ về ViewModel, rồi Activity B nhận trạng thái có dữ liệu.",
    "d07": "E1 và E2 cùng xác nhận C9. Nhật ký giữ cả hai sự kiện. Khóa C9 bảo đảm sổ chỉ ghi 100.000 đồng một lần. Đối soát dùng báo cáo phí 2.000 đồng và tiền ròng 98.000 đồng.",
}


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def layout(title, depth, body, sidebar="", book_link=None):
    root = "../" * depth
    page_title = title if depth == 0 or title == TITLE else f"{title} · {TITLE}"
    book_breadcrumb = f'<span aria-hidden="true">/</span>{link(book_link, TITLE)}' if book_link else ""
    has_sidebar = ' class="reader"' if sidebar else ''
    return f'''<!doctype html>
<html lang="vi">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="Sách tham chiếu tiếng Việt về nền tảng tính toán, kỹ nghệ phần mềm và nghiệp vụ.">
  <title>{escape(page_title)}</title>
  <link rel="stylesheet" href="{root}assets/book.css">
</head>
<body>
  <a class="skip" href="#noi-dung">Đến nội dung chính</a>
  <header class="site-header"><nav aria-label="Vị trí trong thư viện">{link(root + 'index.html', 'Thư viện')}{book_breadcrumb}</nav></header>
  <div{has_sidebar}>{sidebar}
    <main id="noi-dung" tabindex="-1">{body}</main>
  </div>
  <footer class="site-footer">{TITLE} · Bản đọc {EDITION}</footer>
</body>
</html>
'''


def render(text, routes, page):
    tokens = MD.parse(text)
    contents = []
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            label = tokens[index + 1].content
            code = re.match(r"(?:[A-F]\d{2}(?:\.\d{2}){1,2}|T\d{2})(?= — )", label)
            if code:
                anchor = code[0].lower()
                token.attrSet("id", anchor)
                contents.append((anchor, label, token.tag))
        if token.type == "inline":
            for child in token.children or []:
                href = child.attrGet("href")
                if child.type == "link_open" and href in routes:
                    child.attrSet("href", routes[href])
        if token.type == "table_open":
            token.attrSet("class", "book-table")
        if token.type == "fence" and token.info == "mermaid":
            token.type = "html_block"
            src = f"../assets/{page}.png"
            token.content = (f'<figure><img src="{src}" alt="{escape(DIAGRAMS[page], quote=True)}" loading="lazy">'
                             f'<figcaption>{link(src, "Mở sơ đồ ở kích thước đầy đủ")}</figcaption></figure>\n')
    html = MD.renderer.render(tokens, MD.options, {})
    html = html.replace('<table class="book-table">', '<div class="scrollable" tabindex="0" role="region" aria-label="Bảng dữ liệu"><table class="book-table">')
    return html.replace('</table>', '</table></div>'), contents


def chapter_nav(all_codes, index, titles):
    items = [f'<a href="index.html#muc-luc">Về mục lục</a>']
    for offset, name in [(-1, "Đọc trước"), (1, "Đọc tiếp")]:
        other = index + offset
        if 0 <= other < len(all_codes):
            code = all_codes[other]
            items.append(link(f"{code}.html", f"{name} · {titles[code]}"))
    return '<nav class="chapter-nav" aria-label="Điều hướng chương">' + ''.join(items) + '</nav>'


def page_outline(contents):
    if not contents:
        return ""
    items = ''.join(f'<li class="{tag}">{link("#" + anchor, title)}</li>' for anchor, title, tag in contents)
    return f'<aside><details open><summary>Trong trang này</summary><nav aria-label="Trong trang này"><ul>{items}</ul></nav></details></aside>'


def build():
    manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    draft = (SOURCE / f"{SLUG}.md").read_text(encoding="utf-8")
    sections = re.split(r'^<a id="([^\"]+)"></a>\n\n', draft, flags=re.M)
    front = sections[0].removeprefix(f"# {TITLE}\n\n")
    pages = dict(zip(sections[1::2], sections[2::2]))
    pages.pop("muc-luc-sach")
    chapter_codes = [chapter["id"].lower() for chapter in manifest["chapters"]]
    reading_order = chapter_codes + ["tra-cuu", "tinh-huong"]
    routes = {f"#{code}": f"{code}.html" for code in reading_order}
    routes.update({f"#phan-{part.lower()}": f"index.html#phan-{part.lower()}" for part in manifest["partOrder"]})
    routes.update({"README.md": "index.html#muc-luc"})
    titles = {code: pages[code].splitlines()[0].removeprefix("# ") for code in reading_order}

    BOOK.mkdir(parents=True, exist_ok=True)
    assets = PUBLIC / "assets"
    assets.mkdir(exist_ok=True)
    for filename in ("book.css", "b06.png", "d07.png", "noto-serif.woff2", "NOTO-SERIF-OFL.txt"):
        copyfile(ROOT / "web" / filename, assets / filename)
    copyfile(SOURCE / "manifest.json", BOOK / "manifest.json")
    (PUBLIC / ".nojekyll").touch()

    catalog = f'<section class="landing"><h1>Thư viện sách</h1><article class="book-card"><h2>{TITLE}</h2><p>Từ nền tảng tính toán đến xây dựng phần mềm và giải quyết bài toán nghiệp vụ.</p>{link(SLUG + "/index.html", "Mở sách")}</article></section>'
    (PUBLIC / "index.html").write_text(layout("Thư viện sách", 0, catalog), encoding="utf-8", newline="\n")

    intro, _ = render(front, routes, "index")
    groups = []
    for part in manifest["partOrder"]:
        anchor = f"phan-{part.lower()}"
        part_source = pages[anchor].replace("# ", "### ", 1).strip()
        part_html, _ = render(part_source, routes, "index")
        items = ''.join(f'<li>{link(routes["#" + code], titles[code])}</li>' for code in chapter_codes if code.startswith(part.lower()))
        groups.append(f'<section class="toc-group" id="{anchor}">{part_html}<ul>{items}</ul></section>')
    appendices = ''.join(f'<li>{link(routes["#" + code], titles[code])}</li>' for code in reading_order[-2:])
    section_menu = ''.join(f'<li>{link("#phan-" + part.lower(), pages["phan-" + part.lower()].splitlines()[0].removeprefix("# "))}</li>' for part in manifest["partOrder"])
    home = f'''<header class="cover">
      <p class="eyebrow">{len(chapter_codes)} chương · Hai phụ lục · {EDITION}</p>
      <h1>{TITLE}</h1>
      <p class="subtitle">Từ nền tảng tính toán đến phần mềm đi vào đời sống.</p>
      <div class="cover-links">{link('#muc-luc', 'Xem mục lục')}{link('tinh-huong.html', 'Thử tình huống')}</div>
    </header>
    <section class="intro" aria-labelledby="loi-mo-dau"><h2 id="loi-mo-dau">Lời mở đầu</h2>{intro}</section>
    <nav class="toc" aria-labelledby="muc-luc"><h2 id="muc-luc">Mục lục</h2>
      <ul class="part-menu">{section_menu}</ul>
      <div class="toc-grid">{''.join(groups)}</div>
      <section class="toc-group"><h3>Phụ lục</h3><ul>{appendices}</ul></section>
    </nav>'''
    (BOOK / "index.html").write_text(layout(TITLE, 1, home), encoding="utf-8", newline="\n")

    for index, code in enumerate(reading_order):
        text = pages[code]
        title, body = text.split("\n", 1)
        html, contents = render(body, routes, code)
        label = ("Chương " + code.upper()) if code in chapter_codes else "Phụ lục"
        heading = title.removeprefix("# ").removeprefix(f"{code.upper()} — ")
        article = f'''<article class="chapter" aria-labelledby="tieu-de">
          <header class="chapter-header"><p class="eyebrow">{label}</p><h1 id="tieu-de">{escape(heading)}</h1></header>
          {html}
          {chapter_nav(reading_order, index, titles)}
        </article>'''
        page = layout(titles[code], 1, article, page_outline(contents), book_link="index.html")
        (BOOK / f"{code}.html").write_text(page, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    build()
