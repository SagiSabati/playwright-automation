from playwright.sync_api import Locator, Page


class BasePage:
    """Abilities every page shares. Other page classes inherit from this one."""

    path = "/"  # each page class sets its own path

    def __init__(self, page: Page):
        self.page = page  # the browser tab Playwright gives us

    def open(self):
        """Go to this page (relative to the base URL) and wait for it to load."""
        self.page.goto(self.path)
        return self

    def click_and_wait_for_new_page(self, link: Locator):
        """Click a link, then wait until the browser has moved to a different URL."""
        old_url = self.page.url
        link.click()
        self.page.wait_for_url(lambda url: url != old_url)
        