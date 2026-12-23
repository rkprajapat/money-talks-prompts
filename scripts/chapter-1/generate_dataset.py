"""Generate the synthetic GlobalCorp procure-to-pay dataset and its answer key.

Usage: python3 scripts/chapter-1/generate_dataset.py
The CSV files are written to the data folder at the top of the repository.
Requires pandas and numpy. All companies, people and accounts are invented.
"""
import re
import sys
from difflib import SequenceMatcher
from itertools import combinations
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
OUT = Path(__file__).resolve().parents[2] / "data"
OUT.mkdir(exist_ok=True)
rng = np.random.default_rng(SEED)

SIZES = {"vendors": 500, "employees": 300, "purchase_orders": 8000,
         "goods_receipts": 7500, "invoices": 12000, "approvals": 12000,
         "payments": 11500, "bank_changes": 200}
N_NO_PO = 600            # 5% of invoices, including the 30 planted ones
N_OPEN_PO = 400          # purchase orders not yet invoiced
START, END = pd.Timestamp("2024-01-01"), pd.Timestamp("2025-12-31")
DAY = pd.Timedelta(days=1)
WORKDAYS = pd.bdate_range(START, END)

DUP, SPLIT, EMP, BANK, FAST, NOPO, NAME = (
    "1_duplicate_invoice", "2_below_approval_limit", "3_vendor_employee_bank_match",
    "4_payment_after_bank_change", "5_fast_paid_round_amounts",
    "6_high_value_no_po", "7_vendor_name_variant")

# ---------------------------------------------------------------- helpers
SUFFIX = re.compile(r"\b(ltd|limited|inc|llc|gmbh|corp|corporation|plc|co|company|pvt|sa|bv)\b")


def clean_name(name):
    """Lower-case, drop punctuation and legal suffixes."""
    text = re.sub(r"[^a-z0-9 ]", " ", name.lower().replace(".", ""))
    return " ".join(SUFFIX.sub(" ", text).split())


def similarity(a, b):
    """difflib ratio of two cleaned names; it depends on order, so take the larger."""
    return max(SequenceMatcher(None, a, b, autojunk=False).ratio(),
               SequenceMatcher(None, b, a, autojunk=False).ratio())


def lag_to_weekday(date, low, high):
    """Random number of days in low..high that lands on a weekday."""
    days = [d for d in range(low, high + 1) if (date + d * DAY).weekday() < 5]
    return int(rng.choice(days))


used_accounts = set()


def new_account():
    while True:
        acc = "ACC" + str(rng.integers(10**9, 10**10))
        if acc not in used_accounts:
            used_accounts.add(acc)
            return acc


# -------------------------------------------------------------- employees
FIRST = ("Anna Ben Carla David Elena Farid Grace Hugo Irene Jonas Karin Liam Maya Noah Olga "
         "Pavel Quinn Rosa Samir Tara Uma Victor Wendy Yusuf Zoe").split()
LAST = ("Abbott Berger Castillo Dahl Eriksen Fontaine Gupta Hughes Ivanov Jensen Kowalski Lopez "
        "Meyer Nakamura Okafor Patel Rossi Schmidt Tanaka Vargas").split()
STREETS = "Oak Maple Cedar Station Mill Church Park River Hill Garden".split()
TOWNS = "Northfield Eastbrook Westhaven Southport Lakeside".split()
DEPTS = ["Procurement", "Accounts Payable", "Finance", "Operations", "Production",
         "Maintenance", "Logistics", "IT", "HR", "Quality"]

