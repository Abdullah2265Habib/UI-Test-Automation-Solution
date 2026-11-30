@auth @regression
Feature: Sign in and registration
  As a NovaStore shopper
  I want to sign in or create an account
  So that I can check out faster and see my orders

  Background:
    Given I open the sign-in page

  @smoke @datadriven
  Scenario Outline: Sign in with the <account> account read from <source>
    When I sign in as the "<account>" user from "<source>"
    Then I see the sign-in result expected for "<account>" in "<source>"

    Examples: one account per data source
      | account        | source   |
      | standard       | excel    |
      | admin          | database |
      | email_login    | redis    |
      | locked         | excel    |
      | wrong_password | database |
      | unknown_user   | redis    |

  @smoke
  Scenario: A successful sign-in shows the shopper's name in the header
    When I sign in as the "standard" user from "excel"
    Then I am taken to the product catalogue
    And the header shows "Standard Test User" as signed in

  Scenario: Empty credentials show both field errors
    When I submit the sign-in form without credentials
    Then the "username" field error reads "Username or email is required."
    And the "password" field error reads "Password is required."

  Scenario: The eye button reveals and hides the password
    When I type "Password123!" into the password field
    And I press the show-password button
    Then the password field type is "text"
    When I press the show-password button
    Then the password field type is "password"

  Scenario Outline: Registration rejects <problem>
    When I open the Create Account tab
    And I register with name "<name>", email "<email>", password "<password>", confirmation "<confirm>" and terms "<terms>"
    Then the "<field>" field error reads "<error>"

    Examples:
      | problem             | name     | email           | password    | confirm     | terms | field                  | error                                         |
      | a missing name      |          | new@example.com | Password1!  | Password1!  | yes   | reg-name               | Full name is required.                        |
      | an invalid email    | New User | not-an-email    | Password1!  | Password1!  | yes   | reg-email              | Please enter a valid email address.           |
      | a short password    | New User | new@example.com | short       | short       | yes   | reg-password           | Password must be at least 8 characters long.  |
      | mismatched passwords| New User | new@example.com | Password1!  | Password2!  | yes   | reg-confirm-password   | Passwords do not match.                       |
      | unaccepted terms    | New User | new@example.com | Password1!  | Password1!  | no    | reg-terms              | You must accept the Terms of Service.         |
