from pathlib import Path
from .logging import get_logger

log = get_logger(__name__)

def project_root() -> Path:
    return Path(__file__).resolve().parents[2]
