"""
STEP 2: DATA TRANSFORMATION
==============================
Learning Goal: Clean and prepare data for analysis

What This Script Does:
1. Handles missing values (NULL/NaN data)
2. Removes duplicate records
3. Converts data types (e.g., text → dates)
4. Creates new useful columns
5. Joins related tables together
6. Saves cleaned data

Why Transform?
- Raw data is often messy
- Need clean data for accurate analysis
- Transformation = prepare data for insights
"""

import pandas as pd
from pathlib import Path
from datetime import datetime

# Load data (same as Step 1)
current_dir = Path(__file__).parent.parent
data_dir = current_dir / "data"

print("=" * 60)
print("STEP 2: DATA TRANSFORMATION - Cleaning Data")
print("=" * 60)

# Read the raw data
customers_df = pd.read_csv(data_dir / "customers.csv")
orders_df = pd.read_csv(data_dir / "orders.csv")
products_df = pd.read_csv(data_dir / "products.csv")

print("\n🔧 Starting transformation...")

# PART 1: HANDLE MISSING VALUES
# ==============================
print("\n📋 PART 1: Check for Missing Values")
print("-" * 60)

print("Missing values in customers:")
print(customers_df.isnull().sum())

print("\nMissing values in orders:")
print(orders_df.isnull().sum())

# Fill missing values with appropriate defaults
# .fillna() replaces NULL values with specified value
if customers_df['email'].isnull().any():
    customers_df['email'] = customers_df['email'].fillna('unknown@email.com')
    print("✅ Filled missing emails with default value")

# Drop rows where critical data is missing
orders_df = orders_df.dropna()
print(f"✅ Removed rows with missing values. Orders now: {len(orders_df)} rows")


# PART 2: REMOVE DUPLICATES
# ==========================
print("\n\n📋 PART 2: Remove Duplicate Records")
print("-" * 60)

# Check for duplicate rows
print(f"Duplicates in customers: {customers_df.duplicated().sum()}")
print(f"Duplicates in orders: {orders_df.duplicated().sum()}")
print(f"Duplicates in products: {products_df.duplicated().sum()}")

# Remove any duplicates (keep first occurrence)
customers_df = customers_df.drop_duplicates()
orders_df = orders_df.drop_duplicates()
products_df = products_df.drop_duplicates()
print("✅ Duplicates removed")


# PART 3: CONVERT DATA TYPES
# ===========================
print("\n\n📋 PART 3: Convert Data Types")
print("-" * 60)

print("\nBefore conversion:")
print(customers_df.dtypes)

# Convert signup_date from string to datetime
customers_df['signup_date'] = pd.to_datetime(customers_df['signup_date'])

# Convert order_date from string to datetime
orders_df['order_date'] = pd.to_datetime(orders_df['order_date'])

# Convert numeric columns to correct types
orders_df['quantity'] = orders_df['quantity'].astype(int)
orders_df['total_amount'] = orders_df['total_amount'].astype(float)
products_df['price'] = products_df['price'].astype(float)
products_df['stock_quantity'] = products_df['stock_quantity'].astype(int)

print("\nAfter conversion:")
print(customers_df.dtypes)
print("\n✅ Data types corrected")


# PART 4: CREATE NEW COLUMNS
# ============================
print("\n\n📋 PART 4: Create New Useful Columns")
print("-" * 60)

# Extract year and month from dates (useful for reporting)
customers_df['signup_year'] = customers_df['signup_date'].dt.year
customers_df['signup_month'] = customers_df['signup_date'].dt.month

orders_df['order_year'] = orders_df['order_date'].dt.year
orders_df['order_month'] = orders_df['order_date'].dt.month
orders_df['order_day_of_week'] = orders_df['order_date'].dt.day_name()

# Calculate revenue per order (quantity × price)
# To do this, we need to merge with products table first to get prices
orders_with_prices = orders_df.merge(
    products_df[['product_id', 'price']], 
    on='product_id'
)

# Calculate actual revenue (might differ from total_amount)
orders_with_prices['calculated_revenue'] = (
    orders_with_prices['quantity'] * orders_with_prices['price']
)

print("\nNew columns created in customers:")
print(customers_df.columns.tolist())

print("\nNew columns created in orders:")
print(orders_with_prices.columns.tolist())

print("\nSample of enhanced data:")
print(orders_with_prices.head())


# PART 5: JOIN TABLES TOGETHER
# =============================
print("\n\n📋 PART 5: Join Related Tables")
print("-" * 60)

# MERGE = combine tables based on common column
# LEFT JOIN = keep all rows from left table

# Join customers with their orders
customer_orders = customers_df.merge(
    orders_df,
    on='customer_id',
    how='left'  # Keep all customers even if no orders
)

print(f"\nCustomers with orders: {len(customer_orders)} rows")
print("\nFirst few rows of joined data:")
print(customer_orders.head())

# Create a complete view: customers → orders → products
complete_view = customer_orders.merge(
    products_df,
    on='product_id',
    how='left'
)

print("\n\nComplete customer-orders-products view:")
print(complete_view[['customer_name', 'product_name', 'quantity', 'price', 'order_date']].head())


# PART 6: DATA QUALITY CHECKS
# =============================
print("\n\n📋 PART 6: Data Quality Checks")
print("-" * 60)

# Check for invalid data
total_amount_check = (orders_df['total_amount'] > 0).all()
quantity_check = (orders_df['quantity'] > 0).all()
price_check = (products_df['price'] > 0).all()

print(f"All order amounts > 0: {total_amount_check}")
print(f"All quantities > 0: {quantity_check}")
print(f"All prices > 0: {price_check}")

# Check for valid date ranges
earliest_order = orders_df['order_date'].min()
latest_order = orders_df['order_date'].max()
print(f"\nOrder date range: {earliest_order} to {latest_order}")


# PART 7: SAVE TRANSFORMED DATA
# ==============================
print("\n\n📋 PART 7: Save Transformed Data")
print("-" * 60)

# Save cleaned data to new CSV files
output_dir = current_dir / "data" / "transformed"
output_dir.mkdir(exist_ok=True)

customers_df.to_csv(output_dir / "customers_cleaned.csv", index=False)
orders_df.to_csv(output_dir / "orders_cleaned.csv", index=False)
products_df.to_csv(output_dir / "products_cleaned.csv", index=False)
complete_view.to_csv(output_dir / "complete_view.csv", index=False)

print(f"✅ Cleaned data saved to: {output_dir}")


# PART 8: KEY LEARNINGS
# =====================
print("\n\n📚 KEY LEARNINGS:")
print("=" * 60)
print("""
1. MISSING VALUES:
   - .isnull()   → Find NULL values
   - .fillna()   → Replace with default value
   - .dropna()   → Remove rows with NULLs

2. DUPLICATES:
   - .duplicated() → Find duplicate rows
   - .drop_duplicates() → Remove them

3. DATA TYPES:
   - .astype()          → Convert to specific type
   - pd.to_datetime()   → Convert to date format
   - Important for calculations and storage

4. NEW COLUMNS:
   - Create useful derived columns
   - Extract parts of dates (year, month, day)
   - Calculate metrics (revenue, profit, etc.)

5. JOINS:
   - MERGE = combine tables
   - LEFT JOIN = keep all from first table
   - Join on common column (like customer_id)

6. DATA QUALITY:
   - Check data is valid (> 0, within range, etc.)
   - Validate date ranges
   - Ensure relationships are correct
""")

print("\n✅ STEP 2 COMPLETE: Data Successfully Transformed!")
print("=" * 60)
print("Next Step: Run 03_validate.py to check data quality")
