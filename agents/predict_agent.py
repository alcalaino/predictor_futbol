"""Agent to expose prediction interfaces (batch/online)."""
from pathlib import Path

class PredictAgent:
    def __init__(self, model_path: Path):
        self.model_path = model_path

    def predict(self, X):
        # placeholder: load model and predict
        raise NotImplementedError
