from __future__ import annotations

from playwright.sync_api import expect

from .base_page import BasePage


class HomePage(BasePage):
    path = "/index.html"

    def add_featured_deal_to_cart(self) -> None:
        self.tid("hero-btn-add-to-cart").click()

    def featured_cards(self):
        return self.tid("featured-products-grid").locator("[data-testid^='product-card-']")

    def expect_featured_count(self, count: int) -> None:
        expect(self.featured_cards()).to_have_count(count)

    def subscribe(self, email: str) -> None:
        self.tid("input-newsletter-email").fill(email)
        self.tid("btn-newsletter-submit").click()

    def expect_newsletter_feedback(self, text: str) -> None:
        expect(self.tid("newsletter-feedback")).to_contain_text(text)
