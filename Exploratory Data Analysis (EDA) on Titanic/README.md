<div align="center">

# 🚢 Titanic Survival Analysis 📊

**Who was most likely to survive? Let the data answer.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-EDA-150458?logo=pandas&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)

</div>

---

## 📌 Overview
Exploratory Data Analysis of **891 Titanic passengers** to see how **sex, ticket class and age** relate to survival.

## 🧹 Data Cleaning
| Issue | Fix |
|---|---|
| 🎂 `age`: 177 missing | Median of same class and sex |
| 🛳️ `deck`: 688 missing | Dropped |
| ⚓ `embarked`, `embark_town`: 2 missing each | Most common value |
| 👯 107 duplicate rows | Kept (no passenger ID) |

## 🔍 Key Findings
| Factor | Survival rate |
|---|---|
| 👩 Sex | Female **74%** · Male 19% |
| 🎫 Class | 1st **63%** · 2nd 47% · 3rd 24% |
| 🧒 Age | Child **58%** · Teen 43% · Adult 39% · Middle-aged 39% · Senior 23% |

<sub>Age uses recorded values only. Senior group has just 22 passengers.</sub>

![Survival rate by sex, class and age](survival_chart.png)

## 💡 Conclusion
🥇 **Highest:** 1st class women (**97%**)<br>
🔻 **Lowest:** 3rd class men (**14%**)

⚠️ These are associations, not proof of cause.

## ▶️ Run It
```bash
pip install pandas seaborn matplotlib jupyter
jupyter notebook titanic_eda.ipynb
```

---

<div align="center">

👩‍💻 **Roshini** · B.Tech AI & Data Science · [GitHub](https://github.com/rosiee19)

</div>
