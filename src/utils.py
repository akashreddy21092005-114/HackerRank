import csv
from pathlib import Path
from typing import Iterable, Dict, List


def save_output(rows: Iterable[Dict[str, str]], path: str = "output.csv") -> None:
    out_path = Path(path)
    rows = list(rows)
    if not rows:
        out_path.write_text("id,category,prompt\n", encoding="utf-8")
        return

    fieldnames = list(rows[0].keys())
    with out_path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)
