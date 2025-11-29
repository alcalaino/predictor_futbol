from pathlib import Path
from dotenv import load_dotenv
import os

load_dotenv() #carga variables entorno desde .env

ROOT = Path(__file__).resolve().parents[2] #apunta raiz proyecto (src/)
DATA_DIR = Path(os.getenv("DATA_ROOT", ROOT / "data")) #directorio datos src/data
RAW_DATA_DIR = DATA_DIR / "raw"
INTERIM_DATA_DIR = DATA_DIR / "interim"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
LOGS_DIR = ROOT / "logs"


DEFAULTS = {
    "data_root": str(DATA_DIR),
}

# Ligas soportadas
LIGAS = {
    "EPL": "E0",
    "LaLiga": "SP1",
    "SerieA": "I1",
    "Bundesliga": "D1",
    "Ligue1": "F1",
}

# Temporadas a descargar/modelar
TEMPORADAS = list(range(2010, 2025))


FEATURE_CONFIG = {
    "rolling_window_goals": 5,
    "rolling_window_shots": 5,
    "elo": {
        "k_factor": 20,
        "home_advantage": 100,
        "base_rating": 1500,
    },
    "min_matches_for_features": 3
}

MODEL__XGBOOST_CONFIG = {
    "algorithm": "xgboost",
    "params": {
        "n_estimators": 200,
        "max_depth": 4,
        "learning_rate": 0.05,
        "subsample": 0.9,
        "colsample_bytree": 0.8,
    }
}


SPLIT_CONFIG = {
    "train_until_season": 2019,
    "valid_season": 2020,
    "test_season": 2021
}

def get(key, default=None):
    return os.getenv(key.upper(), DEFAULTS.get(key, default))
