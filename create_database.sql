-- ================================================================
-- FILE: sql/create_database.sql
-- RUN THIS FIRST in MySQL Workbench before step4_load_to_mysql.py
-- ================================================================

CREATE DATABASE IF NOT EXISTS finance_db;
USE finance_db;

-- Transactions table (created by Python, but shown here for reference)
CREATE TABLE IF NOT EXISTS transactions (
    id           INT AUTO_INCREMENT PRIMARY KEY,
    date         DATE NOT NULL,
    category     VARCHAR(100),
    amount       DECIMAL(12, 2),
    type         VARCHAR(20),
    description  TEXT,
    payment_mode VARCHAR(50),
    month        VARCHAR(10),
    month_name   VARCHAR(20),
    year         INT,
    quarter      VARCHAR(5),
    weekday      VARCHAR(15)
);
