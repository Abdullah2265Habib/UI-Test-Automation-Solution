"""Step definitions for features/cart.feature."""
from __future__ import annotations

from playwright.sync_api import expect
from pytest_bdd import parsers, scenarios, then, when

from pages.cart_page import CartPage

scenarios("cart.feature")


@when(parsers.parse("I increase the quantity of product {product_id:d}"))
def increase(cart_page: CartPage, product_id: int):
    cart_page.increase(product_id)


@when(parsers.parse("I decrease the quantity of product {product_id:d}"))
def decrease(cart_page: CartPage, product_id: int):
    cart_page.decrease(product_id)


@then(parsers.parse("product {product_id:d} has quantity {qty:d}"))
def has_quantity(cart_page: CartPage, product_id: int, qty: int):
    cart_page.expect_quantity(product_id, qty)


@then(parsers.parse("product {product_id:d} is no longer in the cart"))
def item_removed(cart_page: CartPage, product_id: int):
    cart_page.expect_item_absent(product_id)


@when(parsers.parse('I apply the "{coupon}" coupon from "{source}"'))
def apply_coupon(cart_page: CartPage, data_manager, ctx, coupon: str, source: str):
    row = data_manager.get("coupons", coupon, source)
    ctx["coupon"] = row
    cart_page.apply_coupon(row["code"])


@then(parsers.parse('I see the coupon feedback expected for "{coupon}" in "{source}"'))
def coupon_feedback(cart_page: CartPage, data_manager, coupon: str, source: str):
    row = data_manager.get("coupons", coupon, source)
    cart_page.expect_coupon_feedback(row["feedback"])
    discount_row = cart_page.tid("cart-discount-row")
    if row["valid"] == "yes":
        expect(discount_row).to_be_visible()
        expect(discount_row).to_contain_text(row["discount_name"])
    else:
        expect(discount_row).to_be_hidden()


@then(parsers.parse("the shipping charge is {amount}"))
def shipping_charge(cart_page: CartPage, amount: str):
    expect(cart_page.tid("cart-shipping")).to_have_text(f"${amount}")


@when("I clear the cart")
def clear_cart(cart_page: CartPage):
    cart_page.clear()


@then("the empty cart message is shown")
def empty_cart(cart_page: CartPage):
    cart_page.expect_empty()
