@checkout @regression
Feature: Checkout and order placement
  As a shopper with items in my cart
  I want to enter delivery and payment details
  So that I can place my order

  Background:
    Given my cart contains:
      | id | title                          | price  | category | quantity |
      | 7  | Performance Merino Wool Hoodie | 110.00 | Apparel  | 1        |
    And I open the checkout page

  @smoke @datadriven
  Scenario Outline: Placing an order as <customer> with data from <source>
    When I fill in the shipping details of "<customer>" from "<source>"
    And I pay as "<customer>" from "<source>" specifies
    And I place the order
    Then the order is confirmed for "<customer>" from "<source>"
    And my cart has been emptied

    Examples:
      | customer       | source   |
      | card_lahore    | excel    |
      | paypal_karachi | database |
      | cod_quetta     | redis    |
      | card_peshawar  | excel    |

  Scenario: Submitting an empty form shows every required-field error
    When I place the order
    Then the checkout error alert is shown
    And these field errors are shown:
      | field                  | message                              |
      | error-first-name       | First name is required.              |
      | error-shipping-email   | Valid email address is required.     |
      | error-shipping-zip     | ZIP / Postal code is required.       |
      | error-card-number      | Enter a valid 16-digit card number.  |
      | error-card-cvv         | Valid 3-4 digit CVV is required.     |

  Scenario Outline: Choosing <method> shows its payment note
    When I choose the "<method>" payment method
    Then the payment note mentions "<note>"

    Examples:
      | method | note                   |
      | paypal | PayPal test gateway    |
      | cod    | collected upon parcel  |
