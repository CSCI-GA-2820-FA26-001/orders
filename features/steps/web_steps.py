import os

from behave import given, then, when
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


@when("I visit the home page")
def visit_home_page(context):
    base_url = os.getenv("BASE_URL", "http://localhost:8080")
    context.browser.get(base_url)


@then("I should see the Orders administration page")
def verify_admin_home_page(context):
    heading = WebDriverWait(context.browser, 10).until(
        EC.presence_of_element_located((By.ID, "page-title"))
    )

    assert heading.text == "Orders Service Administration"


@when('I enter "{order_id}" as the Order ID')
def enter_order_id(context, order_id):
    order_id_field = WebDriverWait(context.browser, 10).until(
        EC.presence_of_element_located((By.ID, "order-id"))
    )
    order_id_field.clear()
    order_id_field.send_keys(order_id)


@when("I click the Delete Order button")
def click_delete_order(context):
    delete_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "delete-order-btn"))
    )
    delete_button.click()


@then('I should see the message "{message}"')
def verify_message(context, message):
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "results-message"),
            message,
        )
    )

    results_message = context.browser.find_element(
        By.ID,
        "results-message",
    )

    assert results_message.text == message


@when('I select "{value}" in the Status filter')
def select_status_filter(context, value):
    """Select a value in the Status filter dropdown"""
    status_filter = WebDriverWait(context.browser, 10).until(
        EC.presence_of_element_located((By.ID, "status-filter"))
    )
    Select(status_filter).select_by_value(value)


@when("I click the Search Orders button")
def click_search_orders(context):
    """Click the Search Orders button"""
    search_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "search-orders-btn"))
    )
    search_button.click()


@then('I should see the search message "{message}"')
def verify_search_message(context, message):
    """Check the search results message"""
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element((By.ID, "search-message"), message)
    )
    search_message = context.browser.find_element(By.ID, "search-message")
    assert search_message.text == message


@then("I should see {count:d} orders in the search results")
def verify_search_result_count(context, count):
    """Check how many orders appear in the search results"""
    rows = context.browser.find_elements(By.CSS_SELECTOR, "#search-results-body tr")
    assert len(rows) == count, f"Expected {count} rows, found {len(rows)}"


@then('I should only see orders with status "{order_status}" in the search results')
def verify_search_result_status(context, order_status):
    """Check that every search result has the given status"""
    cells = context.browser.find_elements(
        By.CSS_SELECTOR, "#search-results-body tr td:nth-child(3)"
    )
    assert cells, "Expected at least one order in the search results"
    for cell in cells:
        assert cell.text == order_status, f"Found order with status '{cell.text}'"


@given('the "{order_status}" order is shown in the form')
def show_order_with_status(context, order_status):
    """Retrieve an Order with the given status through the UI"""
    order = next(order for order in context.orders if order["status"] == order_status)
    context.current_order = order
    visit_home_page(context)
    enter_order_id(context, str(order["order_id"]))
    context.browser.find_element(By.ID, "retrieve-order-btn").click()
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "results-message"), "Order retrieved successfully."
        )
    )
    verify_order_status(context, order_status)


@when("I click the Cancel Order button")
def click_cancel_order(context):
    """Click the Cancel Order button"""
    cancel_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "cancel-order-btn"))
    )
    cancel_button.click()


@then('I should see "{text}" in the results message')
def verify_results_message_contains(context, text):
    """Check that the results message contains the given text"""
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element((By.ID, "results-message"), text)
    )


@then('I should see the status "{order_status}"')
def verify_order_status(context, order_status):
    """Check the status shown in the Order details"""
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element((By.ID, "result-status"), order_status)
    )
    result_status = context.browser.find_element(By.ID, "result-status")
    assert result_status.text == order_status, f"Status is '{result_status.text}'"


@when('I enter "{customer_id}" as the create Customer ID')
def enter_create_customer_id(context, customer_id):
    field = context.browser.find_element(By.ID, "create-customer-id")
    field.clear()
    field.send_keys(customer_id)


@when('I enter "{product_id}" as the Product ID')
def enter_product_id(context, product_id):
    field = context.browser.find_element(By.ID, "create-product-id")
    field.clear()
    field.send_keys(product_id)


