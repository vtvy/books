"""Ghép bản đọc Markdown từ các chương. Chạy bằng Python 3.10 trở lên."""

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read(path):
    return (ROOT / path).read_text(encoding="utf-8").strip()


def compile_book():
    manifest = json.loads(read("manifest.json"))
    chapters = manifest["chapters"]
    contents = ["# Bách khoa lập trình", read("loi-mo-dau.md"), '<a id="muc-luc-sach"></a>\n\n## Mục lục']
    body = []
    for part in manifest["partOrder"]:
        intro = read(f"parts/{part.lower()}.md").split("\n- [", 1)[0].strip()
        heading = intro.splitlines()[0].removeprefix("# ")
        contents.append(f"**[{heading}](#phan-{part.lower()})**")
        body.append(f'<a id="phan-{part.lower()}"></a>\n\n{intro}')
        items = []
        for chapter in (c for c in chapters if c["id"].startswith(part)):
            code = chapter["id"]
            anchor = code.lower()
            items.append(f'- [{code} — {chapter["title"]}](#{anchor})')
            draft = read(chapter["manuscript"])
            outline = read(chapter["outline"])
            sources = iter(re.findall(r"^\*\*Nguồn cấp mục\.\*\* .+$", outline, re.MULTILINE))
            chapter_source = next(x for x in outline.splitlines() if x.startswith("**Nguồn cấp chương."))
            def add_sources(match, sources=sources):
                return match[0] + "\n\n" + next(sources)
            draft = re.sub(r"^## " + code + r"\.\d+ — .+$", add_sources, draft, flags=re.MULTILINE)
            if next(sources, None) is not None:
                raise ValueError(f"Thừa nguồn cấp mục trong {code}")
            # Ghi chú cho người soát (Đợt rà, link đề cương) chỉ ở lại trong manuscript/.
            draft = re.split(r"\n\*\*(?:Đợt rà kỹ thuật|Đề cương gốc):\*\*", draft)[0].strip()
            title, rest = draft.split("\n", 1)
            body.append(f'<a id="{anchor}"></a>\n\n{title}\n\n{chapter_source}\n{rest}')
            related = [f"[{ref}](#{ref.lower()})" for ref in chapter["connections"]]
            if related:
                body.append("**Đọc cùng chương này.** " + " · ".join(related))
        contents.append("\n".join(items))
    for filename, anchor in [("phu-luc-tra-cuu.md", "tra-cuu"), ("phu-luc-tinh-huong.md", "tinh-huong")]:
        appendix = read(filename)
        contents.append(f'[{appendix.splitlines()[0][2:]}](#{anchor})')
        appendix = re.sub(r"(?<![\w-])([A-F]\d{2})(?![\w.-])", lambda m: f'[{m[1]}](#{m[1].lower()})', appendix)
        body.append(f'<a id="{anchor}"></a>\n\n{appendix}')
    return "\n\n".join(contents + body) + "\n"


if __name__ == "__main__":
    (ROOT / "bach-khoa-lap-trinh.md").write_text(compile_book(), encoding="utf-8", newline="\n")
