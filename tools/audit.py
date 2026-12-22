"""Measure how complete each book is and flag text problems worth a human look.

Run from the repo root: python -X utf8 tools/audit.py
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MS = ROOT / "manuscripts"
VIET = re.compile(r"[ăâđêôơưạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", re.IGNORECASE)
DOUBLE_WORD = re.compile(r"\b(\w+) \1\b", re.IGNORECASE)
SKIP_DOUBLE = {"that", "had"}


def text_lines(text):
    """Prose lines only: no code fences, no blockquotes (poems and quotes)."""
    fence = False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
            continue
        if not fence and not line.startswith(">"):
            yield line


def chapters(slug):
    if slug == "bach-khoa-lap-trinh":
        manifest = json.loads((MS / slug / "manifest.json").read_text(encoding="utf-8"))
        return [c["id"].lower() for c in manifest["chapters"]], None
    manifest = json.loads((MS / slug / "manifest.json").read_text(encoding="utf-8"))
    return [c["id"] for c in manifest["chapters"]], manifest


def audit():
    catalog = json.loads((MS / "catalog.json").read_text(encoding="utf-8"))
    english = {b["translation_of"]: b["slug"] for b in catalog if b.get("translation_of")}
    rows, problems = [], []
    total_units = done_units = 0
    for book in catalog:
        slug = book["slug"]
        if book.get("lang") == "en":
            continue
        ids, manifest = chapters(slug)
        twin = english.get(slug)
        twin_ids = set(chapters(twin)[0]) if twin else set()
        with_answers = with_source = 0
        exercise_chapters = 0
        for cid in ids:
            path = MS / slug / f"{cid}.md"
            if not path.exists():
                continue
            text = path.read_text(encoding="utf-8")
            if manifest and any(c["id"] == cid and "answers" in c for c in manifest["chapters"]):
                exercise_chapters += 1
                with_answers += text.count("<details>") >= 3
                with_source += bool(re.search(r"\]\(https://", text))
            # Vietnamese reduplication (từ láy) such as “chiều chiều” is normal, so only spacing is checked here.
            for line in text_lines(text):
                if "  " in line.strip():
                    problems.append(f"{slug}/{cid}.md: hai dấu cách liền nhau")
        translated = len([i for i in ids if i in twin_ids])
        leftover = 0
        if twin:
            for cid in twin_ids:
                path = MS / twin / f"{cid}.md"
                text = path.read_text(encoding="utf-8")
                prose = "\n".join(text_lines(text))
                # Vietnamese words are allowed (names, glosses); a high ratio means untranslated prose.
                ratio = len(VIET.findall(prose)) / max(len(prose), 1)
                if ratio > 0.02:
                    leftover += 1
                    problems.append(f"{twin}/{cid}.md: còn nhiều chữ tiếng Việt ({ratio:.1%})")
                for line in text_lines(text):
                    for m in DOUBLE_WORD.finditer(line):
                        if m[1].lower() not in SKIP_DOUBLE and not m[1].isdigit():
                            problems.append(f"{twin}/{cid}.md: repeated word “{m[0]}”")
        units = len(ids) * 2
        done = len(ids) + translated - leftover
        total_units += units
        done_units += done
        rows.append((slug, len(ids), exercise_chapters, with_answers, with_source, translated, leftover))
    print(f"{'Sách':32} {'Chương':>6} {'Có bài':>6} {'≥3 lời giải':>11} {'Có nguồn':>8} {'Bản EN':>6} {'EN sót':>6}")
    for r in rows:
        print(f"{r[0]:32} {r[1]:>6} {r[2]:>6} {r[3]:>11} {r[4]:>8} {r[5]:>6} {r[6]:>6}")
    print(f"\nĐộ hoàn thiện (chương VI có mặt + chương EN đạt): {done_units}/{total_units} = {done_units / total_units:.1%}")
    print(f"Vấn đề cần xem: {len(problems)}")
    for p in problems:
        print(" -", p)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    audit()
