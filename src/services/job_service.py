"""Application services layer."""

from __future__ import annotations

from typing import Any

from src.database.manager import DatabaseManager
from src.logger import get_logger

logger = get_logger()


class JobService:
    """Coordinates scrape job persistence and lifecycle."""

    def __init__(self, database_manager: DatabaseManager) -> None:
        """Initialize the job service."""
        self._db = database_manager

    def create_job(self, name: str, plugin_name: str | None = None) -> int:
        """Create a new scrape job record."""
        cursor = self._db.execute(
            "INSERT INTO scrape_jobs (name, plugin_name, status) VALUES (?, ?, 'pending')",
            (name, plugin_name),
        )
        job_id = int(cursor.lastrowid)
        logger.info("Created job {} ({})", job_id, name)
        return job_id

    def update_status(self, job_id: int, status: str) -> None:
        """Update job status."""
        self._db.execute(
            "UPDATE scrape_jobs SET status = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?",
            (status, job_id),
        )

    def list_jobs(self) -> list[dict[str, Any]]:
        """Return all scrape jobs."""
        rows = self._db.fetchall(
            "SELECT id, name, status, plugin_name, created_at FROM scrape_jobs ORDER BY id DESC"
        )
        return [dict(row) for row in rows]
