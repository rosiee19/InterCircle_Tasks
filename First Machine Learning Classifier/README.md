<div align="center">

# 🚢 Titanic Survival Prediction

### First Machine Learning Classifier with Scikit-Learn

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Decision%20Tree-F7931E?logo=scikitlearn&logoColor=white)
![Colab](https://img.shields.io/badge/Google-Colab-F9AB00?logo=googlecolab&logoColor=white)
![Accuracy](https://img.shields.io/badge/Test%20Accuracy-79.7%25-brightgreen)

*InternCircle | Data Science & AI | Project 04*

</div>

---

## 🎯 Problem Statement
Predict whether a passenger **survived** from their **class, sex, age and fare**.
`survived` is the target; `pclass`, `sex`, `age`, `fare` are the features.

## 🔄 Pipeline
`Load data` ➜ `Clean` ➜ `Split 80/20` ➜ `Baseline` ➜ `Train` ➜ `Evaluate` ➜ `Tune depth`

## 📊 Dataset
- Titanic dataset from `seaborn` (891 rows)
- 177 rows with missing `age` dropped ➜ **714 rows**
- `sex` encoded: male = 0, female = 1
- Stratified split: **571 train / 143 test**, `random_state=42`

## 🏆 Results (`max_depth=4`)

| Metric | Score |
|---|---|
| Baseline (always "Died") | 59.4% |
| Train accuracy | 84.8% |
| **Test accuracy** | **79.7%** |
| Test MSE | 0.203 |

✅ The model beats the baseline by about **20 percentage points**.
*(For 0/1 labels, MSE is the same as the error rate.)*

## 🧩 Confusion Matrix

<p align="center"><img src="confusion_matrix.png" width="450" alt="Confusion matrix"></p>

| Cell | Count | Meaning |
|---|---|---|
| True Negative | 72 | Died, predicted died |
| False Positive | 13 | Died, predicted survived |
| False Negative | 16 | Survived, predicted died |
| True Positive | 42 | Survived, predicted survived |

For survivors: **precision 0.76**, **recall 0.72**.

## 📈 Overfitting Check

<p align="center"><img src="depth_vs_accuracy.png" width="600" alt="Tree depth vs accuracy"></p>

| Depth | Train | Test |
|---|---|---|
| 1 | 77.9% | 78.3% |
| 3 | 81.8% | 81.1% |
| 4 | 84.8% | 79.7% |
| 8 | 92.5% | 79.0% |
| 12 | 96.8% | 77.6% |

As depth grows, train accuracy keeps rising but test accuracy does not. Deep trees memorise noise in the training data.

> Depth 3 scored highest on this test set. I kept depth 4 as set in the task guide; choosing depth using the test set would give an optimistic score. Cross-validation is the better way to pick it.

## ⭐ Feature Importance

<p align="center"><img src="feature_importance(1).png" width="500" alt="Feature importance"></p>

| Feature | Importance |
|---|---|
| sex | 0.545 |
| pclass | 0.235 |
| age | 0.138 |
| fare | 0.082 |

## 🌳 Decision Tree

<p align="center"><img src="decision_tree.png" width="100%" alt="Decision tree"></p>

## ⚠️ Limitations
- Small dataset (143 test rows), so the score is noisy
- Dropping missing `age` removed about 20% of the data and may add bias
- Only 4 features used
- A single decision tree is sensitive to changes in the data

## ▶️ How to Run
1. Open `titanic_classifier.ipynb` in [Google Colab](https://colab.research.google.com/)
2. Click **Runtime ➜ Run all**

## 🚀 Future Improvements
- Fill missing ages instead of dropping rows
- Use cross-validation to choose depth
- Try Random Forest and Logistic Regression

## 📁 Files
```
├── titanic_classifier.ipynb
├── README.md
├── confusion_matrix.png
├── depth_vs_accuracy.png
├── feature_importance.png
└── decision_tree.png
```

---

<div align="center">

**Roshini** · [GitHub](https://github.com/rosiee19) · [LinkedIn](https://linkedin.com/in/roshini-pawar-j-33227a454)

</div>
