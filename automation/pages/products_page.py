from __future__ import annotations

from playwright.sync_api import expect

from .base_page import BasePage


class ProductsPage(BasePage):
    path = "/products.html"

    @property
    def cards(self):
        return self.tid("catalog-products-grid").locator("[data-testid^='product-card-']")

    def search(self, term: str) -> None:
        self.tid("input-search").fill(term)
        self.tid("btn-search").click()

    def filter_category(self, category: str) -> None:
        self.tid("select-category").select_option(category)

    def sort_by(self, value: str) -> None:
        self.tid("select-sort").select_option(value)

    def set_max_price(self, value: int) -> None:
        self.tid("range-price").fill(str(value))

    def in_stock_only(self) -> None:
        self.tid("checkbox-in-stock").check()

    def free_shipping_only(self) -> None:
        self.tid("checkbox-free-shipping").check()

    def reset_filters(self) -> None:
        self.tid("btn-reset-filters").click()

    def add_to_cart(self, product_id: int) -> None:
        self.tid(f"btn-add-to-cart-{product_id}").click()

    def open_quick_view(self, product_id: int) -> None:
        self.tid(f"btn-quick-view-{product_id}").click()
        expect(self.tid("modal-quick-view")).to_be_visible()

    def add_from_quick_view(self) -> None:
        self.tid("modal-btn-add-to-cart").click()

    def close_quick_view(self) -> None:
        self.tid("btn-close-modal").click()

    # ---- reads -------------------------------------------------------------
    def expect_count(self, count: int) -> None:
        expect(self.tid("products-count")).to_have_text(str(count))
        expect(self.cards).to_have_count(count)

    def titles(self) -> list[str]:
        return self.tid("catalog-products-grid").locator(".product-title").all_inner_texts()

    def prices(self) -> list[float]:
        texts = self.tid("catalog-products-grid").locator(".product-price").all_inner_texts()
        return [float(t.replace("$", "").replace(",", "")) for t in texts]

    def categories(self) -> list[str]:
        return self.tid("catalog-products-grid").locator(".product-category").all_inner_texts()

    def expect_empty_state(self) -> None:
        expect(self.tid("no-products-found")).to_be_visible()

    def expect_add_disabled(self, product_id: int) -> None:
        expect(self.tid(f"btn-add-to-cart-{product_id}")).to_be_disabled()