picks = rng.choice(len(FIRST) * len(LAST), SIZES["employees"], replace=False)
employees = pd.DataFrame({
    "employee_id": [f"E{i:04d}" for i in range(1, SIZES["employees"] + 1)],
    "name": [f"{FIRST[p // len(LAST)]} {LAST[p % len(LAST)]}" for p in picks],
    "department": rng.choice(DEPTS, SIZES["employees"],
                             p=[.10, .08, .08, .16, .24, .10, .10, .05, .04, .05]),
    "bank_account": [new_account() for _ in picks],
    "home_address": [f"{rng.integers(1, 400)} {rng.choice(STREETS)} Street, {rng.choice(TOWNS)}"
                     for _ in picks],
})
emp_ids = employees["employee_id"].to_numpy()
buyers = employees.loc[employees.department == "Procurement", "employee_id"].to_numpy()
clerks = employees.loc[employees.department == "Accounts Payable", "employee_id"].to_numpy()
approvers = rng.choice(np.setdiff1d(emp_ids, np.concatenate([buyers, clerks])), 25, replace=False)
requesters = np.setdiff1d(emp_ids, approvers)      # approvers never request

# ---------------------------------------------------------------- vendors
VARIANTS = [
    ["Northwind Hydraulics Ltd", "Northwynd Hydraulics Limited"],
    ["Meridian Castings Inc", "Meridien Castings LLC"],
    ["Silverline Lubricants GmbH", "Silver Line Lubricants GmbH"],
    ["Brightwater Fasteners Ltd", "Brightwatter Fasteners Ltd", "Bright Water Fasteners Limited"],
    ["Castlegate Electronics Corp", "Castelgate Electronics Inc", "Castlegate Electronic Corp"],
    ["Ravensworth Packaging Ltd", "Ravenworth Packaging Ltd", "Ravensworth Packageing Limited"],
]
HEAD_A = ("Alder Bex Cor Dun Elm Fal Gran Hest Iver Jarn Kess Lom Mor Nev Ost Pell Quor Rud "
          "Stav Thorn Ulv Vex Wol Yar Zeph").split()
HEAD_B = "ton mark ridge vale berg well ford stad ora ix une aby low dine esk".split()
TRADE = ["Steel", "Bearings", "Chemicals", "Freight", "Tooling", "Plastics", "Office Supply",
         "Cleaning Services", "Machine Parts", "Consulting", "Software", "Safety Equipment",
         "Paints", "Rubber", "Cables", "Valves", "Timber", "Glassworks", "Motors", "Gases",
         "Catering", "Security", "Pumps", "Textiles", "Printing", "Waste Recovery"]
LEGAL = ["Ltd", "Inc", "LLC", "GmbH", "Corp", "PLC", "Limited"]
COUNTRIES = ["US", "GB", "DE", "IN", "MX", "PL", "NL", "CN"]
CATEGORIES = ["Raw materials", "Components", "Logistics", "Maintenance", "Services",
              "IT", "Office supplies"]

rows = []
for family in VARIANTS:
    country = rng.choice(COUNTRIES)
    category = rng.choice(CATEGORIES)
    rows += [{"vendor_name": n, "country": country, "category": category, "role": NAME}
             for n in family]
cleaned = [clean_name(r["vendor_name"]) for r in rows]
while len(rows) < SIZES["vendors"]:
    name = f"{rng.choice(HEAD_A)}{rng.choice(HEAD_B)} {rng.choice(TRADE)}"
    key = clean_name(name)
    # keep ordinary names well below the 0.85 threshold
    if any(similarity(key, other) >= 0.82 for other in cleaned):
        continue
    cleaned.append(key)
    rows.append({"vendor_name": f"{name} {rng.choice(LEGAL)}", "country": rng.choice(COUNTRIES),
                 "category": rng.choice(CATEGORIES), "role": "normal"})
vendors = pd.DataFrame(rows)
# the planted vendor groups never overlap
vendors.loc[15:19, "role"] = SPLIT
vendors.loc[20:22, "role"] = EMP
vendors.loc[23:32, "role"] = FAST
vendors["bank_account"] = [new_account() for _ in range(len(vendors))]
vendors.loc[vendors.role == EMP, "bank_account"] = rng.choice(
    employees["bank_account"], 3, replace=False)
