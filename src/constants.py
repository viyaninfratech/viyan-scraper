"""Application-wide constants for Viyan Scraper Enterprise."""

from __future__ import annotations

from pathlib import Path

APP_NAME: str = "Viyan Scraper Enterprise"
APP_VERSION: str = "1.0.0"
APP_AUTHOR: str = "Viyan Infratech"

WINDOW_WIDTH: int = 1400
WINDOW_HEIGHT: int = 850
WINDOW_MIN_WIDTH: int = 1024
WINDOW_MIN_HEIGHT: int = 640

PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent
SRC_DIR: Path = PROJECT_ROOT / "src"
ASSETS_DIR: Path = PROJECT_ROOT / "assets"
LOGS_DIR: Path = PROJECT_ROOT / "logs"
OUTPUT_DIR: Path = PROJECT_ROOT / "output"
DATA_DIR: Path = PROJECT_ROOT / "data"
CONFIG_FILE: Path = PROJECT_ROOT / "config.yaml"
DATABASE_FILE: Path = DATA_DIR / "viyan_scraper.db"

DEFAULT_THEME: str = "dark"
DEFAULT_COLOR_THEME: str = "blue"

SIDEBAR_WIDTH: int = 240

NAV_ITEMS: tuple[tuple[str, str], ...] = (
    ("dashboard", "Dashboard"),
    ("scraper", "Scraper"),
    ("browser", "Browser"),
    ("plugins", "Plugins"),
    ("exports", "Exports"),
    ("settings", "Settings"),
)
