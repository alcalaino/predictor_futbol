"""Agent that trains and evaluates models."""
from pathlib import Path

class ModelAgent:
    def __init__(self, model_dir: Path):
        self.model_dir = model_dir

    def train(self, X, y):
        # placeholder: create and train a model
        raise NotImplementedError