vendors = vendors.sample(frac=1, random_state=SEED).reset_index(drop=True)
vendors["vendor_id"] = [f"V{i:04d}" for i in range(1, len(vendors) + 1)]
vendors["tax_id"] = [f"{c}{n}" for c, n in zip(
    vendors.country, rng.choice(9 * 10**8, len(vendors), replace=False) + 10**8)]
vendors["created_by"] = rng.choice(buyers, len(vendors))
vendors["created_date"] = [pd.Timestamp("2015-01-01") + int(d) * DAY
                           for d in rng.integers(0, 3100, len(vendors))]
role = vendors.set_index("vendor_id")["role"]

# --------------------------------------------------------------- invoices
seen = set()       # (vendor, amount, date): kept unique so no accidental duplicates
inv = []


def in_band(x):
    return 9500 <= x <= 9990


def usual_amount():
    x = float(rng.lognormal(np.log(4000), 1.2))
    x = max(x, 50.0)
    return round(x, -3) if x >= 1000 and rng.random() < 0.02 else round(x, 2)


def add_invoice(vendor, kind, draw, dates=WORKDAYS):
    while True:
        date, amount = pd.Timestamp(rng.choice(dates)), float(draw())
        if (vendor, amount, date) not in seen:
            break
    seen.add((vendor, amount, date))
    if kind == FAST:
        lag = lag_to_weekday(date, 1, 6)
    else:
        u = rng.random()
        low, high = (30, 45) if u < .85 else (15, 29) if u < .92 else (46, 75)
        lag = lag_to_weekday(date, low, high)
    inv.append({"vendor_id": vendor, "kind": kind, "amount": amount,
                "invoice_date": date, "payment_date": date + lag * DAY})


def draw_until(test):
    def draw():
        while True:
            x = usual_amount()
            if test(x):
                return x
    return draw


for v in role.index[role == SPLIT]:
    # a run of invoices just below $10,000 inside about eight months
    first = int(rng.integers(0, len(WORKDAYS) - 170))
    for _ in range(int(rng.integers(20, 31))):
        add_invoice(v, SPLIT, lambda: round(rng.uniform(9500, 9990), 2),
                    WORKDAYS[first:first + 170])
    for _ in range(int(rng.integers(5, 13))):
        add_invoice(v, "normal", draw_until(lambda x: not in_band(x)))
for v in role.index[role == FAST]:
    n = int(rng.integers(16, 31))
    n_round = int(np.ceil(n * rng.uniform(.80, .95)))
    for i in range(n):
        if i < n_round:
            add_invoice(v, FAST, lambda: 1000 * max(1, round(rng.lognormal(np.log(6000), .7) / 1000)))
        else:
            add_invoice(v, FAST, draw_until(lambda x: x % 1000 != 0 and not in_band(x)))
plain = role.index[role == "normal"].to_numpy()
for v in rng.choice(plain, 30, replace=False):
    add_invoice(v, NOPO, lambda: round(50000 + rng.gamma(2, 18000) + 100, 2))

others = role.index[~role.isin([SPLIT, FAST])].to_numpy()
remaining = SIZES["invoices"] - 40 - len(inv)       # 40 rows are kept for the duplicates
weights = rng.lognormal(0, .6, len(others))
counts = 3 + rng.multinomial(remaining - 3 * len(others), weights / weights.sum())
for v, n in zip(others, counts):
    for _ in range(n):
        add_invoice(v, "normal", usual_amount)
inv = pd.DataFrame(inv)

# invoice numbers rise with the date for each vendor, in that vendor's own style
inv = inv.sort_values(["vendor_id", "invoice_date"], kind="stable").reset_index(drop=True)
numbers = []
for v, group in inv.groupby("vendor_id", sort=False):
    prefix = rng.choice(["INV-", "BILL-", "SI-", "R-"])
    seq = int(rng.integers(1000, 60000)) + np.cumsum(rng.integers(1, 9, len(group)))
    numbers += [f"{prefix}{s:06d}" for s in seq]
