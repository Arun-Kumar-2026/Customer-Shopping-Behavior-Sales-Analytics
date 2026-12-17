# Customer Shopping Behavior & Sales Analytics

## 1. Project Overview

This project focuses on analyzing customer shopping behavior and sales performance using a retail Superstore dataset.

The objective is to understand how different customer segments, product categories, and purchasing patterns contribute to overall sales and profitability.

The project uses **Excel, SQL, Python, and Power BI** to perform data cleaning, data analysis, business calculations, and interactive dashboard development.

The analysis aims to identify sales trends, profitable customer segments, product performance, and areas where the business can improve its profitability.

## 2. Project Objectives

The main objectives of this project are to:

1. **Clean and validate the dataset** to ensure data accuracy, consistency, and reliability before analysis.
2. **Analyze sales and profitability** across product categories, regions, and customer segments.
3. **Evaluate customer purchasing behavior**, including repeat and one-time customers, order patterns, and customer contribution.
4. **Identify top-performing and underperforming customers and product categories** based on sales and profit.
5. **Examine the relationship between discounts and profitability** to identify potential areas of concern.
6. **Develop interactive Power BI dashboards** to present key business insights through clear and meaningful visualizations.

## 3. Dataset Overview

The project uses a retail Superstore dataset containing transaction-level information about customer orders, products, sales, and profitability.

### Dataset Summary

- **Total Records:** 9,994
- **Total Columns:** 22 (after data cleaning)
- **Unique Orders:** 5,009
- **Unique Customers:** 793

### Key Information in the Dataset

- Order details and order dates
- Customer names and customer segments
- Product categories and sub-categories
- Sales, quantity, discount, and profit
- Shipping details and geographical regions

The dataset was cleaned and validated before being used for further analysis in Excel, SQL, Python, and Power BI.

## 4. Tools and Technologies Used

1. **Microsoft Excel**
   - Data exploration and initial analysis.
   - Formulas, calculations, and summary tables.
   - Analysis of sales, profit, and customer performance.

2. **SQL Server**
   - Database storage and data querying.
   - Data aggregation, filtering, and grouping.
   - Analysis of sales, profitability, and customer behavior.

3. **Python (Pandas, NumPy, Matplotlib)**
   - Data cleaning and preprocessing.
   - Data validation and analysis.
   - Grouping, aggregation, and date calculations.
   - Data visualization and export of the cleaned dataset.

4. **Microsoft Power BI**
   - Interactive dashboard development.
   - Data visualization and business reporting.
   - Analysis of sales, product categories, and customer performance.
   - DAX measures and interactive filtering.

## 5. Data Cleaning and Preparation

Data cleaning and preparation were performed using Python and Pandas to improve data quality and ensure reliable analysis.

The following steps were completed:

1. **Loaded the dataset:** Imported the original Superstore CSV file into a Pandas DataFrame.
2. **Removed unnecessary columns:** Removed irrelevant and unwanted columns, including unnamed columns and duplicate-check helper columns.
3. **Handled missing values:** Checked the dataset for missing values and confirmed that none remained.
4. **Checked duplicate records:** Verified that the cleaned dataset contained no duplicate records.
5. **Converted date columns:** Converted Order Date and Ship Date into proper date formats.
6. **Calculated shipping duration:** Created shipping-day calculations to understand the time taken to deliver orders.
7. **Validated the cleaned data:** Checked record counts and key sales and profit totals to ensure consistency with the original dataset.
8. **Exported the cleaned dataset:** Saved the final cleaned dataset for use in subsequent analysis.

### Final Dataset Status

- **Records:** 9,994
- **Columns:** 22
- **Duplicate Records:** 0
- **Missing Values:** 0
- **Unique Orders:** 5,009
- **Unique Customers:** 793

## 6. Exploratory Data Analysis (EDA)

Exploratory Data Analysis was performed using Excel, SQL, and Python to understand the dataset and identify important business patterns.

The analysis focused on the following areas:

1. **Overall Sales and Profitability:** Examined total sales, total profit, and overall profit margin.
2. **Product Category Performance:** Compared sales, profit, and profit margins across Furniture, Office Supplies, and Technology.
3. **Regional Performance:** Analyzed sales and profitability across different geographical regions.
4. **Customer Segment Analysis:** Compared customer segments based on sales, profit, and purchasing activity.
5. **Customer Purchasing Behavior:** Examined repeat and one-time customers, order counts, and customer contributions.
6. **Top Customer Analysis:** Identified customers contributing the highest sales and profit.
7. **Discount and Profitability Analysis:** Examined how higher discounts relate to profit performance.
8. **Customer Value Segmentation:** Grouped customers into High, Medium, and Low value segments based on their contribution.

