# Web-scrapper
# 🕷️ Python Web Scraper

A clean, reusable web scraper built with `requests` and `BeautifulSoup4`. Supports scraping multiple URLs, saving results to CSV and JSON, and handles errors gracefully.

## Features

- Scrape one or multiple URLs
- Polite delay between requests
- Export to **CSV** and **JSON**
- Easy to customize for any website

## Installation

```bash
pip install requests beautifulsoup4
```

## Usage

```bash
python scraper.py
```

Edit the `urls` list in `scraper.py` to point to your target site(s).

## Customization

Modify the `extract_data()` function to target specific HTML elements:

```python
# Example: scrape all headings
for tag in soup.find_all("h2"):
    results.append({"heading": tag.get_text(strip=True)})
```

## Output

Results are saved as:
- `scraped_YYYYMMDD_HHMMSS.csv`
- `scraped_YYYYMMDD_HHMMSS.json`

## Project Structure

```
.
├── scraper.py      # Main scraper script
└── README.md       # This file
```

## License

MIT

Install dependencies: pip install requests beautifulsoup4
Create a new repo on github.com
Run these commands in your project folder:
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git push -u origin main
