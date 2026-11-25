from urllib.parse import urljoin

from playwright.sync_api import Page

from pages.base_page import BasePage

# The site shows star ratings as a CSS class word, e.g. class="star-rating Three".
RATING_WORDS = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}


class CataloguePage(BasePage):
    """Any page that lists books: the home page and every category page."""

    path = "/index.html"

    def __init__(self, page: Page):
        super().__init__(page)
        # Locators: WHERE things are. Defined once, used by every test and scraper.
        self.heading = page.get_by_role("heading", level=1)
        self.product_cards = page.locator("article.product_pod")
        self.pager_text = page.locator("li.current")  # e.g. "Page 1 of 50"
        self.next_link = page.get_by_role("link", name="next", exact=True)
        self.sidebar = page.locator("div.side_categories")

    # Actions: WHAT a user can do.
    def open_category(self, name: str):
        link = self.sidebar.get_by_role("link", name=name, exact=True)
        self.click_and_wait_for_new_page(link)

    def go_to_next_page(self):
        self.click_and_wait_for_new_page(self.next_link)

    def has_next_page(self) -> bool:
        return self.next_link.count() > 0

    def open_product(self, index: int = 0):
        self.click_and_wait_for_new_page(self.product_cards.nth(index).locator("h3 a"))

    def read_products(self) -> list[dict]:
        """Read every book card on the current page into a list of dictionaries."""
        books = []
        for card in self.product_cards.all():
            link = card.locator("h3 a")
            rating_word = card.locator("p.star-rating").get_attribute("class").split()[-1]
            books.append({
                "title": link.get_attribute("title"),  # full title (the visible text is cut short)
                "price_gbp": float(card.locator("p.price_color").inner_text().replace("£", "")),
                "rating": RATING_WORDS.get(rating_word, 0),
                "in_stock": "In stock" in card.locator("p.availability").inner_text(),
                "url": urljoin(self.page.url, link.get_attribute("href")),
            })
        return books