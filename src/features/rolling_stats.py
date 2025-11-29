"""Rolling-window statistics helpers."""
import pandas as pd

def rolling_mean(series: pd.Series, window: int = 5) -> pd.Series:
    return series.rolling(window=window, min_periods=1).mean()
