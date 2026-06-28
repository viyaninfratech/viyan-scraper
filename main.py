"""Entry point for Viyan Scraper Enterprise."""

from __future__ import annotations

import sys
from pathlib import Path

# Ensure project root is on sys.path for `src` imports.
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.app import ViyanScraperApp  # noqa: E402


def main() -> None:
    """Launch the Viyan Scraper Enterprise desktop application."""
    app = ViyanScraperApp()
    app.run()


if __name__ == "__main__":
    main()
