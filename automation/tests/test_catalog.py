"""Step definitions for features/catalog.feature."""
from __future__ import annotations

from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.products_page import ProductsPage

scenarios("catalog.feature")


@given("I open the product catalogue")
def open_catalogue(products_page: ProductsPage):
    products_page.open()


@then(parsers.parse("the catalogue shows {count:d} products"))
def catalogue_count(products_page: ProductsPage, count: int):
    products_page.expect_count(count)


@when(parsers.parse('I search for the "{search}" term from "{source}"'))
def search_from_source(products_page: ProductsPage, data_manager, search: str, source: str):
    products_page.search(data_manager.get("searches", search, source)["term"])


@then(parsers.parse('the search result matches the expectation for "{search}" in "{source}"'))
def search_result(products_page: ProductsPage, data_manager, search: str, source: str):
    row = data_manager.get("searches", search, source)
    count = int(row["expected_count"])
    products_page.expect_count(count)
    if count == 0:
        products_page.expect_empty_state()
    else:
        assert products_page.titles()[0] == row["expected_first"]


@when(parsers.parse('I filter by the "{category}" category'))
def filter_category(products_page: ProductsPage, category: str):
    products_page.filter_category(category)


@then(parsers.parse('every product shown is in the "{category}" category'))
def all_in_category(products_page: ProductsPage, category: str):
    categories = products_page.categories()
    assert categories and all(c == category for c in categories), categories


@when(parsers.parse('I sort the catalogue by "{option}"'))
def sort_by(products_page: ProductsPage, option: str):
    products_page.sort_by(option)


@then(parsers.parse("the products are ordered by {order}"))
def ordered_by(products_page: ProductsPage, order: str):
    expect(products_page.cards).to_have_count(10)
    if order.endswith("price"):
        values = products_page.prices()
        assert values == sorted(values, reverse=order.startswith("descending")), values
    else:
        values = products_page.titles()
        assert values == sorted(values, key=str.lower, reverse=order.startswith("descending")), values


@when(parsers.parse("I set the maximum price to {value:d}"))
def max_price(products_page: ProductsPage, value: int):
    products_page.set_max_price(value)
    expect(products_page.tid("price-range-display")).to_have_text(f"${value}")


@when("I keep only in-stock items")
def in_stock(products_page: ProductsPage):
    products_page.in_stock_only()


@when("I keep only free-shipping items")
def free_shipping(products_page: ProductsPage):
    products_page.free_shipping_only()


@then(parsers.parse("every product shown costs at most {value:d}"))
def max_cost(products_page: ProductsPage, value: int):
    assert all(p <= value for p in products_page.prices())


@then(parsers.parse("the add to cart button for product {product_id:d} is disabled"))
def add_disabled(products_page: ProductsPage, product_id: int):
    products_page.expect_add_disabled(product_id)


@when(parsers.parse('I search for "{term}"'))
def search_literal(products_page: ProductsPage, term: str):
    products_page.search(term)


@then("the empty catalogue message is shown")
def empty_message(products_page: ProductsPage):
    products_page.expect_empty_state()


@when("I reset all filters")
def reset(products_page: ProductsPage):
    products_page.reset_filters()


@when(parsers.parse("I open quick view for product {product_id:d}"))
def quick_view(products_page: ProductsPage, product_id: int):
    products_page.open_quick_view(product_id)


@when("I add the product from quick view")
def add_from_modal(products_page: ProductsPage):
    products_page.add_from_quick_view()
    expect(products_page.tid("modal-quick-view")).to_be_hidden()