inv["invoice_number"] = numbers

# invoices without a purchase order: 570 ordinary ones (up to $50,000) plus 30 planted
inv["no_po"] = inv.kind == NOPO
eligible = inv.index[(inv.kind == "normal") & inv.vendor_id.isin(others) & (inv.amount <= 50000)]
inv.loc[rng.choice(eligible, N_NO_PO - 30, replace=False), "no_po"] = True

# 1. duplicates: copies of ordinary invoices with a slightly changed number
pool = inv[(inv.kind == "normal") & inv.vendor_id.isin(plain) & ~inv.no_po
           & (inv.invoice_date < "2025-10-15")]
originals = pool.sample(40, random_state=SEED)
CHANGES = [lambda s: s + "A", lambda s: s + "-1", lambda s: s.replace("-", ""),
           lambda s: s.replace("-0", "-", 1)]
copies = originals.copy()
copies["kind"] = DUP
copies["copy_of"] = originals.index
copies["invoice_number"] = [CHANGES[i % 4](s) for i, s in enumerate(originals.invoice_number)]
copies["payment_date"] = [d + lag_to_weekday(d, 30, 45) * DAY for d in copies.invoice_date]
inv["copy_of"] = np.nan
inv = pd.concat([inv, copies], ignore_index=True)

# unpaid: the 500 ordinary invoices that would have been paid last
ordinary = inv[(inv.kind == "normal") & ~inv.index.isin(originals.index)]
unpaid = ordinary.sort_values("payment_date", kind="stable").index[-(
    SIZES["invoices"] - SIZES["payments"]):]
inv["paid"] = ~inv.index.isin(unpaid)

# ----------------------------------------------------------- bank changes
changes, bank_cases = [], []
paid_dates = inv[inv.paid].groupby("vendor_id")["payment_date"].apply(list).to_dict()


def payments_near(vendor, change):
    """Payments 0 to 7 days after the change."""
    return sum(0 <= (p - change).days <= 7 for p in paid_dates.get(vendor, []))


for v in rng.permutation(plain):
    if len(bank_cases) < 15:                         # planted: exactly one payment in the window
        cand = inv[(inv.vendor_id == v) & (inv.kind == "normal") & inv.paid & ~inv.no_po
                   & ~inv.index.isin(originals.index)
                   & (inv.payment_date > "2024-03-01") & (inv.payment_date < "2025-12-15")]
        if cand.empty:
            continue
        i = rng.choice(cand.index)
        p = inv.payment_date[i]
        options = [p - k * DAY for k in range(1, 8)
                   if (p - k * DAY).weekday() < 5 and payments_near(v, p - k * DAY) == 1]
        if options:
            changes.append((v, options[int(rng.integers(len(options)))]))
            bank_cases.append(i)
    elif len(changes) < SIZES["bank_changes"]:       # ordinary: no payment in the window
        options = [d for d in WORKDAYS[10:-10] if payments_near(v, d) == 0]
        if options:
            changes.append((v, options[int(rng.integers(len(options)))]))
inv.loc[bank_cases, "kind"] = BANK
bank_changes = pd.DataFrame(changes, columns=["vendor_id", "change_date"])
bank_changes["changed_by"] = rng.choice(clerks, len(bank_changes))
bank_changes["old_account"] = [new_account() for _ in changes]
bank_changes["new_account"] = bank_changes.vendor_id.map(   # vendor master holds the latest account
    vendors.set_index("vendor_id")["bank_account"])
bank_changes = bank_changes.sort_values("change_date", kind="stable").reset_index(drop=True)