@when('I enter "{quantity}" as the Quantity')
def enter_quantity(context, quantity):
    field = context.browser.find_element(By.ID, "create-quantity")
    field.clear()
    field.send_keys(quantity)


@when('I enter "{price}" as the Price')
def enter_price(context, price):
    field = context.browser.find_element(By.ID, "create-price")
    field.clear()
    field.send_keys(price)


@when("I click the Create Order button")
def click_create_order(context):
    button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "create-order-btn"))
    )
    button.click()


@then("I should see a new Order ID")
def verify_new_order_id(context):
    WebDriverWait(context.browser, 10).until(
        lambda browser: browser.find_element(By.ID, "result-order-id").text.strip()
    )

    order_id = context.browser.find_element(By.ID, "result-order-id").text

    assert int(order_id) > 0
    context.order_id = order_id


@when("I click the List Orders button")
def click_list_orders(context):
    button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "list-orders-btn"))
    )
    button.click()


@then('I should see customer "{customer_id}" in the search results')
def verify_customer_in_search_results(context, customer_id):
    WebDriverWait(context.browser, 10).until(
        lambda browser: any(
            cell.text == customer_id
            for cell in browser.find_elements(
                By.CSS_SELECTOR,
                "#search-results-body tr td:nth-child(2)",
            )
        )
    )

    customer_cells = context.browser.find_elements(
        By.CSS_SELECTOR,
        "#search-results-body tr td:nth-child(2)",
    )

    assert any(cell.text == customer_id for cell in customer_cells)


@when('I change the Customer ID to "{customer_id}"')
def change_customer_id(context, customer_id):
    """Type a new customer id into the order form"""
    customer_id_field = WebDriverWait(context.browser, 10).until(
        EC.presence_of_element_located((By.ID, "customer-id"))
    )
    customer_id_field.clear()
    customer_id_field.send_keys(customer_id)


@when("I click the Update button")
def click_update_order(context):
    """Click the Update button"""
    update_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "update-order-btn"))
    )
    update_button.click()


@when("I click the Clear button")
def click_clear_order(context):
    """Click the Clear button"""
    clear_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "clear-order-btn"))
    )
    clear_button.click()


@when("I click the Clear Form button")
def click_clear_form(context):
    """Click the Clear Form button using Selenium"""
    clear_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "clear-form-btn"))
    )
    clear_button.click()


@when("I retrieve the order again")
def retrieve_order_again(context):
    """Type the same order id and click Retrieve Order"""
    enter_order_id(context, str(context.current_order["order_id"]))
    retrieve_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "retrieve-order-btn"))
    )
    retrieve_button.click()
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element(
            (By.ID, "results-message"),
            "Order retrieved successfully.",
        )
    )


@then('I should see the customer id "{customer_id}"')
def verify_customer_id(context, customer_id):
    """Check the customer id shown after the order is retrieved"""
    WebDriverWait(context.browser, 10).until(
        EC.text_to_be_present_in_element((By.ID, "result-customer-id"), customer_id)
    )
    result_customer_id = context.browser.find_element(By.ID, "result-customer-id")
    assert (
        result_customer_id.text == customer_id
    ), f"Customer id is '{result_customer_id.text}'"
    customer_id_field = context.browser.find_element(By.ID, "customer-id")
    assert customer_id_field.get_attribute("value") == customer_id


@then("all order form fields should be empty")
def verify_order_form_is_empty(context):
    """Verify that all order information has been cleared"""

    for input_id in ["order-id", "customer-id"]:
        field = context.browser.find_element(By.ID, input_id)
        assert field.get_attribute("value") == "", (
            f"Expected {input_id} to be empty"
        )

    field_ids = [
        "result-order-id",
        "result-customer-id",
        "result-status",
        "result-order-date",
        "result-total-amount",
    ]

    for field_id in field_ids:
        field = context.browser.find_element(By.ID, field_id)
        assert field.get_attribute("textContent").strip() == "", (
            f"Expected {field_id} to be empty"
        )

    order_items = context.browser.find_element(By.ID, "order-items")
    assert order_items.get_attribute("textContent").strip() == ""


