from __future__ import annotations

from playwright.sync_api import expect

from .base_page import BasePage


class LoginPage(BasePage):
    path = "/login.html"

    def login(self, username: str, password: str) -> None:
        self.tid("input-username").fill(username)
        self.tid("input-password").fill(password)
        self.tid("btn-login-submit").click()

    def autofill(self, account: str) -> None:
        button = {"standard": "btn-autofill-user", "admin": "btn-autofill-admin", "locked": "btn-autofill-locked"}[account]
        self.tid(button).click()

    def toggle_password(self) -> None:
        self.tid("btn-toggle-password").click()

    def expect_password_type(self, input_type: str) -> None:
        expect(self.tid("input-password")).to_have_attribute("type", input_type)

    def expect_alert(self, kind: str, text: str) -> None:
        alert = self.tid("auth-alert")
        expect(alert).to_be_visible()
        expect(alert).to_have_class(f"alert alert-{'success' if kind == 'success' else 'danger'}")
        expect(alert).to_have_text(text)

    def expect_field_error(self, field: str, text: str) -> None:
        expect(self.tid(f"error-{field}")).to_have_text(text)

    # ---- registration ------------------------------------------------------
    def open_register_tab(self) -> None:
        self.tid("tab-register").click()
        expect(self.tid("panel-register")).to_be_visible()

    def register(self, name: str, email: str, password: str, confirm: str, accept_terms: bool) -> None:
        self.tid("input-reg-name").fill(name)
        self.tid("input-reg-email").fill(email)
        self.tid("input-reg-password").fill(password)
        self.tid("input-reg-confirm-password").fill(confirm)
        if accept_terms:
            self.tid("checkbox-reg-terms").check()
        self.tid("btn-register-submit").click()
