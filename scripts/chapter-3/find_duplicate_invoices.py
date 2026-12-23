"""Find likely duplicate invoices (Chapter 3, Prompt 1).

Same vendor and amount, dates within 30 days, invoice numbers that differ by one or two characters.
Usage: python3 scripts/chapter-3/find_duplicate_invoices.py
"""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parents[2] / "data"


def edit_distance(a, b):
    """Number of single-character insertions, deletions or changes that turn a into b."""
    previous = list(range(len(b) + 1))
    for i, char_a in enumerate(a, 1):
        current = [i]
        for j, char_b in enumerate(b, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (char_a != char_b)))
        previous = current
    return previous[-1]


def find_likely_duplicates(df, max_days=30, max_edits=2):
    df = df.copy()
    df["invoice_date"] = pd.to_datetime(df["invoice_date"])
    df["invoice_number"] = df["invoice_number"].astype(str).str.strip().str.upper()
    df["amount"] = df["amount"].round(2)
    df = df.reset_index().rename(columns={"index": "row_id"})

    # Step 1: self-join on vendor + amount (blocking), keep each pair once
    pairs = df.merge(df, on=["vendor_id", "amount"], suffixes=("_a", "_b"))
    pairs = pairs[pairs["row_id_a"] < pairs["row_id_b"]]

    # Step 2: dates within window
    gap = (pairs["invoice_date_a"] - pairs["invoice_date_b"]).abs().dt.days
    pairs = pairs[gap <= max_days].copy()

    # Step 3: invoice numbers differ by 1-2 edits
    pairs["edit_distance"] = [edit_distance(a, b) for a, b in zip(pairs["invoice_number_a"], pairs["invoice_number_b"])]
    return pairs[pairs["edit_distance"].between(1, max_edits)].reset_index(drop=True)


if __name__ == "__main__":
    invoices = pd.read_csv(DATA / "invoices.csv")
    found = find_likely_duplicates(invoices)
    print(f"{len(found)} likely duplicate pairs. Each is a lead to review, not proof of a double payment.")
    columns = ["vendor_id", "amount", "invoice_id_a", "invoice_number_a", "invoice_date_a",
               "invoice_id_b", "invoice_number_b", "invoice_date_b", "edit_distance"]
    print(found[columns].to_string(index=False))
