print("Hello, World!")
print("Welcome to Python Data Analytics!")
print("I am learning Python for Data Analytics.")
customer_name = "John"
sales = 5000
profit = 1200
print(customer_name)
print(sales)
print(profit)
customer_age = 28
product_price = 125.50
customer_name = "John"
is_repeat_customer = True
print(type(customer_age))
print(type(product_price))
print(type(customer_name))
print(type(is_repeat_customer))
sales = 5000

sales_text = str(sales)

print(sales_text)
print(type(sales_text))
customer_name = "Rahul"
total_sales = 5000
total_profit = 1200
is_repeat_customer = True

print(customer_name)
print(total_sales)
print(total_profit)
print(is_repeat_customer)
total_expenses = total_sales - total_profit
print(total_expenses)
profit_margin = (total_profit / total_sales) * 100
print(profit_margin)
print("Profit Margin:", profit_margin, "%")
discount_percentage = 10

discount_amount = total_sales * discount_percentage / 100

final_sales = total_sales - discount_amount

print(discount_amount)
print(final_sales)
print(f"Customer Name: {customer_name}")
print(f"Total Sales: {total_sales}")
print(f"Total Profit: {total_profit}")
print(f"Profit Margin: {profit_margin}%")
print(f"Total Expenses: {total_expenses}")
print(f"Total Sales: {total_sales}")
print(f"Sales + Profit: {total_sales + total_profit}")
print(f"Profit Margin: {profit_margin:.2f}%")
print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print("========== CUSTOMER FINANCIAL REPORT ==========")
print(f"Customer Name: {customer_name}")
print(f"Total Sales: {total_sales:,.2f}")
print(f"Total Profit: {total_profit:,.2f}")
print(f"Total Expenses: {total_expenses:,.2f}")
print(f"Profit Margin: {profit_margin:.2f}%")
print("==============================================")
customer_name = "Rahul"
total_sales = 5000
total_profit = 1200

print(f"Customer Name: {customer_name}")
print(f"Total Sales: {total_sales}")
print(f"Total Profit: {total_profit}")
print(f"Customer {customer_name} generated sales of {total_sales} and profit of {total_profit}.")

total_sales = 5000

if total_sales > 3000:
    print("High Sales")
    sales = [500, 1000, 1500, 2000]

total_sales = 0
count = 0

for amount in sales:
    total_sales = total_sales + amount
    count = count + 1

average_sales = total_sales / count

print(f"Total Sales: {total_sales}")
print(f"Number of Sales: {count}")
print(f"Average Sales: {average_sales}")
import numpy as np

sales = np.array([1000, 2000, 3000, 4000, 5000])

print(sales)
print(type(sales))
import numpy as np

sales = np.array([1000, 2000, 3000, 4000, 5000])

print("Total Sales:", np.sum(sales))
print("Average Sales:", np.mean(sales))
print("Sales above 2500:", sales[sales > 2500])
print("Number of transactions above 2500:", np.sum(sales > 2500))
import pandas as pd

data = {
    "Customer": ["Rahul", "Akhil", "John"],
    "Sales": [5000, 8000, 3000],
    "Profit": [1200, 2000, 500]
}

df = pd.DataFrame(data)

print(df)
print("First 2 rows:")
print(df.head(2))

print("Last 2 rows:")
print(df.tail(2))

print("DataFrame Shape:")
print(df.shape)

print("Column Names:")
print(df.columns)

print("DataFrame Information:")
df.info()

print("Statistical Summary:")
print(df.describe())
print("Customers sorted by Profit (Highest to Lowest):")
print(df.sort_values(by="Profit", ascending=False))
df.sort_values(by="Profit", ascending=False).reset_index(drop=True)
print("Customers sorted by Profit (Lowest to Highest):")
print(df.sort_values(by="Profit", ascending=True))
import pandas as pd

data = {
    "Customer": ["Rahul", "Akhil", "John"],
    "Sales": [5000, 8000, 3000],
    "Profit": [1200, None, 500]
}

df_missing = pd.DataFrame(data)

print("Original DataFrame:")
print(df_missing)

print("Missing Values:")
print(df_missing.isnull().sum())

print("After Filling Missing Values:")
df_missing["Profit"] = df_missing["Profit"].fillna(0)
print(df_missing)
data = {
    "Segment": ["Consumer", "Corporate", "Consumer", "Home Office", "Corporate"],
    "Sales": [1000, 2000, 1500, 3000, 2500],
    "Profit": [200, 400, 300, 600, 500]
}

df_group = pd.DataFrame(data)

print("Total Sales by Segment:")
print(df_group.groupby("Segment")["Sales"].sum())

