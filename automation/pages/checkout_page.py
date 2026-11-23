from __future__ import annotations

import re

from playwright.sync_api import expect

from .base_page import BasePage

SHIPPING_FIELDS = {
    "first_name": "input-first-name",
    "last_name": "input-last-name",
    "email": "input-shipping-email",
    "phone": "input-shipping-phone",
    "address": "input-shipping-address",
    "city": "input-shipping-city",
    "state": "input-shipping-state",
    "zip": "input-shipping-zip",
}
CARD_FIELDS = {
    "card_name": "input-card-name",
    "card_number": "input-card-number",
    "card_expiry": "input-card-expiry",
    "card_cvv": "input-card-cvv",
}


class CheckoutPage(BasePage):
    path = "/checkout.html"

    def fill_shipping(self, customer: dict[str, str]) -> None:
        for field, test_id in SHIPPING_FIELDS.items():
            self.tid(test_id).fill(customer.get(field, ""))
        if customer.get("country"):
            self.tid("select-shipping-country").select_option(customer["country"])

    def choose_payment(self, method: str) -> None:
        self.tid(f"radio-payment-{method}").check(force=True)  # the radio is visually hidden

    def fill_card(self, customer: dict[str, str]) -> None:
        for field, test_id in CARD_FIELDS.items():
            self.tid(test_id).fill(customer.get(field, ""))

    def place_order(self) -> None:
        self.tid("btn-place-order").click()

    # ---- reads -------------------------------------------------------------
    def expect_confirmation(self, full_name: str, payment_label: str) -> str:
        expect(self.tid("order-success-screen")).to_be_visible()
        expect(self.tid("confirmed-customer-name")).to_have_text(full_name)
        expect(self.tid("confirmed-payment-method")).to_have_text(payment_label)
        order_id = self.tid("confirmed-order-id").inner_text()
        assert re.fullmatch(r"ORD-\d{5}", order_id), f"Unexpected order id {order_id!r}"
        return order_id

    def expect_error_alert(self) -> None:
        expect(self.tid("checkout-error-alert")).to_be_visible()

    def expect_field_error(self, test_id: str, text: str) -> None:
        expect(self.tid(test_id)).to_have_text(text)

    def expect_payment_note(self, text: str) -> None:
        expect(self.tid("payment-info-note")).to_contain_text(text)
