"""Build the static reading edition from the assembled Markdown."""

import json
import re
import unicodedata
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.token import Token

import mermaid_lite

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
DIAGRAMS_EN = {
    "b06": "Activity A requests the profile through the ViewModel. When the device rotates, Activity A is destroyed and Activity B observes the ViewModel. The repository returns the profile to the ViewModel, then Activity B receives the state with data.",
    "d07": "E1 and E2 both confirm C9. The log keeps both events. The C9 key ensures the ledger records 100,000 VND only once. Reconciliation uses the fee report of 2,000 VND and the net amount of 98,000 VND.",
}
UI = {
    "vi": {
        "skip": "Đến nội dung chính", "where": "Vị trí trong thư viện", "library": "Thư viện",
        "contents": "Mục lục", "view_contents": "Xem mục lục", "find": "Tìm theo tên", "results": "kết quả",
        "back": "Về mục lục", "prev": "Đọc trước", "next": "Đọc tiếp", "chapter_nav": "Điều hướng chương",
        "on_page": "Trong trang này", "table": "Bảng dữ liệu", "suffix": "Thư viện sách tiếng Việt",
        "cover": "Bìa truyện", "other": "English", "other_label": "Read this page in English",
    },
    "en": {
        "skip": "Skip to main content", "where": "Location in the library", "library": "Library",
        "contents": "Contents", "view_contents": "View contents", "find": "Find by title", "results": "results",
        "back": "Back to contents", "prev": "Previous", "next": "Next", "chapter_nav": "Chapter navigation",
        "on_page": "On this page", "table": "Data table", "suffix": "Self-study library, English edition",
        "cover": "Cover of", "other": "Tiếng Việt", "other_label": "Đọc trang này bằng tiếng Việt",
    },
}


def save(path, content):
    """Write a file only when its bytes change; opening every page for writing is slow on Windows."""
    data = content.encode("utf-8") if isinstance(content, str) else content
    if not path.is_file() or path.read_bytes() != data:
        path.write_bytes(data)


def link(url, label):
    return f'<a href="{escape(url, quote=True)}">{escape(label)}</a>'


def layout(title, depth, body, sidebar="", book_link=None, series=TITLE, script=None, lang="vi", other=None):
    ui = UI[lang]
    root = "../" * depth
    page_title = title if depth == 0 or title == series else f"{title} · {series}"
    description = "Sách tham chiếu tiếng Việt về nền tảng tính toán, kỹ nghệ phần mềm và nghiệp vụ." if series == TITLE else f"{page_title} · {ui['suffix']}"
    footer = f"{TITLE} · Bản đọc {EDITION}" if series == TITLE else series
    book_breadcrumb = f'<span aria-hidden="true">/</span>{link(book_link, series)}' if book_link else ""
    reader_class = ' class="reader"' if sidebar else ' class="reader reader-single"' if book_link else ""
    script_tag = f'\n  <script src="{root}assets/{script}" defer></script>' if script else ""
    other_link = f'<a class="lang-switch" href="{escape(other, quote=True)}" lang="{"en" if lang == "vi" else "vi"}" aria-label="{escape(ui["other_label"], quote=True)}">{ui["other"]}</a>' if other else ""
    return f'''<!doctype html>
<html lang="{lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="description" content="{escape(description, quote=True)}">
  <title>{escape(page_title)}</title>
  <link rel="stylesheet" href="{root}assets/book.css">{script_tag}
</head>
<body>
  <a class="skip" href="#noi-dung">{ui['skip']}</a>
  <header class="site-header"><nav aria-label="{ui['where']}">{link(root + 'index.html', ui['library'])}{book_breadcrumb}</nav>{other_link}</header>
  <div{reader_class}>{sidebar}
    <main id="noi-dung" tabindex="-1">{body}</main>
  </div>
  <footer class="site-footer">{escape(footer)}</footer>
</body>
</html>
'''


