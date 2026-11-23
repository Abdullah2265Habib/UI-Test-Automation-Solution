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
    loaded_marker = "page-title-cart"

    # ---- setup shortcut ------------------------------------------------------
    def seed(self, items: list[dict], coupon: str | None = None) -> "CartPage":
        """Put items straight into the app's localStorage cart (fast test setup)."""
        self.page.evaluate(
            "([items, coupon]) => {"
            " localStorage.setItem('novastore_cart_items', items);"
            " if (coupon) localStorage.setItem('novastore_applied_coupon', coupon);"
            " else localStorage.removeItem('novastore_applied_coupon'); }",
            [json.dumps(items), coupon],
        )
        return self

    # ---- actions -------------------------------------------------------------
    def increase(self, product_id: int) -> "CartPage":
        self.tid(f"btn-increase-qty-{product_id}").click()
        return self

    def decrease(self, product_id: int) -> "CartPage":
        self.tid(f"btn-decrease-qty-{product_id}").click()
        return self

    def remove(self, product_id: int) -> "CartPage":
        self.tid(f"btn-remove-item-{product_id}").click()
        return self

    def clear(self) -> "CartPage":
        # The app asks window.confirm(); accept it.
        self.page.once("dialog", lambda dialog: dialog.accept())
        self.tid("btn-clear-cart").click()
        return self

    def apply_coupon(self, code: str) -> "CartPage":
        self.tid("input-coupon").fill(code)
        self.tid("btn-apply-coupon").click()
        return self

    def proceed_to_checkout(self):
        from .checkout_page import CheckoutPage

        self.tid("btn-proceed-checkout").click()
        checkout = CheckoutPage(self.page)
        checkout.expect_loaded()
        return checkout

    # ---- reads ---------------------------------------------------------------
    def quantity(self, product_id: int) -> int:
        return int(self.tid(f"input-qty-{product_id}").input_value())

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

    def stored_state(self) -> dict:
        """The cart and coupon exactly as the app stored them."""
        state = self.page.evaluate(
            "() => ({ items: localStorage.getItem('novastore_cart_items'),"
            " coupon: localStorage.getItem('novastore_applied_coupon') })")
        return {"items": json.loads(state["items"] or "[]"), "coupon": state["coupon"] or ""}

    # ---- checks --------------------------------------------------------------
    def expect_quantity(self, product_id: int, qty: int) -> None:
        expect(self.tid(f"input-qty-{product_id}")).to_have_value(str(qty))

    def expect_item_present(self, product_id: int) -> None:
        expect(self.tid(f"cart-item-{product_id}")).to_be_visible()

    def expect_title_present(self, title: str) -> None:
        rows = self.tid("cart-items-list").locator("[data-testid^='cart-item-title-']")
        expect(rows.filter(has_text=title)).to_have_count(1)

    def expect_item_absent(self, product_id: int) -> None:
        expect(self.tid(f"cart-item-{product_id}")).to_have_count(0)

    def expect_empty(self) -> None:
        expect(self.tid("empty-cart-message")).to_be_visible()

    def expect_coupon_feedback(self, text: str) -> None:
        expect(self.tid("coupon-feedback")).to_have_text(text)

    def expect_discount(self, name: str | None) -> None:
        """name=None means no discount row should show."""
        row = self.tid("cart-discount-row")
        if name:
            expect(row).to_be_visible()
            expect(row).to_contain_text(name)
        else:
            expect(row).to_be_hidden()

    def expect_shipping(self, amount: str) -> None:
        expect(self.tid("cart-shipping")).to_have_text(amount)

    def expect_total(self, amount: float) -> None:
        expect(self.tid("cart-total")).to_have_text(f"${amount:.2f}")
