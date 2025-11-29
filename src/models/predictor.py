"""Predictor wrapper: predict_proba + (optional) conformal prediction."""
from typing import Any

class Predictor:
    def __init__(self, model: Any, calibrator=None):
        self.model = model
        self.calibrator = calibrator

    def predict_proba(self, X):
        return self.model.predict_proba(X)

    def predict_with_conformal(self, X):
        probs = self.predict_proba(X)
        if self.calibrator is None:
            return probs
        return self.calibrator.adjust(probs)
