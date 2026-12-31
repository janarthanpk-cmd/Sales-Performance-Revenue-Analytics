
import pandas as pd
import numpy as np

# Load cleaned dataset
df = pd.read_csv(
    "Dataset/Cleaned/sales_cleaned.csv"
)

# Convert dates
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

print("\n========== SALES PERFORMANCE ANALYSIS ==========")

# 1. Overall business performance
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

profit_margin = (total_profit / total_sales) * 100
average_order_value = total_sales / total_orders

print("\n--- OVERALL PERFORMANCE ---")
print("Total Sales:", round(total_sales, 2))
print("Total Profit:", round(total_profit, 2))
print("Total Orders:", total_orders)
print("Total Quantity:", total_quantity)
print("Profit Margin:", round(profit_margin, 2), "%")
print("Average Order Value:", round(average_order_value, 2))

# 2. Year-wise sales
df["Year"] = df["Order Date"].dt.year

yearly_sales = df.groupby("Year")["Sales"].sum()

print("\n--- YEAR-WISE SALES ---")
print(yearly_sales)

# 3. Monthly sales trend
df["Month"] = df["Order Date"].dt.month

monthly_sales = df.groupby("Month")["Sales"].sum()

print("\n--- MONTHLY SALES ---")
print(monthly_sales)

# 4. Region-wise sales
region_sales = df.groupby("Region")["Sales"].sum()

print("\n--- REGION-WISE SALES ---")
print(region_sales)

# 5. Category-wise performance
category_sales = df.groupby("Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print("\n--- CATEGORY PERFORMANCE ---")
print(category_sales)

# 6. Sub-category performance
subcategory_sales = df.groupby("Sub-Category").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
).sort_values("Total_Sales", ascending=False)

print("\n--- SUB-CATEGORY PERFORMANCE ---")
print(subcategory_sales)

# 7. Top 10 products by sales
top_products = df.groupby("Product Name")["Sales"].sum()
top_products = top_products.nlargest(10)

print("\n--- TOP 10 PRODUCTS BY SALES ---")
print(top_products)

# 8. Customer segment analysis
segment_sales = df.groupby("Segment").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum")
)

print("\n--- CUSTOMER SEGMENT PERFORMANCE ---")
print(segment_sales)

# 9. Discount and profit relationship
discount_analysis = df.groupby("Discount").agg(
    Total_Sales=("Sales", "sum"),
    Total_Profit=("Profit", "sum"),
    Transactions=("Order ID", "count")
)

print("\n--- DISCOUNT ANALYSIS ---")
print(discount_analysis)

print("\n========== EDA COMPLETED ==========")
