"""Basic preprocessing helpers."""
import pandas as pd

def clean_matches(df: pd.DataFrame) -> pd.DataFrame:
    """Do basic cleaning on matches dataframe."""
    # example: drop rows with missing team ids
    return df.dropna()
