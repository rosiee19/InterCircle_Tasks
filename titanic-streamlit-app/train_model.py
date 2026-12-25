"""Train the Titanic Decision Tree and save it. Run in Colab or locally."""
import joblib
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

FEATURES = ["pclass", "sex", "age", "fare"]

df = sns.load_dataset("titanic")[["survived"] + FEATURES].dropna()
df["sex"] = df["sex"].map({"male": 0, "female": 1})

X_train, X_test, y_train, y_test = train_test_split(
    df[FEATURES], df["survived"], test_size=0.2, random_state=42, stratify=df["survived"])

model = DecisionTreeClassifier(max_depth=4, random_state=42).fit(X_train, y_train)
print(f"Test accuracy: {model.score(X_test, y_test):.3f}")
joblib.dump(model, "model.joblib")
print("Saved model.joblib")
