@contact @regression
Feature: Home page, newsletter and customer care
  As a visitor
  I want the home page and support form to work
  So that I can find products and get help

  @smoke
  Scenario: The home page features four products and a working hero deal
    Given I open the home page
    Then 4 featured products are shown
    When I add the featured deal to my cart
    Then the cart badge shows 1

  Scenario Outline: Newsletter sign-up with "<email>"
    Given I open the home page
    When I subscribe to the newsletter with "<email>"
    Then the newsletter feedback says "<feedback>"

    Examples:
      | email                   | feedback                              |
      | abdullah@example.pk     | Successfully subscribed!              |
      | not-an-email            | Please provide a valid email address. |

  @datadriven
  Scenario Outline: Contact form submission "<case>" read from <source>
    Given I open the contact page
    When I submit the contact form with "<case>" from "<source>"
    Then the contact form result matches "<case>" in "<source>"

    Examples:
      | case          | source   |
      | valid_bug     | excel    |
      | short_message | redis    |

  Scenario: The message counter tracks typed characters
    Given I open the contact page
    When I type "Hello NovaStore" into the contact message
    Then the character counter reads "15 / 500"

  Scenario: Only one FAQ answer is open at a time
    Given I open the contact page
    When I open FAQ 1
    Then FAQ 1 is open
    When I open FAQ 2
    Then FAQ 2 is open
    And FAQ 1 is closed
