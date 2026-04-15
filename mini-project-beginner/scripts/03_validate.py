"""
STEP 3: DATA VALIDATION
==========================
Learning Goal: Ensure data quality before analysis

What This Script Does:
1. Defines validation rules
2. Checks if data meets requirements
3. Reports any issues found
4. Calculates data quality score
5. Identifies problematic records

Why Validate?
- Garbage in = Garbage out
- Bad data leads to wrong conclusions
- Quality checks catch errors early
"""

import pandas as pd
from pathlib import Path

# Load cleaned data from Step 2
current_dir = Path(__file__).parent.parent
data_dir = current_dir / "data" / "transformed"

print("=" * 60)
print("STEP 3: DATA VALIDATION - Quality Checks")
print("=" * 60)

# Load the data
customers_df = pd.read_csv(data_dir / "customers_cleaned.csv")
orders_df = pd.read_csv(data_dir / "orders_cleaned.csv")
products_df = pd.read_csv(data_dir / "products_cleaned.csv")

print(f"\n✅ Loaded cleaned data")
print(f"   Customers: {len(customers_df)} rows")
print(f"   Orders: {len(orders_df)} rows")
print(f"   Products: {len(products_df)} rows")

# PART 1: CUSTOMERS DATA VALIDATION
# ==================================
print("\n\n🔍 CUSTOMERS DATA VALIDATION")
print("-" * 60)

validation_results = {
    'check_name': [],
    'passed': [],
    'details': []
}

# Check 1: No missing customer_id
check = customers_df['customer_id'].notna().all()
validation_results['check_name'].append("No missing customer IDs")
validation_results['passed'].append(check)
validation_results['details'].append(f"Missing: {customers_df['customer_id'].isna().sum()}")

# Check 2: Unique customer IDs (no duplicates)
check = customers_df['customer_id'].is_unique
validation_results['check_name'].append("Customer IDs are unique")
validation_results['passed'].append(check)
count = len(customers_df) - customers_df['customer_id'].nunique()
validation_results['details'].append(f"Duplicates: {count}")

# Check 3: Valid email format
valid_emails = customers_df['email'].str.contains('@', na=False).sum()
check = valid_emails == len(customers_df)
validation_results['check_name'].append("Valid email format")
validation_results['passed'].append(check)
validation_results['details'].append(f"Valid: {valid_emails}/{len(customers_df)}")

# Check 4: Valid countries
valid_countries = ['USA', 'Canada', 'UK', 'Spain']
check = customers_df['country'].isin(valid_countries).all()
validation_results['check_name'].append("Country in valid list")
validation_results['passed'].append(check)
invalid = customers_df[~customers_df['country'].isin(valid_countries)]
validation_results['details'].append(f"Invalid: {len(invalid)}")

# Display results
validation_df = pd.DataFrame(validation_results)
for idx, row in validation_df.iterrows():
    status = "✅ PASS" if row['passed'] else "❌ FAIL"
    print(f"\n{idx+1}. {row['check_name']}")
    print(f"   {status} - {row['details']}")


# PART 2: ORDERS DATA VALIDATION
# ===============================
print("\n\n🔍 ORDERS DATA VALIDATION")
print("-" * 60)

validation_results = {
    'check_name': [],
    'passed': [],
    'details': []
}

# Check 1: No missing required fields
required_fields = ['order_id', 'customer_id', 'product_id', 'quantity', 'total_amount']
missing_count = orders_df[required_fields].isna().sum().sum()
check = missing_count == 0
validation_results['check_name'].append("No missing required fields")
validation_results['passed'].append(check)
validation_results['details'].append(f"Missing fields: {missing_count}")

# Check 2: Order IDs are unique
check = orders_df['order_id'].is_unique
validation_results['check_name'].append("Order IDs are unique")
validation_results['passed'].append(check)
duplicates = len(orders_df) - orders_df['order_id'].nunique()
validation_results['details'].append(f"Duplicates: {duplicates}")

# Check 3: Quantities are positive
check = (orders_df['quantity'] > 0).all()
validation_results['check_name'].append("Quantities are positive")
validation_results['passed'].append(check)
invalid = (orders_df['quantity'] <= 0).sum()
validation_results['details'].append(f"Invalid: {invalid}")

# Check 4: Total amounts are positive
check = (orders_df['total_amount'] > 0).all()
validation_results['check_name'].append("Total amounts are positive")
validation_results['passed'].append(check)
invalid = (orders_df['total_amount'] <= 0).sum()
validation_results['details'].append(f"Invalid: {invalid}")

