"""Plugin manager skeleton for extensible scrapers."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Any

from src.logger import get_logger

logger = get_logger()


class ScraperPlugin(ABC):
    """Base contract for scraper plugins."""

    name: str = "base"
    version: str = "0.0.0"
    description: str = ""

    @abstractmethod
    async def run(self, config: dict[str, Any]) -> list[dict[str, Any]]:
        """Execute the scraper and return structured results."""


class PluginManager:
    """Discovers, registers, and executes scraper plugins."""

    def __init__(self) -> None:
        """Initialize an empty plugin registry."""
        self._plugins: dict[str, ScraperPlugin] = {}

    def register(self, plugin: ScraperPlugin) -> None:
        """Register a plugin instance by name."""
        self._plugins[plugin.name] = plugin
        logger.info("Registered plugin: {} v{}", plugin.name, plugin.version)

    def unregister(self, name: str) -> None:
        """Remove a plugin from the registry."""
        if name in self._plugins:
            del self._plugins[name]
            logger.info("Unregistered plugin: {}", name)

    def get(self, name: str) -> ScraperPlugin | None:
        """Retrieve a plugin by name."""
        return self._plugins.get(name)

    def list_plugins(self) -> list[str]:
        """Return registered plugin names."""
        return sorted(self._plugins.keys())

    async def run_plugin(self, name: str, config: dict[str, Any]) -> list[dict[str, Any]]:
        """Execute a registered plugin."""
        plugin = self.get(name)
        if plugin is None:
            raise KeyError(f"Plugin not found: {name}")
        logger.info("Running plugin: {}", name)
        return await plugin.run(config)
