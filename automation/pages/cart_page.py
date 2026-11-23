from __future__ import annotations

import json

from playwright.sync_api import expect

from .base_page import BasePage


def money(text: str) -> float:
    text = text.strip()
    if text.upper() == "FREE":
        return 0.0
    return float(text.replace("$", "").replace(",", "").replace("-", ""))


class CartPage(BasePage):
    path = "/cart.html"

    def seed(self, items: list[dict], coupon: str | None = None) -> None:
        """Put items straight into the app's localStorage cart (fast test setup)."""
        self.page.evaluate(
            "([items, coupon]) => {"
            " localStorage.setItem('novastore_cart_items', items);"
            " if (coupon) localStorage.setItem('novastore_applied_coupon', coupon);"
            " else localStorage.removeItem('novastore_applied_coupon'); }",
            [json.dumps(items), coupon],
        )

    def increase(self, product_id: int) -> None:
        self.tid(f"btn-increase-qty-{product_id}").click()

    def decrease(self, product_id: int) -> None:
        self.tid(f"btn-decrease-qty-{product_id}").click()

    def remove(self, product_id: int) -> None:
        self.tid(f"btn-remove-item-{product_id}").click()

    def clear(self) -> None:
        # The app asks window.confirm(); accept it.
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.tid("btn-clear-cart").click()

    def apply_coupon(self, code: str) -> None:
        self.tid("input-coupon").fill(code)
        self.tid("btn-apply-coupon").click()

    def proceed_to_checkout(self) -> None:
        self.tid("btn-proceed-checkout").click()

    # ---- reads -------------------------------------------------------------
    def quantity(self, product_id: int) -> int:
        return int(self.tid(f"input-qty-{product_id}").input_value())

    def expect_quantity(self, product_id: int, qty: int) -> None:
        expect(self.tid(f"input-qty-{product_id}")).to_have_value(str(qty))

    def expect_item_absent(self, product_id: int) -> None:
        expect(self.tid(f"cart-item-{product_id}")).to_have_count(0)

    def expect_empty(self) -> None:
        expect(self.tid("empty-cart-message")).to_be_visible()

    def expect_coupon_feedback(self, text: str) -> None:
        expect(self.tid("coupon-feedback")).to_have_text(text)

    def totals(self) -> dict[str, float]:
        out = {
            "subtotal": money(self.tid("cart-subtotal").inner_text()),
            "shipping": money(self.tid("cart-shipping").inner_text()),
            "tax": money(self.tid("cart-tax").inner_text()),
            "total": money(self.tid("cart-total").inner_text()),
            "discount": 0.0,
        }
        if self.tid("cart-discount-row").is_visible():
            out["discount"] = money(self.tid("cart-discount").inner_text())
        return out
