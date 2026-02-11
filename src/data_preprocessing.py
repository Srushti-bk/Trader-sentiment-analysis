
import pandas as pd

def load_and_prepare_trades(path):
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]

    time_col = next(c for c in df.columns if "time" in c.lower())
    df[time_col] = pd.to_datetime(df[time_col], errors="coerce")
    df["date"] = df[time_col].dt.date

    return df
