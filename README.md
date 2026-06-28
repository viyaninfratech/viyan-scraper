# Viyan Scraper Enterprise

Production-ready desktop web scraping platform built with Python and CustomTkinter.

## Features (Sprint 1)

- Modern dark-themed desktop UI (1400×850)
- Left navigation sidebar with dashboard
- YAML configuration manager
- Loguru logging (console + rotating file logs)
- SQLite database initialization
- Playwright browser manager skeleton
- Plugin manager skeleton
- Excel export utilities (Pandas + OpenPyXL)

## Requirements

- Python 3.12+
- Windows / macOS / Linux

## Quick Start

```bash
# Clone the repository
git clone https://github.com/viyaninfratech/viyan-scraper.git
cd viyan-scraper

# Create and activate a virtual environment (recommended)
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate   # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Install Playwright browsers (required before scraping)
playwright install chromium

# Launch the application
python main.py
```

## Project Structure

```
viyan-scraper/
├── main.py                 # Application entry point
├── requirements.txt
├── pyproject.toml
├── config.yaml             # Auto-generated on first run
├── src/
│   ├── app.py              # Application orchestrator
│   ├── config.py           # Configuration manager
│   ├── logger.py           # Loguru setup
│   ├── constants.py        # App-wide constants
│   ├── ui/                 # CustomTkinter UI components
│   ├── browser/            # Playwright browser manager
│   ├── database/           # SQLite manager
│   ├── plugins/            # Plugin system
│   ├── exporters/          # Data export utilities
│   ├── services/           # Business logic layer
│   └── utils/              # Shared helpers
├── assets/
├── logs/
├── output/
└── tests/
```

## Configuration

On first launch, `config.yaml` is created automatically:

```yaml
theme: dark
color_theme: blue
database_path: data/viyan_scraper.db
log_level: INFO
browser_headless: true
browser_timeout_ms: 30000
output_format: xlsx
max_concurrent_jobs: 3
```

## Development

```bash
# Install dev dependencies
pip install -e ".[dev]"

# Format code
black src tests main.py

# Lint
ruff check src tests main.py

# Run tests
pytest
```

## Architecture

The application follows SOLID principles:

| Layer | Responsibility |
|-------|----------------|
| `ui/` | Presentation — windows, navigation, views |
| `services/` | Business logic — job orchestration |
| `browser/` | Browser automation via Playwright |
| `database/` | Persistence via SQLite |
| `plugins/` | Extensible scraper plugin system |
| `exporters/` | Output formatting (Excel, etc.) |
| `config.py` | Configuration management |
| `logger.py` | Centralized logging |

## License

MIT — see [LICENSE](LICENSE).

## Author

**Viyan Infratech**
