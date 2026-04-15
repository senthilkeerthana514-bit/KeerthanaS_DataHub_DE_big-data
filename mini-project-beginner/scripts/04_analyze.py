"""
STEP 4: DATA ANALYSIS
=======================
Learning Goal: Extract meaningful insights from clean data

What This Script Does:
1. Calculates key metrics and KPIs
2. Performs aggregations (GROUP BY equivalent)
3. Identifies trends and patterns
4. Answers business questions
5. Creates visualizations (text-based)
6. Generates summary reports

Why Analyze?
- Data is only useful if it answers questions
- Analysis reveals patterns and opportunities
- Insights drive business decisions
"""

import pandas as pd
from pathlib import Path

# Load cleaned data
current_dir = Path(__file__).parent.parent
data_dir = current_dir / "data" / "transformed"

print("=" * 60)
print("STEP 4: DATA ANALYSIS - Extracting Insights")
print("=" * 60)

# Load data
customers_df = pd.read_csv(data_dir / "customers_cleaned.csv")
orders_df = pd.read_csv(data_dir / "orders_cleaned.csv")
products_df = pd.read_csv(data_dir / "products_cleaned.csv")
complete_view = pd.read_csv(data_dir / "complete_view.csv")

print(f"\n✅ Data loaded successfully")


# PART 1: CUSTOMER ANALYSIS
# ==========================
print("\n\n📊 PART 1: CUSTOMER ANALYSIS")
print("-" * 60)

print(f"\nTotal Customers: {len(customers_df)}")
print(f"Unique Countries: {customers_df['country'].nunique()}")

# What: Customers by country
# How: Use .value_counts() to count occurrences
print("\nCustomers by Country:")
country_counts = customers_df['country'].value_counts()
for country, count in country_counts.items():
    percentage = (count / len(customers_df)) * 100
    print(f"  {country}: {count} ({percentage:.1f}%)")

# Most recent signup
most_recent = customers_df.sort_values('signup_date').iloc[-1]
print(f"\nNewest Customer: {most_recent['customer_name']} ({most_recent['signup_date']})")


# PART 2: ORDER ANALYSIS
# =======================
print("\n\n📊 PART 2: ORDER ANALYSIS")
print("-" * 60)

print(f"\nTotal Orders: {len(orders_df)}")
print(f"Total Revenue: ${orders_df['total_amount'].sum():.2f}")
print(f"Average Order Value: ${orders_df['total_amount'].mean():.2f}")
print(f"Median Order Value: ${orders_df['total_amount'].median():.2f}")

# Revenue by month
print("\n\nRevenue by Month:")
# Create month_year column for grouping
orders_df['order_date'] = pd.to_datetime(orders_df['order_date'])
orders_df['month_year'] = orders_df['order_date'].dt.to_period('M')

monthly_revenue = orders_df.groupby('month_year')['total_amount'].sum()
for month, revenue in monthly_revenue.items():
    print(f"  {month}: ${revenue:.2f}")

# Order count by date
print("\n\nOrders by Date:")
daily_orders = orders_df.groupby('order_date').size()
for date, count in daily_orders.items():
    print(f"  {date}: {count} order(s)")


# PART 3: PRODUCT ANALYSIS
# =========================
print("\n\n📊 PART 3: PRODUCT ANALYSIS")
print("-" * 60)

print(f"\nTotal Products: {len(products_df)}")
print(f"Total Inventory: {products_df['stock_quantity'].sum().astype(int)} units")
print(f"Average Price: ${products_df['price'].mean():.2f}")

print("\nProducts by Category:")
category_counts = products_df['category'].value_counts()
for category, count in category_counts.items():
    print(f"  {category}: {count} product(s)")

print("\nAll Products:")
for idx, product in products_df.iterrows():
    print(f"  {product['product_name']}: ${product['price']:.2f} ({product['stock_quantity']} in stock)")


# PART 4: CUSTOMER-ORDER RELATIONSHIP
# ====================================
print("\n\n📊 PART 4: CUSTOMER PURCHASE PATTERNS")
print("-" * 60)

# Orders per customer (aggregation with .groupby())
customer_order_count = orders_df.groupby('customer_id').size().reset_index(name='order_count')

print(f"\nCustomers with orders: {len(customer_order_count)}")
print(f"Average orders per customer: {customer_order_count['order_count'].mean():.2f}")

print("\nTop customers by number of orders:")
top_customers = customer_order_count.nlargest(5, 'order_count')
for idx, row in top_customers.iterrows():
    customer_name = customers_df[customers_df['customer_id'] == row['customer_id']]['customer_name'].values[0]
    print(f"  {customer_name}: {row['order_count']} orders")

