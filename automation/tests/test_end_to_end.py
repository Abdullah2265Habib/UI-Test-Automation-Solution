"""Step definitions for features/end_to_end.feature.

The journeys keep the *current* page object in ``ctx["page"]``. Each action
that moves to another page returns the next page object (Page Object Model
navigation), and the next step carries on from it.
"""
from __future__ import annotations

import time

from pytest_bdd import given, parsers, scenarios, then, when

from pages.base_page import BasePage
from pages.contact_page import ContactPage
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

from .conftest import expected_totals

scenarios("end_to_end.feature")

PAGES = {"Home": HomePage, "Products": ProductsPage, "Contact": ContactPage}


@given(parsers.parse('I am signed in as the "{account}" user from "{source}"'))
def signed_in(login_page: LoginPage, data_manager, ctx, account: str, source: str):
    user = data_manager.get("users", account, source)
    ctx["page"] = login_page.open().login_successfully(user["username"], user["password"])
    ctx["page"].header.expect_signed_in_as(user["full_name"])


@when(parsers.parse('I search the catalogue for "{term}"'))
def search_catalogue(ctx, term: str):
    products: ProductsPage = ctx["page"]
    products.search(term)


@when(parsers.parse('I open the "{slug}" department'))
def open_department(home_page: HomePage, ctx, slug: str):
    ctx["page"] = home_page.open_department(slug)


@then(parsers.parse('only "{category}" products are listed'))
def only_category(ctx, category: str):
    products: ProductsPage = ctx["page"]
    products.expect_category_selected(category)
    categories = products.categories()
    assert categories and set(categories) == {category}, categories


@when(parsers.parse('I add "{title}" to my cart'))
def add_title(page, ctx, title: str):
    products = ctx.get("page")
    if not isinstance(products, ProductsPage):
        products = ProductsPage(page)
    products.add_by_title(title)
    products.expect_toast("success", title)


@when("I open my cart from the header")
def open_cart_from_header(page, ctx):
    current: BasePage = ctx.get("page") or ProductsPage(page)
    ctx["page"] = current.header.go_to_cart()


@then(parsers.parse('"{title}" is in my cart'))
def title_in_cart(ctx, title: str):
    ctx["page"].expect_title_present(title)


@when(parsers.parse('I apply the "{coupon}" promo code from "{source}"'))
def apply_promo(data_manager, ctx, coupon: str, source: str):
    row = data_manager.get("coupons", coupon, source)
    ctx["page"].apply_coupon(row["code"]).expect_coupon_feedback(row["feedback"])


@when("I proceed to checkout")
def proceed(ctx):
    cart = ctx["page"]
    state = cart.stored_state()
    ctx["cart_total"] = expected_totals(state["items"], state["coupon"])["total"]
    ctx["page"] = cart.proceed_to_checkout()
    ctx["page"].expect_summary_total(ctx["cart_total"])


@then(parsers.parse('the checkout email is pre-filled with "{email}"'))
def email_prefilled(ctx, email: str):
    ctx["page"].expect_prefilled(email)


@when(parsers.parse('I complete checkout as "{customer}" from "{source}"'))
def complete_checkout(data_manager, ctx, customer: str, source: str):
    row = data_manager.get("customers", customer, source)
    ctx["customer"] = row
    ctx["page"].fill_shipping(row).pay_as(row).place_order()


@then("my order is confirmed for the amount shown in the cart")
def order_confirmed(ctx):
    checkout = ctx["page"]
    row = ctx["customer"]
    ctx["order_id"] = checkout.expect_confirmation(f"{row['first_name']} {row['last_name']}", row["payment_label"])
    checkout.expect_delivery_address(row)
    checkout.expect_order_total(ctx["cart_total"])
    checkout.expect_cart_emptied()


# ---- account journey ---------------------------------------------------------
@when("I go to the sign-in page from the header")
def go_to_sign_in(page, ctx):
    current: BasePage = ctx.get("page") or HomePage(page)
    ctx["page"] = current.header.go_to_sign_in()


@when(parsers.parse('I register a new account named "{name}"'))
def register_new(ctx, name: str):
    email = f"{name.split()[0].lower()}.{int(time.time() * 1000)}@example.pk"
    ctx["account"] = {"name": name, "email": email, "password": "Welcome123!"}
    login: LoginPage = ctx["page"]
    login.open_register_tab().register(name, email, "Welcome123!", "Welcome123!", accept_terms=True)
    login.expect_alert("success", "Account created successfully! Redirecting...")
    ctx["page"] = ProductsPage(login.page)
    ctx["page"].expect_loaded()


@then(parsers.parse('I am signed in as "{name}"'))
def signed_in_as(ctx, name: str):
    ctx["page"].header.expect_signed_in_as(name)


@when("I sign out")
def sign_out(ctx):
    ctx["page"].header.logout()


@then("I am signed out")
def signed_out(ctx):
    ctx["page"].header.expect_signed_out()


@when("I sign in with the new account's email and password")
def sign_in_new(ctx):
    account = ctx["account"]
    ctx["page"] = ctx["page"].login_successfully(account["email"], account["password"])


# ---- navigation and persistence ---------------------------------------------
@when(parsers.parse('I follow the "{link}" link in the header'))
def follow_link(home_page: HomePage, ctx, link: str):
    current: BasePage = ctx.get("page") or home_page
    ctx["page"] = current.header.go_to(link)


@then(parsers.parse('the "{link}" page is shown'))
def page_shown(ctx, link: str):
    assert isinstance(ctx["page"], PAGES[link])
    ctx["page"].expect_loaded()


@when("I reload the page")
def reload_page(page, ctx):
    page.reload()
    ctx["page"].expect_loaded()
