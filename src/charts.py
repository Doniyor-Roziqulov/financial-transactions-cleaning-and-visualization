import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter

df = pd.read_csv("sales_ready.csv")
df["Transaction_Date"] = pd.to_datetime(df["Transaction_Date"])

# Savdo summasi uchun yakunlangan tranzaksiyalarni olamiz
sales = df.loc[df["Transaction_Status"].eq("Completed")].copy()
sales["Sales_Amount"] = sales["Quantity"] * sales["Price"]

# 1. Har bir status bo‘yicha qatorlar soni
status_counts = df["Transaction_Status"].value_counts()

# 2. Har oy bo‘yicha savdo summasi
monthly_sales = (
    sales.assign(Month=sales["Transaction_Date"].dt.to_period("M"))
    .groupby("Month")["Sales_Amount"]
    .sum()
    .sort_index()
)

# 3. Savdo summasi bo‘yicha Top 10 mahsulot
top_products = (
    sales.groupby("Product_Name")["Sales_Amount"]
    .sum()
    .nlargest(10)
    .sort_values()
)

fig = plt.figure(figsize=(13, 9), layout="constrained")
grid = fig.add_gridspec(2, 2)
status_ax = fig.add_subplot(grid[0, 0])
product_ax = fig.add_subplot(grid[0, 1])
monthly_ax = fig.add_subplot(grid[1, :])

status_ax.bar(status_counts.index, status_counts.values, color="#2563EB")
status_ax.set(title="Tranzaksiya statuslari", ylabel="Qatorlar soni")

product_ax.barh(top_products.index, top_products.values, color="#0F766E")
product_ax.set(title="Savdo summasi bo‘yicha Top 10 mahsulot",
               xlabel="Savdo summasi")
product_ax.xaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))

monthly_ax.plot(
    monthly_sales.index.to_timestamp(),
    monthly_sales.values,
    color="#7C3AED",
    marker="o",
    markersize=3,
)
monthly_ax.set(title="Oylik savdo summasi", xlabel="Oy", ylabel="Savdo summasi")
monthly_ax.yaxis.set_major_formatter(StrMethodFormatter("{x:,.0f}"))
monthly_ax.grid(axis="y", alpha=0.25)

fig.suptitle("Savdo tahlili", fontsize=18, fontweight="bold")
fig.savefig("sales_charts.png", dpi=180)
plt.show()