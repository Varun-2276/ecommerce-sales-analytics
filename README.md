# E-Commerce Sales Analytics Dashboard
### End-to-End Exploratory Data Analysis using Python

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)](https://python.org)
[![Pandas](https://img.shields.io/badge/Pandas-2.0-green?logo=pandas)](https://pandas.pydata.org)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-orange?logo=jupyter)](https://jupyter.org)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen)]()

---

## Overview

An end-to-end data analysis project on a synthetic Indian e-commerce dataset (5,000 orders, Jan–Dec 2023). This project covers the full data analyst workflow: data cleaning, exploratory data analysis (EDA), business KPI calculation, and visual storytelling.

---

## Key Results

| Metric | Value |
|--------|-------|
| Total Revenue | ₹1.38 Crore |
| Total Orders | 5,000 |
| Avg Order Value | ₹3,546 |
| Unique Customers | 1,442 |
| Delivery Rate | 78.1% |
| Return Rate | 10.2% |

---

## Project Structure

```
ecommerce-sales-analytics/
│
├── data/
│   └── ecommerce_orders.csv       # Dataset (5,000 orders)
│
├── notebooks/
│   └── ecommerce_analysis.ipynb   # Main analysis notebook
│
├── outputs/
│   ├── 01_monthly_revenue_trend.png
│   ├── 02_revenue_by_category.png
│   ├── 03_top_cities_revenue.png
│   ├── 04_order_status.png
│   ├── 05_payment_methods.png
│   ├── 06_category_quarter_heatmap.png
│   ├── 07_discount_impact.png
│   └── 08_top_products.png
│
├── src/
│   ├── generate_data.py           # Dataset generation script
│   └── analysis.py                # Standalone analysis script
│
├── requirements.txt
└── README.md
```

---

## Analysis Performed

1. **Monthly Revenue & Order Trend** — Dual-axis chart showing revenue and order volume across all 12 months
2. **Revenue by Category** — Horizontal bar chart with % contribution for all 5 categories
3. **Top 10 Cities by Revenue** — City-level performance breakdown
4. **Order Status Distribution** — Pie chart of Delivered / Returned / Cancelled / Pending
5. **Payment Method Preference** — UPI, Credit Card, Debit Card, Net Banking, COD breakdown
6. **Category × Quarter Heatmap** — Revenue heatmap to identify seasonal patterns
7. **Discount Impact Analysis** — Effect of discount % on average order revenue
8. **Top 10 Products by Revenue** — Best-performing SKUs

---

## Key Business Insights

- **Q4 (Oct–Dec) drives peak revenue** — festive season (Diwali, Big Billion Day equivalent) accounts for ~30% of annual revenue
- **Electronics is the #1 category** — contributes the highest revenue; ideal for targeted marketing investment
- **UPI dominates payments** — consistent with India's digital payments growth; COD still ~20% of orders
- **10.2% return rate** — highest in Electronics and Clothing; better product descriptions and sizing guides could reduce this
- **15–20% discounts offer the best revenue-to-discount ratio** — beyond 20%, margins compress without proportional volume gain

---

## Setup & Run

```bash
# Clone the repo
git clone https://github.com/varunkumar2207/ecommerce-sales-analytics.git
cd ecommerce-sales-analytics

# Install dependencies
pip install -r requirements.txt

# Run the analysis (generates all charts)
python src/analysis.py

# Or open the notebook
jupyter notebook notebooks/ecommerce_analysis.ipynb
```

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Core language |
| Pandas | Data manipulation & cleaning |
| NumPy | Numerical operations |
| Matplotlib | Chart creation |
| Seaborn | Statistical visualisation |
| Jupyter Notebook | Interactive analysis |

---

## Dataset

Synthetic dataset generated to simulate realistic Indian e-commerce patterns including:
- Seasonal demand spikes (Q4 festive season)
- City-tier distribution (Metro vs Tier-2)
- Indian payment method mix (UPI heavy)
- Realistic pricing in INR across 5 categories

---

## Author

**Varun Kumar**  
BCA Data Science | SRM University  
[LinkedIn](https://linkedin.com/in/varunkumar2207) · [GitHub](https://github.com/varunkumar2207)
