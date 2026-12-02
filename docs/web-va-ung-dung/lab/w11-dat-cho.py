"""Reproduce the booking cases in W11 with real SQLite transactions."""

from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory
from threading import Barrier


SCHEMA = """
CREATE TABLE slot (
    slot_id TEXT PRIMARY KEY,
    remaining INTEGER NOT NULL CHECK (remaining >= 0)
);
CREATE TABLE booking (
    booking_id INTEGER PRIMARY KEY,
    account TEXT NOT NULL,
    slot_id TEXT NOT NULL REFERENCES slot
);
CREATE TABLE operation (
    account TEXT NOT NULL,
    request_id TEXT NOT NULL,
    slot_id TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('BOOKED', 'FULL')),
    booking_id INTEGER REFERENCES booking,
    PRIMARY KEY (account, request_id),
    CHECK ((status = 'BOOKED') = (booking_id IS NOT NULL))
);
INSERT INTO slot VALUES ('S1', 1), ('S2', 1);
"""


class SimulatedFailure(Exception):
    """The lab interrupted the transaction before it committed."""


def reserve(path, *, account, request_id, slot_id="S1", start=None, fail_before_insert=False):
    with closing(sqlite3.connect(path, timeout=5)) as db:
        db.execute("PRAGMA foreign_keys = ON")
        if start is not None:
            start.wait(timeout=5)
        db.execute("BEGIN IMMEDIATE")
        with db:
            prior = db.execute(
                "SELECT slot_id, status, booking_id FROM operation WHERE account = ? AND request_id = ?",
                (account, request_id),
            ).fetchone()
            if prior:
                return (prior[1], prior[2]) if prior[0] == slot_id else ("CONFLICT", None)

            if not db.execute("SELECT 1 FROM slot WHERE slot_id = ?", (slot_id,)).fetchone():
                return "NOT_FOUND", None

            changed = db.execute(
                "UPDATE slot SET remaining = remaining - 1 WHERE slot_id = ? AND remaining > 0",
                (slot_id,),
            ).rowcount
            status, booking_id = "FULL", None
            if changed:
                if fail_before_insert:
                    raise SimulatedFailure(request_id)
                booking_id = db.execute(
                    "INSERT INTO booking (account, slot_id) VALUES (?, ?)", (account, slot_id)
                ).lastrowid
                status = "BOOKED"
            db.execute(
                "INSERT INTO operation VALUES (?, ?, ?, ?, ?)",
                (account, request_id, slot_id, status, booking_id),
            )
            return status, booking_id


def create_database(path):
    with closing(sqlite3.connect(path)) as db:
        db.executescript(SCHEMA)


def read_state(path):
    with closing(sqlite3.connect(path)) as db:
        remaining = db.execute("SELECT remaining FROM slot WHERE slot_id = 'S1'").fetchone()[0]
        bookings = db.execute("SELECT count(*) FROM booking WHERE slot_id = 'S1'").fetchone()[0]
        operations = db.execute("SELECT count(*) FROM operation WHERE slot_id = 'S1'").fetchone()[0]
        return remaining, bookings, operations


def main():
    with TemporaryDirectory() as directory:
        path = Path(directory) / "before-commit.db"
        create_database(path)
        try:
            reserve(path, account="An", request_id="P1", fail_before_insert=True)
        except SimulatedFailure:
            assert read_state(path) == (1, 0, 0)
        else:
            raise AssertionError("Expected a failure before commit")
        assert reserve(path, account="An", request_id="P1") == ("BOOKED", 1)
        print("E3 rollback: one retry can still reserve the last seat")

        path = Path(directory) / "two-users.db"
        create_database(path)
        start = Barrier(2)
        with ThreadPoolExecutor(max_workers=2) as pool:
            attempts = {"An": "P1", "Binh": "P2"}
            futures = {
                account: pool.submit(reserve, path, account=account, request_id=request_id, start=start)
                for account, request_id in attempts.items()
            }
            results = {account: future.result() for account, future in futures.items()}
        assert sorted(results.values()) == [("BOOKED", 1), ("FULL", None)]
        assert read_state(path) == (0, 1, 2)
        print("E1 race:", results)

        winner = next(account for account, result in results.items() if result[0] == "BOOKED")
        request_id = attempts[winner]
        assert reserve(path, account=winner, request_id=request_id) == ("BOOKED", 1)
        assert reserve(path, account=winner, request_id=request_id, slot_id="S2") == ("CONFLICT", None)
        assert read_state(path) == (0, 1, 2)
        print("E2 replay: returns the committed result, then rejects a changed slot")


if __name__ == "__main__":
    main()
