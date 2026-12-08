Feature: Orders administration home page

  Scenario: Open the administration home page
    When I visit the home page
    Then I should see the Orders administration page
  
  Scenario: Delete an existing order
    When I visit the home page
    And I enter "1004" as the Order ID
    And I click the Delete Order button
    Then I should see the message "Order 1004 deleted successfully."

  Scenario: Create an order
    When I visit the home page
    And I enter "501" as the create Customer ID
    And I enter "1001" as the Product ID
    And I enter "2" as the Quantity
    And I enter "10.50" as the Price
    And I click the Create Order button
    Then I should see the message "Success"
    And I should see a new Order ID