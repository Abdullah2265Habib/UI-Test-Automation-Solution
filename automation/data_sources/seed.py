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
    # Checkout customers (shipping + payment). Pakistan, one per province.
    "customers": [
        {"key": "card_lahore", "first_name": "Sarmad", "last_name": "Abdullah", "email": "sarmad.abdullah@example.pk",
         "phone": "+92 300 1234567", "address": "12 Mall Road", "city": "Lahore",
         "state": "Punjab", "zip": "54000", "country": "PK", "payment": "card",
         "card_name": "Sarmad Abdullah", "card_number": "4532 0000 0000 0000", "card_expiry": "12/28",
         "card_cvv": "123", "payment_label": "Credit / Debit Card"},
        {"key": "paypal_karachi", "first_name": "Rehan", "last_name": "Bilal", "email": "rehan.bilal@example.pk",
         "phone": "+92 321 2345678", "address": "45 Shahrah-e-Faisal", "city": "Karachi",
         "state": "Sindh", "zip": "74000", "country": "PK", "payment": "paypal",
         "card_name": "", "card_number": "", "card_expiry": "", "card_cvv": "", "payment_label": "PayPal Express"},
        {"key": "cod_quetta", "first_name": "Abdulrehman", "last_name": "Faizan", "email": "abdulrehman.faizan@example.pk",
         "phone": "+92 333 3456789", "address": "8 Jinnah Road", "city": "Quetta",
         "state": "Balochistan", "zip": "87300", "country": "PK", "payment": "cod",
         "card_name": "", "card_number": "", "card_expiry": "", "card_cvv": "", "payment_label": "Cash On Delivery"},
        {"key": "card_peshawar", "first_name": "Ahsan", "last_name": "Rehan", "email": "ahsan.rehan@example.pk",
         "phone": "+92 345 4567890", "address": "21 University Road", "city": "Peshawar",
         "state": "KPK", "zip": "25000", "country": "PK", "payment": "card",
         "card_name": "Ahsan Rehan", "card_number": "5425 2334 3010 9903", "card_expiry": "08/29",
         "card_cvv": "456", "payment_label": "Credit / Debit Card"},
    ],
    # Contact form submissions
    "contact": [
        {"key": "valid_bug", "name": "Faizan Ahsan", "email": "faizan.ahsan@example.pk", "subject": "bug",
         "message": "The coupon field accepts lowercase codes; confirming expected behaviour.", "consent": "yes", "outcome": "success"},
        {"key": "short_message", "name": "Bilal Sarmad", "email": "bilal.sarmad@example.pk", "subject": "order",
         "message": "Where is it?", "consent": "yes", "outcome": "error"},
    ],
}
