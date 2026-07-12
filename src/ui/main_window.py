"""Main application window."""

from __future__ import annotations

import customtkinter as ctk

from src.browser.manager import BrowserManager
from src.config import ConfigManager
from src.constants import (
    APP_NAME,
    DEFAULT_COLOR_THEME,
    DEFAULT_THEME,
    WINDOW_HEIGHT,
    WINDOW_MIN_HEIGHT,
    WINDOW_MIN_WIDTH,
    WINDOW_WIDTH,
)
from src.database.manager import DatabaseManager
from src.logger import get_logger
from src.plugins.manager import PluginManager
from src.ui.dashboard import DashboardView
from src.ui.sidebar import Sidebar
from src.ui.statusbar import StatusBar
from src.ui.theme import DARK_THEME, FONT_HEADING

logger = get_logger()


class MainWindow:
    """Top-level desktop window hosting navigation and content views."""

    def __init__(
        self,
        config_manager: ConfigManager,
        database_manager: DatabaseManager,
        browser_manager: BrowserManager,
        plugin_manager: PluginManager,
    ) -> None:
        """Initialize the main window and child views."""
        self.config_manager = config_manager
        self.database_manager = database_manager
        self.browser_manager = browser_manager
        self.plugin_manager = plugin_manager

        config = config_manager.config
        ctk.set_appearance_mode(config.theme or DEFAULT_THEME)
        ctk.set_default_color_theme(config.color_theme or DEFAULT_COLOR_THEME)

        self.root = ctk.CTk()
        self.root.title(APP_NAME)
        self.root.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.root.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        self.root.configure(fg_color=DARK_THEME.background)

        self.root.grid_columnconfigure(1, weight=1)
        self.root.grid_rowconfigure(0, weight=1)

        self.sidebar = Sidebar(self.root, on_navigate=self._on_navigate)
        self.sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")

        self.content = ctk.CTkFrame(self.root, fg_color=DARK_THEME.background, corner_radius=0)
        self.content.grid(row=0, column=1, sticky="nsew", padx=(0, 0), pady=(0, 0))
        self.content.grid_columnconfigure(0, weight=1)
        self.content.grid_rowconfigure(1, weight=1)

        self._section_title = ctk.CTkLabel(
            self.content,
            text="Dashboard",
            font=FONT_HEADING,
            text_color=DARK_THEME.text_primary,
            anchor="w",
        )
        self._section_title.grid(row=0, column=0, sticky="ew", padx=24, pady=(24, 8))

        self._view_container = ctk.CTkFrame(self.content, fg_color="transparent")
        self._view_container.grid(row=1, column=0, sticky="nsew", padx=16, pady=(0, 16))
        self._view_container.grid_columnconfigure(0, weight=1)
        self._view_container.grid_rowconfigure(0, weight=1)

        self.statusbar = StatusBar(self.root)
        self.statusbar.grid(row=1, column=1, sticky="ew")

        self._views: dict[str, ctk.CTkFrame] = {}
        self._build_views()
        self.sidebar.select("dashboard")
        self._show_view("dashboard")

        plugin_count = len(self.plugin_manager.list_plugins())
        dashboard = self._views.get("dashboard")
        if isinstance(dashboard, DashboardView):
            dashboard.update_metrics(plugins=plugin_count)

        self.statusbar.set_status("Application ready")
        logger.info("Main window initialized")

    def _build_views(self) -> None:
        """Create all navigable content views."""
        self._views["dashboard"] = DashboardView(self._view_container)
        for key in ("scraper", "browser", "plugins", "exports", "settings"):
            self._views[key] = self._create_placeholder_view(key)

    def _create_placeholder_view(self, key: str) -> ctk.CTkFrame:
        """Build a placeholder panel for future sprint features."""
        frame = ctk.CTkFrame(self._view_container, fg_color="transparent")

        if key == "browser":
            label = ctk.CTkLabel(
                frame,
                text="🌐 Browser",
                font=FONT_HEADING,
                text_color=DARK_THEME.text_primary,
            )
            label.pack(pady=20)

            button = ctk.CTkButton(
                frame,
                text="Open Browser",
                width=220,
                command=lambda: self.statusbar.set_status("Browser button clicked"),
            )
            button.pack(pady=20)
        else:
            label = ctk.CTkLabel(
                frame,
                text=f"The {key.title()} module will be implemented in a future sprint.",
                font=FONT_HEADING,
                text_color=DARK_THEME.text_secondary,
            )
            label.pack(expand=True)

        return frame

    def _on_navigate(self, key: str) -> None:
        """Handle sidebar navigation events."""
        from src.constants import NAV_ITEMS

        title_map = dict(NAV_ITEMS)
        self._section_title.configure(text=title_map.get(key, key.title()))
        self._show_view(key)
        self.statusbar.set_status(f"Viewing {title_map.get(key, key.title())}")
        logger.debug("Navigated to {}", key)

    def _show_view(self, key: str) -> None:
        """Display the requested view inside the content area."""
        for view in self._views.values():
            view.grid_forget()

        view = self._views.get(key)
        if view is not None:
            view.grid(row=0, column=0, sticky="nsew")

    def run(self) -> None:
        """Start the Tkinter main event loop."""
        self.root.mainloop()
