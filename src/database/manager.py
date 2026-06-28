"""SQLite database manager for Viyan Scraper Enterprise."""

from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from src.logger import get_logger

logger = get_logger()


class DatabaseManager:
    """Manages SQLite connection lifecycle and schema initialization."""

    SCHEMA_VERSION = 1

    def __init__(self, database_path: str | Path) -> None:
        """Initialize the database manager.

        Args:
            database_path: Filesystem path to the SQLite database file.
        """
        self._database_path = Path(database_path)
        self._connection: sqlite3.Connection | None = None

    @property
    def path(self) -> Path:
        """Return the database file path."""
        return self._database_path

    @property
    def connection(self) -> sqlite3.Connection:
        """Return an active database connection, opening one if needed."""
        if self._connection is None:
            self._connection = self._connect()
        return self._connection

    def initialize(self) -> None:
        """Create the database file and apply schema migrations."""
        self._database_path.parent.mkdir(parents=True, exist_ok=True)
        conn = self.connection
        self._create_schema(conn)
        logger.info("Database initialized at {}", self._database_path)

    def _connect(self) -> sqlite3.Connection:
        """Open a SQLite connection with sensible defaults."""
        conn = sqlite3.connect(self._database_path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        return conn

    def _create_schema(self, conn: sqlite3.Connection) -> None:
        """Apply the initial database schema."""
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS schema_version (
                version INTEGER NOT NULL
            );

            CREATE TABLE IF NOT EXISTS scrape_jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                plugin_name TEXT,
                config_json TEXT,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                completed_at TEXT
            );

            CREATE TABLE IF NOT EXISTS scrape_results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                job_id INTEGER NOT NULL,
                row_data TEXT NOT NULL,
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (job_id) REFERENCES scrape_jobs(id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS app_settings (
                key TEXT PRIMARY KEY,
                value TEXT NOT NULL
            );
            """
        )

        row = conn.execute("SELECT COUNT(*) AS count FROM schema_version").fetchone()
        if row is not None and row["count"] == 0:
            conn.execute(
                "INSERT INTO schema_version (version) VALUES (?)",
                (self.SCHEMA_VERSION,),
            )
            conn.commit()

    def execute(self, query: str, params: tuple[Any, ...] = ()) -> sqlite3.Cursor:
        """Execute a SQL statement and commit."""
        cursor = self.connection.execute(query, params)
        self.connection.commit()
        return cursor

    def fetchall(self, query: str, params: tuple[Any, ...] = ()) -> list[sqlite3.Row]:
        """Execute a query and return all rows."""
        return list(self.connection.execute(query, params).fetchall())

    def close(self) -> None:
        """Close the active database connection."""
        if self._connection is not None:
            self._connection.close()
            self._connection = None
            logger.debug("Database connection closed")
