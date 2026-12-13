from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

reviews = pd.read_csv(ROOT / "data" / "reviews.csv")

reviews = reviews.dropna(subset=["comment", "sentiment"])

# Train sentiment classification model
model = Pipeline([
    ("tfidf", TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 4)
    )),
    ("classifier", LogisticRegression(max_iter=1000))
])

model.fit(reviews["comment"], reviews["sentiment"])

# Classify customer comments
reviews["predicted_sentiment"] = model.predict(
    reviews["comment"]
)

# Generate sentiment summary
summary = reviews["predicted_sentiment"].value_counts().reset_index()
summary.columns = ["Sentiment", "Count"]

summary["Percentage"] = (
    summary["Count"] / len(reviews) * 100
).round(2)

# Save results
reviews.to_csv(
    OUT / "sentiment_results.csv",
    index=False,
    encoding="utf-8-sig"
)

summary.to_csv(
    OUT / "sentiment_summary.csv",
    index=False
)

print("Sentiment Analysis Completed")
print("Total Reviews:", len(reviews))
print(summary.to_string(index=False))

# Test a new comment
new_comment = "العدسات جميلة لكن التوصيل تأخر"
print("New Comment:", new_comment)
print("Prediction:", model.predict([new_comment])[0])

print("Results saved successfully")