"""Step definitions for features/checkout.feature."""
from __future__ import annotations

from pytest_bdd import given, parsers, scenarios, then, when

from pages.checkout_page import CheckoutPage

scenarios("checkout.feature")


@given("I open the checkout page")
def open_checkout(checkout_page: CheckoutPage):
    checkout_page.open()


@when(parsers.parse('I fill in the shipping details of "{customer}" from "{source}"'))
def fill_shipping(checkout_page: CheckoutPage, data_manager, customer: str, source: str):
    checkout_page.fill_shipping(data_manager.get("customers", customer, source))


@when(parsers.parse('I pay as "{customer}" from "{source}" specifies'))
def pay(checkout_page: CheckoutPage, data_manager, customer: str, source: str):
    row = data_manager.get("customers", customer, source)
    checkout_page.choose_payment(row["payment"])
    if row["payment"] == "card":
        checkout_page.fill_card(row)


@when("I place the order")
def place_order(checkout_page: CheckoutPage):
    checkout_page.place_order()


@then(parsers.parse('the order is confirmed for "{customer}" from "{source}"'))
def order_confirmed(checkout_page: CheckoutPage, data_manager, ctx, customer: str, source: str):
    row = data_manager.get("customers", customer, source)
    ctx["order_id"] = checkout_page.expect_confirmation(f"{row['first_name']} {row['last_name']}",
                                                        row["payment_label"])


@then("my cart has been emptied")
def cart_emptied(checkout_page: CheckoutPage):
    stored = checkout_page.page.evaluate("() => localStorage.getItem('novastore_cart_items')")
    assert stored in (None, "[]"), f"Cart still holds {stored}"


@then("the checkout error alert is shown")
def error_alert(checkout_page: CheckoutPage):
    checkout_page.expect_error_alert()


@then("these field errors are shown:")
def field_errors(checkout_page: CheckoutPage, datatable):
    _, *rows = datatable
    for test_id, message in rows:
        checkout_page.expect_field_error(test_id, message)


@when(parsers.parse('I choose the "{method}" payment method'))
def choose_method(checkout_page: CheckoutPage, method: str):
    checkout_page.choose_payment(method)


@then(parsers.parse('the payment note mentions "{text}"'))
def payment_note(checkout_page: CheckoutPage, text: str):
    checkout_page.expect_payment_note(text)
