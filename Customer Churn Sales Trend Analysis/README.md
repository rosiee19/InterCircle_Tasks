<div align="center">

# 🛒 E-commerce Sales Trend Analysis

**Turning 2,970 orders into three business actions**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0)
![Data](https://img.shields.io/badge/Data-Simulated-orange)

*InternCircle · Data Science & AI · Project 3*

| 💰 Revenue | 🏆 Best month | 📦 Top category | 👑 Top 10% customers |
|:---:|:---:|:---:|:---:|
| **Rs 44.8 lakh** | **November** | **Electronics (40.1%)** | **48.9% of revenue** |

</div>

---

## 🎯 Business questions
1. Which months and categories earn the most?
2. Who are our best customers?
3. What should we do next?

## 🧪 Data
**Simulated data**, generated in the notebook (random seed 7). No real customer data is used.

- 3,020 raw rows, with 30 missing amounts and 20 duplicates added on purpose
- 2,970 clean orders from 371 customers, January to December 2025
- Assumptions built into the generator: higher order volume in October and November, and uneven buying frequency across customers

## ⚙️ Method
Cleaning, date features (month, weekday, quarter), monthly totals with `pct_change()`, `groupby` and `pivot_table` by category, Pareto analysis and simple customer segments.

## 🔍 Key findings
| Measure | Result |
|---|---|
| Total revenue | Rs 44.8 lakh |
| Best month | November (Rs 5.64 lakh) |
| Worst month | August (Rs 3.10 lakh) |
| Top category | Electronics (40.1% of revenue) |
| Top 10% of customers | 48.9% of revenue |
| Customers needed for 80% of revenue | 37.2% |

## 📊 Visual insights

### 📈 Monthly revenue
![Monthly revenue](images/monthly_revenue.png)

### 🏷️ Revenue by category
![Revenue by category](images/category_revenue.png)

### 🗓️ Month by category
![Month by category](images/month_category_heatmap.png)

### 👥 Customer Pareto curve
![Customer Pareto curve](images/customer_pareto.png)

## 💡 Recommendations
1. 🎁 **Reward** the top 37 customers with a loyalty programme.
2. 📦 **Stock up** on Electronics by September.
3. 📩 **Win back** 106 inactive customers, and test the offer against a control group.

Details are in the [business brief](business_brief.md).

## 🚀 How to run
**Google Colab:** upload `sales_trend_analysis.ipynb` and choose *Runtime > Run all*. Charts are saved in the `images/` folder.

**Locally:**
```bash
pip install jupyter pandas numpy matplotlib seaborn
jupyter notebook sales_trend_analysis.ipynb
```

## 📁 Files
```
├── sales_trend_analysis.ipynb
├── business_brief.md
├── orders_clean.csv
├── images/
└── README.md
```

## ⚠️ Limitations
The data is simulated, so the results show the method and do not describe a real market. One year of data cannot confirm that a seasonal pattern repeats. Revenue is analysed, not profit.

## 👩‍💻 Author
Roshini J, B.Tech Artificial Intelligence and Data Science
