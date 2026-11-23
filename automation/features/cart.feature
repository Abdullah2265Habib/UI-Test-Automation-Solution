@cart @regression
Feature: Shopping cart quantities, coupons and totals
  As a shopper
  I want to adjust my cart and apply promo codes
  So that I know exactly what I will pay

  Background:
    Given my cart contains:
      | id | title                          | price  | category    | quantity |
      | 1  | AeroSound Pro ANC Headphones   | 199.99 | Electronics | 1        |
      | 7  | Performance Merino Wool Hoodie | 110.00 | Apparel     | 2        |
    And I open the cart

  @smoke
  Scenario: Cart totals follow the pricing rules
    Then the cart totals are calculated correctly

  Scenario: Increasing a quantity updates the totals
    When I increase the quantity of product 1
    Then product 1 has quantity 2
    And the cart badge shows 4
    And the cart totals are calculated correctly

  Scenario: Decreasing a quantity to zero removes the item
    When I decrease the quantity of product 1
    Then product 1 is no longer in the cart
    And the cart totals are calculated correctly

  @datadriven
  Scenario Outline: Promo code "<coupon>" read from <source>
    When I apply the "<coupon>" coupon from "<source>"
    Then I see the coupon feedback expected for "<coupon>" in "<source>"
    And the cart totals are calculated correctly

    Examples:
      | coupon    | source   |
      | save10    | excel    |
      | testqa    | database |
      | lowercase | redis    |
      | invalid   | excel    |

  Scenario: Orders under $50 pay $10 shipping
    Given my cart contains:
      | id | title                         | price | category    | quantity |
      | 10 | Ultra-Compact 65W GaN Charger | 38.50 | Electronics | 1        |
    And I open the cart
    Then the shipping charge is 10.00
    And the cart totals are calculated correctly

  Scenario: Clearing the cart shows the empty state
    When I clear the cart
    Then the empty cart message is shown
    And the cart badge shows 0
