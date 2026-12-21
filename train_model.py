import json, joblib, pandas as pd
import matplotlib; matplotlib.use("Agg")
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, ConfusionMatrixDisplay
from utils.preprocessing import build_preprocessor, FEATURES

def train():
    df = pd.read_csv("dataset/fertilizer.csv").drop_duplicates().dropna(subset=["Crop", "Fertilizer"])
    Xtr, Xte, ytr, yte = train_test_split(df[FEATURES], df.Fertilizer, test_size=0.2,
                                          stratify=df.Fertilizer, random_state=42)
    prep = build_preprocessor()
    A, B = prep.fit_transform(Xtr), prep.transform(Xte)   # fit on training data only
    models = {"Random Forest": RandomForestClassifier(n_estimators=100, max_depth=14, random_state=42),
              "Decision Tree": DecisionTreeClassifier(random_state=42),
              "KNN": KNeighborsClassifier(7)}
    scores = {}
    for name, m in models.items():
        pred = m.fit(A, ytr).predict(B)
        p, r, f, _ = precision_recall_fscore_support(yte, pred, average="macro", zero_division=0)
        scores[name] = dict(accuracy=accuracy_score(yte, pred), precision=p, recall=r, f1=f)
    rf = models["Random Forest"]
    joblib.dump(rf, "models/fertilizer_model.pkl", compress=3)
    joblib.dump(prep, "models/preprocessing_pipeline.pkl")
    d = ConfusionMatrixDisplay.from_predictions(yte, rf.predict(B), xticks_rotation=45, cmap="Greens")
    d.figure_.savefig("models/confusion_matrix.png", bbox_inches="tight")
    json.dump(scores, open("models/metrics.json", "w"), indent=2)
    return scores

if __name__ == "__main__":
    print(pd.DataFrame(train()).T.round(3))
