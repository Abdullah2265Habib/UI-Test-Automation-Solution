"""Step definitions for features/authentication.feature."""
from __future__ import annotations

import re

from playwright.sync_api import Page, expect
from pytest_bdd import given, parsers, scenarios, then, when

from pages.login_page import LoginPage

scenarios("authentication.feature")


@given("I open the sign-in page")
def open_login(login_page: LoginPage):
    login_page.open()


@when(parsers.parse('I sign in as the "{account}" user from "{source}"'))
def sign_in(login_page: LoginPage, data_manager, ctx, account: str, source: str):
    user = data_manager.get("users", account, source)
    ctx["user"] = user
    login_page.login(user["username"], user["password"])


@then(parsers.parse('I see the sign-in result expected for "{account}" in "{source}"'))
def sign_in_result(login_page: LoginPage, data_manager, account: str, source: str):
    user = data_manager.get("users", account, source)
    login_page.expect_alert(user["outcome"], user["message"])


@then("I am taken to the product catalogue")
def on_catalogue(page: Page):
    expect(page).to_have_url(re.compile(r".*/products\.html$"))


@then(parsers.parse('the header shows "{name}" as signed in'))
def header_name(login_page: LoginPage, name: str):
    expect(login_page.logged_in_name).to_have_text(name)
    expect(login_page.tid("btn-logout")).to_be_visible()


@when("I submit the sign-in form without credentials")
def submit_empty(login_page: LoginPage):
    login_page.tid("btn-login-submit").click()


@then(parsers.parse('the "{field}" field error reads "{text}"'))
def field_error(login_page: LoginPage, field: str, text: str):
    login_page.expect_field_error(field, text)


@when(parsers.parse('I type "{text}" into the password field'))
def type_password(login_page: LoginPage, text: str):
    login_page.tid("input-password").fill(text)


@when("I press the show-password button")
def press_eye(login_page: LoginPage):
    login_page.toggle_password()


@then(parsers.parse('the password field type is "{input_type}"'))
def password_type(login_page: LoginPage, input_type: str):
    login_page.expect_password_type(input_type)


@when("I open the Create Account tab")
def open_register(login_page: LoginPage):
    login_page.open_register_tab()


@when(parsers.re(r'I register with name "(?P<name>.*)", email "(?P<email>.*)", password "(?P<password>.*)", '
                 r'confirmation "(?P<confirm>.*)" and terms "(?P<terms>yes|no)"'))
def register(login_page: LoginPage, name: str, email: str, password: str, confirm: str, terms: str):
    login_page.register(name, email, password, confirm, accept_terms=terms == "yes")
