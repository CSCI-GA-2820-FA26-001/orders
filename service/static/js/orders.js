document.addEventListener("DOMContentLoaded", () => {
    const orderIdInput = document.getElementById("order-id");
    const customerIdInput = document.getElementById("customer-id");
    const retrieveButton = document.getElementById("retrieve-order-btn");
    const updateButton = document.getElementById("update-order-btn");
    const clearButton = document.getElementById("clear-order-btn");
    const deleteButton = document.getElementById("delete-order-btn");
    const createCustomerId = document.getElementById("create-customer-id");
    const createStatus = document.getElementById("create-status");
    const createProductId = document.getElementById("create-product-id");
    const createQuantity = document.getElementById("create-quantity");
    const createPrice = document.getElementById("create-price");
    const createButton = document.getElementById("create-order-btn");

    const resultsMessage = document.getElementById("results-message");
    const orderDetails = document.getElementById("order-details");

    const resultOrderId = document.getElementById("result-order-id");
    const resultCustomerId = document.getElementById("result-customer-id");
    const resultStatus = document.getElementById("result-status");
    const resultOrderDate = document.getElementById("result-order-date");
    const resultTotalAmount = document.getElementById("result-total-amount");
    const orderItems = document.getElementById("order-items");

    function showOrder(order) {
        resultOrderId.textContent = order.order_id;
        resultCustomerId.textContent = order.customer_id;
        resultStatus.textContent = order.status;
        resultOrderDate.textContent = order.order_date;
        resultTotalAmount.textContent = order.total_amount;
        customerIdInput.value = order.customer_id;

        orderItems.innerHTML = "";

        order.items.forEach((item) => {
            const itemElement = document.createElement("p");

            itemElement.textContent =
                `Product ID: ${item.product_id}, ` +
                `Quantity: ${item.quantity}, ` +
                `Price: ${item.price}`;

            orderItems.appendChild(itemElement);
        });

        orderDetails.hidden = false;
    }

    createButton.addEventListener("click", async () => {
        const customerId = createCustomerId.value.trim();
        const productId = createProductId.value.trim();
        const quantity = createQuantity.value.trim();
        const price = createPrice.value.trim();

        if (!customerId || !productId || !quantity || !price) {
            resultsMessage.textContent =
                "Please enter a customer ID and item details.";
            return;
        }

        const payload = {
            customer_id: Number(customerId),
            status: createStatus.value,
            items: [
                {
                    product_id: Number(productId),
                    quantity: Number(quantity),
                    price: price,
                },
            ],
        };

        try {
            const response = await fetch("/api/orders", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify(payload),
            });

            if (!response.ok) {
                let message = "Unable to create the order.";

                try {
                    const error = await response.json();
                    if (error.message) {
                        message = error.message;
                    }
                } catch (parseError) {
                    // Keep the default message
                }

                resultsMessage.textContent = message;
                return;
            }

            const order = await response.json();

            orderIdInput.value = order.order_id;

            resultOrderId.textContent = order.order_id;
            resultCustomerId.textContent = order.customer_id;
            resultStatus.textContent = order.status;
            resultOrderDate.textContent = order.order_date;
            resultTotalAmount.textContent = order.total_amount;

            orderItems.innerHTML = "";

            order.items.forEach((item) => {
                const itemElement = document.createElement("p");

                itemElement.textContent =
                    `Product ID: ${item.product_id}, ` +
                    `Quantity: ${item.quantity}, ` +
                    `Price: ${item.price}`;

                orderItems.appendChild(itemElement);
            });

            orderDetails.hidden = false;
            resultsMessage.textContent = "Success";
        } catch (error) {
            resultsMessage.textContent = "Unable to create the order.";
        }
    });
    const clearFormButton = document.getElementById("clear-form-btn");

    retrieveButton.addEventListener("click", async () => {
        const orderId = orderIdInput.value.trim();

        if (!orderId) {
            orderDetails.hidden = true;
            resultsMessage.textContent = "Please enter an Order ID.";
            return;
        }

        try {
            const response = await fetch(`/api/orders/${orderId}`);

            if (!response.ok) {
                orderDetails.hidden = true;

                if (response.status === 404) {
                    resultsMessage.textContent = `Order ${orderId} was not found.`;
                } else {
                    resultsMessage.textContent = "Unable to retrieve the order.";
                }

                return;
            }

            const order = await response.json();

            showOrder(order);
            resultsMessage.textContent = "Order retrieved successfully.";
        } catch (error) {
            orderDetails.hidden = true;
            resultsMessage.textContent = "Unable to retrieve the order.";
        }
    });

    deleteButton.addEventListener("click", async () => {
        const orderId = orderIdInput.value.trim();

        if (!orderId) {
            resultsMessage.textContent = "Please enter an Order ID.";
            return;
        }

        try {
            const response = await fetch(`/api/orders/${orderId}`, {
                method: "DELETE",
            });

            if (!response.ok) {
                resultsMessage.textContent = "Unable to delete the order.";
                return;
            }

            orderDetails.hidden = true;
            resultsMessage.textContent =
                `Order ${orderId} deleted successfully.`;
            orderIdInput.value = "";
            customerIdInput.value = "";
        } catch (error) {
            resultsMessage.textContent = "Unable to delete the order.";
        }
    });
    const cancelButton = document.getElementById("cancel-order-btn");

    cancelButton.addEventListener("click", async () => {
        const orderId = orderIdInput.value.trim();

        if (!orderId) {
            resultsMessage.textContent = "Please enter an Order ID.";
            return;
        }

        try {
            const response = await fetch(`/api/orders/${orderId}/cancel`, {
                method: "PUT",
            });

            if (!response.ok) {
                let message = "Unable to cancel the order.";

                if (response.status === 404) {
                    message = `Order ${orderId} was not found.`;
                } else {
                    try {
                        const error = await response.json();
                        if (error.message) {
                            message = error.message;
                        }
                    } catch (parseError) {
                        // Keep the default message when the body is not JSON
                    }
                }

                resultsMessage.textContent = message;
                return;
            }

            const order = await response.json();

            showOrder(order);
            resultsMessage.textContent =
                `Order ${orderId} cancelled successfully.`;
        } catch (error) {
            resultsMessage.textContent = "Unable to cancel the order.";
        }
    });

    updateButton.addEventListener("click", async () => {
        const orderId = orderIdInput.value.trim();
        const customerId = customerIdInput.value.trim();

        if (!orderId) {
            resultsMessage.textContent = "Please enter an Order ID.";
            return;
        }

        if (!customerId) {
            resultsMessage.textContent = "Please enter a Customer ID.";
            return;
        }

        try {
            const response = await fetch(`/api/orders/${orderId}`, {
                method: "PUT",
                headers: {
                    "Content-Type": "application/json",
                },
                body: JSON.stringify({
                    customer_id: Number(customerId),
                }),
            });

            if (!response.ok) {
                let message = "Unable to update the order.";

                if (response.status === 404) {
                    message = `Order ${orderId} was not found.`;
                } else {
                    try {
                        const error = await response.json();
                        if (error.message) {
                            message = error.message;
                        }
                    } catch (parseError) {
                        // Keep the default message when the body is not JSON
                    }
                }

                resultsMessage.textContent = message;
                return;
            }

            const order = await response.json();

            showOrder(order);
            resultsMessage.textContent =
                `Order ${orderId} updated successfully.`;
        } catch (error) {
            resultsMessage.textContent = "Unable to update the order.";
        }
    });

    const statusFilter = document.getElementById("status-filter");
    const searchButton = document.getElementById("search-orders-btn");
    const searchMessage = document.getElementById("search-message");
    const searchResultsBody = document.getElementById("search-results-body");
    const listButton = document.getElementById("list-orders-btn");

    listButton.addEventListener("click", async () => {
        searchResultsBody.innerHTML = "";

        try {
            const response = await fetch("/api/orders");

            if (!response.ok) {
                searchMessage.textContent = "Unable to list orders.";
                return;
            }

            const orders = await response.json();

            orders.forEach((order) => {
                const row = document.createElement("tr");

                [
                    order.order_id,
                    order.customer_id,
                    order.status,
                    order.order_date,
                    order.total_amount,
                ].forEach((value) => {
                    const cell = document.createElement("td");
                    cell.textContent = value;
                    row.appendChild(cell);
                });

                searchResultsBody.appendChild(row);
            });

            searchMessage.textContent = orders.length
                ? `${orders.length} order(s) found.`
                : "No orders found.";
        } catch (error) {
            searchMessage.textContent = "Unable to list orders.";
        }
    });

    searchButton.addEventListener("click", async () => {
        const selectedStatus = statusFilter.value;
        const url = selectedStatus
            ? `/api/orders?status=${encodeURIComponent(selectedStatus)}`
            : "/api/orders";

        searchResultsBody.innerHTML = "";

        try {
            const response = await fetch(url);

            if (!response.ok) {
                searchMessage.textContent = "Unable to search orders.";
                return;
            }

            const orders = await response.json();

            orders.forEach((order) => {
                const row = document.createElement("tr");

                [
                    order.order_id,
                    order.customer_id,
                    order.status,
                    order.order_date,
                    order.total_amount,
                ].forEach((value) => {
                    const cell = document.createElement("td");
                    cell.textContent = value;
                    row.appendChild(cell);
                });

                searchResultsBody.appendChild(row);
            });

            searchMessage.textContent = orders.length
                ? `${orders.length} order(s) found.`
                : "No orders found.";
        } catch (error) {
            searchMessage.textContent = "Unable to search orders.";
        }
    });

    function clearOrderForm() {
        // Clear the form inputs
        orderIdInput.value = "";
        customerIdInput.value = "";

        // Clear all displayed order information
        resultOrderId.textContent = "";
        resultCustomerId.textContent = "";
        resultStatus.textContent = "";
        resultOrderDate.textContent = "";
        resultTotalAmount.textContent = "";

        // Clear the order items
        orderItems.innerHTML = "";

        // Hide the previous order
        orderDetails.hidden = true;

        // Reset the results message
        resultsMessage.textContent =
            "Enter an Order ID and click Retrieve Order.";
    }

    clearButton.addEventListener("click", clearOrderForm);
    clearFormButton.addEventListener("click", clearOrderForm);

    const customerFilter = document.getElementById("customer-filter");
    const queryCustomerButton = document.getElementById("query-customer-btn");

    queryCustomerButton.addEventListener("click", async () => {
        const customerId = customerFilter.value.trim();
        searchResultsBody.innerHTML = "";

        if (!customerId) {
            searchMessage.textContent = "Please enter a Customer ID.";
            return;
        }

        try {
            const response = await fetch(
                `/api/orders?customer_id=${encodeURIComponent(customerId)}`
            );

            if (!response.ok) {
                searchMessage.textContent = "Unable to query orders.";
                return;
            }

            const orders = await response.json();

            orders.forEach((order) => {
                const row = document.createElement("tr");

                [
                    order.order_id,
                    order.customer_id,
                    order.status,
                    order.order_date,
                    order.total_amount,
                ].forEach((value) => {
                    const cell = document.createElement("td");
                    cell.textContent = value;
                    row.appendChild(cell);
                });

                searchResultsBody.appendChild(row);
            });

            searchMessage.textContent = orders.length
                ? `${orders.length} order(s) found.`
                : "No orders found.";
        } catch (error) {
            searchMessage.textContent = "Unable to query orders.";
        }
    });
});
