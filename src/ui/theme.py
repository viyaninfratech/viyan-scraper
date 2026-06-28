"""Theme definitions for Viyan Scraper Enterprise."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ThemePalette:
    """Color palette used across the desktop UI."""

    background: str = "#0f1117"
    surface: str = "#161b22"
    surface_alt: str = "#1c2333"
    sidebar: str = "#12151c"
    accent: str = "#3b82f6"
    accent_hover: str = "#2563eb"
    text_primary: str = "#f0f6fc"
    text_secondary: str = "#8b949e"
    text_muted: str = "#6e7681"
    border: str = "#30363d"
    success: str = "#3fb950"
    warning: str = "#d29922"
    error: str = "#f85149"
    card: str = "#1a1f2b"


DARK_THEME = ThemePalette()

FONT_FAMILY: str = "Segoe UI"
FONT_TITLE: tuple[str, int, str] = (FONT_FAMILY, 22, "bold")
FONT_HEADING: tuple[str, int, str] = (FONT_FAMILY, 16, "bold")
FONT_BODY: tuple[str, int] = (FONT_FAMILY, 13)
FONT_SMALL: tuple[str, int] = (FONT_FAMILY, 11)
FONT_BUTTON: tuple[str, int, str] = (FONT_FAMILY, 13, "bold")
