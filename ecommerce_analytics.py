"""
E-Commerce Sales Analytics & KPI Reporting Platform
====================================================
Author : Supriya D
Tools  : Python, Pandas, SQLite (SQL), Matplotlib, Seaborn
         (Mirrors a real-world SQL → Power BI pipeline)
"""

import pandas as pd
import numpy as np
import sqlite3
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import seaborn as sns
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings("ignore")

print("=" * 60)
print("  E-COMMERCE SALES ANALYTICS PLATFORM")
print("=" * 60)

# ─── 1. GENERATE SYNTHETIC DATASET ───────────────────────────────────────────
np.random.seed(42)
n = 8000

categories    = ["Electronics","Clothing","Home & Kitchen","Books","Sports","Beauty"]
regions       = ["Northeast","Southeast","Midwest","West","Southwest"]
pay_methods   = ["Credit Card","Debit Card","PayPal","Buy Now Pay Later"]
start_date    = datetime(2023, 1, 1)

orders = pd.DataFrame({
    "order_id":       range(1, n+1),
    "customer_id":    np.random.randint(1000, 4000, n),
    "order_date":     [start_date + timedelta(days=int(d)) for d in np.random.randint(0, 365, n)],
    "category":       np.random.choice(categories, n, p=[0.28,0.22,0.20,0.10,0.12,0.08]),
    "region":         np.random.choice(regions, n),
    "payment_method": np.random.choice(pay_methods, n, p=[0.45,0.25,0.20,0.10]),
    "unit_price":     np.round(np.random.uniform(5, 500, n), 2),
    "quantity":       np.random.choice([1,2,3,4,5], n, p=[0.50,0.28,0.12,0.06,0.04]),
    "discount_pct":   np.random.choice([0,5,10,15,20], n, p=[0.55,0.15,0.15,0.10,0.05]),
    "returned":       np.random.choice([0,1], n, p=[0.88,0.12]),
})

orders["revenue"]       = np.round(orders["unit_price"] * orders["quantity"] * (1 - orders["discount_pct"]/100), 2)
orders["month"]         = orders["order_date"].dt.to_period("M").astype(str)
orders["quarter"]       = orders["order_date"].dt.to_period("Q").astype(str)
orders["day_of_week"]   = orders["order_date"].dt.day_name()

print(f"\n✅ Dataset: {n:,} orders | {orders['customer_id'].nunique():,} unique customers")
print(f"   Date range: {orders['order_date'].min().date()} → {orders['order_date'].max().date()}")
print(f"   Total Revenue: ${orders['revenue'].sum():,.2f}\n")

# ─── 2. LOAD INTO SQLite & RUN SQL QUERIES ────────────────────────────────────
print("── SQL Analytics Layer ──────────────────────────────────")

conn = sqlite3.connect(":memory:")
orders.to_sql("orders", conn, index=False, if_exists="replace")

# Query 1 — Monthly Revenue Trend
monthly_revenue = pd.read_sql("""
    SELECT
        month,
        COUNT(order_id)           AS total_orders,
        SUM(revenue)              AS total_revenue,
        AVG(revenue)              AS avg_order_value,
        SUM(CASE WHEN returned=1 THEN 1 ELSE 0 END) * 1.0 / COUNT(*) AS return_rate
    FROM orders
    GROUP BY month
    ORDER BY month
""", conn)

# Query 2 — KPIs by Category
category_kpi = pd.read_sql("""
    SELECT
        category,
        COUNT(DISTINCT customer_id)  AS unique_customers,
        SUM(revenue)                 AS total_revenue,
        ROUND(AVG(unit_price),2)     AS avg_price,
        ROUND(AVG(discount_pct),1)   AS avg_discount,
        ROUND(SUM(CASE WHEN returned=1 THEN 1 ELSE 0 END)*100.0/COUNT(*),1) AS return_rate_pct
    FROM orders
    GROUP BY category
    ORDER BY total_revenue DESC
""", conn)

# Query 3 — Regional Performance
regional_kpi = pd.read_sql("""
    SELECT
        region,
        SUM(revenue)           AS total_revenue,
        COUNT(order_id)        AS order_count,
        AVG(revenue)           AS avg_order_value,
        COUNT(DISTINCT customer_id) AS unique_customers
    FROM orders
    GROUP BY region
    ORDER BY total_revenue DESC
""", conn)

# Query 4 — Repeat Customer Rate
repeat_customers = pd.read_sql("""
    SELECT
        COUNT(CASE WHEN order_count > 1 THEN 1 END) * 100.0 / COUNT(*) AS repeat_customer_rate
    FROM (
        SELECT customer_id, COUNT(order_id) AS order_count
        FROM orders GROUP BY customer_id
    )
""", conn)

print(f"\n   📋 Monthly Revenue Query → {len(monthly_revenue)} rows")
print(f"   📋 Category KPI Query    → {len(category_kpi)} rows")
print(f"   📋 Regional KPI Query    → {len(regional_kpi)} rows")
print(f"   📋 Repeat Customer Rate  → {repeat_customers.iloc[0,0]:.1f}%")

