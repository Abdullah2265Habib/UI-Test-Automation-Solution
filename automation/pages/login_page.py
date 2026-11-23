from __future__ import annotations

import re

from playwright.sync_api import expect

from .base_page import BasePage

AUTOFILL_BUTTONS = {"standard": "btn-autofill-user", "admin": "btn-autofill-admin", "locked": "btn-autofill-locked"}


class LoginPage(BasePage):
    path = "/login.html"
    loaded_marker = "auth-card"

    # ---- sign in -----------------------------------------------------------
    def login(self, username: str, password: str) -> "LoginPage":
        self.tid("input-username").fill(username)
        self.tid("input-password").fill(password)
        self.tid("btn-login-submit").click()
        return self

    def login_successfully(self, username: str, password: str):
        """Sign in and wait for the redirect; returns the catalogue page."""
        from .products_page import ProductsPage

        self.login(username, password)
        products = ProductsPage(self.page)
        products.expect_loaded()
        return products

    def submit_empty(self) -> "LoginPage":
        self.tid("btn-login-submit").click()
        return self

    def autofill(self, account: str) -> "LoginPage":
        self.tid(AUTOFILL_BUTTONS[account]).click()
        return self

    def type_password(self, text: str) -> "LoginPage":
        self.tid("input-password").fill(text)
        return self

    def toggle_password(self) -> "LoginPage":
        self.tid("btn-toggle-password").click()
        return self

    # ---- registration ------------------------------------------------------
    def open_register_tab(self) -> "LoginPage":
        self.tid("tab-register").click()
        expect(self.tid("panel-register")).to_be_visible()
        return self

    def register(self, name: str, email: str, password: str, confirm: str, accept_terms: bool) -> "LoginPage":
        self.tid("input-reg-name").fill(name)
        self.tid("input-reg-email").fill(email)
        self.tid("input-reg-password").fill(password)
        self.tid("input-reg-confirm-password").fill(confirm)
        if accept_terms:
            self.tid("checkbox-reg-terms").check()
        self.tid("btn-register-submit").click()
        return self

    # ---- checks ------------------------------------------------------------
    def expect_alert(self, kind: str, text: str) -> None:
        alert = self.tid("auth-alert")
        expect(alert).to_be_visible()
        expect(alert).to_have_class(f"alert alert-{'success' if kind == 'success' else 'danger'}")
        expect(alert).to_have_text(text)

    def expect_field_error(self, field: str, text: str) -> None:
        expect(self.tid(f"error-{field}")).to_have_text(text)

    def expect_password_type(self, input_type: str) -> None:
        expect(self.tid("input-password")).to_have_attribute("type", input_type)

    def expect_credentials(self, username: str, password: str) -> None:
        expect(self.tid("input-username")).to_have_value(username)
        expect(self.tid("input-password")).to_have_value(password)

    def expect_redirect_to_catalogue(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*/products\.html$"))
