"""Agent for data ingestion and processing flows."""
from pathlib import Path
from src.data.downloader import download_football_data

class DataAgent:
    def __init__(self, data_root: Path):
        self.data_root = data_root

    def fetch_and_prepare(self):
        download_football_data(self.data_root / "raw")
        # TODO: call loader and preprocessing
