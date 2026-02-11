
import pandas as pd

def merge_with_sentiment(metrics, sentiment):
    sentiment.columns = [c.strip() for c in sentiment.columns]

    date_col = next(c for c in sentiment.columns if "date" in c.lower())
    class_col = next(c for c in sentiment.columns if "class" in c.lower())

    sentiment[date_col] = pd.to_datetime(sentiment[date_col])
    sentiment["date"] = sentiment[date_col].dt.date

    merged = metrics.merge(sentiment[["date", class_col]], on="date")
    return merged
