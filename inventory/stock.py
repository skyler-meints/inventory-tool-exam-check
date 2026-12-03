"""Read a stock file and find the items that need reordering."""

import csv


def load_stock(path):
    """Return a list of {"item": str, "qty": int} from a CSV with columns item,qty."""
    with open(path, newline="") as f:
        return [{"item": row["item"], "qty": int(row["qty"])} for row in csv.DictReader(f)]


def low_stock(items, threshold=5):
    """Return the items whose quantity is at or below the threshold, in file order."""
    return [i for i in items if i["qty"] <= threshold]
