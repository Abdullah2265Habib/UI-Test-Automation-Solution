# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Two audiences share one surface:

- **Shoppers (presentation audience):** the store presents itself as a believable, premium online shop for tech, apparel, home and fitness goods. Every surface is designed as if real customers browse, compare, and buy here.
- **QA engineers (actual operators):** a two-person university team writing Playwright + Cucumber BDD suites with the Page Object Model against this app on localhost. They depend on stable selectors and predictable state flows.

## Product Purpose

NovaStore is the target application for a Software Testing course's UI test-automation framework. It has to behave like a real e-commerce store (auth, catalog search/filter/sort, quick view, cart, coupons, multi-step checkout, contact form, FAQ accordion) so the test suite exercises realistic flows. Success means the store looks and feels real, and every automated flow stays deterministic.

## Positioning

A test target that does not look like a test target: production-grade storefront craft over a fully scripted, deterministic state machine (LocalStorage/SessionStorage), with a `data-testid` on every interactive element.

## Operating Context

- Served by a zero-dependency Node HTTP server (`npm start` → http://localhost:3000), or opened directly from `public/`.
- Exercised headless and headed in Chromium, Firefox and WebKit.
- Testing aids (demo credentials with auto-fill, promo codes `SAVE10` / `TESTQA`) must stay available, but present quietly in the background, never dominating the store.

## Capabilities and Constraints

- Static HTML/CSS/vanilla JS. No build step and no npm dependencies; Google Fonts is the only external resource.
- **Binding:** every `data-testid`, element `id`, `name`, form `value`, and JS-driven class (`d-none`, `active`, `alert-*`, `feedback-msg success|error`, `toast-*`) keeps working; the test suite locates by them.
- The user authorized redesigning everything else: layout, copy, components, structure.
- Products are authored demo data (10 items, 4 categories) with no real photography; prices and ratings are synthetic.

## Brand Commitments

- Name: **NovaStore**. No logo asset exists; the old ⚡ emoji mark is not binding.

## Evidence on Hand

- No real customer testimonials, reviews, press, or sales figures. Do not fabricate them.
- Product data lives in `public/js/products.js`.

## Product Principles

1. Real store first; test aids stay discoverable but quiet.
2. Selectors are a contract: visual change never breaks a locator.
3. Deterministic state: every interaction gives visible, testable feedback.
4. Accessible by default: keyboard, contrast and focus are part of the test surface.