@then("the previous order should no longer be displayed")
def verify_previous_order_is_hidden(context):
    """Verify that the previous order details are hidden"""

    order_details = context.browser.find_element(
        By.ID, "order-details"
    )

    assert not order_details.is_displayed(), (
        "The previous order details are still visible"
    )


@when('I enter "{customer_id}" in the Customer ID filter')
def enter_customer_filter(context, customer_id):
    field = WebDriverWait(context.browser, 10).until(
        EC.presence_of_element_located((By.ID, "customer-filter"))
    )
    field.clear()
    field.send_keys(customer_id)


@when("I click the Query Customer button")
def click_query_customer(context):
    button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "query-customer-btn"))
    )
    button.click()


@then('I should only see customer "{customer_id}" in the search results')
def verify_only_customer_in_results(context, customer_id):
    WebDriverWait(context.browser, 10).until(
        lambda browser: len(
            browser.find_elements(
                By.CSS_SELECTOR,
                "#search-results-body tr",
            )
        )
        > 0
    )

    customer_cells = context.browser.find_elements(
        By.CSS_SELECTOR,
        "#search-results-body tr td:nth-child(2)",
    )

    assert customer_cells, "Expected at least one order in the search results"

    for cell in customer_cells:
        assert (
            cell.text == customer_id
        ), f"Expected customer '{customer_id}', found '{cell.text}'"


@given("an order is created and shown through the page")
def create_and_show_order_for_deletion(context):
    """Create and retrieve a real order through the administration UI"""
    visit_home_page(context)

    enter_create_customer_id(context, "501")
    enter_product_id(context, "1001")
    enter_quantity(context, "2")
    enter_price(context, "10.50")

    click_create_order(context)
    verify_message(context, "Success")
    verify_new_order_id(context)

    enter_order_id(context, context.order_id)

    retrieve_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "retrieve-order-btn"))
    )
    retrieve_button.click()

    verify_message(context, "Order retrieved successfully.")

    order_details = context.browser.find_element(By.ID, "order-details")
    assert order_details.is_displayed()

    result_order_id = context.browser.find_element(By.ID, "result-order-id")
    assert result_order_id.text == context.order_id


@when("I retrieve the deleted order")
def retrieve_deleted_order(context):
    """Attempt to retrieve the same order after deletion"""
    enter_order_id(context, context.order_id)

    retrieve_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "retrieve-order-btn"))
    )
    retrieve_button.click()


@then("I should see that the deleted order was not found")
def verify_deleted_order_not_found(context):
    """Verify that the deleted order can no longer be retrieved"""
    expected_message = f"Order {context.order_id} was not found."

    verify_message(context, expected_message)

    order_details = context.browser.find_element(By.ID, "order-details")
    assert not order_details.is_displayed(), (
        "The deleted order is still displayed"
    )


@when("I enter the saved Order ID")
def enter_saved_order_id(context):
    """Type the id of the Order created through the page"""
    enter_order_id(context, context.order_id)


@when("I click the Retrieve Order button")
def click_retrieve_order(context):
    """Click the Retrieve Order button"""
    retrieve_button = WebDriverWait(context.browser, 10).until(
        EC.element_to_be_clickable((By.ID, "retrieve-order-btn"))
    )
    retrieve_button.click()


@then("I should see the saved Order ID in the order details")
def verify_saved_order_id(context):
    """Check that the retrieved Order is the one that was created"""
    result_order_id = context.browser.find_element(By.ID, "result-order-id")
    assert result_order_id.text == context.order_id


@then('I should see the total amount "{amount}"')
def verify_total_amount(context, amount):
    """Check the total amount shown in the Order details"""
    total = context.browser.find_element(By.ID, "result-total-amount")
    assert total.text == amount, f"Total amount is '{total.text}'"


@then(
    'I should see an item with product "{product_id}", '
    'quantity "{quantity}" and price "{price}"'
)
def verify_order_item(context, product_id, quantity, price):
    """Check that the Order details list the item"""
    expected = f"Product ID: {product_id}, Quantity: {quantity}, Price: {price}"
    items = context.browser.find_elements(By.CSS_SELECTOR, "#order-items p")
    shown = [item.text for item in items]
    assert expected in shown, f"Items shown: {shown}"
