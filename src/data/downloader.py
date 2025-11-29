"""Utilities to download football data (placeholder)."""
from pathlib import Path

def download_football_data(destination: Path):
    """Download raw data and save to destination.

    This is a placeholder: implement the real downloader using football-data.org API or similar.
    """
    destination.mkdir(parents=True, exist_ok=True)
    # TODO: implement download logic
    return destination
