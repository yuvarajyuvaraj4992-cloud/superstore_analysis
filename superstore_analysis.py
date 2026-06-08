import pandas as pd

# Load dataset
df = pd.read_csv("cleaned_superstore.csv")

# Convert order_date to datetime
df["order_date"] = pd.to_datetime(df["order_date"])

# -------------------------------
# 1. Total Sales by Region
# -------------------------------
total_sales_by_region = df.groupby("region")["sales"].sum()

print("1. Total Sales by Region")
print(total_sales_by_region)
print("\n")

# -------------------------------
# 2. Top 5 Products by Profit
# -------------------------------
top_5_products_by_profit = (
    df.groupby("product_name")["profit"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("2. Top 5 Products by Profit")
print(top_5_products_by_profit)
print("\n")

# -------------------------------
# 3. Monthly Sales Trend
# -------------------------------
df["month"] = df["order_date"].dt.to_period("M")

monthly_sales_trend = (
    df.groupby("month")["sales"]
    .sum()
)

print("3. Monthly Sales Trend")
print(monthly_sales_trend)
print("\n")

# -------------------------------
# 4. Average Discount by Category
# -------------------------------
average_discount_by_category = (
    df.groupby("category")["discount"]
    .mean()
)

print("4. Average Discount by Category")
print(average_discount_by_category)
print("\n")

# -------------------------------
# 5. Customer Segment with Highest Order Count
# -------------------------------
segment_order_count = (
    df.groupby("segment")["order_id"]
    .count()
)

highest_order_segment = segment_order_count.idxmax()

print("5. Customer Segment with Highest Order Count")
print(highest_order_segment)
print("\n")

# -------------------------------
# 6. States with Negative Profit
# -------------------------------
states_negative_profit = (
    df.groupby("state")["profit"]
    .sum()
)

states_negative_profit = states_negative_profit[
    states_negative_profit < 0
]

print("6. States with Negative Profit")
print(states_negative_profit)
print("\n")

# -------------------------------
# 7. Year-over-Year Sales Comparison
# -------------------------------
df["year"] = df["order_date"].dt.year

year_over_year_sales = (
    df.groupby("year")["sales"]
    .sum()
)

print("7. Year-over-Year Sales Comparison")
print(year_over_year_sales)
print("\n")

# -------------------------------
# 8. Correlation Between Discount and Profit
# -------------------------------
discount_profit_correlation = (
    df["discount"]
    .corr(df["profit"])
)

print("8. Correlation Between Discount and Profit")
print(discount_profit_correlation)
print("\n")