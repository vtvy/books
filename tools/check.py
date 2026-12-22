"""Check the published pages, local links, chapter codes and answer disclosures."""

import json
import re
import sys
from concurrent.futures import ProcessPoolExecutor
from functools import cache
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

from build import BOOK, PUBLIC, ROOT, SLUG, SOURCE


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.h1s = 0
        self.images = 0
        self.closed_answers = 0
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        anchor = attrs.get("id")
        if anchor:
            assert anchor not in self.ids, anchor
            self.ids.add(anchor)
        if tag == "h1":
            self.h1s += 1
        if tag == "img":
            assert attrs.get("alt"), attrs
            self.images += 1
        if tag == "details" and "open" not in attrs:
            self.closed_answers += 1
        for key in ("href", "src"):
            if key in attrs:
                self.urls.append(attrs[key])


def read_pages():
    """Parse every published page; several processes keep this quick on Windows."""
    paths = [path.resolve() for path in PUBLIC.rglob("*.html")]
    with ProcessPoolExecutor(6) as pool:
        return dict(zip(paths, pool.map(Page, paths, chunksize=40)))


@cache
def local_target(directory, link):
    """Resolve a link once per directory; return None if it leaves docs/ or has no file."""
    target = (directory / unquote(link)).resolve()
    return target if target.is_relative_to(PUBLIC.resolve()) and target.is_file() else None


def check():
    manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    pages = read_pages()
    actual = {path.stem for path in pages if path.parent == BOOK.resolve()}
    expected = {chapter["id"].lower() for chapter in manifest["chapters"]}
    assert actual == expected | {"index", "tra-cuu", "tinh-huong"}
    landing = pages[(BOOK / "index.html").resolve()]
    assert {code + ".html" for code in expected} <= set(landing.urls)
    catalog = json.loads((ROOT / "manuscripts" / "catalog.json").read_text(encoding="utf-8"))
    assert set(pages[(PUBLIC / "index.html").resolve()].urls) >= {
        f'{entry["slug"]}/index.html' for entry in catalog
    }
    for entry in catalog:
        slug = entry["slug"]
        if slug == SLUG:
            continue
        collection = json.loads((ROOT / "manuscripts" / slug / "manifest.json").read_text(encoding="utf-8"))
        directory = (PUBLIC / slug).resolve()
        chapters = {chapter["id"] + ".html" for chapter in collection["chapters"]}
        assert chapters <= set(pages[directory / "index.html"].urls), slug
        assert {path.name for path in pages if path.parent == directory} == chapters | {"index.html"}, slug
        for chapter in collection["chapters"]:
            if "answers" in chapter:
                page = pages[directory / (chapter["id"] + ".html")]
                assert page.closed_answers == chapter["answers"] > 0, (slug, chapter["id"])
                exercise_links = [a for a in page.ids if re.fullmatch(r"[a-z]\d{2}-e\d+", a)]
                assert len(exercise_links) == chapter["answers"], (slug, chapter["id"])

    for path, page in pages.items():
        assert page.h1s == 1, path
        assert "noi-dung" in page.ids, path
        for url in page.urls:
            parts = urlsplit(url)
            if parts.scheme == "https":
                continue
            assert not (parts.scheme or parts.netloc or parts.path.startswith("/")), (path, url)
            target = local_target(path.parent, parts.path) if parts.path else path
            assert target, (path, url)
            if parts.fragment:
                assert unquote(parts.fragment) in pages[target].ids, (path, url)

    for chapter in manifest["chapters"]:
        code = chapter["id"].lower()
        page = pages[(BOOK / f"{code}.html").resolve()]
        for count, key in [(1, "sections"), (2, "topics")]:
            pattern = code + r"\.\d{2}" * count
            assert sum(bool(re.fullmatch(pattern, anchor)) for anchor in page.ids) == chapter[key], (code, key)
        assert all(ref.lower() + ".html" in page.urls for ref in chapter["connections"]), code

    appendix = pages[(BOOK / "tinh-huong.html").resolve()]
    assert appendix.closed_answers == 5 and {f"t{i:02}" for i in range(1, 6)} <= appendix.ids
    assert sum(page.images for path, page in pages.items() if path.parent == BOOK.resolve()) == 2
    print(f"OK: {len(pages)} trang HTML, {len(expected)} chương, liên kết nội bộ, hai hình và năm lời giải")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    check()
