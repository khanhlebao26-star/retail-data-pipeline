PRAGMA foreign_keys = ON;

CREATE TABLE [Products] (
    [product_id] VARCHAR(10) primary key NOT NULL,
    [name] VARCHAR(100) NOT NULL,
    [category] VARCHAR(50) NOT NULL,
    [price] DECIMAL(18, 2) NOT NULL CHECK (price > 0)
);

CREATE TABLE [Orders] (
    [order_id] VARCHAR(10) primary key NOT NULL,
    [product_id] VARCHAR(10) NOT NULL,
    [quantity] INT NOT NULL CHECK (quantity > 0),
    [unit_price] DECIMAL(18, 2) NOT NULL CHECK (unit_price > 0),
    [order_date] DATE NOT NULL,
    FOREIGN KEY (product_id) REFERENCES Products(product_id)
);