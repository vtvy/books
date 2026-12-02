"""Run the W08 server-side synchronization trace with Python 3 and SQLite."""

import hashlib
import json
import sqlite3


SCHEMA = """
CREATE TABLE note (
    owner TEXT NOT NULL,
    id TEXT NOT NULL,
    title TEXT NOT NULL,
    body TEXT NOT NULL,
    version INTEGER NOT NULL,
    PRIMARY KEY (owner, id)
);
CREATE TABLE operation (
    owner TEXT NOT NULL,
    id TEXT NOT NULL,
    fingerprint TEXT NOT NULL,
    result_version INTEGER NOT NULL,
    PRIMARY KEY (owner, id)
);
"""


class SimulatedDisconnect(Exception):
    """The application committed, and the simulator dropped the response."""


def edit(db, owner, note_id, operation_id, base, title, body, disconnect=False):
    payload = json.dumps([note_id, base, title, body], ensure_ascii=False)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()

    db.execute("BEGIN IMMEDIATE")
    with db:
        current = db.execute(
            "SELECT version FROM note WHERE owner = ? AND id = ?", (owner, note_id)
        ).fetchone()
        if current is None:
            return 404, None

        saved = db.execute(
            "SELECT fingerprint, result_version FROM operation WHERE owner = ? AND id = ?",
            (owner, operation_id),
        ).fetchone()
        if saved is not None:
            return (200, saved[1]) if saved[0] == digest else (409, None)
        if current[0] != base:
            return 412, current[0]

        version = base + 1
        db.execute(
            "UPDATE note SET title = ?, body = ?, version = ? WHERE owner = ? AND id = ?",
            (title, body, version, owner, note_id),
        )
        db.execute(
            "INSERT INTO operation VALUES (?, ?, ?, ?)",
            (owner, operation_id, digest, version),
        )

    if disconnect:
        raise SimulatedDisconnect(operation_id)
    return 200, version


def main():
    with sqlite3.connect(":memory:") as db:
        db.executescript(SCHEMA)
        db.execute("INSERT INTO note VALUES (?, ?, ?, ?, ?)", ("A", "n1", "Paper", "Buy one ream", 4))
        db.commit()

        try:
            edit(db, "A", "n1", "X1", 4, "Supplies", "Buy one ream", disconnect=True)
        except SimulatedDisconnect as error:
            print(f"{error}: committed, response dropped")
        else:
            raise AssertionError("Expected the simulated disconnect")

        steps = [
            ("Y1", 4, "Paper", "Buy two reams", (412, 5)),
            ("X1", 4, "Supplies", "Buy one ream", (200, 5)),
            ("Y2", 5, "Supplies", "Buy two reams", (200, 6)),
            ("X1", 4, "Supplies", "Buy one ream", (200, 5)),
            ("X1", 4, "Supplies", "Buy three reams", (409, None)),
        ]
        for operation, base, title, body, expected in steps:
            result = edit(db, "A", "n1", operation, base, title, body)
            print(f"{operation}: {result}")
            assert result == expected, (result, expected)

        final = db.execute("SELECT title, body, version FROM note").fetchone()
        operations = db.execute("SELECT id FROM operation ORDER BY id").fetchall()
        assert final == ("Supplies", "Buy two reams", 6), final
        assert operations == [("X1",), ("Y2",)], operations
        print("OK: note v6 and two committed operations")


if __name__ == "__main__":
    main()