The findings from this analysis helped identify business trends, profitable areas, and opportunities for improvement.

## 7. Key Business Insights

The analysis produced the following important business insights:

1. **Overall Performance:** The business generated total sales of 2,297,200.86 and total profit of 286,397.02, with an overall profit margin of approximately 12.47%.

2. **Technology Performance:** Technology generated the highest profit among the three product categories, with a profit of 145,454.95 and a profit margin of 17.40%.

3. **Furniture Profitability:** Furniture generated sales of 741,999.80 but achieved a relatively low profit margin of 2.49%, indicating a profitability concern.

4. **Regional Performance:** The West region generated the highest sales and profit among the four regions, with sales of 725,457.82 and profit of 108,418.45.

5. **Customer Segment Performance:** The Consumer segment generated the highest sales, while the Corporate segment achieved a higher profit margin than the Consumer segment.

6. **Customer Retention:** The analysis identified 781 repeat customers and 12 one-time customers, showing a high proportion of repeat customers.

7. **Customer Profitability:** Out of 793 customers, 638 generated positive profit and 155 generated negative profit.

8. **Discount Impact:** Higher discounts, particularly discounts of 30% or more, were associated with negative profit margins in the analysis.

9. **Customer Value Segmentation:** High-value customers generated approximately 140,313.08 in profit, despite representing a smaller customer group than the Medium-value segment.

These insights highlight the importance of monitoring product profitability, discount levels, customer contributions, and regional performance alongside total sales.

## 8. Power BI Dashboard Development

Microsoft Power BI was used to transform the analyzed dataset into an interactive business intelligence report.

The report consists of three dashboard pages:

### 8.1 Executive Sales Overview

Provides a high-level view of overall business performance through key sales and profitability indicators and visualizations.

![Executive Sales Overview](Screenshots/Executive_Sales_Overview.png)

### 8.2 Product & Category Analysis

Focuses on product and category performance, helping compare sales and profitability across different product groups.

![Product & Category Analysis](Screenshots/Product_Category_Analysis.png)

### 8.3 Customer Analysis

Examines customer performance and purchasing behavior through visualizations covering:

- Top 10 customers by sales and profit.
- Sales and profit by customer segment.
- Customer count and orders by segment.
- Repeat versus one-time customers.
- Top 10 customers by orders.
- Customer sales versus profit.
- Customer profit margin by segment.

![Customer Analysis Dashboard](Screenshots/Customer_Analysis_Dashboard.png)

### 8.4 Dashboard Features

The report includes:

- Interactive visualizations and cross-filtering.
- DAX measures for business calculations.
- Consistent formatting and clear chart titles.
- Organized layouts with readable labels.
- A 16:9 report page layout configured for Fit to Page viewing.

## 9. The project files are organized in a dedicated folder named `Customer_Behaviour_Shopping_Analysis`.

The main project files include:

- **Customer_Shopping_Behavior_Analysis.pbix** — Power BI report containing the three dashboard pages.
- **Customer_Shopping_Behavior_Analysis.xlsx** — Excel analysis workbook.
- **python_basics.py** — Python script used for data cleaning, analysis, validation, and visualization.
- **superstore_analysis.sql** — SQL script containing 10 analysis queries.
- **cleaned_superstore.csv** — Cleaned dataset exported after data cleaning and preparation.
- **Dashboard screenshots** — Images of the Executive Sales Overview, Product & Category Analysis, and Customer Analysis dashboards.

## 10. Project Conclusion

The Customer Shopping Behavior & Sales Analytics project provided an opportunity to apply data analytics techniques to a real-world retail dataset.

Using Excel, SQL Server, Python, and Power BI, the project covered the complete analytical process, including data cleaning, data validation, exploratory data analysis, business calculations, and interactive dashboard development.

The analysis revealed important insights into sales performance, product profitability, customer purchasing behavior, regional performance, and discount-related profitability patterns.

The project strengthened practical skills in data analysis, problem-solving, data visualization, and business insight communication.

Overall, this project demonstrates the ability to work with structured datasets, analyze business performance, and present meaningful findings through interactive dashboards.