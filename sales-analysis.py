import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
data = pd.read_csv("sales_data.csv")

# Create Total Sales column
data["Total_Sales"] = data["Quantity"] * data["Price"]

# 1️⃣ Total Revenue
total_revenue = data["Total_Sales"].sum()
print("Total Revenue:", total_revenue)

# 2️⃣ Best Selling Product
best_product = data.groupby("Product")["Quantity"].sum().idxmax()
print("Best Selling Product:", best_product)

# 3️⃣ Monthly Revenue
data["Date"] = pd.to_datetime(data["Date"])
data["Month"] = data["Date"].dt.month

monthly_sales = data.groupby("Month")["Total_Sales"].sum()
print("\nMonthly Revenue:")
print(monthly_sales)

# 4️⃣ Visualization - Monthly Sales
plt.figure(figsize=(8,5))
monthly_sales.plot(kind="bar", color="skyblue")
plt.title("Monthly Sales Revenue")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.tight_layout()
plt.show()