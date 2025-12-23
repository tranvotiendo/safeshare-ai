-- ==========================================
-- PROJECT: SafeShare AI
-- THEME: Privacy-Safe Cross-Company Insights
-- PURPOSE: Setup Data Infrastructure & Security
-- ==========================================

-- 1. SET ENVIRONMENT & ROLE
USE ROLE ACCOUNTADMIN;
CREATE DATABASE IF NOT EXISTS SAFESHARE_DB;
CREATE SCHEMA IF NOT EXISTS SAFESHARE_DB.PROTOTYPE;
USE SCHEMA SAFESHARE_DB.PROTOTYPE;

-- 2. CREATE DATA FOR COMPANY A (Retail/Electronics)
-- Contains sensitive PII (Customer Email)
CREATE OR REPLACE TABLE COMPANY_A_SALES (
    SALE_ID STRING,
    SALE_DATE DATE,
    REGION STRING,
    PRODUCT_CATEGORY STRING,
    REVENUE FLOAT,
    CUSTOMER_EMAIL STRING 
);

INSERT INTO COMPANY_A_SALES VALUES 
('A001', '2025-01-01', 'North', 'Electronics', 1200.5, 'user1@gmail.com'),
('A002', '2025-01-02', 'South', 'Electronics', 850.0, 'user2@yahoo.com'),
('A003', '2025-01-05', 'North', 'Appliances', 2100.0, 'user3@hotmail.com'),
('A004', '2025-01-10', 'Central', 'Electronics', 500.25, 'user4@gmail.com'),
('A005', '2025-01-15', 'South', 'Appliances', 1500.0, 'user5@outlook.com');

-- 3. CREATE DATA FOR COMPANY B (Mobile Devices)
-- Contains sensitive PII (Client Name)
CREATE OR REPLACE TABLE COMPANY_B_SALES (
    ORDER_ID STRING,
    SALE_DATE DATE,
    REGION STRING,
    ITEM_TYPE STRING,
    TOTAL_PRICE FLOAT,
    CLIENT_NAME STRING 
);

INSERT INTO COMPANY_B_SALES VALUES 
('B991', '2025-01-02', 'North', 'Mobile', 900.0, 'Nguyen Van A'),
('B992', '2025-01-04', 'North', 'Accessories', 150.0, 'Tran Thi B'),
('B993', '2025-01-08', 'South', 'Mobile', 1100.0, 'Le Van C'),
('B994', '2025-01-12', 'Central', 'Mobile', 950.0, 'Pham Van D'),
('B995', '2025-01-14', 'South', 'Accessories', 200.0, 'Hoang Thi E');

-- 4. CREATE SECURE VIEW (DATA CLEAN ROOM LOGIC)
-- Merge insights WITHOUT exposing raw or sensitive data
CREATE OR REPLACE SECURE VIEW ANALYTICS_VIEW AS
SELECT 
    'Company A' AS PROVIDER, 
    SALE_DATE, 
    REGION, 
    REVENUE 
FROM SAFESHARE_DB.PROTOTYPE.COMPANY_A_SALES
UNION ALL
SELECT 
    'Company B' AS PROVIDER, 
    SALE_DATE, 
    REGION, 
    TOTAL_PRICE AS REVENUE 
FROM SAFESHARE_DB.PROTOTYPE.COMPANY_B_SALES;

-- 5. FINAL VERIFICATION
-- Confirm that sensitive columns (Email/Name) are NOT present in the view
SELECT * FROM ANALYTICS_VIEW;
