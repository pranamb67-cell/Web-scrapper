import requests
from bs4 import BeautifulSoup
import csv
import json
import time
from datetime import datetime


def scrape_page(url: str, headers: dict = None) -> BeautifulSoup | None:
    """Fetch a page and return a BeautifulSoup object."""
    default_headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/120.0.0.0 Safari/537.36"
        )
    }
    headers = headers or default_headers

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        return BeautifulSoup(response.text, "html.parser")
    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch {url}: {e}")
        return None


def extract_data(soup: BeautifulSoup) -> list[dict]:
    """
    Extract data from the parsed HTML.
    Customize this function for your target website.
    """
    results = []

    # Example: scrape all links and their text from the page
    for tag in soup.find_all("a", href=True):
        text = tag.get_text(strip=True)
        href = tag["href"]
        if text:  # skip empty links
            results.append({"text": text, "url": href})

    return results


def save_to_csv(data: list[dict], filename: str = None) -> str:
    """Save scraped data to a CSV file."""
    if not data:
        print("[WARN] No data to save.")
        return ""

    filename = filename or f"scraped_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    keys = data[0].keys()

    with open(filename, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        writer.writerows(data)

    print(f"[INFO] Saved {len(data)} rows to {filename}")
    return filename


def save_to_json(data: list[dict], filename: str = None) -> str:
    """Save scraped data to a JSON file."""
    if not data:
        print("[WARN] No data to save.")
        return ""

    filename = filename or f"scraped_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

    print(f"[INFO] Saved {len(data)} records to {filename}")
    return filename


def scrape_multiple(urls: list[str], delay: float = 1.5) -> list[dict]:
    """Scrape multiple URLs with a polite delay between requests."""
    all_data = []

    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] Scraping: {url}")
        soup = scrape_page(url)
        if soup:
            data = extract_data(soup)
            all_data.extend(data)
            print(f"  → Found {len(data)} items")
        time.sleep(delay)  # be polite to servers

    return all_data


# ── Entry point ────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # ✏️  Change these URLs to your target site(s)
    urls = [
        "https://example.com",
    ]

    print("🕷️  Web Scraper Starting...\n")
    data = scrape_multiple(urls)

    if data:
        save_to_csv(data)
        save_to_json(data)
        print(f"\n✅ Done! Scraped {len(data)} total items.")
    else:
        print("\n⚠️  No data was scraped. Check your URLs or extract_data() logic.")
