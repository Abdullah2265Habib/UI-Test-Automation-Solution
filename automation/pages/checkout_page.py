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
    loaded_marker = "checkout-stepper"

    # ---- actions -------------------------------------------------------------
    def fill_shipping(self, customer: dict[str, str]) -> "CheckoutPage":
        for field, test_id in SHIPPING_FIELDS.items():
            self.tid(test_id).fill(customer.get(field, ""))
        if customer.get("country"):
            self.tid("select-shipping-country").select_option(customer["country"])
        return self

    def choose_payment(self, method: str) -> "CheckoutPage":
        self.tid(f"radio-payment-{method}").check(force=True)  # the radio is visually hidden
        return self

    def fill_card(self, customer: dict[str, str]) -> "CheckoutPage":
        for field, test_id in CARD_FIELDS.items():
            self.tid(test_id).fill(customer.get(field, ""))
        return self

    def pay_as(self, customer: dict[str, str]) -> "CheckoutPage":
        """Choose the customer's payment method and fill card details when needed."""
        self.choose_payment(customer["payment"])
        if customer["payment"] == "card":
            self.fill_card(customer)
        return self

    def place_order(self) -> "CheckoutPage":
        self.tid("btn-place-order").click()
        return self

    # ---- checks --------------------------------------------------------------
    def expect_confirmation(self, full_name: str, payment_label: str) -> str:
        """Check the confirmation screen; returns the generated order id."""
        expect(self.tid("order-success-screen")).to_be_visible()
        expect(self.tid("confirmed-customer-name")).to_have_text(full_name)
        expect(self.tid("confirmed-payment-method")).to_have_text(payment_label)
        order_id = self.tid("confirmed-order-id").inner_text()
        assert re.fullmatch(r"ORD-\d{5}", order_id), f"Unexpected order id {order_id!r}"
        return order_id

    def expect_delivery_address(self, customer: dict[str, str]) -> None:
        """The confirmation repeats the address as 'street, city, province zip, country'."""
        expected = (f"{customer['address']}, {customer['city']}, {customer['state']} "
                    f"{customer['zip']}, {customer['country']}")
        expect(self.tid("confirmed-address")).to_have_text(expected)

    def expect_order_total(self, amount: float) -> None:
        expect(self.tid("confirmed-order-total")).to_have_text(f"${amount:.2f}")

    def expect_summary_total(self, amount: float) -> None:
        expect(self.tid("checkout-total")).to_have_text(f"${amount:.2f}")

    def expect_prefilled(self, email: str) -> None:
        expect(self.tid("input-shipping-email")).to_have_value(email)

    def expect_error_alert(self) -> None:
        expect(self.tid("checkout-error-alert")).to_be_visible()

    def expect_field_error(self, test_id: str, text: str) -> None:
        expect(self.tid(test_id)).to_have_text(text)

    def expect_payment_note(self, text: str) -> None:
        expect(self.tid("payment-info-note")).to_contain_text(text)

    def expect_cart_emptied(self) -> None:
        stored = self.stored_cart()
        assert stored in (None, "[]"), f"Cart still holds {stored}"
