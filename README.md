# UI Test Automation Solution - NovaStore Platform

> **Academic Project:** Software Testing (ST) - UI Test Automation Framework  
> **Target Application:** NovaStore Modern E-Commerce Platform (Localhost)  
> **Technology Stack:** HTML5, CSS3, Vanilla JavaScript, Node.js (Zero-Dependency HTTP Server)

---

## 📋 Table of Contents
1. [Project Overview & Objectives](#-project-overview--objectives)
2. [Team Roster & Task Breakdown](#-team-roster--task-breakdown)
3. [Localhost Web Application Setup](#-localhost-web-application-setup)
4. [Application Features & Test Scenarios Catalog](#-application-features--test-scenarios-catalog)
5. [Test Automation Selectors (`data-testid`) Reference](#-test-automation-selectors-data-testid-reference)
6. [Roadmap for Future Automation Phase](#-roadmap-for-future-automation-phase)
7. [Git Workflow & Collaboration Standards](#-git-workflow--collaboration-standards)

---

## 🎯 Project Overview & Objectives

This repository contains the target web application and foundational architecture for a comprehensive **Web UI Test Automation Framework**.

The application—**NovaStore**—is a full-featured, responsive e-commerce web platform engineered with dedicated test identifiers (`data-testid`), predictable state flows, client-side validation, and simulated backend storage (LocalStorage + SessionStorage). It serves as the local testing environment for UI automation using **Playwright**, **Cucumber BDD (Gherkin)**, **Page Object Model (POM)**, and **Allure Reporting**.

---

## 👥 Team Roster & Task Breakdown

In accordance with project requirements, the project has been partitioned into modular work packages assigned across a two-person team:

| Team Member | Role | Core Responsibilities & Assigned Tasks |
| :--- | :--- | :--- |
| **Member 1** (e.g. Abdullah Habib) | **Lead Framework & Data Architecture Engineer** | • Localhost web application design, semantic structure, and test attributes<br>• Local HTTP server configuration (`server.js`, `package.json`)<br>• Page Object Model (POM) base classes and page representations<br>• External data source integrations (Excel, Mock Database, Redis fixtures)<br>• Environment configuration & multi-browser runners (Chromium, Firefox, WebKit) |
| **Member 2** (Group Partner) | **BDD Test Engineer & CI/CD Specialist** | • Gherkin `.feature` specifications (Scenario Outlines & Data Tables)<br>• Step definition implementations matching POM locators<br>• Allure reporting integration (screenshots on failure, logs, timeline)<br>• GitHub Actions CI/CD workflows (automated test runs on branch merge)<br>• PR management, code review, and final test deliverables compilation |

---

## 🚀 Localhost Web Application Setup

### Prerequisites
* [Node.js](https://nodejs.org/) (Version 16.x or higher)
* Any modern web browser (Google Chrome, Microsoft Edge, Mozilla Firefox)

### Running the Localhost Server
1. Clone or open the repository root:
   ```bash
   cd d:/UNI/ST/UI-Test-Automation-Solution
   ```

2. Start the local server:
   ```bash
   npm start
   ```

3. Open your browser and navigate to:
   ```text
   http://localhost:3000
   ```
   *(The server serves static assets directly from `/public` with zero external dependencies).*

### Alternative (No Node.js Required)
You can also open `public/index.html` directly in any web browser via file protocol or through VSCode Live Server.

---

## 🛍️ Application Features & Test Scenarios Catalog

NovaStore provides rich testing surfaces specifically mapped to automation requirements:

### 1. Authentication & Session Management (`login.html`)
* **Dual Tab Architecture:** Toggle between Sign In and Registration panels.
* **Credentials Validation:** Real-time checking for empty inputs, password length, confirmation match, and terms acceptance.
* **Pre-configured Test Accounts:**
  * **Standard User:** `testuser` / `Password123!` (Successful sign-in and redirect to catalog)
  * **Admin User:** `admin` / `AdminPass123!` (Privileged account)
  * **Locked Account:** `locked_user` / `Secret123!` (Simulates account lockout alert)
* **Auto-fill Buttons:** Quick buttons (`data-fill`) to assist during manual validation and smoke checks.
* **Session Persistence:** Navbar updates dynamically with username and provides a functional Logout button (`data-testid="btn-logout"`).

### 2. Product Catalog & Live Search / Filtering (`products.html`)
* **Keyword Search:** Instant live filter by keyword in product title, category, or description.
* **Category Filtering:** Filter across `Electronics`, `Apparel`, `Home & Living`, and `Fitness`.
* **Price Range Slider:** Filter items by custom maximum price threshold (`$20` to `$1000`).
* **Stock & Shipping Toggles:** Checkboxes to isolate in-stock items and free-shipping eligible products.
* **Sorting Capabilities:** Sort by Featured, Price (Low to High / High to Low), Alphabetical (A-Z / Z-A), and Customer Rating.
* **Interactive Quick View Modal:** View full specifications and add to cart directly from modal.
* **Zero Results State:** Displays clear "No matching products found" banner with a reset action.

### 3. Shopping Cart Management (`cart.html`)
* **Cart Steppers:** Increment and decrement item quantities with automatic recalculation.
* **Line Item Removal:** Remove individual items or clear the entire cart.
* **Dynamic Calculations:**
  * Subtotal calculation
  * Free shipping logic ($0 for orders over $50, else $10)
  * Estimated Tax (10%)
* **Coupon & Discount Engine:**
  * `SAVE10`: 10% discount off subtotal
  * `TESTQA`: Flat $25 discount off order
* **Empty Cart State:** Displays placeholder message and link back to catalog.

### 4. Multi-Step Checkout Flow (`checkout.html`)
* **Shipping Form Validation:** Validates First Name, Last Name, Email, Phone, Address, City, State, ZIP, and Country.
* **Payment Selector:** Toggle between Credit Card, PayPal Express, and Cash on Delivery.
* **Payment Form Validation:** Validates Cardholder Name, 16-digit Card Number, Expiry (`MM/YY`), and 3-digit CVV.
* **Order Placement:** Generates a unique order reference (e.g. `ORD-74892`), clears cart state, and displays an itemized order receipt card.

### 5. Customer Care & Contact Form (`contact.html`)
* **Input Validation:** Name, email format, subject category dropdown, minimum 20-character message constraint, and consent checkbox.
* **Character Counter:** Real-time counter (`0 / 500`) for the message textarea.
* **Ticket Generation:** Displays generated support ticket ID upon valid submission.
* **Collapsible FAQ Accordion:** Interactive expandable/collapsible elements for accordion automation testing.

---

## 🏷️ Test Automation Selectors (`data-testid`) Reference

All interactive elements have standardized `data-testid` attributes to allow stable, resilient locators in Playwright Page Objects:

| Page / Component | Element | Locator (`data-testid`) |
| :--- | :--- | :--- |
| **Global Nav** | Brand Logo | `data-testid="nav-brand"` |
| **Global Nav** | Cart Button & Counter | `data-testid="nav-btn-cart"`, `data-testid="nav-cart-count"` |
| **Global Nav** | Login / Logout | `data-testid="nav-btn-login"`, `data-testid="btn-logout"` |
| **Auth** | Username & Password Inputs | `data-testid="input-username"`, `data-testid="input-password"` |
| **Auth** | Login Submit Button | `data-testid="btn-login-submit"` |
| **Auth** | Alert Banner | `data-testid="auth-alert"` |
| **Catalog** | Search Input & Button | `data-testid="input-search"`, `data-testid="btn-search"` |
| **Catalog** | Category & Sort Selects | `data-testid="select-category"`, `data-testid="select-sort"` |
| **Catalog** | Product Card & Add Button | `data-testid="product-card-{id}"`, `data-testid="btn-add-to-cart-{id}"` |
| **Cart** | Qty Stepper & Remove | `data-testid="btn-decrease-qty-{id}"`, `data-testid="btn-increase-qty-{id}"`, `data-testid="btn-remove-item-{id}"` |
| **Cart** | Coupon Input & Apply | `data-testid="input-coupon"`, `data-testid="btn-apply-coupon"` |
| **Cart** | Cart Total | `data-testid="cart-total"` |
| **Checkout** | Place Order Button | `data-testid="btn-place-order"` |
| **Checkout** | Confirmation ID | `data-testid="confirmed-order-id"` |
| **Contact** | Form Submit & Ticket ID | `data-testid="btn-contact-submit"`, `data-testid="ticket-number"` |

---

## 🗺️ Roadmap for Future Automation Phase

The upcoming automation phase will integrate:
1. **Playwright Core Framework:**
   - Multi-browser cross-platform execution (Chromium, Firefox, WebKit).
   - Headless / headed mode configurations.
2. **Behavior-Driven Development (Cucumber Gherkin):**
   - Feature files with `Scenario Outline`, `Examples:`, and `Background:`.
3. **Page Object Model (POM):**
   - Dedicated page classes: `LoginPage`, `ProductsPage`, `CartPage`, `CheckoutPage`, `ContactPage`.
4. **Data-Driven Testing (DDT):**
   - External fixtures via Excel (`.xlsx`), JSON/mock DB, and Redis caching.
5. **Reporting & CI/CD:**
   - Allure Reports with failure screenshots and execution step logs.
   - GitHub Actions workflow running on pull request merges.

---

## 🛠️ Git Workflow & Collaboration Standards

* **Branching Strategy:** `main` (production-ready), feature branches named `feature/<feature-name>`.
* **Commit Conventions:** Conventional Commits standard (`feat:`, `fix:`, `docs:`, `style:`, `test:`, `chore:`).
* **PR Process:** All changes are submitted through Pull Requests with peer review before merging.
