"""Main application orchestrator for Viyan Scraper Enterprise."""

from __future__ import annotations

from src.browser.manager import BrowserManager
from src.config import ConfigManager
from src.constants import APP_NAME, APP_VERSION, DATA_DIR, LOGS_DIR, OUTPUT_DIR
from src.database.manager import DatabaseManager
from src.logger import get_logger, setup_logger
from src.plugins.manager import PluginManager
from src.ui.main_window import MainWindow

logger = get_logger()


class ViyanScraperApp:
    """Coordinates configuration, services, and the desktop UI."""

    def __init__(self) -> None:
        """Initialize core services and prepare the application shell."""
        self._ensure_directories()
        self.config_manager = ConfigManager()
        self.config = self.config_manager.load()

        setup_logger(log_level=self.config.log_level)
        logger.info("Starting {} v{}", APP_NAME, APP_VERSION)

        self.database_manager = DatabaseManager(self.config.database_path)
        self.database_manager.initialize()

        self.browser_manager = BrowserManager(
            headless=self.config.browser_headless,
            timeout_ms=self.config.browser_timeout_ms,
        )
        self.plugin_manager = PluginManager()

        self.main_window = MainWindow(
            config_manager=self.config_manager,
            database_manager=self.database_manager,
            browser_manager=self.browser_manager,
            plugin_manager=self.plugin_manager,
        )

    @staticmethod
    def _ensure_directories() -> None:
        """Create required runtime directories if they do not exist."""
        for directory in (LOGS_DIR, OUTPUT_DIR, DATA_DIR):
            directory.mkdir(parents=True, exist_ok=True)

    def run(self) -> None:
        """Launch the desktop application main loop."""
        logger.info("Launching main window")
        self.main_window.run()
