from __future__ import annotations

from playwright.sync_api import Locator, expect

from .base_page import BasePage


class ProductsPage(BasePage):
    path = "/products.html"
    loaded_marker = "page-title-products"

    @property
    def cards(self) -> Locator:
        return self.tid("catalog-products-grid").locator("[data-testid^='product-card-']")

    # ---- actions -------------------------------------------------------------
    def search(self, term: str) -> "ProductsPage":
        self.tid("input-search").fill(term)
        self.tid("btn-search").click()
        return self

    def filter_category(self, category: str) -> "ProductsPage":
        self.tid("select-category").select_option(category)
        return self

    def sort_by(self, value: str) -> "ProductsPage":
        self.tid("select-sort").select_option(value)
        return self

    def set_max_price(self, value: int) -> "ProductsPage":
        self.tid("range-price").fill(str(value))
        expect(self.tid("price-range-display")).to_have_text(f"${value}")
        return self

    def in_stock_only(self) -> "ProductsPage":
        self.tid("checkbox-in-stock").check()
        return self

    def free_shipping_only(self) -> "ProductsPage":
        self.tid("checkbox-free-shipping").check()
        return self

    def reset_filters(self) -> "ProductsPage":
        self.tid("btn-reset-filters").click()
        return self

    def add_to_cart(self, product_id: int) -> "ProductsPage":
        self.tid(f"btn-add-to-cart-{product_id}").click()
        return self

    def add_by_title(self, title: str) -> "ProductsPage":
        """Add the product whose card shows this exact title."""
        card = self.cards.filter(has=self.page.get_by_text(title, exact=True))
        expect(card).to_have_count(1)
        card.locator(".btn-add-cart").click()
        return self

    def open_quick_view(self, product_id: int) -> "ProductsPage":
        self.tid(f"btn-quick-view-{product_id}").click()
        expect(self.tid("modal-quick-view")).to_be_visible()
        return self

    def add_from_quick_view(self) -> "ProductsPage":
        self.tid("modal-btn-add-to-cart").click()
        expect(self.tid("modal-quick-view")).to_be_hidden()
        return self

    def close_quick_view(self) -> "ProductsPage":
        self.tid("btn-close-modal").click()
        expect(self.tid("modal-quick-view")).to_be_hidden()
        return self

    # ---- reads ---------------------------------------------------------------
    def titles(self) -> list[str]:
        return self.tid("catalog-products-grid").locator(".product-title").all_inner_texts()

    def prices(self) -> list[float]:
        texts = self.tid("catalog-products-grid").locator(".product-price").all_inner_texts()
        return [float(t.replace("$", "").replace(",", "")) for t in texts]

    def categories(self) -> list[str]:
        return self.tid("catalog-products-grid").locator(".product-category").all_inner_texts()

    # ---- checks --------------------------------------------------------------
    def expect_count(self, count: int) -> None:
        expect(self.tid("products-count")).to_have_text(str(count))
        expect(self.cards).to_have_count(count)

    def expect_empty_state(self) -> None:
        expect(self.tid("no-products-found")).to_be_visible()

    def expect_add_disabled(self, product_id: int) -> None:
        expect(self.tid(f"btn-add-to-cart-{product_id}")).to_be_disabled()

    def expect_category_selected(self, category: str) -> None:
        expect(self.tid("select-category")).to_have_value(category)
