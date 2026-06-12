import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ── Style ────────────────────────────────────────────────────────────────────
sns.set_theme(style="whitegrid", font_scale=1.05)
TEAL   = "#1A7A5E"
BLUE   = "#185FA5"
CORAL  = "#D85A30"
AMBER  = "#BA7517"
PURPLE = "#534AB7"
GRAY   = "#888780"
PALETTE = [TEAL, BLUE, CORAL, AMBER, PURPLE, GRAY]

OUT = "/home/claude/ecommerce_project/outputs"

# ── Load & Clean ─────────────────────────────────────────────────────────────
df = pd.read_csv("/home/claude/ecommerce_project/data/ecommerce_orders.csv", parse_dates=["order_date"])
df["month"]      = df["order_date"].dt.to_period("M")
df["month_name"] = df["order_date"].dt.strftime("%b")
df["month_num"]  = df["order_date"].dt.month
df["quarter"]    = df["order_date"].dt.quarter.map({1:"Q1",2:"Q2",3:"Q3",4:"Q4"})

delivered = df[df["order_status"] == "Delivered"]

# ── KPI Summary ──────────────────────────────────────────────────────────────
total_revenue    = delivered["revenue"].sum()
total_orders     = len(df)
delivered_orders = len(delivered)
avg_order_value  = delivered["revenue"].mean()
unique_customers = df["customer_id"].nunique()
return_rate      = (df["order_status"]=="Returned").sum() / total_orders * 100

print("=" * 50)
print("KPI SUMMARY")
print("=" * 50)
print(f"Total Revenue       : ₹{total_revenue:,.0f}")
print(f"Total Orders        : {total_orders:,}")
print(f"Delivered Orders    : {delivered_orders:,}")
print(f"Avg Order Value     : ₹{avg_order_value:,.0f}")
print(f"Unique Customers    : {unique_customers:,}")
print(f"Return Rate         : {return_rate:.1f}%")
print()

# ── 1. Monthly Revenue Trend ─────────────────────────────────────────────────
monthly = (delivered.groupby("month_num")
           .agg(revenue=("revenue","sum"), orders=("order_id","count"))
           .reset_index())
monthly["month_label"] = pd.to_datetime(monthly["month_num"], format="%m").dt.strftime("%b")

fig, ax1 = plt.subplots(figsize=(12, 5))
ax2 = ax1.twinx()
bars = ax1.bar(monthly["month_label"], monthly["revenue"]/1e5, color=TEAL, alpha=0.85, width=0.6, label="Revenue (₹ Lakh)")
ax2.plot(monthly["month_label"], monthly["orders"], color=CORAL, marker="o", linewidth=2.5, markersize=6, label="Orders")
ax1.set_ylabel("Revenue (₹ Lakh)", color=TEAL, fontweight="bold")
ax2.set_ylabel("Number of Orders", color=CORAL, fontweight="bold")
ax1.set_xlabel("")
ax1.tick_params(axis="y", labelcolor=TEAL)
ax2.tick_params(axis="y", labelcolor=CORAL)
ax1.set_title("Monthly Revenue & Order Volume — 2023", fontsize=14, fontweight="bold", pad=15)
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1+lines2, labels1+labels2, loc="upper left", framealpha=0.9)
plt.tight_layout()
plt.savefig(f"{OUT}/01_monthly_revenue_trend.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 01_monthly_revenue_trend.png")

# ── 2. Revenue by Category ───────────────────────────────────────────────────
cat_rev = (delivered.groupby("category")["revenue"]
           .sum().sort_values(ascending=True).reset_index())
cat_pct = cat_rev.copy()
cat_pct["pct"] = cat_pct["revenue"] / cat_pct["revenue"].sum() * 100

fig, ax = plt.subplots(figsize=(10, 5))
colors_bar = [TEAL, BLUE, CORAL, AMBER, PURPLE]
bars = ax.barh(cat_rev["category"], cat_rev["revenue"]/1e5, color=colors_bar, height=0.55)
for bar, row in zip(bars, cat_pct.itertuples()):
    ax.text(bar.get_width() + 0.3, bar.get_y() + bar.get_height()/2,
            f"₹{bar.get_width():.1f}L  ({row.pct:.1f}%)", va="center", fontsize=10, color="#333")
ax.set_xlabel("Revenue (₹ Lakh)", fontweight="bold")
ax.set_title("Revenue by Product Category", fontsize=14, fontweight="bold", pad=15)
ax.set_xlim(0, cat_rev["revenue"].max()/1e5 * 1.25)
sns.despine(left=True, bottom=False)
plt.tight_layout()
plt.savefig(f"{OUT}/02_revenue_by_category.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 02_revenue_by_category.png")

# ── 3. Top 10 Cities by Revenue ──────────────────────────────────────────────
city_rev = (delivered.groupby("city")["revenue"]
            .sum().sort_values(ascending=False).head(10).reset_index())

fig, ax = plt.subplots(figsize=(10, 5))
bar_colors = [TEAL if i < 3 else BLUE for i in range(len(city_rev))]
bars = ax.bar(city_rev["city"], city_rev["revenue"]/1e5, color=bar_colors, width=0.6)
ax.set_ylabel("Revenue (₹ Lakh)", fontweight="bold")
ax.set_title("Top 10 Cities by Revenue", fontsize=14, fontweight="bold", pad=15)
ax.tick_params(axis="x", rotation=30)
for bar in bars:
    ax.text(bar.get_x()+bar.get_width()/2, bar.get_height()+0.2,
            f"₹{bar.get_height():.1f}L", ha="center", va="bottom", fontsize=9, color="#444")
