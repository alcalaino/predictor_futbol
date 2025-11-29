"""Model training utilities (placeholder)."""
from pathlib import Path

def train(model, X, y, save_path: Path = None):
    """Train model and optionally save it."""
    model.fit(X, y)
    if save_path:
        save_path.parent.mkdir(parents=True, exist_ok=True)
        # placeholder: implement saving
    return model
