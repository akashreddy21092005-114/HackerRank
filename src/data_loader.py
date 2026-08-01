import csv
from pathlib import Path
from typing import List, Dict

from .config import DATASET_DIR


def load_csv(name: str) -> List[Dict[str, str]]:
    path = Path(DATASET_DIR) / name
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))
