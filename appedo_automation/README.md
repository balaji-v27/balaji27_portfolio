# Appedo Automation

This project automates the login flow for the Appedo QA portal using Playwright and Python.

## Structure

- `config/`: Configuration settings (URLs, Credentials).
- `pages/`: Page Object Model implementation.
- `utils/`: Helper utilities (Browser setup).
- `main.py`: Entry point for the automation.

## Prerequisites

- Python 3.8+
- Playwright

## Installation

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Install Playwright browsers:
   ```bash
   playwright install chromium
   ```

## Usage

Run the main script:

```bash
python main.py
```

## Configuration

Modify `config/settings.py` to change valid credentials or the target URL.
