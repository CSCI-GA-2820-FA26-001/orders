Feature: Clear the Admin Order Form

  As an administrator
  I want to clear the order form
  So that I can remove the previous order from the screen

  Background:
    Given the following orders
      | customer_id | status  |
      | 301         | pending |
      | 302         | shipped |

  Scenario: Clear the currently displayed order
    Given the "pending" order is shown in the form
    When I click the Clear Form button
    Then all order form fields should be empty
    And the previous order should no longer be displayed
