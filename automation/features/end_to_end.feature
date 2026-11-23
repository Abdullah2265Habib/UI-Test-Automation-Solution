@e2e @regression
Feature: End-to-end shopping journeys
  As a NovaStore customer
  I want to go from finding a product to a confirmed order
  So that I can buy what I need in one visit

  These journeys cross several pages, so they show the framework working as
  a whole: page objects hand over to each other, test data comes from all
  three sources, and the totals are checked independently along the way.

  @smoke @datadriven
  Scenario: A signed-in shopper buys a searched product with a coupon
    Given I am signed in as the "standard" user from "database"
    When I search the catalogue for "keyboard"
    And I add "Quantum Mechanical Keyboard" to my cart
    And I open my cart from the header
    And I apply the "save10" promo code from "excel"
    Then the cart totals are calculated correctly
    When I proceed to checkout
    Then the checkout email is pre-filled with "testuser@example.com"
    When I complete checkout as "card_lahore" from "excel"
    Then my order is confirmed for the amount shown in the cart

  @datadriven
  Scenario Outline: A guest buys from the <department> department and pays as <customer>
    Given I open the home page
    When I open the "<department>" department
    Then only "<category>" products are listed
    When I add "<product>" to my cart
    And I open my cart from the header
    Then "<product>" is in my cart
    And the cart totals are calculated correctly
    When I proceed to checkout
    And I complete checkout as "<customer>" from "<source>"
    Then my order is confirmed for the amount shown in the cart

    Examples:
      | department  | category      | product                        | customer       | source   |
      | electronics | Electronics   | Ultra-Compact 65W GaN Charger  | paypal_karachi | database |
      | apparel     | Apparel       | Performance Merino Wool Hoodie | cod_quetta     | redis    |
      | home        | Home & Living | Smart LED Ambient Desk Lamp    | card_peshawar  | excel    |
      | fitness     | Fitness       | Titanium Smart Fitness Watch   | card_lahore    | redis    |

  @auth
  Scenario: A new customer registers, signs out and signs back in
    Given I open the home page
    When I go to the sign-in page from the header
    And I register a new account named "Bilal Abdulrehman"
    Then I am signed in as "Bilal Abdulrehman"
    When I sign out
    Then I am signed out
    When I go to the sign-in page from the header
    And I sign in with the new account's email and password
    Then I am signed in as "Bilal Abdulrehman"

  Scenario Outline: The header link "<link>" opens the <link> page
    Given I open the home page
    When I follow the "<link>" link in the header
    Then the "<link>" page is shown

    Examples:
      | link     |
      | Products |
      | Contact  |
      | Home     |

  Scenario: The cart is kept when the page is reloaded
    Given I open the home page
    When I follow the "Products" link in the header
    And I add "Ergonomic Mesh Office Chair" to my cart
    And I reload the page
    Then the cart badge shows 1
