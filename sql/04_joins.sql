SELECT
    o.order_id,
    p.name,
    o.quantity,
    o.unit_price
FROM
    Orders AS o
    INNER JOIN Products AS p ON o.product_id = p.product_id;

SELECT
    p.name,
    SUM(o.quantity * o.unit_price) AS Revenue
FROM
    Orders o
    INNER JOIN Products p ON o.product_id = p.product_id
GROUP BY
    p.name;

SELECT
    p.category,
    SUM(o.quantity * o.unit_price) AS Revenue
FROM
    Orders o
    INNER JOIN Products p ON o.product_id = p.product_id
GROUP BY
    p.category;

SELECT
    p.name,
    p.product_id,
    SUM(o.quantity * o.unit_price) AS Revenue
FROM
    Orders o
    INNER JOIN Products p ON o.product_id = p.product_id
GROUP BY
    p.name,
    p.product_id
ORDER BY
    Revenue DESC
LIMIT
    5;

SELECT
    p.*
FROM
    Products p
    LEFT JOIN Orders o ON o.product_id = p.product_id
WHERE
    o.order_id IS NULL;

SELECT
    p.product_id,
    p.name,
    COUNT(o.order_id) AS total_orders
FROM
    Products p
    LEFT JOIN Orders o ON p.product_id = o.product_id
GROUP BY
    p.product_id,
    p.name;

SELECT
    p.name,
    o.product_id,
    o.quantity * o.unit_price AS order_value
FROM
    Orders o
    INNER JOIN Products p ON o.product_id = p.product_id
ORDER BY
    order_value DESC
LIMIT
    1;