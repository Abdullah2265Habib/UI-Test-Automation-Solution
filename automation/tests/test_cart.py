"""Step definitions for features/cart.feature."""
from __future__ import annotations

from pytest_bdd import parsers, scenarios, then, when

from pages.cart_page import CartPage

scenarios("cart.feature")





@when(parsers.parse('I apply the "{coupon}" coupon from "{source}"'))
def apply_coupon(cart_page: CartPage, data_manager, ctx, coupon: str, source: str):
    row = data_manager.get("coupons", coupon, source)
    ctx["coupon"] = row
    cart_page.apply_coupon(row["code"])


@

@when("I clear the cart")
def clear_cart(cart_page: CartPage):
    cart_page.clear()


@then("the empty cart message is shown")
def empty_cart(cart_page: CartPage):
    cart_page.expect_empty()
