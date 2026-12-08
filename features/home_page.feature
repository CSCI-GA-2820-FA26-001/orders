Feature: Orders administration home page

  Scenario: Open the administration home page
    When I visit the home page
    Then I should see the Orders administration page
  
  Scenario: Delete an existing order
    Given an order is created and shown through the page
    When I click the Delete Order button
    Then I should see the message "Order has been Deleted"
    When I retrieve the deleted order
    Then I should see that the deleted order was not found

  Scenario: Create an order
    When I visit the home page
    And I enter "501" as the create Customer ID
    And I enter "1001" as the Product ID
    And I enter "2" as the Quantity
    And I enter "10.50" as the Price
    And I click the Create Order button
    Then I should see the message "Success"
    And I should see a new Order ID

  Scenario: List all orders
    When I visit the home page
    And I enter "10" as the create Customer ID
    And I enter "1001" as the Product ID
    And I enter "1" as the Quantity
    And I enter "5.00" as the Price
    And I click the Create Order button
    And I enter "20" as the create Customer ID
    And I enter "1002" as the Product ID
    And I enter "1" as the Quantity
    And I enter "7.00" as the Price
    And I click the Create Order button
    And I click the List Orders button
    Then I should see customer "10" in the search results
    And I should see customer "20" in the search results

  Scenario: Query orders by customer
    When I visit the home page
    And I enter "10" as the create Customer ID
    And I enter "1001" as the Product ID
    And I enter "1" as the Quantity
    And I enter "5.00" as the Price
    And I click the Create Order button
    And I enter "20" as the create Customer ID
    And I enter "1002" as the Product ID
    And I enter "1" as the Quantity
    And I enter "7.00" as the Price
    And I click the Create Order button
    And I enter "10" in the Customer ID filter
    And I click the Query Customer button
    Then I should only see customer "10" in the search results

