
def create_daily_metrics(df, pnl_col, leverage_col=None):
    df["win"] = df[pnl_col] > 0

    agg = {
        "daily_pnl": (pnl_col, "sum"),
        "trades_per_day": (pnl_col, "count"),
        "win_rate": ("win", "mean"),
    }

    if leverage_col:
        agg["avg_leverage"] = (leverage_col, "mean")

    daily = df.groupby("date").agg(**agg).reset_index()
    return daily
