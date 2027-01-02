SELECT
    *
FROM
    RawOrders
WHERE
    order_id IS NULL
    OR TRIM(order_id) = '';

SELECT
    *
FROM
    RawOrders
WHERE
    CAST(quantity AS INTEGER) <= 0;