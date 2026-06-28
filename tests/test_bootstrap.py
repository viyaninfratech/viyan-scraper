"""Smoke tests for application bootstrap."""

from __future__ import annotations

from pathlib import Path

from src.config import ConfigManager
from src.constants import PROJECT_ROOT
from src.database.manager import DatabaseManager


def test_project_root_exists() -> None:
    """Ensure project root is discoverable."""
    assert PROJECT_ROOT.exists()


def test_config_manager_defaults(tmp_path: Path) -> None:
    """Config manager should create defaults when file is missing."""
    config_path = tmp_path / "config.yaml"
    manager = ConfigManager(config_path=config_path)
    config = manager.load()
    assert config.theme == "dark"
    assert config_path.exists()


def test_database_initialization(tmp_path: Path) -> None:
    """Database manager should initialize schema."""
    db_path = tmp_path / "test.db"
    manager = DatabaseManager(db_path)
    manager.initialize()
    rows = manager.fetchall(
        "SELECT name FROM sqlite_master WHERE type='table' AND name='scrape_jobs'"
    )
    assert len(rows) == 1
    manager.close()