# Revenue per customer
customer_revenue = orders_df.groupby('customer_id')['total_amount'].sum().reset_index(name='total_spent')

print("\n\nTop customers by total spending:")
top_spenders = customer_revenue.nlargest(5, 'total_spent')
for idx, row in top_spenders.iterrows():
    customer_name = customers_df[customers_df['customer_id'] == row['customer_id']]['customer_name'].values[0]
    print(f"  {customer_name}: ${row['total_spent']:.2f}")


# PART 5: PRODUCT-ORDER RELATIONSHIP
# ===================================
print("\n\n📊 PART 5: PRODUCT PERFORMANCE")
print("-" * 60)

# Orders per product
product_sales = orders_df.groupby('product_id').agg({
    'quantity': 'sum',
    'total_amount': 'sum',
    'order_id': 'count'  # Number of times ordered
}).reset_index()
product_sales.columns = ['product_id', 'total_quantity', 'total_revenue', 'order_count']

print("\nBest selling products by quantity:")
for idx, row in product_sales.nlargest(5, 'total_quantity').iterrows():
    product_name = products_df[products_df['product_id'] == row['product_id']]['product_name'].values[0]
    print(f"  {product_name}: {int(row['total_quantity'])} units, ${row['total_revenue']:.2f} revenue")

print("\n\nBest performing products by revenue:")
for idx, row in product_sales.nlargest(5, 'total_revenue').iterrows():
    product_name = products_df[products_df['product_id'] == row['product_id']]['product_name'].values[0]
    print(f"  {product_name}: {int(row['order_count'])} orders, ${row['total_revenue']:.2f}")


# PART 6: KEY METRICS SUMMARY
# ============================
print("\n\n📊 PART 6: KEY METRICS DASHBOARD")
print("-" * 60)

print(f"""
CUSTOMER METRICS:
  Total Customers:     {len(customers_df)}
  New Customers:       {len(customers_df[customers_df['signup_year'] == 2024])} (2024)
  
ORDER METRICS:
  Total Orders:        {len(orders_df)}
  Total Revenue:       ${orders_df['total_amount'].sum():,.2f}
  Avg Order Value:     ${orders_df['total_amount'].mean():.2f}
  Orders per Customer: {len(orders_df) / len(customers_df):.2f}
  
PRODUCT METRICS:
  Total Products:      {len(products_df)}
  Total Stock:         {int(products_df['stock_quantity'].sum())} units
  Avg Product Price:   ${products_df['price'].mean():.2f}
  
PERFORMANCE:
  Top Customer Orders: {customer_order_count['order_count'].max()} orders
  Max Single Order:    ${orders_df['total_amount'].max():.2f}
  Min Single Order:    ${orders_df['total_amount'].min():.2f}
""")


# PART 7: SAVE ANALYSIS RESULTS
# ==============================
print("\n📁 Saving analysis results...")
output_dir = current_dir / "data" / "analysis"
output_dir.mkdir(exist_ok=True)

# Save key metrics
customer_order_count.to_csv(output_dir / "customer_order_counts.csv", index=False)
customer_revenue.to_csv(output_dir / "customer_revenue.csv", index=False)
product_sales.to_csv(output_dir / "product_sales.csv", index=False)

print(f"✅ Analysis results saved to: {output_dir}")


# PART 8: KEY LEARNINGS
# =====================
print("\n\n📚 KEY LEARNINGS:")
print("=" * 60)
print("""
1. AGGREGATION FUNCTIONS:
   - .sum()      → Total
   - .mean()     → Average
   - .median()   → Middle value
   - .count()    → How many
   - .min/.max() → Smallest/largest

2. GROUPBY - POWERFUL TOOL:
   - Group data by one or more columns
   - Apply aggregate function to each group
   - Example: total revenue by month
   - Syntax: df.groupby('column').sum()

3. RANKING & SORTING:
   - .nlargest(n)   → Top N records
   - .nsmallest(n)  → Bottom N records
   - .sort_values() → Sort ascending/descending

4. BUSINESS INSIGHTS:
   - Answer questions with data
   - Find patterns (trends, seasonality)
   - Identify top performers/problem areas
   - Calculate KPIs (Key Performance Indicators)

5. COMMON ANALYTICS QUESTIONS:
   - What are our top products?
   - Who is our best customer?
   - When do we get most sales?
   - What's total revenue/profit?
   - Is there a trend over time?

6. VISUALIZATION (TEXT-BASED):
   - Format numbers nicely
   - Use simple tables
   - Show trends with text graphs
   - Highlight important numbers
""")

print("\n✅ STEP 4 COMPLETE: Analysis Finished!")
print("=" * 60)
print("🎉 All 4 steps complete! Your data pipeline works end-to-end!")
