"""Navigation sidebar for Viyan Scraper Enterprise."""

from __future__ import annotations

from collections.abc import Callable

import customtkinter as ctk

from src.constants import APP_NAME, NAV_ITEMS, SIDEBAR_WIDTH
from src.ui.theme import DARK_THEME, FONT_BODY, FONT_BUTTON, FONT_HEADING, FONT_SMALL


class Sidebar(ctk.CTkFrame):
    """Left navigation sidebar with section switching."""

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        on_navigate: Callable[[str], None],
        **kwargs,
    ) -> None:
        """Initialize the sidebar.

        Args:
            master: Parent widget.
            on_navigate: Callback invoked with the selected navigation key.
        """
        super().__init__(
            master,
            width=SIDEBAR_WIDTH,
            corner_radius=0,
            fg_color=DARK_THEME.sidebar,
            **kwargs,
        )
        self._on_navigate = on_navigate
        self._buttons: dict[str, ctk.CTkButton] = {}
        self._active_key = "dashboard"

        self.grid_propagate(False)
        self.grid_rowconfigure(len(NAV_ITEMS) + 2, weight=1)

        brand = ctk.CTkLabel(
            self,
            text="Viyan",
            font=FONT_HEADING,
            text_color=DARK_THEME.accent,
        )
        brand.grid(row=0, column=0, padx=24, pady=(28, 0), sticky="w")

        product = ctk.CTkLabel(
            self,
            text="Scraper Enterprise",
            font=FONT_SMALL,
            text_color=DARK_THEME.text_secondary,
        )
        product.grid(row=1, column=0, padx=24, pady=(2, 24), sticky="w")

        for index, (key, label) in enumerate(NAV_ITEMS, start=2):
            button = ctk.CTkButton(
                self,
                text=f"  {label}",
                anchor="w",
                height=42,
                corner_radius=8,
                font=FONT_BODY,
                fg_color="transparent",
                text_color=DARK_THEME.text_secondary,
                hover_color=DARK_THEME.surface_alt,
                command=lambda nav_key=key: self.select(nav_key),
            )
            button.grid(row=index, column=0, padx=16, pady=4, sticky="ew")
            self._buttons[key] = button

        footer = ctk.CTkLabel(
            self,
            text=APP_NAME,
            font=FONT_SMALL,
            text_color=DARK_THEME.text_muted,
        )
        footer.grid(row=len(NAV_ITEMS) + 3, column=0, padx=24, pady=24, sticky="sw")

    def select(self, key: str) -> None:
        """Highlight the active navigation item and notify listeners."""
        if key not in self._buttons:
            return

        self._active_key = key
        for nav_key, button in self._buttons.items():
            if nav_key == key:
                button.configure(
                    fg_color=DARK_THEME.accent,
                    hover_color=DARK_THEME.accent_hover,
                    text_color=DARK_THEME.text_primary,
                    font=FONT_BUTTON,
                )
            else:
                button.configure(
                    fg_color="transparent",
                    hover_color=DARK_THEME.surface_alt,
                    text_color=DARK_THEME.text_secondary,
                    font=FONT_BODY,
                )

        self._on_navigate(key)

    @property
    def active_key(self) -> str:
        """Return the currently selected navigation key."""
        return self._active_key