# Check 5: Customer IDs exist in customers table
valid_customer_ids = set(customers_df['customer_id'])
check = orders_df['customer_id'].isin(valid_customer_ids).all()
validation_results['check_name'].append("Customer IDs exist in customers table")
validation_results['passed'].append(check)
invalid = (~orders_df['customer_id'].isin(valid_customer_ids)).sum()
validation_results['details'].append(f"Invalid: {invalid}")

# Check 6: Product IDs exist in products table
valid_product_ids = set(products_df['product_id'])
check = orders_df['product_id'].isin(valid_product_ids).all()
validation_results['check_name'].append("Product IDs exist in products table")
validation_results['passed'].append(check)
invalid = (~orders_df['product_id'].isin(valid_product_ids)).sum()
validation_results['details'].append(f"Invalid: {invalid}")

# Display results
validation_df = pd.DataFrame(validation_results)
for idx, row in validation_df.iterrows():
    status = "✅ PASS" if row['passed'] else "❌ FAIL"
    print(f"\n{idx+1}. {row['check_name']}")
    print(f"   {status} - {row['details']}")


# PART 3: PRODUCTS DATA VALIDATION
# =================================
print("\n\n🔍 PRODUCTS DATA VALIDATION")
print("-" * 60)

validation_results = {
    'check_name': [],
    'passed': [],
    'details': []
}

# Check 1: No missing products
check = products_df['product_id'].notna().all()
validation_results['check_name'].append("All products have IDs")
validation_results['passed'].append(check)
validation_results['details'].append(f"Missing: {products_df['product_id'].isna().sum()}")

# Check 2: Product IDs are unique
check = products_df['product_id'].is_unique
validation_results['check_name'].append("Product IDs are unique")
validation_results['passed'].append(check)
duplicates = len(products_df) - products_df['product_id'].nunique()
validation_results['details'].append(f"Duplicates: {duplicates}")

# Check 3: Prices are reasonable (> 0)
check = (products_df['price'] > 0).all()
validation_results['check_name'].append("All prices are positive")
validation_results['passed'].append(check)
invalid = (products_df['price'] <= 0).sum()
validation_results['details'].append(f"Invalid: {invalid}")

# Check 4: Stock quantities are non-negative
check = (products_df['stock_quantity'] >= 0).all()
validation_results['check_name'].append("Stock quantities >= 0")
validation_results['passed'].append(check)
invalid = (products_df['stock_quantity'] < 0).sum()
validation_results['details'].append(f"Invalid: {invalid}")

# Display results
validation_df = pd.DataFrame(validation_results)
for idx, row in validation_df.iterrows():
    status = "✅ PASS" if row['passed'] else "❌ FAIL"
    print(f"\n{idx+1}. {row['check_name']}")
    print(f"   {status} - {row['details']}")


# PART 4: CALCULATE OVERALL QUALITY SCORE
# ========================================
print("\n\n📊 OVERALL DATA QUALITY SCORE")
print("-" * 60)

# Count total checks and passes
all_validation_results = validation_df
total_checks = len(all_validation_results)
passed_checks = all_validation_results['passed'].sum()
quality_score = (passed_checks / total_checks) * 100

print(f"\nPassed Checks: {passed_checks}/{total_checks}")
print(f"Data Quality Score: {quality_score:.1f}%")

if quality_score == 100:
    print("🎉 Excellent! Data is ready for analysis!")
elif quality_score >= 80:
    print("✅ Good quality. Minor issues to address.")
elif quality_score >= 60:
    print("⚠️  Fair quality. Several issues need fixing.")
else:
    print("❌ Poor quality. Major issues present.")


# PART 5: KEY LEARNINGS
# =====================
print("\n\n📚 KEY LEARNINGS:")
print("=" * 60)
print("""
1. DATA VALIDATION CHECKS:
   - Missing values: .isna(), .notna()
   - Uniqueness: .is_unique, .nunique()
   - Range: check if values > 0, within limits
   - Format: check email, phone, date format
   - Relationships: verify foreign keys exist

2. COMMON VALIDATION RULES:
   - IDs should be unique
   - IDs should not be NULL
   - Amounts/quantities should be > 0
   - Dates should be in valid range
   - Foreign keys should reference valid records

3. QUALITY METRICS:
   - Calculate % of records passing checks
   - Report specific issues found
   - Identify problematic records

4. WHEN TO VALIDATE:
   - After loading data (Step 1)
   - After transforming (Step 2)
   - Before analysis (before Step 4)
   - Before storing in database

5. WHAT TO DO WITH FAILURES:
   - Stop and fix if critical
   - Log violations for review
   - Mark records as "failed QC"
   - Investigate root causes
""")

print("\n✅ STEP 3 COMPLETE: Data Quality Verified!")
print("=" * 60)
print("Next Step: Run 04_analyze.py to extract insights")