# -------------------------------------------------------- purchase orders
# Consecutive invoices of a vendor (up to 60 days apart) can share a purchase order.
line = inv[~inv.no_po & (inv.kind != DUP)].sort_values(["vendor_id", "invoice_date"], kind="stable")
same_vendor = line.vendor_id.eq(line.vendor_id.shift())
close = line.invoice_date.diff().dt.days.between(0, 60)
single = line.kind.eq(BANK) | line.kind.shift().eq(BANK)
can_join = line.index[same_vendor & close & ~single]
n_join = len(line) - (SIZES["purchase_orders"] - N_OPEN_PO)
join = pd.Series(False, index=line.index)
join[rng.choice(can_join, n_join, replace=False)] = True
inv["po_key"] = (~join).cumsum()
is_copy = inv.kind == DUP
inv.loc[is_copy, "po_key"] = inv.loc[inv.loc[is_copy, "copy_of"].astype(int), "po_key"].to_numpy()

groups = inv[~inv.no_po & ~is_copy].groupby("po_key")
po = groups.agg(vendor_id=("vendor_id", "first"), invoiced=("amount", "sum"),
                first_invoice=("invoice_date", "min")).reset_index()
margin = np.where(rng.random(len(po)) < .8, 1.0, rng.uniform(1.0, 1.08, len(po)))
po["amount"] = np.ceil(po.invoiced * margin * 100 - 1e-6) / 100
over = rng.choice(bank_cases, 3, replace=False)      # planted payments above the order value
for i in over:
    po.loc[po.po_key == inv.po_key[i], "amount"] = round(inv.amount[i] / rng.uniform(1.15, 1.5), 2)
po["receipt_date"] = [d - int(k) * DAY for d, k in zip(po.first_invoice, rng.integers(0, 11, len(po)))]
po["po_date"] = [d - lag_to_weekday(d, -45, -7) * -DAY for d in po.receipt_date]
open_dates = rng.choice(WORKDAYS, N_OPEN_PO)
open_po = pd.DataFrame({"po_key": -np.arange(1, N_OPEN_PO + 1), "vendor_id": rng.choice(others, N_OPEN_PO),
                        "amount": [usual_amount() for _ in range(N_OPEN_PO)], "po_date": open_dates})
open_po["receipt_date"] = [d + int(k) * DAY for d, k in zip(open_po.po_date, rng.integers(7, 46, N_OPEN_PO))]
po = pd.concat([po, open_po], ignore_index=True).sort_values("po_date", kind="stable").reset_index(drop=True)
po["po_id"] = [f"PO{i:05d}" for i in range(1, len(po) + 1)]
po["requester_id"] = rng.choice(requesters, len(po))

# 500 orders have no receipt: 250 open ones and 250 already invoiced
no_receipt = np.concatenate([rng.choice(po.index[po.po_key < 0], 250, replace=False),
                             rng.choice(po.index[po.po_key > 0], 250, replace=False)])
receipts = po.drop(index=no_receipt).sort_values("receipt_date", kind="stable").reset_index(drop=True)
receipts["receipt_id"] = [f"GR{i:05d}" for i in range(1, len(receipts) + 1)]
receipts["received_value"] = receipts["amount"]

# ------------------------------------------------ final ids and approvals
inv = inv.sort_values(["invoice_date", "kind"], key=lambda s: s.eq(DUP) if s.name == "kind" else s,
                      kind="stable").reset_index(drop=True)
inv["invoice_id"] = [f"I{i:05d}" for i in range(1, len(inv) + 1)]
inv["po_id"] = inv.po_key.map(po.set_index("po_key")["po_id"]).where(~inv.no_po)

split_approver = rng.choice(approvers)
inv["approver_id"] = rng.choice(approvers, len(inv))
inv.loc[inv.kind == SPLIT, "approver_id"] = split_approver
gap = (inv.payment_date - inv.invoice_date).dt.days
inv["approval_date"] = [d + lag_to_weekday(d, 0, min(int(g), 14)) * DAY
                        for d, g in zip(inv.invoice_date, gap)]

