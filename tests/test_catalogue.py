import re

import pytest
from playwright.sync_api import expect


@pytest.mark.smoke
def test_home_page_has_title(catalogue):
    # expect(...) waits up to 5 seconds for the condition, then fails if still false.
    expect(catalogue.page).to_have_title(re.compile("Books to Scrape"))


@pytest.mark.smoke
def test_home_page_lists_20_books_on_page_1_of_50(catalogue):
    expect(catalogue.product_cards).to_have_count(20)
    expect(catalogue.pager_text).to_contain_text("Page 1 of 50")


def test_next_link_goes_to_page_2(catalogue):
    catalogue.go_to_next_page()
    expect(catalogue.page).to_have_url(re.compile(r"page-2\.html"))
    expect(catalogue.pager_text).to_contain_text("Page 2 of 50")


def test_travel_category_shows_its_books(catalogue):
    catalogue.open_category("Travel")
    expect(catalogue.heading).to_have_text("Travel")
    expect(catalogue.product_cards).to_have_count(11)


def test_collected_book_data_is_valid(catalogue):
    books = catalogue.read_products()
    assert len(books) == 20
    for book in books:
        assert book["title"], "every book needs a title"
        assert book["price_gbp"] > 0, f"bad price for {book['title']}"
        assert 1 <= book["rating"] <= 5, f"bad rating for {book['title']}"