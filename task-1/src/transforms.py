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

def remove_invalid(rows: list[dict]) -> list[dict]:
    """Remove rows with empty product_name OR negative price."""
    clean_rows = []
    for row in rows:
        name = row.get("product_name", "")
        price = float(row.get("price", 0))
        if name and name.strip() and price >= 0:
            clean_rows.append(row.copy())
    return clean_rows

def clean_fields(rows: list[dict]) -> list[dict]:
    """Clean string fields without mutating input."""
    new_rows = []
    for row in rows:
        new_row = row.copy()
        new_row["product_name"] = new_row.get("product_name", "").strip().title()
        new_row["customer_email"] = new_row.get("customer_email", "").strip().lower()
        
        category = new_row.get("category", "")
        if not category or not category.strip():
            new_row["category"] = "Unknown"
        
        new_rows.append(new_row)
    return new_rows

def calculate_revenue(rows: list[dict], vat_rate: float = 0.21) -> list[dict]:
    """Add 'revenue' and 'vat' fields. Round to 2 decimal places."""
    new_rows = []
    for row in rows:
        new_row = row.copy()
        price = float(new_row["price"])
        qty = int(new_row["quantity"])
        
        revenue = round(price * qty, 2)
        vat = round(revenue * vat_rate, 2)
        
        new_row["revenue"] = revenue
        new_row["vat"] = vat
        new_rows.append(new_row)
    return new_rows

def filter_zero_quantity(rows: list[dict]) -> list[dict]:
    """Remove rows where quantity is 0."""
    return [row.copy() for row in rows if int(row.get("quantity", 0)) != 0]