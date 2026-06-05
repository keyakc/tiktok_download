# CLAUDE.md
<!--claudex --resume 025e8ae3-34fc-4b78-993c-ad038a564f46 -->

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Commands
- **Install Dependencies**: `uv sync`
- **Run the Application**: `uv run main.py`
- **Run Tests**: `uv run pytest`
- **Run a Single Test**: `uv run pytest path/to/test_file.py::test_function_name`
- **Lint Code**: `uv run ruff check .`
- **Format Code**: `uv run ruff format .`

## Architecture & Structure
This is a cross-platform data collection and download tool for Douyin/TikTok, utilizing HTTPX for network requests and providing multiple access modes (Terminal, API, Web UI, Clipboard monitoring).

- **`main.py`**: The application entry point which initializes `TikTokDownloader`.
- **`src/application/`**: Contains the core runtime modes: 
  - `TikTokDownloader.py` (Main orchestration)
  - `main_terminal.py` (CLI interactive mode)
  - `main_server.py` (FastAPI-based Web API mode)
  - `main_monitor.py` (Clipboard parsing and downloading)
- **`src/interface/`**: Defines the endpoints and interaction logic for different platform data types (e.g., `account.py`, `comment.py`, `live.py`, with separate `*_tiktok.py` files for TikTok-specific endpoints).
- **`src/extract/`**: Responsible for the data extraction layer (`Extractor`), processing raw API responses.
- **`src/manager/`**: Contains database operations, application settings, and download tracking records (SQlite/CSV/XLSX generation).
- **`src/module/`**: Handles core capabilities, such as `Cookie` loading/management and `MigrateFolder`.
- **`src/tools/`**: Various utilities like `ColorfulConsole` for Rich UI output, request session handling (`create_client`), and customized error handlers.
- **`src/translation/`**: Internal i18n/localization engine for swapping between languages.