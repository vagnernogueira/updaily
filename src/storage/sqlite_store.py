from __future__ import annotations

import sqlite3
from pathlib import Path


class SQLiteStore:
    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

    def ensure_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS executions (
                    run_id TEXT PRIMARY KEY,
                    started_at REAL NOT NULL,
                    finished_at REAL,
                    status TEXT NOT NULL,
                    items_processed INTEGER NOT NULL DEFAULT 0,
                    items_sent INTEGER NOT NULL DEFAULT 0,
                    trace_summary TEXT NOT NULL DEFAULT ''
                )
                """
            )
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS dedup_items (
                    item_hash TEXT PRIMARY KEY,
                    title TEXT,
                    url TEXT,
                    first_seen_at REAL NOT NULL,
                    last_run_id TEXT NOT NULL
                )
                """
            )

    def record_execution_start(self, run_id: str, started_at: float) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                INSERT INTO executions (run_id, started_at, status)
                VALUES (?, ?, ?)
                """,
                (run_id, started_at, "running"),
            )

    def record_execution_finish(
        self,
        run_id: str,
        finished_at: float,
        status: str,
        items_processed: int,
        items_sent: int,
        trace_summary: str,
    ) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                UPDATE executions
                   SET finished_at = ?,
                       status = ?,
                       items_processed = ?,
                       items_sent = ?,
                       trace_summary = ?
                 WHERE run_id = ?
                """,
                (finished_at, status, items_processed, items_sent, trace_summary, run_id),
            )

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self.db_path)
