from __future__ import annotations

from playwright.sync_api import Locator, expect

from .base_page import BasePage


class HomePage(BasePage):
    path = "/index.html"
    loaded_marker = "hero-heading"

    def featured_cards(self) -> Locator:
        return self.tid("featured-products-grid").locator("[data-testid^='product-card-']")

    def add_featured_deal_to_cart(self) -> "HomePage":
        self.tid("hero-btn-add-to-cart").click()
        return self

    def browse_catalogue(self):
        from .products_page import ProductsPage

        self.tid("hero-btn-shop").click()
        products = ProductsPage(self.page)
        products.expect_loaded()
        return products

    def open_department(self, slug: str):
        """slug: electronics, apparel, home or fitness."""
        from .products_page import ProductsPage

        self.tid(f"dept-link-{slug}").click()
        products = ProductsPage(self.page)
        products.expect_loaded()
        return products

    def subscribe(self, email: str) -> "HomePage":
        self.tid("input-newsletter-email").fill(email)
        self.tid("btn-newsletter-submit").click()
        return self

    # ---- checks ------------------------------------------------------------
    def expect_featured_count(self, count: int) -> None:
        expect(self.featured_cards()).to_have_count(count)

    def expect_newsletter_feedback(self, text: str) -> None:
        expect(self.tid("newsletter-feedback")).to_contain_text(text)
