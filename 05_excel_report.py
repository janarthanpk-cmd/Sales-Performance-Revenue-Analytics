
import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("Dataset/Cleaned/sales_cleaned.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])

# Create output directory
os.makedirs("Excel", exist_ok=True)

# KPI calculations
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order ID"].nunique()
total_quantity = df["Quantity"].sum()

kpi = pd.DataFrame({
    "Metric": [
        "Total Revenue",
        "Total Profit",
        "Total Orders",
        "Total Quantity",
        "Profit Margin",
        "Average Order Value"
    ],
    "Value": [
        total_sales,
        total_profit,
        total_orders,
        total_quantity,
        (total_profit / total_sales) * 100,
        total_sales / total_orders
    ]
})

# Regional analysis
region = df.groupby("Region").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Quantity=("Quantity", "sum")
).reset_index()

# Category analysis
category = df.groupby("Category").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum"),
    Quantity=("Quantity", "sum")
).reset_index()

# Monthly analysis
df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)

monthly = df.groupby("YearMonth").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
).reset_index()

# Top 10 products
top_products = df.groupby("Product Name").agg(
    Revenue=("Sales", "sum"),
    Profit=("Profit", "sum")
).sort_values("Revenue", ascending=False).head(10).reset_index()

# Generate Excel workbook
output = "Excel/Sales_Analysis.xlsx"

with pd.ExcelWriter(output, engine="openpyxl") as writer:

    df.to_excel(writer, sheet_name="Sales_Data", index=False)
    kpi.to_excel(writer, sheet_name="KPI_Summary", index=False)
    region.to_excel(writer, sheet_name="Region_Analysis", index=False)
    category.to_excel(writer, sheet_name="Category_Analysis", index=False)
    monthly.to_excel(writer, sheet_name="Monthly_Analysis", index=False)
    top_products.to_excel(writer, sheet_name="Top_Products", index=False)

print("Excel workbook generated successfully!")
print("Location:", output)
