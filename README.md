# Webpage Scraper

A Python automation script that scrapes and saves webpage titles from URLs.

## Features

- **Automated Scraping**: Fetches webpage content and extracts titles using regex
- **Logging**: Records all actions with timestamps
- **Backup Management**: Automatically backs up scraped data with timestamps
- **File Organization**: Organized directory structure for output and backups

## Project Structure

```
webpage_scraper.py      # Main scraper script
scraped_data/
├── titles.txt          # Extracted webpage titles
├── scraper_log.txt     # Execution logs
└── backups/            # Timestamped backup files
```

## Key Concepts Used

- **os**: Directory and file path operations
- **shutil**: File operations (backup, copy)
- **re**: Regular expressions for title extraction
- **requests**: HTTP requests to fetch webpages
- **File handling**: Reading, writing, and managing files

## Usage

Run the script directly:

```bash
python webpage_scraper.py
```

## Requirements

- Python 3.x
- requests library

Install dependencies:

```bash
pip install requests
```

## License

This is a learning project for task automation with Python.
