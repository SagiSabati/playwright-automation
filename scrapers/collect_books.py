"""Save every book in one category to a CSV file.

Run from the project root:  python -m scrapers.collect_books Mystery
"""
import csv
import sys
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

from pages.catalogue_page import CataloguePage

BASE_URL = "https://books.toscrape.com"
PAUSE_SECONDS = 1  # be polite: wait between pages


def collect(category: str) -> list[dict]:
    with sync_playwright() as p:
        browser = p.chromium.launch()  # add headless=False to watch it work
        page = browser.new_page(base_url=BASE_URL)
        catalogue = CataloguePage(page).open()
        catalogue.open_category(category)

        books = catalogue.read_products()
        while catalogue.has_next_page():
            time.sleep(PAUSE_SECONDS)
            catalogue.go_to_next_page()
            books += catalogue.read_products()

        browser.close()
    return books


def save_csv(books: list[dict], path: Path):
    path.parent.mkdir(exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=books[0].keys())
        writer.writeheader()
        writer.writerows(books)


if __name__ == "__main__":
    category = sys.argv[1] if len(sys.argv) > 1 else "Travel"
    books = collect(category)
    out = Path("data") / f"{category.lower()}.csv"
    save_csv(books, out)
    print(f"Saved {len(books)} books to {out}")