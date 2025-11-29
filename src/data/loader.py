"""Data loading utilities."""
import pandas as pd
from pathlib import Path

def load_csv(path: Path) -> pd.DataFrame:
    """Load a CSV dataset into a pandas DataFrame."""
    return pd.read_csv(path)
