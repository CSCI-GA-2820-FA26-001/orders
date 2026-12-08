Feature: Retrieve an Order
  As an administrator
  I need to retrieve an existing order from the admin page
  So that I can view the order and its items without calling the REST API

  Scenario: Retrieve an order created through the admin page
    When I visit the home page
    And I enter "601" as the create Customer ID
    And I enter "2001" as the Product ID
    And I enter "2" as the Quantity
    And I enter "10.50" as the Price
    And I click the Create Order button
    Then I should see the message "Success"
    And I should see a new Order ID
    When I click the Clear Form button
    Then all order form fields should be empty
    When I enter the saved Order ID
    And I click the Retrieve Order button
    Then I should see the message "Order retrieved successfully."
    And I should see the saved Order ID in the order details
    And I should see the customer id "601"
    And I should see the status "pending"
    And I should see the total amount "21.00"
    And I should see an item with product "2001", quantity "2" and price "10.50"
