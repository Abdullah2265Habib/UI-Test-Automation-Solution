"""BasePage: what every page object shares (navigation, header, toasts).

Locators use Playwright's get_by_test_id, which reads the app's data-testid
attributes. Those ids are a contract with the app, so a restyle or a text
change does not break the suite.
"""
from __future__ import annotations

import logging

from playwright.sync_api import Locator, Page, expect

from config import settings

log = logging.getLogger(__name__)


class BasePage:
    path = "/index.html"

    def __init__(self, page: Page):
        self.page = page

    # ---- navigation ------------------------------------------------------
    def open(self, query: str = "") -> "BasePage":
        url = f"{settings.BASE_URL}{self.path}{query}"
        log.info("Open %s", url)
        self.page.goto(url, wait_until="domcontentloaded")
        return self

    def tid(self, test_id: str) -> Locator:
        return self.page.get_by_test_id(test_id)

    # ---- shared header ----------------------------------------------------
    @property
    def cart_count(self) -> Locator:
        return self.tid("nav-cart-count")

    @property
    def logged_in_name(self) -> Locator:
        return self.tid("user-logged-in-name")

    def go_to_cart(self) -> None:
        self.tid("nav-btn-cart").click()

    def logout(self) -> None:
        self.tid("btn-logout").click()

    def expect_cart_count(self, count: int) -> None:
        expect(self.cart_count).to_have_text(str(count))

    # ---- toasts ------------------------------------------------------------
    def expect_toast(self, kind: str, contains: str) -> None:
        expect(self.tid(f"toast-{kind}").last).to_contain_text(contains)

    # ---- browser storage (the app keeps auth and cart in localStorage) -----
    def reset_storage(self) -> None:
        self.page.evaluate("() => { localStorage.clear(); sessionStorage.clear(); }")