print("Average Profit by Segment:")
print(df_group.groupby("Segment")["Profit"].mean())
customers = pd.DataFrame({
    "Customer_ID": ["C001", "C002", "C003"],
    "Customer": ["Rahul", "Akhil", "John"]
})

sales = pd.DataFrame({
    "Customer_ID": ["C001", "C002", "C004"],
    "Sales": [5000, 8000, 7000]
})

print("Inner Merge:")
print(pd.merge(customers, sales, on="Customer_ID", how="inner"))

print("Left Merge:")
print(pd.merge(customers, sales, on="Customer_ID", how="left"))

print("Right Merge:")
print(pd.merge(customers, sales, on="Customer_ID", how="right"))

print("Outer Merge:")
print(pd.merge(customers, sales, on="Customer_ID", how="outer"))
import pandas as pd

file_path = r"C:\Users\akhil\Documents\Customer Shopping Behavior & Sales Analytics\sample_superstore.csv"

df = pd.read_csv(file_path)

print(df.head())
import pandas as pd

file_path = r"C:\Users\akhil\Documents\Customer Shopping Behavior & Sales Analytics\sample_superstore.csv"

df = pd.read_csv(file_path, encoding="utf-8-sig")

print(df.head())
print("Dataset Shape:")
print(df.shape)

print("Column Names:")
print(df.columns.tolist())

print("Dataset Information:")
df.info()
print(df[df["65"].notna()].to_string())
df = pd.read_csv(file_path, encoding="utf-8-sig")

df.columns = df.columns.str.replace('\ufeff', '', regex=False)
df = pd.read_csv(file_path, encoding="utf-8-sig")

df.columns = df.columns.str.replace('\ufeff', '', regex=False)

df = df.drop(columns=["Unnamed: 23", "Unnamed: 24", "65"])

print(df.head())
print("Updated Dataset Shape:", df.shape)
print("Updated Columns:", df.columns.tolist())
print("Duplicate Rows:", df.duplicated().sum())
print("Unique Orders:", df["Order ID"].nunique())
print("Missing Values:", df.isnull().sum())
print("Column Data Types:", df.dtypes)
df["Order Date"] = pd.to_datetime(df["Order Date"], format="%d,%m,%y")
print("Order Date Data Type:", df["Order Date"].dtype)
print(df["Order Date"].head())
df["Ship Date"] = pd.to_datetime(df["Ship Date"], format="%d,%m,%y")
print("Ship Date Data Type:", df["Ship Date"].dtype)
print(df["Ship Date"].head())
df["Shipping Days"] = (df["Ship Date"] - df["Order Date"]).dt.days
print("Shipping Days:")
print(df[["Order Date", "Ship Date", "Shipping Days"]].head())
print(df["Shipping Days"].describe())
print(df["Shipping Days"].value_counts().sort_index())
import sys
sys.stdout.reconfigure(encoding="utf-8")
print("Helper Column Inspection:")
print(df[["csvbase_row_id", "Row ID", "Exact Duplicate Check"]].head(10))

print("Unique csvbase_row_id:", df["csvbase_row_id"].nunique())

print("Exact Duplicate Check Values:")
print(df["Exact Duplicate Check"].value_counts(dropna=False))
print("Are both ID columns identical?")
print((df["csvbase_row_id"] == df["Row ID"]).all())
df = df.drop(columns=["csvbase_row_id", "Exact Duplicate Check"])

print("Final Dataset Shape:", df.shape)
print("Final Dataset Columns:", df.columns.tolist())
print("FINAL DATASET VALIDATION")

print("Dataset Shape:", df.shape)
print("Duplicate Rows:", df.duplicated().sum())
print("Missing Values:", df.isnull().sum().sum())
print("Unique Customers:", df["Customer ID"].nunique())
print("Unique Orders:", df["Order ID"].nunique())
print("Total Sales:", df["Sales"].sum())
print("Total Profit:", df["Profit"].sum())
category_analysis = df.groupby("Category")[["Sales", "Profit"]].sum()

print("CATEGORY-WISE SALES AND PROFIT")
print(category_analysis)
category_analysis["Profit Margin (%)"] = (
    category_analysis["Profit"] / category_analysis["Sales"] * 100
)

print("CATEGORY-WISE PROFIT MARGIN")
print(category_analysis.round(2))
region_analysis = df.groupby("Region")[["Sales", "Profit"]].sum()

print("REGION-WISE SALES AND PROFIT")
print(region_analysis.round(2))
region_analysis["Profit Margin (%)"] = (
    region_analysis["Profit"] / region_analysis["Sales"] * 100
)

print("REGION-WISE PROFIT MARGIN")
print(region_analysis.round(2))
df["Month-Year"] = df["Order Date"].dt.to_period("M")

monthly_sales = df.groupby("Month-Year")["Sales"].sum()

