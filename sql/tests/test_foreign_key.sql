PRAGMA foreign_keys = ON;

INSERT INTO
    Products(product_id, name, category, price)
VALUES
('P0001', 'Keyboard', 'Accessories', 500000);

INSERT INTO
    Orders (
        order_id,
        product_id,
        quantity,
        unit_price,
        order_date
    )
VALUES
    ('O0001', 'P0001', 2, 500000, '2026-01-03');

INSERT INTO
    Orders (
        order_id,
        product_id,
        quantity,
        unit_price,
        order_date
    )
VALUES
    ('O0002', 'P9999', 1, 100000, '2026-01-04');