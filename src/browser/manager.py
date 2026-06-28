"""Playwright browser manager skeleton."""

from __future__ import annotations

from typing import Any

from src.logger import get_logger

logger = get_logger()


class BrowserManager:
    """Manages Playwright browser lifecycle for scraping operations."""

    def __init__(self, headless: bool = True, timeout_ms: int = 30_000) -> None:
        """Initialize browser manager settings.

        Args:
            headless: Whether browsers run without a visible window.
            timeout_ms: Default timeout for browser operations in milliseconds.
        """
        self.headless = headless
        self.timeout_ms = timeout_ms
        self._playwright: Any | None = None
        self._browser: Any | None = None
        self._initialized = False

    @property
    def is_initialized(self) -> bool:
        """Return True when the browser stack has been started."""
        return self._initialized

    async def initialize(self) -> None:
        """Start Playwright and launch a Chromium browser instance."""
        if self._initialized:
            return

        try:
            from playwright.async_api import async_playwright
        except ImportError as exc:
            logger.error("Playwright is not installed: {}", exc)
            raise

        self._playwright = await async_playwright().start()
        self._browser = await self._playwright.chromium.launch(headless=self.headless)
        self._initialized = True
        logger.info("Browser manager initialized (headless={})", self.headless)

    async def new_page(self) -> Any:
        """Create a new browser page, initializing the browser if needed."""
        if not self._initialized:
            await self.initialize()
        assert self._browser is not None
        context = await self._browser.new_context()
        page = await context.new_page()
        page.set_default_timeout(self.timeout_ms)
        return page

    async def shutdown(self) -> None:
        """Gracefully close browser and Playwright resources."""
        if self._browser is not None:
            await self._browser.close()
            self._browser = None
        if self._playwright is not None:
            await self._playwright.stop()
            self._playwright = None
        self._initialized = False
        logger.info("Browser manager shut down")
