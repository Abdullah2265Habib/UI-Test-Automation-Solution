"""Page-object fixtures and the steps shared by several features."""
from __future__ import annotations

import json

import pytest
from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, then

from config import settings
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

COUPON_RULES = {"SAVE10": ("percent", 0.10), "TESTQA": ("fixed", 25.00)}


# ---------------------------------------------------------------- page objects
@pytest.fixture
def home_page(page: Page) -> HomePage:
    return HomePage(page)


@pytest.fixture
def login_page(page: Page) -> LoginPage:
    return LoginPage(page)


@pytest.fixture
def products_page(page: Page) -> ProductsPage:
    return ProductsPage(page)


@pytest.fixture
def cart_page(page: Page) -> CartPage:
    return CartPage(page)


@pytest.fixture
def checkout_page(page: Page) -> CheckoutPage:
    return CheckoutPage(page)


@pytest.fixture
def contact_page(page: Page) -> ContactPage:
    return ContactPage(page)


# ---------------------------------------------------------------- shared Given
@given("I open the home page")
def open_home(home_page: HomePage):
    home_page.open()


@given(parsers.parse("my cart contains:"))
def cart_contains(page: Page, cart_page: CartPage, datatable, ctx):
    headers, *rows = datatable
    items = []
    for row in rows:
        record = dict(zip(headers, row))
        items.append({"id": int(record["id"]), "title": record["title"], "price": float(record["price"]),
                      "category": record["category"], "quantity": int(record["quantity"])})
    if not page.url.startswith(settings.BASE_URL):
        HomePage(page).open()  # localStorage is per origin: be on the app first
    cart_page.seed(items)
    ctx["cart_items"] = items


@given("I open the cart")
def open_cart(cart_page: CartPage):
    cart_page.open()


# ---------------------------------------------------------------- shared Then
@then(parsers.parse("the cart badge shows {count:d}"))
def cart_badge(home_page: HomePage, count: int):
    home_page.expect_cart_count(count)


@then(parsers.parse('a "{kind}" toast says "{text}"'))
def toast_says(home_page: HomePage, kind: str, text: str):
    home_page.expect_toast(kind, text)


@then("the cart totals are calculated correctly")
def totals_correct(page: Page, cart_page: CartPage):
    """Recompute the expected totals from the app's stored cart and compare with the page."""
    state = page.evaluate(
        "() => ({ items: localStorage.getItem('novastore_cart_items'),"
        " coupon: localStorage.getItem('novastore_applied_coupon') })")
    items = json.loads(state["items"] or "[]")
    subtotal = sum(i["price"] * i["quantity"] for i in items)
    shipping = 0.0 if subtotal == 0 or subtotal >= 50 else 10.0
    tax = subtotal * 0.10
    discount = 0.0
    rule = COUPON_RULES.get((state["coupon"] or "").upper())
    if rule:
        discount = subtotal * rule[1] if rule[0] == "percent" else min(subtotal, rule[1])
    expected = {"subtotal": subtotal, "shipping": shipping, "tax": tax, "discount": discount,
                "total": max(0.0, subtotal + shipping + tax - discount)}
    expect(page.get_by_test_id("cart-total")).to_have_text(f"${expected['total']:.2f}")
    shown = cart_page.totals()
    for key, value in expected.items():
        assert round(shown[key], 2) == round(value, 2), f"{key}: page shows {shown[key]}, expected {value:.2f}"
