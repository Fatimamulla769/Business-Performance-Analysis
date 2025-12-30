
import pandas as pd
import matplotlib.pyplot as plt


# 1. BUSINESS DATA (DICTIONARY)

data = {
    "order_id": [101, 102, 103, 104, 105, 106],
    "order_date": [
        "2024-01-10", "2024-01-15",
        "2024-02-02", "2024-02-18",
        "2024-03-05", "2024-03-20"
    ],
    "customer_id": ["C001", "C002", "C003", "C001", "C004", "C005"],
    "customer_type": ["New", "Repeat", "New", "Repeat", "New", "Repeat"],
    "product_category": [
        "Electronics", "Furniture",
        "Electronics", "Electronics",
        "Clothing", "Electronics"
    ],
    "product_name": [
        "Headphones", "Office Chair",
        "Smart Watch", "Mouse",
        "Jacket", "Laptop"
    ],
    "quantity": [2, 1, 1, 3, 2, 1],
    "unit_price": [2000, 5500, 7000, 800, 3000, 55000],
    "discount": [200, 500, 700, 0, 300, 2000],
    "revenue": [3800, 5000, 6300, 2400, 5400, 53000],
    "cost": [3000, 4200, 5200, 1500, 4000, 47000],
    "profit": [800, 800, 1100, 900, 1400, 6000],
    "region": ["West", "South", "North", "West", "East", "South"],
    "churn_flag": [1, 0, 1, 0, 1, 0]
}


# 2. CREATE DATAFRAME

df = pd.DataFrame(data)
df["order_date"] = pd.to_datetime(df["order_date"])

print("✅ Data Loaded Successfully\n")
print(df.head())


# 3. MONTHLY SALES TREND

df["month"] = df["order_date"].dt.to_period("M")
monthly_sales = df.groupby("month")["revenue"].sum()

print("\n📈 Monthly Sales Trend:")
print(monthly_sales)

monthly_sales.plot(kind="line", title="Monthly Sales Trend")
plt.ylabel("Revenue")
plt.xlabel("Month")
plt.show()


# 4. PRODUCT PROFIT ANALYSIS

product_profit = (
    df.groupby("product_name")["profit"]
    .sum()
    .sort_values(ascending=False)
)

print("\n💰 Product-wise Profit:")
print(product_profit)

product_profit.plot(kind="bar", title="Product Profit Analysis")
plt.ylabel("Profit")
plt.show()


# 5. CUSTOMER CHURN ANALYSIS

overall_churn = df["churn_flag"].mean() * 100
print(f"\n Overall Churn Rate: {overall_churn:.2f}%")

churn_by_customer_type = (
    df.groupby("customer_type")["churn_flag"]
    .mean() * 100
)

print("\nChurn by Customer Type:")
print(churn_by_customer_type)


# 6. REGION-WISE PERFORMANCE

region_revenue = df.groupby("region")["revenue"].sum()

print("\n🌍 Region-wise Revenue:")
print(region_revenue)

region_revenue.plot(
    kind="pie",
    autopct="%1.1f%%",
    title="Region-wise Revenue Contribution"
)
plt.ylabel("")
plt.show()


# 7. FINAL BUSINESS INSIGHTS

print("\n FINAL BUSINESS INSIGHTS:")
print("1. Electronics category generates the highest revenue.")
print("2. New customers have higher churn risk than repeat customers.")
print("3. Laptop is the most profitable product.")
print("4. South and West regions perform better in sales.")
print("\n✅ End of Advanced Data Analytics Project")
