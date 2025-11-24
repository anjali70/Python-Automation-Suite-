# web_scraper.py
"""
Simple web scraper example:
- Scrapes quotes from http://quotes.toscrape.com (for learning)
- Saves scraped data to CSV
"""
import requests
from bs4 import BeautifulSoup
import csv
from pathlib import Path

BASE_URL = "http://quotes.toscrape.com"

def scrape_quotes(max_pages=3):
    """Scrape quotes (text, author, tags) from the demo site.
    max_pages: number of pages to crawl (keeps it small / polite).
    Returns list of dicts.
    """
    results = []
    for page in range(1, max_pages + 1):
        url = f"{BASE_URL}/page/{page}/"
        resp = requests.get(url, timeout=10)
        if resp.status_code != 200:
            print(f"Warning: received status {resp.status_code} for {url}")
            break
        soup = BeautifulSoup(resp.text, "lxml")
        quote_blocks = soup.select(".quote")
        if not quote_blocks:
            break
        for q in quote_blocks:
            text = q.select_one(".text").get_text(strip=True)
            author = q.select_one(".author").get_text(strip=True)
            tags = [t.get_text(strip=True) for t in q.select(".tags .tag")]
            results.append({"text": text, "author": author, "tags": "|".join(tags)})
    return results

def save_quotes_csv(quotes, out_path):
    p = Path(out_path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with open(p, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["text", "author", "tags"])
        writer.writeheader()
        for row in quotes:
            writer.writerow(row)

if __name__ == "__main__":
    quotes = scrape_quotes(max_pages=2)
    print(f"Scraped {len(quotes)} quotes.")
    save_quotes_csv(quotes, "data/quotes.csv")
    print("Saved to data/quotes.csv")
