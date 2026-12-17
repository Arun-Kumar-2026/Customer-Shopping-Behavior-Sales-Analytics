USE Superstore_Analysis;
GO
-- 1. View Dataset

SELECT *
FROM dbo.sample_superstore;

SELECT *
FROM dbo.sample_superstore;
-- 1. Dataset Summary

SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT [Order_ID]) AS Unique_Orders,
    COUNT(DISTINCT [Customer_ID]) AS Unique_Customers
FROM dbo.sample_superstore;
-- 2. Overall Sales and Profit

SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100 AS Profit_Margin_Percentage
FROM dbo.sample_superstore;
-- 3. Category-wise Sales and Profit

SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100
        AS Profit_Margin_Percentage
FROM dbo.sample_superstore
GROUP BY Category
ORDER BY Total_Sales DESC;
-- 4. Region-wise Sales and Profit

SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100
        AS Profit_Margin_Percentage
FROM dbo.sample_superstore
GROUP BY Region
ORDER BY Total_Sales DESC;
-- 5. Segment-wise Sales and Profit

SELECT
    Segment,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100
        AS Profit_Margin_Percentage
FROM dbo.sample_superstore
GROUP BY Segment
ORDER BY Total_Sales DESC;
SELECT TOP 5 *
FROM dbo.sample_superstore;
-- 7. Top 10 Customers by Sales

SELECT TOP 10
    Customer_Name,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM dbo.sample_superstore
GROUP BY Customer_Name
ORDER BY Total_Sales DESC;
-- 8. Discount and Profitability Analysis

SELECT
    Discount,
    COUNT(*) AS Total_Transactions,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    (SUM(Profit) / NULLIF(SUM(Sales), 0)) * 100
        AS Profit_Margin_Percentage
FROM dbo.sample_superstore
GROUP BY Discount
ORDER BY Discount;
-- 9. Customer Order Frequency

SELECT
    Customer_ID,
    Customer_Name,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales) AS Total_Sales
FROM dbo.sample_superstore
GROUP BY Customer_ID, Customer_Name
ORDER BY Total_Orders DESC;
-- 10. Average Shipping Duration by Shipping Mode

SELECT
    Ship_Mode,
    COUNT(*) AS Total_Orders,
    AVG(CAST(DATEDIFF(DAY, Order_Date, Ship_Date) AS FLOAT))
        AS Average_Shipping_Days
FROM dbo.sample_superstore
GROUP BY Ship_Mode
ORDER BY Average_Shipping_Days;