def render(text, routes, page, heading_links=False, lang="vi", diagram_dir=None):
    tokens = MD.parse(text)
    diagrams = 0
    contents = []
    seen = set()
    for index, token in enumerate(tokens):
        if token.type == "heading_open":
            inline = tokens[index + 1]
            label = inline.content
            code = re.match(r"(?:[A-F]\d{2}(?:\.\d{2}){1,2}|T\d{2})(?= — )", label)
            if code or (heading_links and token.tag in {"h2", "h3"}):
                if code:
                    anchor = code[0].lower()
                else:
                    normalized = unicodedata.normalize("NFKD", label.lower().replace("đ", "d"))
                    plain = ''.join(char for char in normalized if not unicodedata.combining(char))
                    base = re.sub(r"[^a-z0-9]+", "-", plain).strip("-") or "muc"
                    anchor = f"muc-{base}"
                    sequence = 2
                    while anchor in seen:
                        anchor = f"muc-{base}-{sequence}"
                        sequence += 1
                seen.add(anchor)
                token.attrSet("id", anchor)
                reference = re.match(r"(?:Bài |Exercise )?([A-Z]\d{2}(?:\.\d{2}|-E\d+))(?= · )", label) if heading_links else None
                if reference:
                    reference_id = reference[1].lower()
                    assert reference_id not in seen, (page, reference_id)
                    seen.add(reference_id)
                    marker = Token("html_inline", "", 0)
                    marker.content = f'<span id="{reference_id}" class="heading-code" aria-hidden="true"></span>'
                    inline.children.insert(0, marker)
                    contents.append((reference_id, label, token.tag))
                else:
                    contents.append((anchor, label, token.tag))
        if token.type == "inline":
            for child in token.children or []:
                href = child.attrGet("href")
                if child.type == "link_open" and href in routes:
                    child.attrSet("href", routes[href])
        if token.type == "table_open":
            token.attrSet("class", "book-table")
        if token.type == "fence" and token.info == "mermaid" and diagram_dir is not None and page not in DIAGRAMS:
            diagrams += 1
            svg, alt = mermaid_lite.render(token.content)
            name = f"{page}-{diagrams}.svg"
            diagram_dir.mkdir(parents=True, exist_ok=True)
            save(diagram_dir / name, svg)
            token.type = "html_block"
            caption = "Sơ đồ dựng từ mã mermaid trong bản thảo" if lang == "vi" else "Diagram drawn from mermaid code in the manuscript"
            token.content = (f'<figure class="diagram"><img src="{diagram_dir.name}/{name}" alt="{escape(alt, quote=True)}" loading="lazy">'
                             f'<figcaption>{caption}</figcaption></figure>\n')
        elif token.type == "fence" and token.info == "mermaid":
            token.type = "html_block"
            src = f"../assets/{page}.png"
            token.content = (f'<figure><img src="{src}" alt="{escape((DIAGRAMS_EN if lang == "en" else DIAGRAMS)[page], quote=True)}" loading="lazy">'
                             f'<figcaption>{link(src, "Open the full-size diagram" if lang == "en" else "Mở sơ đồ ở kích thước đầy đủ")}</figcaption></figure>\n')
    html = MD.renderer.render(tokens, MD.options, {})
    html = html.replace('<table class="book-table">', f'<div class="scrollable" tabindex="0" role="region" aria-label="{UI[lang]["table"]}"><table class="book-table">')
    return html.replace('</table>', '</table></div>'), contents


def chapter_nav(all_codes, index, titles, lang="vi"):
    ui = UI[lang]
    items = [f'<a href="index.html#muc-luc">{ui["back"]}</a>']
    for offset, name in [(-1, ui["prev"]), (1, ui["next"])]:
        other = index + offset
        if 0 <= other < len(all_codes):
            code = all_codes[other]
            items.append(link(f"{code}.html", f"{name} · {titles[code]}"))
    return f'<nav class="chapter-nav" aria-label="{ui["chapter_nav"]}">' + ''.join(items) + '</nav>'


def page_outline(contents, lang="vi"):
    if not contents:
        return ""
    label = UI[lang]["on_page"]
    items = ''.join(f'<li class="{tag}">{link("#" + anchor, title)}</li>' for anchor, title, tag in contents)
    return f'<aside><details open><summary>{label}</summary><nav aria-label="{label}"><ul>{items}</ul></nav></details></aside>'


def build_programming(twin=None):
    manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    draft = (SOURCE / f"{SLUG}.md").read_text(encoding="utf-8")
    sections = re.split(r'^<a id="([^\"]+)"></a>\n\n', draft, flags=re.MULTILINE)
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
    for filename in ("book.css", "b06.png", "d07.png", "noto-serif.woff2", "NOTO-SERIF-OFL.txt", "toc-filter.js"):
        save(assets / filename, (ROOT / "web" / filename).read_bytes())
    save(BOOK / "manifest.json", (SOURCE / "manifest.json").read_bytes())
    (PUBLIC / ".nojekyll").touch()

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
    save(BOOK / "index.html", layout(TITLE, 1, home, other=f"../{twin}/index.html" if twin else None))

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
        other = f"../{twin}/{code}.html" if twin and (ROOT / "manuscripts" / twin / f"{code}.md").exists() else None
        page = layout(titles[code], 1, article, page_outline(contents), book_link="index.html", other=other)
        save(BOOK / f"{code}.html", page)


def write_page(path, html):
    path.parent.mkdir(parents=True, exist_ok=True)
    save(path, html)