print("MONTHLY SALES TREND")
print(monthly_sales)
monthly_performance = df.groupby("Month-Year")[["Sales", "Profit"]].sum()

print("MONTHLY SALES AND PROFIT")
print(monthly_performance.round(2))
monthly_performance["Profit Margin (%)"] = (
    monthly_performance["Profit"] /
    monthly_performance["Sales"] * 100
)

print("MONTHLY PROFIT MARGIN")
print(monthly_performance.round(2))
segment_analysis = df.groupby("Segment")[["Sales", "Profit"]].sum()

segment_analysis["Profit Margin (%)"] = (
    segment_analysis["Profit"] / segment_analysis["Sales"] * 100
)

print("SEGMENT-WISE BUSINESS PERFORMANCE")
print(segment_analysis.round(2))
shipping_analysis = df.groupby("Ship Mode")[["Sales", "Profit"]].sum()

shipping_analysis["Profit Margin (%)"] = (
    shipping_analysis["Profit"] / shipping_analysis["Sales"] * 100
)

print("SHIPPING MODE BUSINESS PERFORMANCE")
print(shipping_analysis.round(2))
subcategory_analysis = df.groupby("Sub-Category")[["Sales", "Profit"]].sum()

subcategory_analysis["Profit Margin (%)"] = (
    subcategory_analysis["Profit"] / subcategory_analysis["Sales"] * 100
)

subcategory_analysis = subcategory_analysis.sort_values(
    by="Profit", ascending=False
)

print("SUB-CATEGORY BUSINESS PERFORMANCE")
print(subcategory_analysis.round(2))
customer_analysis = df.groupby(
    ["Customer ID", "Customer Name"]
)[["Sales", "Profit"]].sum()

customer_analysis = customer_analysis.sort_values(
    by="Sales", ascending=False
)

print("TOP 10 CUSTOMERS BY SALES")
print(customer_analysis.head(10).round(2))
top_profit_customers = customer_analysis.sort_values(
    by="Profit", ascending=False
)

print("TOP 10 CUSTOMERS BY PROFIT")
print(top_profit_customers.head(10).round(2))
customer_analysis["Profit Margin (%)"] = (
    customer_analysis["Profit"] / customer_analysis["Sales"] * 100
)

top_margin_customers = customer_analysis.sort_values(
    by="Profit Margin (%)", ascending=False
)

print("TOP 10 CUSTOMERS BY PROFIT MARGIN")
print(top_margin_customers.head(10).round(2))
monthly_orders = df.groupby("Month-Year")["Order ID"].nunique()

print("MONTHLY ORDER TREND")
print(monthly_orders)
yearly_analysis = df.groupby(
    df["Order Date"].dt.year
).agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order ID", "nunique")
)

yearly_analysis["Profit Margin (%)"] = (
    yearly_analysis["Profit"] / yearly_analysis["Sales"] * 100
)

print("YEAR-WISE BUSINESS PERFORMANCE")
print(yearly_analysis.round(2))
yearly_analysis["Sales Growth (%)"] = (
    yearly_analysis["Sales"].pct_change() * 100
)

print("YEAR-OVER-YEAR SALES GROWTH")
print(yearly_analysis[["Sales", "Sales Growth (%)"]].round(2))
yearly_analysis["Profit Growth (%)"] = (
    yearly_analysis["Profit"].pct_change() * 100
)

print("YEAR-OVER-YEAR PROFIT GROWTH")
print(
    yearly_analysis[
        ["Profit", "Profit Growth (%)"]
    ].round(2)
)
yearly_customers = df.groupby(
    df["Order Date"].dt.year
)["Customer ID"].nunique()

print("YEAR-WISE UNIQUE CUSTOMERS")
print(yearly_customers)
yearly_aov = df.groupby(
    df["Order Date"].dt.year
).agg(
    Sales=("Sales", "sum"),
    Orders=("Order ID", "nunique")
)

yearly_aov["Average Order Value"] = (
    yearly_aov["Sales"] / yearly_aov["Orders"]
)

print("YEAR-WISE AVERAGE ORDER VALUE")
print(yearly_aov.round(2))
yearly_quantity = df.groupby(
    df["Order Date"].dt.year
)["Quantity"].sum()

print("YEAR-WISE QUANTITY SOLD")
print(yearly_quantity)
yearly_unit_analysis = df.groupby(
    df["Order Date"].dt.year
).agg(
    Sales=("Sales", "sum"),
    Quantity=("Quantity", "sum")
)

yearly_unit_analysis["Average Sales per Unit"] = (
    yearly_unit_analysis["Sales"] /
    yearly_unit_analysis["Quantity"]
)

