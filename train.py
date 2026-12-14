from pathlib import Path
import re
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"

def read_data(filename, columns):
    path = DATA / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing {path}. Copy the dataset file into the data folder.")
    rows = []
    with path.open("r", encoding="utf-8", errors="replace") as f:
        for line_no, line in enumerate(f, 1):
            line = line.strip()
            if not line:
                continue
            parts = re.split(r"\s*:::\s*", line, maxsplit=len(columns)-1)
            if len(parts) == len(columns):
                rows.append(parts)
            else:
                print(f"Skipping malformed line {line_no} in {filename}")
    return pd.DataFrame(rows, columns=columns)

def make_text(df):
    return (df["title"].fillna("").astype(str) + " " +
            df["description"].fillna("").astype(str)).str.strip()

def main():
    train = read_data("train_data.txt", ["id", "title", "genre", "description"])
    test = read_data("test_data.txt", ["id", "title", "description"])
    train["genre"] = train["genre"].astype(str).str.strip()
    train = train[train["genre"] != ""].dropna(subset=["description"])
    X, y = make_text(train), train["genre"]

    print(f"Training records: {len(train):,}")
    print(f"Genres: {y.nunique()}")
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    model = Pipeline([
        ("tfidf", TfidfVectorizer(stop_words="english", max_features=200000,
                                  ngram_range=(1, 2), min_df=2, sublinear_tf=True)),
        ("classifier", LogisticRegression(max_iter=1000, C=4, class_weight="balanced"))
    ])
    print("Training model...")
    model.fit(X_train, y_train)
    val_pred = model.predict(X_val)
    print("\nValidation accuracy:", round(accuracy_score(y_val, val_pred), 4))
    print(classification_report(y_val, val_pred, zero_division=0))

    # Refit with all labeled training rows before predicting the competition/test file.
    model.fit(X, y)
    test_pred = model.predict(make_text(test))
    output = pd.DataFrame({"ID": test["id"], "Predicted_Genre": test_pred})
    output.to_csv(BASE / "movie_genre_predictions.csv", index=False)
    print("Saved movie_genre_predictions.csv")

    solution_path = DATA / "test_data_solution.txt"
    if solution_path.exists():
        solution = read_data("test_data_solution.txt",
                             ["id", "title", "genre", "description"])
        merged = output.merge(solution[["id", "genre"]], left_on="ID", right_on="id")
        if len(merged):
            print("\nTest solution accuracy:",
                  round(accuracy_score(merged["genre"], merged["Predicted_Genre"]), 4))
            print(classification_report(merged["genre"], merged["Predicted_Genre"],
                                        zero_division=0))

if __name__ == "__main__":
    main()
