# SPDX-FileCopyrightText: Copyright the FleetPilot contributors
# SPDX-License-Identifier: GPL-3.0-or-later
"""Tests for db_util.ClosingConnection: commit/rollback, then close."""
import sqlite3

import pytest

import db_util


def _connect(tmp_path):
    return sqlite3.connect(tmp_path / "test.db", factory=db_util.ClosingConnection)


@pytest.fixture
def db_path(tmp_path):
    with _connect(tmp_path) as conn:
        conn.execute("CREATE TABLE items (name TEXT)")
    return tmp_path


def test_with_block_commits_and_closes(db_path):
    with _connect(db_path) as conn:
        conn.execute("INSERT INTO items VALUES ('committed')")

    with pytest.raises(sqlite3.ProgrammingError):
        conn.execute("SELECT 1")
    with _connect(db_path) as check:
        rows = check.execute("SELECT name FROM items").fetchall()
    assert rows == [("committed",)]


def test_with_block_rolls_back_and_closes(db_path):
    with pytest.raises(RuntimeError, match="boom"):
        with _connect(db_path) as conn:
            conn.execute("INSERT INTO items VALUES ('rolled back')")
            raise RuntimeError("boom")

    with pytest.raises(sqlite3.ProgrammingError):
        conn.execute("SELECT 1")
    with _connect(db_path) as check:
        rows = check.execute("SELECT name FROM items").fetchall()
    assert rows == []
