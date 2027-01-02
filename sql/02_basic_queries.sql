SELECT
    *
FROM
    Products;

SELECT
    name,
    price
FROM
    Products;

SELECT
    *
FROM
    Products
WHERE
    price > 1000000;

SELECT
    *
FROM
    Products
WHERE
    category = 'Electronics';

SELECT
    *
FROM
    Products
WHERE
    category = 'Electronics'
    and price > 2000000;

SELECT
    DISTINCT category
FROM
    Products;

SELECT
    *
FROM
    Products
ORDER BY
    price DESC
LIMIT
    5;

SELECT
    *
FROM
    Products
WHERE
    price BETWEEN 500000
    AND 3000000;

SELECT
    *
FROM
    Products
Where
    category = "Electronics"
    OR category = "Furniture";

SELECT
    *
FROM
    Products
WHERE
    name like 'M%';

SELECT
    *
FROM
    Orders
WHERE
    order_date >= '2026-01-01'
    AND order_date < '2026-02-01';

SELECT
    *
FROM
    Orders
ORDER BY
    quantity DESC
LIMIT
    10;