sns.despine()
plt.tight_layout()
plt.savefig(f"{OUT}/03_top_cities_revenue.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 03_top_cities_revenue.png")

# ── 4. Order Status Breakdown ────────────────────────────────────────────────
status_counts = df["order_status"].value_counts()
pie_colors = [TEAL, CORAL, AMBER, GRAY]
fig, ax = plt.subplots(figsize=(7, 6))
wedges, texts, autotexts = ax.pie(
    status_counts, labels=status_counts.index, autopct="%1.1f%%",
    colors=pie_colors, startangle=140, pctdistance=0.78,
    wedgeprops={"linewidth": 1.5, "edgecolor": "white"})
for at in autotexts:
    at.set_fontsize(11); at.set_fontweight("bold"); at.set_color("white")
ax.set_title("Order Status Distribution", fontsize=14, fontweight="bold", pad=15)
plt.tight_layout()
plt.savefig(f"{OUT}/04_order_status.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 04_order_status.png")

# ── 5. Payment Method Preference ─────────────────────────────────────────────
pay = df["payment_method"].value_counts().reset_index()
pay.columns = ["method", "count"]

fig, ax = plt.subplots(figsize=(9, 4))
bar_colors2 = [TEAL, BLUE, CORAL, AMBER, PURPLE]
bars = ax.barh(pay["method"], pay["count"], color=bar_colors2, height=0.55)
for bar in bars:
    ax.text(bar.get_width() + 10, bar.get_y() + bar.get_height()/2,
            str(int(bar.get_width())), va="center", fontsize=10)
ax.set_xlabel("Number of Orders", fontweight="bold")
ax.set_title("Payment Method Preference", fontsize=14, fontweight="bold", pad=15)
ax.set_xlim(0, pay["count"].max() * 1.15)
sns.despine(left=True)
plt.tight_layout()
plt.savefig(f"{OUT}/05_payment_methods.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 05_payment_methods.png")

# ── 6. Discount vs Revenue Heatmap (Category x Quarter) ──────────────────────
pivot = delivered.pivot_table(values="revenue", index="category",
                               columns="quarter", aggfunc="sum") / 1e5

fig, ax = plt.subplots(figsize=(9, 5))
sns.heatmap(pivot, annot=True, fmt=".1f", cmap="YlGn", ax=ax,
            linewidths=0.5, cbar_kws={"label": "Revenue (₹ Lakh)"})
ax.set_title("Revenue Heatmap — Category × Quarter (₹ Lakh)", fontsize=14, fontweight="bold", pad=15)
ax.set_xlabel("Quarter", fontweight="bold")
ax.set_ylabel("Category", fontweight="bold")
plt.tight_layout()
plt.savefig(f"{OUT}/06_category_quarter_heatmap.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 06_category_quarter_heatmap.png")

# ── 7. Discount Impact on Revenue ────────────────────────────────────────────
disc_rev = (delivered.groupby("discount_pct")["revenue"]
            .mean().reset_index())

fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(disc_rev["discount_pct"], disc_rev["revenue"], color=TEAL,
        marker="o", linewidth=2.5, markersize=7)
ax.fill_between(disc_rev["discount_pct"], disc_rev["revenue"], alpha=0.12, color=TEAL)
ax.set_xlabel("Discount %", fontweight="bold")
ax.set_ylabel("Avg Revenue per Order (₹)", fontweight="bold")
ax.set_title("Effect of Discount % on Average Order Revenue", fontsize=14, fontweight="bold", pad=15)
sns.despine()
plt.tight_layout()
plt.savefig(f"{OUT}/07_discount_impact.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 07_discount_impact.png")

# ── 8. Top 10 Products by Revenue ────────────────────────────────────────────
prod_rev = (delivered.groupby("product")["revenue"]
            .sum().sort_values(ascending=True).tail(10).reset_index())

fig, ax = plt.subplots(figsize=(10, 6))
colors_p = [TEAL if i >= 7 else BLUE for i in range(len(prod_rev))]
bars = ax.barh(prod_rev["product"], prod_rev["revenue"]/1e5, color=colors_p, height=0.6)
for bar in bars:
    ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
            f"₹{bar.get_width():.1f}L", va="center", fontsize=9)
ax.set_xlabel("Revenue (₹ Lakh)", fontweight="bold")
ax.set_title("Top 10 Products by Revenue", fontsize=14, fontweight="bold", pad=15)
ax.set_xlim(0, prod_rev["revenue"].max()/1e5 * 1.2)
sns.despine(left=True)
plt.tight_layout()
plt.savefig(f"{OUT}/08_top_products.png", dpi=150, bbox_inches="tight")
plt.close()
print("Saved: 08_top_products.png")

print("\nAll charts generated successfully!")
print(f"\nKEY METRICS FOR README:")
print(f"total_revenue={total_revenue:,.0f}")
print(f"avg_order_value={avg_order_value:,.0f}")
print(f"unique_customers={unique_customers}")
print(f"return_rate={return_rate:.1f}")
