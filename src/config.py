"""Configuration manager for Viyan Scraper Enterprise."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

import yaml

from src.constants import CONFIG_FILE, DATABASE_FILE, DEFAULT_COLOR_THEME, DEFAULT_THEME


@dataclass
class AppConfig:
    """Application configuration model."""

    theme: str = DEFAULT_THEME
    color_theme: str = DEFAULT_COLOR_THEME
    database_path: str = str(DATABASE_FILE)
    log_level: str = "INFO"
    browser_headless: bool = True
    browser_timeout_ms: int = 30_000
    output_format: str = "xlsx"
    max_concurrent_jobs: int = 3
    extra: dict[str, Any] = field(default_factory=dict)


class ConfigManager:
    """Loads, persists, and exposes application configuration."""

    def __init__(self, config_path: Path | None = None) -> None:
        """Initialize the configuration manager.

        Args:
            config_path: Optional override path for the YAML config file.
        """
        self._config_path = config_path or CONFIG_FILE
        self._config = AppConfig()

    @property
    def path(self) -> Path:
        """Return the active configuration file path."""
        return self._config_path

    @property
    def config(self) -> AppConfig:
        """Return the loaded configuration object."""
        return self._config

    def load(self) -> AppConfig:
        """Load configuration from disk, creating defaults when missing."""
        if not self._config_path.exists():
            self._config = AppConfig()
            self.save()
            return self._config

        with self._config_path.open("r", encoding="utf-8") as handle:
            raw: dict[str, Any] = yaml.safe_load(handle) or {}

        known_fields = {f.name for f in AppConfig.__dataclass_fields__.values()}
        core = {key: value for key, value in raw.items() if key in known_fields and key != "extra"}
        extra = {key: value for key, value in raw.items() if key not in known_fields}
        self._config = AppConfig(**core, extra=extra)
        return self._config

    def save(self) -> None:
        """Persist the current configuration to disk."""
        payload = asdict(self._config)
        extra = payload.pop("extra", {})
        payload.update(extra)

        self._config_path.parent.mkdir(parents=True, exist_ok=True)
        with self._config_path.open("w", encoding="utf-8") as handle:
            yaml.safe_dump(payload, handle, default_flow_style=False, sort_keys=False)

    def get(self, key: str, default: Any = None) -> Any:
        """Retrieve a configuration value by key."""
        if hasattr(self._config, key):
            return getattr(self._config, key)
        return self._config.extra.get(key, default)

    def set(self, key: str, value: Any) -> None:
        """Update a configuration value and persist changes."""
        if hasattr(self._config, key) and key != "extra":
            setattr(self._config, key, value)
        else:
            self._config.extra[key] = value
        self.save()
