from __future__ import annotations

import re

from playwright.sync_api import expect

from .base_page import BasePage


class ContactPage(BasePage):
    path = "/contact.html"
    loaded_marker = "page-title-contact"

    # ---- actions -------------------------------------------------------------
    def submit(self, data: dict[str, str]) -> "ContactPage":
        self.tid("input-contact-name").fill(data.get("name", ""))
        self.tid("input-contact-email").fill(data.get("email", ""))
        if data.get("subject"):
            self.tid("select-contact-subject").select_option(data["subject"])
        self.tid("textarea-contact-message").fill(data.get("message", ""))
        if data.get("consent") == "yes":
            self.tid("checkbox-contact-terms").check()
        self.tid("btn-contact-submit").click()
        return self

    def type_message(self, text: str) -> "ContactPage":
        self.tid("textarea-contact-message").fill(text)
        return self

    def toggle_faq(self, number: int) -> "ContactPage":
        self.tid(f"faq-toggle-{number}").click()
        return self

    # ---- checks --------------------------------------------------------------
    def expect_counter(self, text: str) -> None:
        expect(self.tid("contact-char-counter")).to_have_text(text)

    def expect_success(self) -> str:
        """Check the success alert; returns the ticket number."""
        expect(self.tid("alert-contact-success")).to_be_visible()
        ticket = self.tid("ticket-number").inner_text()
        assert re.fullmatch(r"#TK-\d{4}", ticket), f"Unexpected ticket {ticket!r}"
        return ticket

    def expect_error(self) -> None:
        expect(self.tid("alert-contact-error")).to_be_visible()

    def expect_message_error(self, text: str) -> None:
        expect(self.tid("error-contact-message")).to_have_text(text)

    def expect_faq_open(self, number: int, is_open: bool) -> None:
        content = self.tid(f"faq-content-{number}")
        if is_open:
            expect(content).to_be_visible()
        else:
            expect(content).to_be_hidden()
