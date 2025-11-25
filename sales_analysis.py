import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the dataset
df = pd.read_csv("sales_data.csv")
print("First 5 rows of data:")
print(df.head())
print("\nBasic info:")
print(df.info())

# 2. Data Cleaning
# Remove missing values (if any)
df.dropna(inplace=True)

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# 3. Create a Sales column  (Quantity * Unit_Price)
df["Sales"] = df["Quantity"] * df["Unit_Price"]

# 4. Basic metrics
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()

print("\nTotal Sales:", total_sales)
print("Total Profit:", total_profit)

# 5. Best-selling products (by quantity)
best_products = (
    df.groupby("Product")["Quantity"]
    .sum()
    .sort_values(ascending=False)
)
print("\nBest-selling products (by quantity):")
print(best_products)

# 6. Monthly Sales Trend
df["Month"] = df["Date"].dt.month

monthly_sales = (
    df.groupby("Month")["Sales"]
    .sum()
    .sort_index()
)

print("\nMonthly Sales:")
print(monthly_sales)

plt.figure()
plt.plot(monthly_sales.index, monthly_sales.values, marker="o")
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Sales")
plt.grid(True)
plt.tight_layout()
plt.show()

# 7. Top 5 Profitable Products
top_profit = (
    df.groupby("Product")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print("\nTop 5 products by profit:")
print(top_profit)

plt.figure()
sns.barplot(x=top_profit.values, y=top_profit.index)
plt.title("Top 5 Profitable Products")
plt.xlabel("Total Profit")
plt.ylabel("Product")
plt.tight_layout()
plt.show()

# 8. City-wise Sales
city_sales = (
    df.groupby("City")["Sales"]
    .sum()
    .sort_values(ascending=False)
)

print("\nCity-wise sales:")
print(city_sales)

plt.figure()
sns.barplot(x=city_sales.index, y=city_sales.values)
plt.title("Sales by City")
plt.xlabel("City")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
