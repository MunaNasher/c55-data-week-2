"""Pure transform functions over a list of dicts.

Tasks (see chapter Task 3):
  Build at least these four pure, composable transforms. Each MUST:
    - take a list of dicts and return a NEW list (never mutate the input)
    - be free of I/O (no file reads, no prints)
    - be testable with hand-rolled data (see tests/test_transforms.py)

Each function must return a new list of new dicts, not mutate the input
rows in place. The chapter (Functional Composition) shows the canonical
pattern; the auto-grader checks that you used it inside the function
bodies, not just in prose.
"""
import csv
from dataclasses import asdict
from pathlib import Path
from .config import INPUT_PATH, OUTPUT_PATH
from .models import Transaction
from .transforms import (
    calculate_revenue,
    clean_fields,
    filter_zero_quantity,
    remove_invalid,
)

def read_csv(path: str) -> list[dict]:
    """Read a CSV file into a list of dicts."""
    with open(path, mode='r', encoding='utf-8') as f:
        return list(csv.DictReader(f))

def write_csv(rows: list[dict], path: str) -> None:
    """Write a list of dicts to CSV."""
    if not rows:
        return
    with open(path, mode='w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)

def run() -> None:
    # 1. Load
    raw = read_csv(INPUT_PATH)
    
    # 2. Transform chain
    data = remove_invalid(raw)
    data = clean_fields(data)
    data = filter_zero_quantity(data)
    data = calculate_revenue(data)

    # 3. Convert to Transaction dataclass instances
    transactions = []
    for row in data:
        # Important: Ensure numeric fields are correctly typed for the dataclass
        row["transaction_id"] = int(row["transaction_id"])
        row["price"] = float(row["price"])
        row["quantity"] = int(row["quantity"])
        # revenue and vat are already floats from calculate_revenue
        transactions.append(Transaction(**row))

    # 4. Save
    Path(OUTPUT_PATH).parent.mkdir(parents=True, exist_ok=True)
    write_csv([asdict(t) for t in transactions], OUTPUT_PATH)

    # 5. Summary
    total_revenue = sum(t.revenue for t in transactions)
    total_vat = sum(t.vat for t in transactions)
    print(f"Processed {len(transactions)} transactions")
    print(f"Total revenue: €{total_revenue:.2f}")
    print(f"Total VAT:     €{total_vat:.2f}")

if __name__ == "__main__":
    run()