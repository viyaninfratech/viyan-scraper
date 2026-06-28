"""Application status bar."""

from __future__ import annotations

from datetime import datetime
from typing import Callable

import customtkinter as ctk

from src.constants import APP_VERSION
from src.ui.theme import DARK_THEME, FONT_SMALL


class StatusBar(ctk.CTkFrame):
    """Bottom status bar displaying runtime information."""

    def __init__(
        self,
        master: ctk.CTkBaseClass,
        on_status_change: Callable[[str], None] | None = None,
        **kwargs,
    ) -> None:
        """Initialize the status bar.

        Args:
            master: Parent widget.
            on_status_change: Optional callback invoked when status text changes.
            **kwargs: Additional frame keyword arguments.
        """
        super().__init__(master, height=32, corner_radius=0, fg_color=DARK_THEME.surface, **kwargs)
        self._on_status_change = on_status_change
        self.grid_columnconfigure(1, weight=1)

        self._status_label = ctk.CTkLabel(
            self,
            text="Ready",
            font=FONT_SMALL,
            text_color=DARK_THEME.text_secondary,
            anchor="w",
        )
        self._status_label.grid(row=0, column=0, padx=16, pady=6, sticky="w")

        self._clock_label = ctk.CTkLabel(
            self,
            text="",
            font=FONT_SMALL,
            text_color=DARK_THEME.text_muted,
            anchor="e",
        )
        self._clock_label.grid(row=0, column=2, padx=16, pady=6, sticky="e")

        self._version_label = ctk.CTkLabel(
            self,
            text=f"v{APP_VERSION}",
            font=FONT_SMALL,
            text_color=DARK_THEME.text_muted,
            anchor="e",
        )
        self._version_label.grid(row=0, column=1, padx=8, pady=6, sticky="e")

        self._tick()

    def set_status(self, message: str) -> None:
        """Update the status message."""
        self._status_label.configure(text=message)
        if self._on_status_change:
            self._on_status_change(message)

    def _tick(self) -> None:
        """Refresh the clock display every second."""
        self._clock_label.configure(text=datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.after(1000, self._tick)
