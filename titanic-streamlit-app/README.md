<div align="center">

# 🚢 Titanic Survival Predictor

### Interactive Machine Learning Web App

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-Decision%20Tree-F7931E?logo=scikitlearn&logoColor=white)
![Accuracy](https://img.shields.io/badge/Test%20Accuracy-79.7%25-brightgreen)

*InternCircle | Data Science & AI | Project 05*

**🔗 Live App:** _add your Streamlit link here_

</div>

---

## 📑 Contents
Overview · Screenshot · Features · Model · How It Works · Sample Predictions · Run · Deploy · Limitations

## 📖 Overview
A trained model inside a notebook is hard for others to try. This project turns a Titanic survival classifier into a web app: choose passenger details, click **Predict**, and see the estimated chance of survival.

## 📸 Prediction Screenshot

<p align="center"><img src="prediction.png" width="600" alt="Prediction screenshot"></p>

## 🛠️ Tech Stack
| Tool | Used for |
|---|---|
| Python | Programming language |
| pandas | Preparing data and input rows |
| seaborn | Loading the Titanic dataset |
| scikit-learn | Training the Decision Tree |
| joblib | Saving and loading the model |
| Streamlit | Web interface |

## ✨ Features
- 🎛️ Dropdown, radio button and sliders with sensible limits
- ⚡ Real-time prediction with survival probability
- 💾 Model saved with `joblib` and cached with `@st.cache_resource`
- 🛡️ Friendly messages for a missing or unloadable model

## 🧠 Model
| Item | Detail |
|---|---|
| Algorithm | Decision Tree (`max_depth=4`) |
| Features | `pclass`, `sex`, `age`, `fare` |
| Data | Titanic (seaborn), 714 rows after removing missing ages |
| Baseline accuracy | 59.4% |
| Test accuracy | 79.7% |

## 🎚️ App Inputs
| Input | Widget | Range | Default |
|---|---|---|---|
| Ticket class | Dropdown | 1st, 2nd, 3rd | 3rd |
| Sex | Radio button | female, male | female |
| Age | Slider | 1 to 80 | 30 |
| Fare paid (£) | Slider | 0 to 512 | 30 |

## 🔄 How It Works
`User input` ➜ `One-row DataFrame` ➜ `predict_proba` ➜ `Survival chance`

1. `train_model.py` removes rows with missing values, encodes sex (male = 0, female = 1), trains the tree and saves `model.joblib`
2. `app.py` loads the model once and keeps it cached
3. Your inputs become a one-row table in the same column order used in training
4. `predict_proba` returns the survival probability
5. 50% or higher is shown as **Survived**

## 🧪 Sample Predictions
| Class | Sex | Age | Fare (£) | Survival chance |
|---|---|---|---|---|
| 1 | female | 30 | 30 | 96% |
| 3 | female | 30 | 30 | 0% |
| 3 | female | 30 | 8 | 59% |
| 1 | male | 30 | 30 | 66% |
| 3 | male | 30 | 8 | 14% |
| 2 | male | 5 | 20 | 91% |

A result of 0% or 100% does not mean certainty. It means all training passengers in that tree branch had the same outcome.

## ▶️ Run Locally
```bash
pip install -r requirements.txt
streamlit run app.py
```
To retrain the model: `python train_model.py`

## ☁️ Deploy
1. Push this folder to a public GitHub repository
2. Sign in at [share.streamlit.io](https://share.streamlit.io) and create a new app
3. Select the repository, set the main file to `app.py`, choose Python 3.12 and deploy

## 📁 Files
```
├── app.py
├── train_model.py
├── model.joblib
├── requirements.txt
├── prediction.png
└── README.md
```

## 🚧 Limitations
- Small dataset, so accuracy can change with a different split
- Rows with missing age were removed, which may add bias
- Only four features are used
- A single decision tree gives step-like probabilities

## 🚀 Future Improvements
- Try Random Forest and Logistic Regression
- Choose tree depth with cross-validation
- Fill missing ages instead of removing rows
- Show which features influenced each prediction

## 📚 What This Project Covers
- Saving and loading a model with `joblib`
- Building an interface with Streamlit
- Caching and input limits
- Preparing an app for deployment

## ⚠️ Disclaimer
An educational example based on a historical dataset. It is not advice. No personal data is stored.

---

<div align="center">

**Roshini** · [GitHub](https://github.com/rosiee19) · [LinkedIn](https://linkedin.com/in/roshini-pawar-j-33227a454)

</div>
