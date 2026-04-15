"""
STEP 1: DATA INGESTION
=================================
Learning Goal: Load CSV files into memory using Pandas

What This Script Does:
1. Reads CSV files from /data/ folder
2. Displays the data in a nice format
3. Shows basic statistics about the data
4. Explains what each data column means

Why Pandas?
- Simple to use for reading/writing files
- Built-in methods for data exploration
- Works with CSV, Excel, JSON, SQL databases, etc.

Let's break it down:
"""

# PART 1: IMPORT REQUIRED LIBRARIES
# ===================================
# pandas: Library for data manipulation and analysis
# This is like Excel but in Python!
import pandas as pd
import os
from pathlib import Path

# Define paths
# Path.resolve() finds absolute path regardless of computer
current_dir = Path(__file__).parent.parent
data_dir = current_dir / "data"

print("=" * 60)
print("STEP 1: DATA INGESTION - Loading CSV Files")
print("=" * 60)

# PART 2: READ CUSTOMER DATA
# ===========================
print("\n📥 Loading Customers Data...")
print("-" * 60)

# pd.read_csv() reads a CSV file and creates a DataFrame
# DataFrame = a 2D table (like Excel) in Python
customers_file = data_dir / "customers.csv"
customers_df = pd.read_csv(customers_file)

print(f"\n✅ Successfully loaded {customers_file.name}")
print(f"\nShape: {customers_df.shape[0]} rows × {customers_df.shape[1]} columns")
print("\nFirst few rows of data:")
print(customers_df.head())  # .head() shows first 5 rows

print("\nColumn names and types:")
print(customers_df.dtypes)  # Show data type of each column

print("\nData Summary:")
print(customers_df.info())  # Show more detailed information


# PART 3: READ ORDERS DATA
# =========================
print("\n\n📥 Loading Orders Data...")
print("-" * 60)

orders_file = data_dir / "orders.csv"
orders_df = pd.read_csv(orders_file)

print(f"\n✅ Successfully loaded {orders_file.name}")
print(f"\nShape: {orders_df.shape[0]} rows × {orders_df.shape[1]} columns")
print("\nFirst few rows of data:")
print(orders_df.head())

print("\nBasic Statistics:")
print(orders_df.describe())  # Show min, max, mean, std, etc.


# PART 4: READ PRODUCTS DATA
# ============================
print("\n\n📥 Loading Products Data...")
print("-" * 60)

products_file = data_dir / "products.csv"
products_df = pd.read_csv(products_file)

print(f"\n✅ Successfully loaded {products_file.name}")
print(f"\nShape: {products_df.shape[0]} rows × {products_df.shape[1]} columns")
print("\nFirst few rows of data:")
print(products_df.head())


# PART 5: EXPLORE DATA RELATIONSHIPS
# ====================================
print("\n\n🔍 Understanding Data Relationships...")
print("-" * 60)

# customer_id appears in both customers_df and orders_df
# This is called a Foreign Key
print("\nCustomer IDs in Orders:")
print(f"Unique customers: {orders_df['customer_id'].nunique()}")
print(f"Total orders: {len(orders_df)}")

print("\nProduct IDs in Orders:")
print(f"Unique products: {orders_df['product_id'].nunique()}")

print("\nCheck for missing values (NULL data):")
print("\nCustomers missing data:")
print(customers_df.isnull().sum())

print("\nOrders missing data:")
print(orders_df.isnull().sum())

print("\nProducts missing data:")
print(products_df.isnull().sum())


# PART 6: KEY LEARNINGS
# =====================
print("\n\n📚 KEY LEARNINGS:")
print("=" * 60)
print("""
1. WHAT IS A DATAFRAME?
   - A 2D table (rows and columns) in Python
   - Like Excel but with more power
   - Can hold different data types (numbers, text, dates)

2. CSV FILES:
   - Comma-Separated Values
   - Human-readable plain text format
   - First row = column names, rest = data

3. PANDAS METHODS USED:
   - pd.read_csv()      → Read CSV file
   - .head()            → Show first N rows (default=5)
   - .info()            → Column names, types, non-null count
   - .describe()        → Statistics (min, max, mean, std)
   - .dtypes            → Data type of each column
   - .isnull().sum()    → Count NULL values per column
   - .shape             → (rows, columns) size
   - .nunique()         → Count unique values

4. DATA RELATIONSHIPS:
   - customer_id in orders links to customers table
   - product_id in orders links to products table
   - These are called Foreign Keys

5. DATA QUALITY:
   - Check for missing values (NULL)
   - Check data types match what we expect
   - Check for outliers in statistics
""")

print("\n✅ STEP 1 COMPLETE: Data Successfully Ingested!")
print("=" * 60)
print("\nNext Step: Run 02_transform.py to clean the data")
