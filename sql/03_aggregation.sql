SELECT
    COUNT(order_id) AS total_orders
FROM
    Orders;

SELECT
    SUM(quantity) AS total_quantity
FROM
    Orders;

SELECT
    SUM(quantity * unit_price) AS Revenue
FROM
    Orders;

SELECT
    AVG(quantity * unit_price) AS average_order_value
FROM
    Orders;

SELECT
    product_id,
    SUM(quantity)
FROM
    Orders
GROUP BY
    product_id;

SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    SUM(quantity * unit_price) AS Revenue
FROM
    Orders
GROUP BY
    strftime('%Y-%m', order_date)
ORDER BY
    sales_month;

SELECT
    product_id,
    SUM(quantity)
FROM
    Orders
GROUP BY
    product_id
HAVING
    SUM(quantity) > 100;

SELECT
    product_id,
    COUNT(*) AS total_orders
FROM
    Orders
GROUP BY
    product_id
HAVING
    COUNT(*) >= 30;