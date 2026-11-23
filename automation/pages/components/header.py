"""HeaderComponent: the site header that appears on every page.

A component object is the Page Object Model applied to a part of a page that
repeats across pages. Every page object owns one (``page_object.header``), so
header locators and actions are written once instead of on every page.
"""
from __future__ import annotations

from typing import TYPE_CHECKING

from playwright.sync_api import Locator, Page, expect

if TYPE_CHECKING:  # imported only for type hints, avoiding circular imports
    from pages.cart_page import CartPage
    from pages.login_page import LoginPage

NAV_LINKS = {"Home": "nav-link-home", "Products": "nav-link-products", "Contact": "nav-link-contact"}


class HeaderComponent:
    def __init__(self, page: Page):
        self.page = page

    # ---- locators ---------------------------------------------------------
    @property
    def brand(self) -> Locator:
        return self.page.get_by_test_id("nav-brand")

    @property
    def cart_count(self) -> Locator:
        return self.page.get_by_test_id("nav-cart-count")

    @property
    def signed_in_name(self) -> Locator:
        return self.page.get_by_test_id("user-logged-in-name")

    @property
    def sign_in_link(self) -> Locator:
        return self.page.get_by_test_id("nav-btn-login")

    @property
    def logout_button(self) -> Locator:
        return self.page.get_by_test_id("btn-logout")

    # ---- actions (each returns the page object it lands on) ----------------
    def go_to(self, link: str):
        """Follow a main-nav link by its visible name: Home, Products or Contact."""
        from pages.contact_page import ContactPage
        from pages.home_page import HomePage
        from pages.products_page import ProductsPage

        self.page.get_by_test_id(NAV_LINKS[link]).click()
        target = {"Home": HomePage, "Products": ProductsPage, "Contact": ContactPage}[link](self.page)
        target.expect_loaded()
        return target

    def go_to_cart(self) -> "CartPage":
        from pages.cart_page import CartPage

        self.page.get_by_test_id("nav-btn-cart").click()
        cart = CartPage(self.page)
        cart.expect_loaded()
        return cart

    def go_to_sign_in(self) -> "LoginPage":
        from pages.login_page import LoginPage

        self.sign_in_link.click()
        login = LoginPage(self.page)
        login.expect_loaded()
        return login

    def logout(self) -> None:
        self.logout_button.click()

    # ---- checks ------------------------------------------------------------
    def expect_cart_count(self, count: int) -> None:
        expect(self.cart_count).to_have_text(str(count))

    def expect_signed_in_as(self, name: str) -> None:
        expect(self.signed_in_name).to_have_text(name)
        expect(self.logout_button).to_be_visible()

    def expect_signed_out(self) -> None:
        expect(self.sign_in_link).to_be_visible()
        expect(self.signed_in_name).to_have_count(0)
