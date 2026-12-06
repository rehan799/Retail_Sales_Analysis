# 🛒 Retail Data Analytics & Sales Dashboard (BlueMart)

An end-to-end Exploratory Data Analysis (EDA) and visualization project built on retail store data for BlueMart. This project transforms raw, multi-table retail data into actionable business insights covering store performance, regional sales trends, product profitability, and inventory bottlenecks.

---

## 📌 Project Overview
Retail businesses generate massive amounts of transactional data across multiple stores and product categories. The goal of this project is to clean, integrate, and analyze raw datasets to answer key business questions:
- Which stores and cities generate the highest revenue and profit margins?
- Which product categories and SKUs drive the majority of sales?
- Where are the critical inventory bottlenecks or stock-out risks?
- How do promotional campaigns impact overall order volume?

---

## 🛠️ Tech Stack & Tools Used
- **Language:** Python
- **Data Manipulation & Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib
- **Dashboarding:** Interactive HTML Executive Dashboard (generated via Claude AI)
- **Environment:** Vs code

---

## 📂 Dataset Architecture
The analysis integrates **6 relational CSV datasets** to form a unified analytical table:
1. `sales.csv` – Order transactions, quantities, and total sales value
2. `products.csv` – SKU details, categories, cost price, and selling price
3. `stores.csv` – Store IDs, locations, and city mappings
4. `customers.csv` – Customer demographics and segments
5. `inventory.csv` – Current stock levels and reorder thresholds
6. `promotions.csv` – Discount campaigns and promotional periods

---

## 🔍 Key Analytical Steps
1. **Data Wrangling & Cleaning:** Handled missing values, standardized column formats, removed duplicates, and validated data types across all 6 tables.
2. **Data Integration:** Performed relational merges using `Pandas` to combine sales transactions with store, product, and inventory metadata.
3. **Exploratory Data Analysis (EDA):** Grouped and aggregated metrics to evaluate city-wise revenue, store-level rankings, profit margins, and category trends.
4. **Visualization & Reporting:** Plotted comparative bar charts and trend graphs using `Matplotlib` and compiled key KPIs into an interactive HTML management dashboard.

---

## 📊 Key Business Insights
- **Store & Regional Performance:** Identified top-performing BlueMart branches vs. underperforming locations requiring operational support.
- **Category & SKU Drivers:** Highlighted high-margin product categories and top revenue-generating SKUs.
- **Inventory Optimization:** Flagged fast-moving items with low stock levels to prevent potential stock-outs.
