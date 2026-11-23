"""Canonical test data. scripts/seed_test_data.py writes it to Excel and SQLite;
the Redis source loads it at session start. Edit the .xlsx or .db directly to
change data for those sources; edit here to change all three at once.
"""
from __future__ import annotations

SEED_DATA: dict[str, list[dict]] = {
    # Sign-in accounts and the outcome each one must produce
    "users": [
        {"key": "standard", "username": "testuser", "password": "Password123!",
         "full_name": "Standard Test User", "outcome": "success",
         "message": "Welcome back, Standard Test User! Redirecting to catalog..."},
        {"key": "admin", "username": "admin", "password": "AdminPass123!",
         "full_name": "System Administrator", "outcome": "success",
         "message": "Welcome back, System Administrator! Redirecting to catalog..."},
        {"key": "email_login", "username": "testuser@example.com", "password": "Password123!",
         "full_name": "Standard Test User", "outcome": "success",
         "message": "Welcome back, Standard Test User! Redirecting to catalog..."},
        {"key": "locked", "username": "locked_user", "password": "Secret123!",
         "full_name": "Locked Out User", "outcome": "error",
         "message": "Sorry, this user account has been locked. Please contact support."},
        {"key": "wrong_password", "username": "testuser", "password": "WrongPass!",
         "full_name": "", "outcome": "error", "message": "Invalid username or password."},
        {"key": "unknown_user", "username": "ghost_user", "password": "Password123!",
         "full_name": "", "outcome": "error", "message": "Invalid username or password."},
    ],
    # Catalogue keyword searches and the number of products each must return
    "searches": [
        {"key": "headphones", "term": "headphones", "expected_count": 1, "expected_first": "AeroSound Pro ANC Headphones"},
        {"key": "keyboard", "term": "keyboard", "expected_count": 1, "expected_first": "Quantum Mechanical Keyboard"},
        {"key": "category_word", "term": "electronics", "expected_count": 3, "expected_first": "AeroSound Pro ANC Headphones"},
        {"key": "description_word", "term": "usb", "expected_count": 1, "expected_first": "Ultra-Compact 65W GaN Charger"},
        {"key": "no_match", "term": "zzqx", "expected_count": 0, "expected_first": ""},
    ],
    # Promo codes and the feedback and discount they must produce
    "coupons": [
        {"key": "save10", "code": "SAVE10", "valid": "yes", "feedback": 'Coupon "SAVE10" applied!', "discount_name": "10% Discount"},
        {"key": "testqa", "code": "TESTQA", "valid": "yes", "feedback": 'Coupon "TESTQA" applied!', "discount_name": "$25 QA Discount"},
        {"key": "lowercase", "code": "save10", "valid": "yes", "feedback": 'Coupon "SAVE10" applied!', "discount_name": "10% Discount"},
        {"key": "invalid", "code": "FAKE50", "valid": "no", "feedback": "Invalid promo coupon code.", "discount_name": ""},
    ],
    # Checkout customers (shipping + payment)
    "customers": [
        {"key": "card_us", "first_name": "Jane", "last_name": "Doe", "email": "jane.doe@example.com",
         "phone": "+1 555 019 2834", "address": "123 Main Street", "city": "San Francisco",
         "state": "CA", "zip": "94103", "country": "US", "payment": "card",
         "card_name": "Jane Doe", "card_number": "4532 0000 0000 0000", "card_expiry": "12/28",
         "card_cvv": "123", "payment_label": "Credit / Debit Card"},
        {"key": "paypal_uk", "first_name": "Oliver", "last_name": "Smith", "email": "oliver@example.co.uk",
         "phone": "+44 20 7946 0000", "address": "10 Downing Lane", "city": "London",
         "state": "LDN", "zip": "SW1A 2AA", "country": "UK", "payment": "paypal",
         "card_name": "", "card_number": "", "card_expiry": "", "card_cvv": "", "payment_label": "PayPal Express"},
        {"key": "cod_pk", "first_name": "Ali", "last_name": "Khan", "email": "ali.khan@example.pk",
         "phone": "+92 300 1234567", "address": "45 Mall Road", "city": "Lahore",
         "state": "Punjab", "zip": "54000", "country": "PK", "payment": "cod",
         "card_name": "", "card_number": "", "card_expiry": "", "card_cvv": "", "payment_label": "Cash On Delivery"},
    ],
    # Contact form submissions
    "contact": [
        {"key": "valid_bug", "name": "Alex Morgan", "email": "alex@example.com", "subject": "bug",
         "message": "The coupon field accepts lowercase codes; confirming expected behaviour.", "consent": "yes", "outcome": "success"},
        {"key": "short_message", "name": "Sam Lee", "email": "sam@example.com", "subject": "order",
         "message": "Where is it?", "consent": "yes", "outcome": "error"},
    ],
}
