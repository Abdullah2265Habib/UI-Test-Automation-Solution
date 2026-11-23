"""Step definitions for features/contact_and_home.feature."""
from __future__ import annotations

from playwright.sync_api import expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.contact_page import ContactPage
from pages.home_page import HomePage

scenarios("contact_and_home.feature")


@then(parsers.parse("{count:d} featured products are shown"))
def featured_count(home_page: HomePage, count: int):
    home_page.expect_featured_count(count)


@when("I add the featured deal to my cart")
def add_deal(home_page: HomePage):
    home_page.add_featured_deal_to_cart()


@when(parsers.parse('I subscribe to the newsletter with "{email}"'))
def subscribe(home_page: HomePage, email: str):
    home_page.subscribe(email)


@then(parsers.parse('the newsletter feedback says "{text}"'))
def newsletter_feedback(home_page: HomePage, text: str):
    home_page.expect_newsletter_feedback(text)


@given("I open the contact page")
def open_contact(contact_page: ContactPage):
    contact_page.open()


@when(parsers.parse('I submit the contact form with "{case}" from "{source}"'))
def submit_contact(contact_page: ContactPage, data_manager, case: str, source: str):
    contact_page.submit(data_manager.get("contact", case, source))


@then(parsers.parse('the contact form result matches "{case}" in "{source}"'))
def contact_result(contact_page: ContactPage, data_manager, case: str, source: str):
    if data_manager.get("contact", case, source)["outcome"] == "success":
        contact_page.expect_success()
    else:
        contact_page.expect_error()
        expect(contact_page.tid("error-contact-message")).to_have_text("Message must be at least 20 characters.")


@when(parsers.parse('I type "{text}" into the contact message'))
def type_message(contact_page: ContactPage, text: str):
    contact_page.type_message(text)


@then(parsers.parse('the character counter reads "{text}"'))
def counter(contact_page: ContactPage, text: str):
    contact_page.expect_counter(text)


@when(parsers.parse("I open FAQ {number:d}"))
def open_faq(contact_page: ContactPage, number: int):
    contact_page.toggle_faq(number)


@then(parsers.parse("FAQ {number:d} is open"))
def faq_open(contact_page: ContactPage, number: int):
    contact_page.expect_faq_open(number, True)


@then(parsers.parse("FAQ {number:d} is closed"))
def faq_closed(contact_page: ContactPage, number: int):
    contact_page.expect_faq_open(number, False)
