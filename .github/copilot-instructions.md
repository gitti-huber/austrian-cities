# Copilot Instructions

## Project Overview
This is a Python web scraping project that fetches the list of Austrian cities (Städte in Österreich) from Wikipedia and exports the data as a CSV file.

## Tech Stack
- **Python 3.13+**
- **Package manager**: [uv](https://docs.astral.sh/uv/) — use `uv run`, `uv add`, `uv sync` instead of pip/venv commands
- **Dependencies**: `requests`, `beautifulsoup4`
- **Build backend**: `uv_build`
- **Entry point**: `cities` CLI command → `cities:main`

## Project Structure
```
src/cities/        # Main package
  __init__.py      # Entry point (main function)
  scrap.py         # Web scraping logic
staedte_oesterreich.csv  # Output file (generated)
pyproject.toml
```

## Coding Conventions
- **Docstrings**: Always write docstrings in **English**
- **Type hints**: Use type hints on all function signatures
- **Style**: Follow PEP 8
- **Error handling**: Use `raise` with descriptive messages; don't silently swallow exceptions

## Key Patterns
- HTTP requests always include a browser-like `User-Agent` header and a `timeout`
- CSV output uses UTF-8 with BOM (`utf-8-sig`) for Excel compatibility
- Column names in `RAW_COLS` match the Wikipedia table headers; `OUTPUT_COLS` are the human-readable export names

## Running the Project
```bash
uv run cities          # Run the scraper
uv sync                # Install/update dependencies
```
