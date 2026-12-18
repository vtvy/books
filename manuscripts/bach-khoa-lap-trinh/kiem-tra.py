"""Kiểm tra bản ghép và chạy năm bộ dữ liệu tổng hợp bằng thư viện chuẩn."""

import json
import re
import runpy
import sqlite3
from bisect import bisect_left
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def check_book():
    book = (ROOT / "bach-khoa-lap-trinh.md").read_text(encoding="utf8")
    assert book == runpy.run_path(str(ROOT / "ghep-sach.py"))["compile_book"]()
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf8"))
    anchors = re.findall(r'<a id="([^"]+)"></a>', book)
    assert len(anchors) == len(set(anchors))
    for href in re.findall(r"\]\((?!https?://)([^)]+)\)", book):
        assert href[1:] in anchors if href.startswith("#") else (ROOT / href).is_file(), href
    for c in manifest["chapters"]:
        source = (ROOT / c["manuscript"]).read_text(encoding="utf8")
        outline = (ROOT / c["outline"]).read_text(encoding="utf8")
        code = c["id"]
        for level, key in [(2, "sections"), (3, "topics")]:
            pattern = code + (r"\.\d{2}" * (level - 1)) + r"(?![.\d])"
            ids = re.findall("^" + "#" * level + " (" + pattern + ")", source, re.MULTILINE)
            expected = re.findall(r"^(?:## |‐ |\- \*\*)(" + pattern + ")", outline, re.MULTILINE)
            assert len(ids) == c[key] and ids == expected, (code, key, ids, expected)
        for block in re.split(r"^### ", source, flags=re.MULTILINE)[1:]:
            text = re.split(r"^## ", block, maxsplit=1, flags=re.MULTILINE)[0]
            assert 1 <= text.count("](http") <= 2, block[:40]
    assert book.count("```") % 2 == 0


def run_cases(db):
    # T01. Vé giao và khoản thu có vòng đời riêng.
    db.execute("create table event (provider text, account text, ref text, primary key(provider, account, ref))")
    db.execute("""create table capture (provider text, account text, ref text, gross int, fee int,
               primary key(provider, account, ref))""")
    for account, event, capture in [("shop", "E1", "C9"), ("shop", "E1", "C9"), ("shop", "E2", "C9")]:
        db.execute("insert into event values ('PSP', ?, ?) on conflict do nothing", (account, event))
        db.execute("insert into capture values ('PSP', ?, ?, 100000, 2000) on conflict do nothing", (account, capture))
    assert db.execute("select count(*) from event").fetchone() == (2,)
    assert db.execute("select count(*), sum(gross - fee) from capture").fetchone() == (1, 98000)
    db.execute("insert into capture values ('PSP', 'other-shop', 'C9', 100000, 2000) on conflict do nothing")
    assert db.execute("select count(*) from capture").fetchone() == (2,)
    demand, delivered = 3, sum([2, 0])
    assert demand - delivered == 1
    # T02. Giữ kết quả kỳ khóa và tính khoản điều chỉnh vào kỳ sau.
    begin, end = map(datetime.fromisoformat, ["2026-11-30T22:00+07:00", "2026-12-01T05:00+07:00"])
    hours = (end - begin).total_seconds() / 3600
    locked = int(hours * 80000)
    db.execute("create table adjustment (ref text primary key, delta int)")
    for _ in range(2):
        db.execute("insert or ignore into adjustment values ('ADJ-01', 40000)")
    assert locked == 560000 and locked + db.execute("select sum(delta) from adjustment").fetchone()[0] == 600000
    # T03. Timeout và retry tham chiếu cùng khoản giải ngân.
    db.execute("create table payout (ref text primary key, principal int)")
    for _ in range(2):
        db.execute("insert or ignore into payout values ('TX-01', 60000000)")
    assert db.execute("select count(*), sum(principal) from payout").fetchone() == (1, 60000000)
    # T04. Mẫu của cảm biến cũ đến sau khi cảm biến thay thế đã gửi dữ liệu.
    records = [("LOT-01", "B", "new", 11, 12), ("LOT-01", "A", "old", 9, 13)]
    assert [r[1:3] for r in sorted(records, key=lambda r: r[3])] == [("A", "old"), ("B", "new")]
    assert [(r[1], r[4] - r[3]) for r in records] == [("B", 1), ("A", 4)]
    # T05. Chỉ nguồn hiện hành đúng quyền được đưa vào ngữ cảnh trả lời.
    docs = [("v1", False, "public", {"standard": 14}),
            ("v2", True, "public", {"standard": 30, "custom": 7}),
            ("internal", True, "admin", {"standard": 90})]
    eligible = {key: days for key, active, role, days in docs if active and role == "public"}
    assert list(eligible) == ["v2"]
    assert eligible["v2"] == {"standard": 30, "custom": 7}


def check_examples():
    assert bisect_left([1, 4, 4, 9], 4) == 1
    assert bisect_left([1, 4, 4, 9], 10) == 4
    assert bisect_left([], 4) == 0
    assert int.from_bytes(bytes.fromhex("01 00"), "big") == 256
    assert int.from_bytes(bytes.fromhex("01 00"), "little") == 1
    assert min(4*x + 6*y for x in range(4) for y in range(3) if 3*x + 5*y >= 8) == 10
    assert 600 // (1000 - 800) == 3
    assert len({"A", "B", "C"} & {"B", "D", "A"}) == 2
    assert (10 + 9) / 10000 == 0.0019
    assert (200 / 20000) / 0.001 == 10
    assert (8 / 20, 8 / 10) == (0.4, 0.8)
    for physical, quarantine, reserved in [(100, 20, 15), (90, 20, 5), (92, 22, 5)]:
        assert physical - quarantine - reserved == 65
    assert (21 - 10 * 2, 21 - 10 * 1.8) == (1, 3)
    assert divmod(64 * 1024 // 32, 60) == (34, 8)
    assert 12 * 4 / (4 - 2) == 24
    times = [10] * 99 + [2010]
    assert sum(times) / len(times) == 30 and sorted(times)[98] == 10
    assert (800 + 60 * 200) / 1000 == 12.8


if __name__ == "__main__":
    check_book()
    check_examples()
    with sqlite3.connect(":memory:") as database:
        run_cases(database)
    print("OK: ban ghep, muc luc, ma, nguon tieu muc va T01-T05")
