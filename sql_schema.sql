
-- SQL Schema for Online Retail Dataset
CREATE TABLE online_retail (
    InvoiceNo VARCHAR(20),
    StockCode VARCHAR(20),
    Description TEXT,
    Quantity INT,
    InvoiceDate TIMESTAMP,
    UnitPrice FLOAT,
    CustomerID INT,
    Country VARCHAR(100)
);

-- Use bulk CSV import for loading `data/online_retail_clean.csv`
-- Example (Postgres):
-- COPY online_retail FROM '/path/to/online_retail_clean.csv' CSV HEADER;