def build_reading_collection(collection, counterparts):
    slug = collection["slug"]
    lang = collection.get("lang", "vi")
    ui = UI[lang]
    twin = counterparts.get(slug)
    name = collection["title"]
    source = ROOT / "manuscripts" / slug
    destination = PUBLIC / slug
    manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    chapters = manifest["chapters"]
    codes = [chapter["id"] for chapter in chapters]
    titles = {chapter["id"]: chapter["title"] for chapter in chapters}
    assert len(titles) == len(codes) and all(re.fullmatch(r"[a-z0-9-]+", code) for code in codes)
    routes = {f"{code}.md": f"{code}.html" for code in codes}
    routes["README.md"] = "index.html"

    for asset in manifest.get("assets", []):
        target = destination / asset
        target.parent.mkdir(parents=True, exist_ok=True)
        save(target, (source / asset).read_bytes())
    intro, _ = render((source / "README.md").read_text(encoding="utf-8"), routes, "index", lang=lang)
    grouped = {}
    for chapter in chapters:
        code = chapter["id"]
        grouped.setdefault(chapter["group"], []).append(f'<li>{link(code + ".html", titles[code])}</li>')
    sections = []
    for group, entries in grouped.items():
        items = "".join(entries)
        sections.append(f'<section class="toc-group"><h3>{escape(group)}</h3><ul>{items}</ul></section>')
    search = f"""<div class="toc-filter" data-results="{ui['results']}" hidden><label for="tim-ten">{ui['find']}</label>
    <input id="tim-ten" type="search" aria-controls="cac-muc">
    <span role="status"></span></div>""" if len(chapters) > 50 else ""
    home = f"""<header class="cover"><h1>{escape(name)}</h1>
    <p class="subtitle">{escape(collection['description'])}</p>
    <div class="cover-links">{link('#muc-luc', ui['view_contents'])}</div></header>
    <section class="intro">{intro}</section>
    <nav class="toc" aria-labelledby="muc-luc"><h2 id="muc-luc">{ui['contents']}</h2>
    {search}<div class="toc-grid" id="cac-muc">{''.join(sections)}</div></nav>"""
    twin_index = f"../{twin}/index.html" if twin else None
    write_page(destination / "index.html", layout(name, 1, home, series=name, script="toc-filter.js" if search else None, lang=lang, other=twin_index))
    twin_codes = set()
    if twin:
        twin_codes = {c["id"].lower() for c in json.loads((ROOT / "manuscripts" / twin / "manifest.json").read_text(encoding="utf-8"))["chapters"]}
        if twin == SLUG:
            twin_codes |= {"tra-cuu", "tinh-huong"}

    for index, chapter in enumerate(chapters):
        code = chapter["id"]
        text = (source / f"{code}.md").read_text(encoding="utf-8")
        html, contents = render(text, routes, code, heading_links=True, lang=lang, diagram_dir=destination / "so-do")
        cover = chapter.get("cover")
        art = f'<figure><img src="{escape(cover)}" alt="{ui["cover"]} {escape(titles[code])}" width="800" height="500"></figure>' if cover else ""
        article = f"""<article class="chapter"><header class="chapter-header">
        <p class="eyebrow">{escape(chapter['group'])}</p><h1>{escape(titles[code])}</h1></header>
        {art}{html}{chapter_nav(codes, index, titles, lang)}</article>"""
        other = f"../{twin}/{code.lower()}.html" if code.lower() in twin_codes else None
        write_page(destination / f"{code}.html", layout(titles[code], 1, article, page_outline(contents, lang), "index.html", name, lang=lang, other=other))


def build():
    catalog = json.loads((ROOT / "manuscripts" / "catalog.json").read_text(encoding="utf-8"))
    counterparts = {}
    for book in catalog:
        if book.get("translation_of"):
            counterparts[book["slug"]] = book["translation_of"]
            counterparts[book["translation_of"]] = book["slug"]
    build_programming(counterparts.get(SLUG))
    for collection in catalog:
        if collection["slug"] != SLUG:
            build_reading_collection(collection, counterparts)

    def cards(lang, verb):
        return "".join(
            f'<article class="book-card"{"" if lang == "vi" else f" lang={chr(34)}{lang}{chr(34)}"}><h2>{escape(book["title"])}</h2><p>{escape(book["description"])}</p>'
            f'{link(book["slug"] + "/index.html", verb + " " + book["title"])}</article>'
            for book in catalog if book.get("lang", "vi") == lang
        )
    english = cards("en", "Open")
    english_section = f'<section class="landing" lang="en" aria-labelledby="english-editions"><h2 id="english-editions">English editions</h2><div class="catalog-grid">{english}</div></section>' if english else ""
    home = f'<section class="landing"><h1>Thư viện sách</h1><p>{link("lo-trinh.html", "Lộ trình tự học")}</p><div class="catalog-grid">{cards("vi", "Mở")}</div></section>{english_section}'
    write_page(PUBLIC / "index.html", layout("Thư viện sách", 0, home, series="Thư viện sách"))
    guide = (ROOT / "manuscripts" / "LO-TRINH-BIEN-SOAN.md").read_text(encoding="utf-8")
    body, _ = render(guide, {}, "lo-trinh")
    write_page(PUBLIC / "lo-trinh.html", layout("Lộ trình tự học", 0, f'<article class="intro">{body}</article>', series="Thư viện sách"))


if __name__ == "__main__":
    build()