print("YEAR-WISE AVERAGE SALES PER UNIT")
print(yearly_unit_analysis.round(2))
discount_analysis = df.groupby("Discount").agg(
    Sales=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Orders=("Order ID", "nunique")
)

discount_analysis["Profit Margin (%)"] = (
    discount_analysis["Profit"] /
    discount_analysis["Sales"] * 100
)

print("DISCOUNT-WISE BUSINESS PERFORMANCE")
print(discount_analysis.round(2))
discount_order_analysis = df.groupby("Discount").agg(
    Order_Lines=("Order ID", "count"),
    Unique_Orders=("Order ID", "nunique"),
    Customers=("Customer ID", "nunique")
)

print("DISCOUNT-WISE ORDER AND CUSTOMER ANALYSIS")
print(discount_order_analysis)
customer_orders = df.groupby("Customer ID")["Order ID"].nunique()

repeat_customers = (customer_orders > 1).sum()
one_time_customers = (customer_orders == 1).sum()

print("CUSTOMER PURCHASE FREQUENCY")
print("Repeat Customers:", repeat_customers)
print("One-Time Customers:", one_time_customers)
print("Total Customers:", customer_orders.count())

print(
    "Repeat Customer Percentage:",
    round(repeat_customers / customer_orders.count() * 100, 2)
)

print(
    "One-Time Customer Percentage:",
    round(one_time_customers / customer_orders.count() * 100, 2)
)
customer_segments = df.groupby("Customer ID").agg(
    Customer_Name=("Customer Name", "first"),
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

customer_segments["Customer Segment"] = customer_segments[
    "Total_Sales"
].apply(
    lambda sales: "High Value" if sales >= 5000
    else "Medium Value" if sales >= 1000
    else "Low Value"
)

print("CUSTOMER VALUE SEGMENTATION")
print(customer_segments["Customer Segment"].value_counts())

print("\nCUSTOMER SEGMENT SALES AND PROFIT")
print(
    customer_segments.groupby("Customer Segment")[
        ["Total_Sales", "Total_Profit"]
    ].sum().round(2)
)
print("CUSTOMER COUNT BY SEGMENT")
print(customer_segments["Customer Segment"].value_counts())
print("FINAL PYTHON EDA VALIDATION")

print("Total Customers:", customer_segments.shape[0])
print("Segment Customer Count:", customer_segments["Customer Segment"].value_counts().sum())

print("Total Segment Sales:", round(customer_segments["Total_Sales"].sum(), 2))
print("Total Segment Profit:", round(customer_segments["Total_Profit"].sum(), 2))

print("Original Dataset Sales:", round(df["Sales"].sum(), 2))
print("Original Dataset Profit:", round(df["Profit"].sum(), 2))
import matplotlib.pyplot as plt

category_analysis[["Sales", "Profit"]].plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Category-wise Sales and Profit")
plt.xlabel("Category")
plt.ylabel("Amount ($)")
plt.xticks(rotation=0)
plt.legend()
plt.tight_layout()
plt.savefig("category_sales_profit.png")
import matplotlib.pyplot as plt
region_analysis[["Sales", "Profit"]].plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Region-wise Sales and Profit")
plt.xlabel("Region")
plt.ylabel("Amount ($)")
plt.xticks(rotation=0)
plt.legend()
plt.tight_layout()
plt.savefig("region_sales_profit.png")
monthly_sales.plot(
    kind="line",
    figsize=(12, 5)
)

plt.title("Monthly Sales Trend")
plt.xlabel("Month-Year")
plt.ylabel("Sales ($)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_sales_trend.png")
segment_analysis[["Sales", "Profit"]].plot(
    kind="bar",
    figsize=(9, 5)
)

plt.title("Segment-wise Sales and Profit")
plt.xlabel("Customer Segment")
plt.ylabel("Amount ($)")
plt.xticks(rotation=0)
plt.legend()
plt.tight_layout()
plt.savefig("segment_sales_profit.png")
subcategory_analysis["Profit"].sort_values().plot(
    kind="bar",
    figsize=(12, 6)
)

plt.title("Sub-category-wise Profit")
plt.xlabel("Sub-category")
plt.ylabel("Profit ($)")
plt.xticks(rotation=45, ha="right")
plt.axhline(y=0, linestyle="--")
plt.tight_layout()
plt.savefig("subcategory_profit.png")
discount_analysis["Profit"].plot(
    kind="bar",
    figsize=(10, 5)
)

plt.title("Discount Level vs Profit")
plt.xlabel("Discount")
plt.ylabel("Profit ($)")
plt.xticks(rotation=45)
plt.axhline(y=0, linestyle="--")
plt.tight_layout()
plt.savefig("discount_vs_profit.png")
df.to_csv("cleaned_superstore.csv", index=False)

print("Cleaned dataset exported successfully!")