pay = inv[inv.paid].sort_values("payment_date", kind="stable").reset_index(drop=True)
pay["payment_id"] = [f"P{i:05d}" for i in range(1, len(pay) + 1)]
current = vendors.set_index("vendor_id")["bank_account"]
chg = bank_changes.set_index("vendor_id")
before = pay.payment_date <= pay.vendor_id.map(chg["change_date"])
pay["bank_account_paid"] = pay.vendor_id.map(current).where(
    ~before, pay.vendor_id.map(chg["old_account"]))

# ------------------------------------------------------------- answer key
pid = pay.set_index("invoice_id")["payment_id"]
hit = inv[inv.kind != "normal"]
key = pd.DataFrame({"case_type": hit.kind, "vendor_id": hit.vendor_id,
                    "invoice_id": hit.invoice_id, "payment_id": hit.invoice_id.map(pid)})
vend = vendors[vendors.role.isin([EMP, NAME])]
key = pd.concat([key, pd.DataFrame({"case_type": vend.role, "vendor_id": vend.vendor_id})])
key = key.sort_values(["case_type", "vendor_id", "invoice_id"])

# ------------------------------------------------------------------- save
tables = {
    "vendors": vendors[["vendor_id", "vendor_name", "country", "tax_id", "bank_account",
                        "created_by", "created_date", "category"]],
    "employees": employees,
    "purchase_orders": po[["po_id", "vendor_id", "requester_id", "amount", "po_date"]],
    "goods_receipts": receipts[["receipt_id", "po_id", "received_value", "receipt_date"]],
    "invoices": inv[["invoice_id", "vendor_id", "po_id", "invoice_number", "amount", "invoice_date"]],
    "approvals": inv[["invoice_id", "approver_id", "approval_date"]],
    "payments": pay[["payment_id", "invoice_id", "amount", "payment_date", "bank_account_paid"]],
    "bank_changes": bank_changes[["vendor_id", "change_date", "changed_by", "old_account", "new_account"]],
    "answer_key": key,
}
for name, table in tables.items():
    table.to_csv(OUT / f"{name}.csv", index=False, date_format="%Y-%m-%d", float_format="%.2f")

# ------------------------------------------------------------- self-check
# Read the files back and run each test on the saved data, without using the labels above.
T = {n: pd.read_csv(OUT / f"{n}.csv") for n in tables}
for t, c in [("invoices", "invoice_date"), ("payments", "payment_date"), ("bank_changes", "change_date")]:
    T[t][c] = pd.to_datetime(T[t][c])
V, I, P, K = T["vendors"], T["invoices"], T["payments"], T["answer_key"]
ok = True


def report(label, passed, text):
    global ok
    ok &= bool(passed)
    print(f"  [{'OK' if passed else 'FAIL'}] {label}: {text}")


print("Table sizes")
for name, size in SIZES.items():
    report(name, len(T[name]) == size, f"{len(T[name]):,} rows (expected {size:,})")
report("blank po_id", I.po_id.isna().sum() == N_NO_PO, f"{I.po_id.isna().mean():.1%} of invoices")
lags = P.merge(I, on="invoice_id", suffixes=("", "_inv"))
lags["days"] = (lags.payment_date - lags.invoice_date).dt.days
report("paid in 30 to 45 days", lags.days.between(30, 45).mean() > .5,
       f"{lags.days.between(30, 45).mean():.1%} of payments")

print("Planted cases (answer key compared with what each test finds in the saved files)")


def planted(case, col):
    return set(K.loc[K.case_type == case, col].dropna())


same = I[I.duplicated(["vendor_id", "amount", "invoice_date"], keep="first")]
report(DUP, set(same.invoice_id) == planted(DUP, "invoice_id") and len(same) == 40,
       f"{len(planted(DUP, 'invoice_id'))} planted, {len(same)} found")

