from playwright.sync_api import Page

from pages.base_page import BasePage


class ProductPage(BasePage):
    """One book's detail page."""

    def __init__(self, page: Page):
        super().__init__(page)
        main = page.locator("div.product_main")
        self.title = main.get_by_role("heading", level=1)
        self.price = main.locator("p.price_color")
        self.availability = main.locator("p.availability")
        self.breadcrumb = page.locator("ul.breadcrumb")  # Home > Books > Poetry > ...

    def info(self, row_name: str) -> str:
        """Read one row of the 'Product Information' table, e.g. info('UPC')."""
        row = self.page.locator("table tr").filter(has=self.page.locator("th", has_text=row_name))
        return row.locator("td").inner_text()