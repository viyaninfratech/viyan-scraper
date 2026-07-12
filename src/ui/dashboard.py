"""Dashboard view for Viyan Scraper Enterprise."""

from __future__ import annotations

import customtkinter as ctk

from src.constants import APP_NAME
from src.ui.theme import DARK_THEME, FONT_BODY, FONT_HEADING, FONT_SMALL, FONT_TITLE


class DashboardView(ctk.CTkFrame):
    """Primary dashboard with overview cards and quick actions."""

    def __init__(self, master: ctk.CTkBaseClass, **kwargs) -> None:
        """Initialize the dashboard view."""
        super().__init__(master, fg_color="transparent", **kwargs)
        self.grid_columnconfigure((0, 1, 2), weight=1, uniform="cards")
        self.grid_rowconfigure(2, weight=1)

        header = ctk.CTkLabel(
            self,
            text=f"Welcome to {APP_NAME}",
            font=FONT_TITLE,
            text_color=DARK_THEME.text_primary,
            anchor="w",
        )
        header.grid(row=0, column=0, columnspan=3, sticky="w", padx=8, pady=(8, 4))

        subtitle = ctk.CTkLabel(
            self,
            text="Enterprise web scraping platform — Sprint 1 bootstrap",
            font=FONT_BODY,
            text_color=DARK_THEME.text_secondary,
            anchor="w",
        )
        subtitle.grid(row=1, column=0, columnspan=3, sticky="w", padx=8, pady=(0, 24))

        self._cards = [
            self._create_card(self, "Active Jobs", "0", "No jobs running", 2, 0),
            self._create_card(self, "Completed", "0", "Total successful runs", 2, 1),
            self._create_card(self, "Plugins", "0", "Registered plugins", 2, 2),
        ]

        info_frame = ctk.CTkFrame(self, fg_color=DARK_THEME.card, corner_radius=12)
        info_frame.grid(row=3, column=0, columnspan=3, sticky="nsew", padx=8, pady=(16, 8))
        info_frame.grid_columnconfigure(0, weight=1)

        info_title = ctk.CTkLabel(
            info_frame,
            text="Getting Started",
            font=FONT_HEADING,
            text_color=DARK_THEME.text_primary,
            anchor="w",
        )
        info_title.grid(row=0, column=0, sticky="w", padx=20, pady=(20, 8))

        steps = (
            "1. Configure browser and output settings from the Settings panel.\n"
            "2. Install Playwright browsers: playwright install chromium\n"
            "3. Register scraping plugins under the Plugins section.\n"
            "4. Launch jobs and export results to Excel via the Exports panel."
        )
        info_body = ctk.CTkLabel(
            info_frame,
            text=steps,
            font=FONT_BODY,
            text_color=DARK_THEME.text_secondary,
            justify="left",
            anchor="nw",
        )
        info_body.grid(row=1, column=0, sticky="nsew", padx=20, pady=(0, 20))
       

    @staticmethod
    def _create_card(
        master: ctk.CTkBaseClass,
        title: str,
        value: str,
        subtitle: str,
        row: int,
        column: int,
    ) -> ctk.CTkFrame:
        """Build a metric card widget."""
        card = ctk.CTkFrame(master, fg_color=DARK_THEME.card, corner_radius=12)
        card.grid(row=row, column=column, sticky="nsew", padx=8, pady=8)

        ctk.CTkLabel(
            card,
            text=title,
            font=FONT_SMALL,
            text_color=DARK_THEME.text_muted,
            anchor="w",
        ).pack(anchor="w", padx=20, pady=(20, 4))

        ctk.CTkLabel(
            card,
            text=value,
            font=(FONT_TITLE[0], 28, "bold"),
            text_color=DARK_THEME.accent,
            anchor="w",
        ).pack(anchor="w", padx=20, pady=(0, 4))

        ctk.CTkLabel(
            card,
            text=subtitle,
            font=FONT_SMALL,
            text_color=DARK_THEME.text_secondary,
            anchor="w",
        ).pack(anchor="w", padx=20, pady=(0, 20))

        return card

    def update_metrics(self, active: int = 0, completed: int = 0, plugins: int = 0) -> None:
        """Refresh dashboard metric cards."""
        values = (str(active), str(completed), str(plugins))
        for card, value in zip(self._cards, values, strict=True):
            for widget in card.winfo_children():
                if isinstance(widget, ctk.CTkLabel) and widget.cget("font")[1] == 28:
                    widget.configure(text=value)
