import seaborn as sns

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv")
df["order_date"] = pd.to_datetime(df["order_date"])

# Exercise 1: Revenue by Region
# Which region generates the most revenue?

region = df.groupby("region")["revenue"].sum().reset_index()
region = region.sort_values("revenue", ascending=False)

plt.figure(figsize=(8, 5))
sns.barplot(data=region, x="region", y="revenue", color="steelblue")

# Exercise 5: Seaborn provides cleaner default styling
# and allows me to reference DataFrame columns directly.
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Total Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png")
plt.show()

print(region)

# Exercise 1: The south had the most revenue which was $605,454.95.

# Exercise 5: Seaborn makes the chart easier to create.


# Exercise 2: Monthly Revenue Trend
# Which month generates the most revenue?

df["month"] = df["order_date"].dt.month
monthly = df.groupby("month")["revenue"].sum()

plt.figure(figsize=(8, 5))
plt.plot(monthly.index, monthly.values, marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png")
plt.show()

print("Peak month:", monthly.idxmax())
print("Peak revenue:", monthly.max())
print("Average monthly revenue:", monthly.mean())
print("Percentage above average:",
      (monthly.max() / monthly.mean() - 1) * 100)

# Exercise 2: December had the highest revenue which was
# $199,684.11, it was 26.48% above the average.


# Exercise 3: Order Size Distribution
# How are order values distributed?

plt.figure(figsize=(8, 5))
plt.hist(df["revenue"], bins=20, color="steelblue",
         edgecolor="black")
plt.title("Order Size Distribution")
plt.xlabel("Order Revenue ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png")
plt.show()

print("Median order size:", df["revenue"].median())
print("Mean order size:", df["revenue"].mean())
print("Skewness:", df["revenue"].skew())

# Exercise 3: The data is right-skewed. The median
# is more reliable because larger orders can increase the mean.


# Exercise 4: Average Order Value by Region
# Which region has the highest average order value?
# A bar chart makes comparing regions easier.

avg_order = df.groupby("region")["revenue"].mean()

plt.figure(figsize=(8, 5))
plt.bar(avg_order.index, avg_order.values, color="green")
plt.title("Average Order Value by Region")
plt.xlabel("Region")
plt.ylabel("Average Order Value ($)")
plt.tight_layout()
plt.savefig("charts/q4_custom.png")
plt.show()

# Exercise 4: The north had the highest average order
# at $454.00.


# Exercise 6: Multiple Aggregations

summary = df.groupby("region").agg(
    total_revenue=("revenue", "sum"),
    order_count=("revenue", "count")
)

summary["average_order_value"] = (
    summary["total_revenue"] / summary["order_count"]
)

print(summary)
print("Most orders:", summary["order_count"].idxmax())
print("Highest average order value:",
      summary["average_order_value"].idxmax())

# Exercise 6: The south had the most orders and The north
# had the highest average order value.


# Self-Assessment

# 1. Adding labels and titles can make the charts easier
# to understand what it is showing

# 2. The south had earned $605,454.95, which was 28.61% above
# the regional average.
# December earned $199,684.11, 26.48% above average.
# The mean order was $409.32 and the median was $144.99,
# showing that larger orders increased the mean.

# 3. The hardest part of the lab was finding
# which type of graph was the best to use for 
# the specific data. The lab helped me prepare
# for the capstone project by making it easier
# to make graphs to display data