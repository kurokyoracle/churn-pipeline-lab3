import pickle
from pathlib import Path
from sklearn.ensemble import GradientBoostingClassifier

MODEL_PATH = Path(__file__).parent.parent / "models" / "churn_model.pkl"

def train_model(X, y):
    clf = GradientBoostingClassifier(n_estimators=50, max_depth=3, random_state=42)
    clf.fit(X, y)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(MODEL_PATH, "wb") as f:
        pickle.dump(clf, f)
    return clf

def predict_proba(X):
    if not MODEL_PATH.exists():
        raise FileNotFoundError("Модель не найдена.")
    with open(MODEL_PATH, "rb") as f:
        clf = pickle.load(f)
    return clf.predict_proba(X)[:, 1]
