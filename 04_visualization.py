
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load cleaned dataset
df = pd.read_csv("Dataset/Cleaned/sales_cleaned.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Year"] = df["Order Date"].dt.year
df["Month"] = df["Order Date"].dt.month

# Output directory
os.makedirs("Screenshots", exist_ok=True)

sns.set_theme(style="whitegrid")

# 1. Year-wise revenue
yearly = df.groupby("Year")["Sales"].sum()

plt.figure(figsize=(10, 6))
yearly.plot(kind="bar")
plt.title("Year-wise Sales Performance")
plt.xlabel("Year")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("Screenshots/yearly_sales.png", dpi=300)
plt.close()

# 2. Region-wise revenue
region = df.groupby("Region")["Sales"].sum().sort_values()

plt.figure(figsize=(10, 6))
region.plot(kind="barh")
plt.title("Region-wise Sales Performance")
plt.xlabel("Revenue ($)")
plt.tight_layout()
plt.savefig("Screenshots/region_sales.png", dpi=300)
plt.close()

# 3. Category-wise profit
category = df.groupby("Category")["Profit"].sum()

plt.figure(figsize=(10, 6))
category.plot(kind="bar")
plt.title("Category-wise Profit Analysis")
plt.ylabel("Profit ($)")
plt.tight_layout()
plt.savefig("Screenshots/category_profit.png", dpi=300)
plt.close()

# 4. Monthly revenue trend
monthly = df.groupby("Month")["Sales"].sum()

plt.figure(figsize=(10, 6))
monthly.plot(kind="line", marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("Screenshots/monthly_sales.png", dpi=300)
plt.close()

print("All four visualisations created successfully!")

