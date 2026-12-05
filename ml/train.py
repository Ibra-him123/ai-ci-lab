import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, precision_score, recall_score
from sklearn.model_selection import train_test_split

FEATURES = ["files_changed", "lines_changed", "deps_updated"]
df = pd.read_csv("ml/build_history.csv")

X = df[FEATURES]
y = df["failed"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, stratify=y, random_state=42
)

models = {
    "logreg": LogisticRegression(max_iter=5000),
    "forest": RandomForestClassifier(random_state=42),
}

for name, model in models.items():
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    prec = precision_score(y_test, pred)
    rec = recall_score(y_test, pred)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    far = fp / (fp + tn)
    print(f"{name}: Precision={prec:.3f}, Recall={rec:.3f}, False Alarm Rate={far:.3f}")

joblib.dump(models["logreg"], "ml/model.joblib")
