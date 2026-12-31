import pandas as pd

# Load the sales dataset
file_path = "Dataset/Raw/sales_data.csv"

df = pd.read_csv(file_path, encoding="latin1")

print("\n========== DATASET OVERVIEW ==========")

# Dataset dimensions
print("\nDataset Shape:")
print(df.shape)

# Column names
print("\nColumn Names:")
print(df.columns.tolist())

# First five records
print("\nFirst 5 Records:")
print(df.head())

# Dataset information
print("\nDataset Information:")
df.info()

# Missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Statistical summary
print("\nStatistical Summary:")
print(df.describe(include="all"))

print("\n========== INSPECTION COMPLETED ==========")