# ─── 3. KPI DASHBOARD ─────────────────────────────────────────────────────────
print("\n── KPI Dashboard ────────────────────────────────────────")

total_rev    = orders["revenue"].sum()
total_orders = len(orders)
aov          = orders["revenue"].mean()
return_rate  = orders["returned"].mean()
unique_cust  = orders["customer_id"].nunique()

print(f"   💰 Total Revenue    : ${total_rev:>12,.2f}")
print(f"   🛒 Total Orders     : {total_orders:>12,}")
print(f"   📦 Avg Order Value  : ${aov:>12.2f}")
print(f"   🔄 Return Rate      : {return_rate:>11.1%}")
print(f"   👤 Unique Customers : {unique_cust:>12,}")

# ─── 4. VISUALIZATIONS ────────────────────────────────────────────────────────
fig = plt.figure(figsize=(18, 12))
fig.suptitle("E-Commerce Sales Analytics Dashboard", fontsize=16, fontweight="bold", y=0.98)

# Monthly Revenue
ax1 = fig.add_subplot(3, 3, (1,2))
months = monthly_revenue["month"].str[-5:]
ax1.bar(months, monthly_revenue["total_revenue"]/1000, color="#1F4E79", alpha=0.85, label="Revenue")
ax1.set_title("Monthly Revenue Trend (2023)"); ax1.set_ylabel("Revenue ($K)")
ax1.tick_params(axis='x', rotation=45)
ax2 = ax1.twinx()
ax2.plot(months, monthly_revenue["avg_order_value"], color="#F44336", lw=2, marker="o", label="AOV")
ax2.set_ylabel("Avg Order Value ($)", color="#F44336")

# Revenue by Category
ax3 = fig.add_subplot(3, 3, 3)
colors_cat = ["#1F4E79","#2E75B6","#4472C4","#9DC3E6","#BDD7EE","#DEEAF1"]
category_kpi.set_index("category")["total_revenue"].sort_values().plot.barh(
    ax=ax3, color=colors_cat, edgecolor="white")
ax3.set_title("Revenue by Category"); ax3.set_xlabel("Revenue ($)")
ax3.xaxis.set_major_formatter(mtick.FuncFormatter(lambda x,_: f"${x/1000:.0f}K"))

# Regional Revenue
ax4 = fig.add_subplot(3, 3, 4)
regional_kpi.set_index("region")["total_revenue"].plot.pie(
    ax=ax4, autopct="%1.1f%%", startangle=90,
    colors=["#1F4E79","#2E75B6","#4472C4","#9DC3E6","#BDD7EE"],
    wedgeprops=dict(edgecolor="white"))
ax4.set_title("Revenue by Region"); ax4.set_ylabel("")

# Return Rate by Category
ax5 = fig.add_subplot(3, 3, 5)
category_kpi.set_index("category")["return_rate_pct"].sort_values(ascending=True).plot.barh(
    ax=ax5, color="#E74C3C", alpha=0.8, edgecolor="white")
ax5.set_title("Return Rate by Category (%)"); ax5.set_xlabel("Return Rate (%)")

# Avg Discount by Category
ax6 = fig.add_subplot(3, 3, 6)
category_kpi.set_index("category")["avg_discount"].plot.bar(
    ax=ax6, color="#2E75B6", alpha=0.85, edgecolor="white")
ax6.set_title("Avg Discount % by Category"); ax6.set_ylabel("Discount %")
ax6.tick_params(axis='x', rotation=30)

# Revenue heatmap: Month × Category
ax7 = fig.add_subplot(3, 3, (7,9))
heatmap_data = orders.groupby(["month","category"])["revenue"].sum().unstack(fill_value=0)
heatmap_data.index = heatmap_data.index.str[-5:]
sns.heatmap(heatmap_data/1000, ax=ax7, cmap="Blues", annot=True, fmt=".0f",
            linewidths=0.5, cbar_kws={"label":"Revenue ($K)"})
ax7.set_title("Revenue Heatmap: Month × Category ($K)")
ax7.tick_params(axis='x', rotation=30)

plt.tight_layout()
plt.savefig("sales_dashboard.png", dpi=120, bbox_inches="tight")
plt.close()
print("\n   📊 Dashboard saved → sales_dashboard.png")

# ─── 5. EXPORT REPORTS ────────────────────────────────────────────────────────
print("\n── Exporting Reports ────────────────────────────────────")
monthly_revenue.to_csv("monthly_revenue_report.csv", index=False)
category_kpi.to_csv("category_kpi_report.csv", index=False)
regional_kpi.to_csv("regional_kpi_report.csv", index=False)
print("   📁 monthly_revenue_report.csv")
print("   📁 category_kpi_report.csv")
print("   📁 regional_kpi_report.csv")

conn.close()
print("\n✅ Pipeline complete!\n")
