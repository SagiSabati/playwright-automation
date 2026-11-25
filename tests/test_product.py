import re

from playwright.sync_api import expect


def test_first_product_page_shows_details(catalogue, product):
    catalogue.open_product(0)
    expect(product.title).to_have_text("A Light in the Attic")
    expect(product.price).to_have_text(re.compile(r"^£\d+\.\d{2}$"))  # like £51.77
    expect(product.breadcrumb).to_contain_text("Poetry")
    assert len(product.info("UPC")) == 16  # every UPC here is 16 characters