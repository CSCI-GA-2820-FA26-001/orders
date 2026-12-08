Feature: Update an Order
  As an administrator
  I need to update an order's customer id from the admin page
  So that I can correct an order without calling the REST API

  Background:
    Given the following orders
      | customer_id | status  |
      | 301         | pending |

  Scenario: Update an order's customer id
    Given the "pending" order is shown in the form
    When I change the Customer ID to "999"
    And I click the Update button
    Then I should see "updated successfully." in the results message
    When I click the Clear button
    And I retrieve the order again
    Then I should see the customer id "999"
