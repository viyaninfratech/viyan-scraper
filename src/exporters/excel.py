"""Data export utilities."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from src.constants import OUTPUT_DIR
from src.logger import get_logger

logger = get_logger()


class ExcelExporter:
    """Exports structured data to Excel workbooks."""

    def __init__(self, output_dir: Path | None = None) -> None:
        """Initialize the exporter.

        Args:
            output_dir: Directory where export files are written.
        """
        self.output_dir = output_dir or OUTPUT_DIR
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def export(self, rows: list[dict[str, Any]], filename: str) -> Path:
        """Write rows to an Excel file and return the output path."""
        destination = self.output_dir / filename
        frame = pd.DataFrame(rows)
        frame.to_excel(destination, index=False, engine="openpyxl")
        logger.info("Exported {} rows to {}", len(rows), destination)
        return destination
