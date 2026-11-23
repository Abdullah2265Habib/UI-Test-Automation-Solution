@catalog @regression
Feature: Product catalogue search, filters and quick view
  As a shopper
  I want to search, filter and sort the catalogue
  So that I find the right product quickly

  Background:
    Given I open the product catalogue
    Then the catalogue shows 10 products

  @smoke @datadriven
  Scenario Outline: Keyword search "<search>" using data from <source>
    When I search for the "<search>" term from "<source>"
    Then the search result matches the expectation for "<search>" in "<source>"

    Examples:
      | search           | source   |
      | headphones       | excel    |
      | keyboard         | database |
      | category_word    | redis    |
      | description_word | excel    |
      | no_match         | database |

  Scenario Outline: Filtering by the <category> category
    When I filter by the "<category>" category
    Then the catalogue shows <count> products
    And every product shown is in the "<category>" category

    Examples:
      | category      | count |
      | Electronics   | 3     |
      | Apparel       | 2     |
      | Home & Living | 3     |
      | Fitness       | 2     |

  Scenario Outline: Sorting by <label>
    When I sort the catalogue by "<option>"
    Then the products are ordered by <order>

    Examples:
      | label              | option     | order            |
      | price low to high  | price-asc  | ascending price  |
      | price high to low  | price-desc | descending price |
      | name A to Z        | name-asc   | ascending name   |

  Scenario: Combining price, stock and shipping filters
    When I set the maximum price to 100
    And I keep only in-stock items
    And I keep only free-shipping items
    Then the catalogue shows 2 products
    And every product shown costs at most 100

  Scenario: An out-of-stock product cannot be added
    Then the add to cart button for product 6 is disabled

  Scenario: A search with no matches can be reset
    When I search for "zzqx-nothing"
    Then the empty catalogue message is shown
    When I reset all filters
    Then the catalogue shows 10 products

  Scenario: Adding a product from quick view
    When I open quick view for product 2
    And I add the product from quick view
    Then the cart badge shows 1
    And a "success" toast says "Added"
