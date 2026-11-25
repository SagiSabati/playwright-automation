import pytest

from pages.catalogue_page import CataloguePage
from pages.product_page import ProductPage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Settings for every browser window: a laptop-sized screen."""
    return {**browser_context_args, "viewport": {"width": 1366, "height": 768}}


@pytest.fixture
def catalogue(page):
    """An already-opened home page, handed to any test that asks for 'catalogue'."""
    return CataloguePage(page).open()


@pytest.fixture
def product(page):
    """A ProductPage helper for the current tab (open a product first)."""
    return ProductPage(page)


import base64
from pathlib import Path


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """After each test: if it failed, add a screenshot of the page to the HTML report."""
    outcome = yield
    report = outcome.get_result()
    page = item.funcargs.get("page")
    if report.when == "call" and report.failed and page:
        Path("reports").mkdir(exist_ok=True)
        png = page.screenshot(full_page=True)
        extras = getattr(report, "extras", [])
        from pytest_html import extras as html_extras
        extras.append(html_extras.png(base64.b64encode(png).decode()))
        report.extras = extras