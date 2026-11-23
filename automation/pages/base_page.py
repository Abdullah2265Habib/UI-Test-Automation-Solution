"""BasePage: what every page object inherits.

Page Object Model rules followed across pages/:
  1. Locators live only in page objects. Step definitions never use a selector.
  2. Locators use data-testid (Playwright's get_by_test_id), which survives
     restyling and copy changes.
  3. Actions that move to another page return that page's object, so a journey
     reads as a chain:  products.add_to_cart(2); cart = products.header.go_to_cart()
  4. Checks (expect_*) live next to the elements they check and rely on
     Playwright's auto-retrying expect(), so no test needs sleep().
  5. Shared parts of the UI are component objects (HeaderComponent).
"""
from __future__ import annotations

import logging
import re

from playwright.sync_api import Locator, Page, expect

from config import settings

from .components.header import HeaderComponent

log = logging.getLogger(__name__)


class BasePage:
    #: URL path of the page, relative to BASE_URL
    path = "/index.html"
    #: data-testid of an element that proves this page has loaded
    loaded_marker = "nav-brand"

    def __init__(self, page: Page):
        self.page = page
        self.header = HeaderComponent(page)

    # ---- navigation ------------------------------------------------------
    def open(self, query: str = ""):
        url = f"{settings.BASE_URL}{self.path}{query}"
        log.info("Open %s", url)
        self.page.goto(url, wait_until="domcontentloaded")
        self.expect_loaded()
        return self

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(re.escape(self.path)))
        expect(self.tid(self.loaded_marker)).to_be_visible()

    def tid(self, test_id: str) -> Locator:
        """Locator by data-testid. Used inside page objects only."""
        return self.page.get_by_test_id(test_id)

    # ---- shortcuts kept for readability in steps ----------------------------
    @property
    def cart_count(self) -> Locator:
        return self.header.cart_count

    def expect_cart_count(self, count: int) -> None:
        self.header.expect_cart_count(count)

    # ---- toasts ------------------------------------------------------------
    def expect_toast(self, kind: str, contains: str) -> None:
        expect(self.tid(f"toast-{kind}").last).to_contain_text(contains)

    # ---- browser storage (the app keeps auth and cart in localStorage) -----
    def reset_storage(self) -> None:
        self.page.evaluate("() => { localStorage.clear(); sessionStorage.clear(); }")

    def stored_cart(self) -> str | None:
        return self.page.evaluate("() => localStorage.getItem('novastore_cart_items')")
