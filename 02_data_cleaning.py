
import pandas as pd

# Load original dataset
df = pd.read_csv(
    "Dataset/Raw/sales_data.csv",
    encoding="latin1"
)

print("========== DATA CLEANING STARTED ==========")

# 1. Remove unnecessary spaces from text columns
text_columns = df.select_dtypes(include="object").columns

for col in text_columns:
    df[col] = df[col].str.strip()

# 2. Convert date columns
df["Order Date"] = pd.to_datetime(
    df["Order Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

df["Ship Date"] = pd.to_datetime(
    df["Ship Date"],
    format="%m/%d/%Y",
    errors="coerce"
)

# 3. Check invalid dates
print("\nInvalid Order Dates:",
      df["Order Date"].isna().sum())

print("Invalid Ship Dates:",
      df["Ship Date"].isna().sum())

# 4. Check shipping date consistency
invalid_shipping = (
    df["Ship Date"] < df["Order Date"]
).sum()

print("Ship dates before order dates:", invalid_shipping)

# 5. Check duplicate records
print("\nDuplicate rows:", df.duplicated().sum())

# 6. Check numerical values
print("\nNegative Sales:", (df["Sales"] < 0).sum())
print("Negative Quantity:", (df["Quantity"] < 0).sum())
print("Negative Profit:", (df["Profit"] < 0).sum())

# 7. Check discount range
print("Discount outside 0-1:",
      ((df["Discount"] < 0) | (df["Discount"] > 1)).sum())

# 8. Save cleaned dataset
output_path = "Dataset/Cleaned/sales_cleaned.csv"

df.to_csv(output_path, index=False)

print("\nCleaned dataset saved successfully!")
print("Output:", output_path)
print("Final dataset shape:", df.shape)

print("\n========== DATA CLEANING COMPLETED ==========")