band = I[I.amount.between(9500, 9990)].merge(T["approvals"], on="invoice_id")
stats = band.groupby("vendor_id").agg(n=("invoice_id", "size"), who=("approver_id", "nunique"))
found = stats[(stats.n >= 20) & (stats.who == 1)]
report(SPLIT, set(found.index) == planted(SPLIT, "vendor_id") and len(found) == 5 and found.n.max() <= 30
       and set(band[band.vendor_id.isin(found.index)].invoice_id) == planted(SPLIT, "invoice_id"),
       f"{len(planted(SPLIT, 'vendor_id'))} vendors planted ({len(planted(SPLIT, 'invoice_id'))} invoices), "
       f"{len(found)} found; most in-band invoices at any other vendor: {stats.n.drop(found.index).max()}")

match = set(V[V.bank_account.isin(T["employees"].bank_account)].vendor_id)
report(EMP, match == planted(EMP, "vendor_id") and len(match) == 3,
       f"{len(planted(EMP, 'vendor_id'))} planted, {len(match)} found")

w = lags.merge(T["bank_changes"], on="vendor_id")
w = w[(w.payment_date - w.change_date).dt.days.between(1, 7)].merge(
    T["purchase_orders"][["po_id", "amount"]], on="po_id", how="left", suffixes=("", "_po"))
n_over = int((w.amount > w.amount_po).sum())
report(BANK, set(w.payment_id) == planted(BANK, "payment_id") and len(w) == 15 and n_over == 3,
       f"{len(planted(BANK, 'payment_id'))} planted, {len(w)} found, {n_over} above the order value")

speed = lags.groupby("vendor_id").days.max()
rounded = (I.amount % 1000 == 0).groupby(I.vendor_id).mean()
fast = set(speed.index[speed < 7]) & set(rounded.index[rounded >= .75])
report(FAST, fast == planted(FAST, "vendor_id") and len(fast) == 10 and set(speed.index[speed < 7]) == fast,
       f"{len(planted(FAST, 'vendor_id'))} vendors planted ({len(planted(FAST, 'invoice_id'))} invoices), "
       f"{len(fast)} found; payments under 7 days at other vendors: "
       f"{int((lags.days[~lags.vendor_id.isin(fast)] < 7).sum())}")

big = I[I.po_id.isna() & (I.amount > 50000)]
report(NOPO, set(big.invoice_id) == planted(NOPO, "invoice_id") and len(big) == 30,
       f"{len(planted(NOPO, 'invoice_id'))} planted, {len(big)} found")

names = [(v, clean_name(n)) for v, n in zip(V.vendor_id, V.vendor_name)]
pairs = [(a, b) for (a, x), (b, y) in combinations(names, 2) if similarity(x, y) >= .85]
parent = {v: v for v, _ in names}
for a, b in pairs:
    old, new = parent[b], parent[a]
    parent = {v: new if g == old else g for v, g in parent.items()}
families = pd.Series(parent).value_counts()
families = families[families > 1]
alike = {v for pair in pairs for v in pair}
report(NAME, alike == planted(NAME, "vendor_id") and len(families) == 6 and families.between(2, 3).all()
       and len(pairs) == sum(n * (n - 1) // 2 for n in families)
       and V[V.vendor_id.isin(alike)].bank_account.is_unique,
       f"{len(planted(NAME, 'vendor_id'))} vendor records planted, {len(alike)} found in {len(families)} name groups")

print("Unavoidable overlaps")
print("  - Test 1 matches both invoices of a pair. The answer key lists the later copy;")
print("    the 40 ordinary originals also match when both sides are flagged.")
print("  - Some ordinary invoices are round amounts or fall between $9,500 and $9,990, and some")
print("    have no purchase order. None of them meets a full test.")
print("RESULT:", "all checks passed" if ok else "CHECKS FAILED")
sys.exit(0 if ok else 1)
