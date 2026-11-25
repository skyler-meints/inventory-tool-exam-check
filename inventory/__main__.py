"""python -m inventory FILE [THRESHOLD]: print the items to reorder."""

import sys

from inventory.stock import load_stock, low_stock


def main(argv):
    if len(argv) < 2:
        print("usage: python -m inventory FILE [THRESHOLD]", file=sys.stderr)
        return 2
    threshold = int(argv[2]) if len(argv) > 2 else 5
    items = load_stock(argv[1])
    low = low_stock(items, threshold)
    for i in low:
        print(f"REORDER {i['item']} (qty {i['qty']})")
    print(f"{len(low)} of {len(items)} items at or below {threshold}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
