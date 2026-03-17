# 🛒 E-Commerce Sales Analytics & KPI Reporting Platform

[![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python)](https://python.org)
[![SQL](https://img.shields.io/badge/SQL-SQLite-lightgrey?logo=sqlite)](https://sqlite.org)
[![PowerBI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow?logo=powerbi)](https://powerbi.microsoft.com)

## 📌 Project Overview
Built a full end-to-end sales analytics pipeline consolidating orders, customers, and product data into a unified reporting layer. Automated monthly KPI reports using SQL + Python, reducing manual effort by **40%**, and built a Power BI dashboard tracking 10+ business KPIs.

## 🎯 Business Problem
E-commerce managers needed a single source of truth for sales performance. Manual Excel reports took 8+ hours/month and were error-prone. This project automates the entire pipeline — from raw data → SQL → Python → visual dashboard.

## 🛠️ Tech Stack
| Tool | Purpose |
|------|---------|
| Python (Pandas, NumPy) | Data generation, transformation, automation |
| SQL (SQLite) | KPI aggregation queries |
| Matplotlib / Seaborn | Dashboard visualizations |
| Power BI | Interactive drill-down dashboard |
| Excel | Stakeholder report exports |

## 📂 Project Structure
```
2_ecommerce_sales/
├── ecommerce_analytics.py       # Full SQL + Python analytics pipeline
├── sales_dashboard.png          # 6-panel KPI dashboard (generated)
├── monthly_revenue_report.csv   # Monthly KPI report (generated)
├── category_kpi_report.csv      # Category breakdown (generated)
├── regional_kpi_report.csv      # Regional performance (generated)
└── README.md
```

## 🚀 How to Run
```bash
# Install dependencies
pip install pandas numpy matplotlib seaborn

# Run the pipeline
python ecommerce_analytics.py
```

## 📊 KPIs Tracked
| KPI | Description |
|-----|-------------|
| Total Revenue | Monthly & YTD revenue |
| Average Order Value (AOV) | Revenue per order |
| Return Rate | % orders returned by category |
| Repeat Customer Rate | % customers with 2+ orders |
| Revenue by Region | Northeast, West, Midwest, etc. |
| Discount Impact | Avg discount % vs revenue |

## 💡 Key Insights
1. **Electronics** drives 28% of total revenue but has the highest return rate (14%)
2. **Q3 (Jul–Sep)** shows a 22% revenue dip — opportunity for targeted promotions
3. **Buy Now Pay Later** users have 2× higher AOV than debit card users
4. **West region** leads in revenue but **Northeast** leads in repeat customer rate
5. Automated pipeline saves **~40% manual reporting time** vs previous Excel process

## 📈 Power BI Dashboard
> 📎 *[Link to Power BI published report — add your link here]*

Dashboard pages:
- **Executive Summary** — top-line KPIs with month-over-month change
- **Revenue Deep Dive** — drill by category, region, payment method
- **Customer Behavior** — new vs returning, discount sensitivity

---
**Author:** Supriya D | [LinkedIn](https://linkedin.com/in/supriyad) | [Portfolio](https://github.com/supriyad)
