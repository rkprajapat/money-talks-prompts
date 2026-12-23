"""Find unusual vendors with k-means and Isolation Forest (Chapter 4, Prompt 1).

Builds the five vendor features from the practice dataset, then lists the vendors both methods flag.
Usage: python3 scripts/chapter-4/find_unusual_vendors.py
"""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.ensemble import IsolationForest
from sklearn.preprocessing import StandardScaler

DATA = Path(__file__).resolve().parents[2] / "data"

# Vendor features
invoices = pd.read_csv(DATA / "invoices.csv", parse_dates=["invoice_date"])
payments = pd.read_csv(DATA / "payments.csv", parse_dates=["payment_date"])
invoices = invoices.merge(payments[["invoice_id", "payment_date"]], on="invoice_id", how="left")
invoices["days_to_pay"] = (invoices["payment_date"] - invoices["invoice_date"]).dt.days
invoices["is_round"] = invoices["amount"] % 1000 == 0
invoices["has_po"] = invoices["po_id"].notna()
months = invoices["invoice_date"].dt.to_period("M").nunique()

df = invoices.groupby("vendor_id").agg(
    invoices_per_month=("invoice_id", lambda ids: len(ids) / months),
    avg_amount=("amount", "mean"),
    days_to_pay=("days_to_pay", "mean"),
    round_share=("is_round", "mean"),
    po_share=("has_po", "mean"),
).dropna()
features = list(df.columns)

# Scale (avg_amount is heavily skewed, so log it first)
X = df[features].copy()
X["avg_amount"] = np.log1p(X["avg_amount"])
Xs = StandardScaler().fit_transform(X)

# k-means with 5 clusters; "unusual" = far from own centroid (top 10%)
km = KMeans(n_clusters=5, n_init=10, random_state=0).fit(Xs)
df["cluster"] = km.labels_
df["km_dist"] = np.linalg.norm(Xs - km.cluster_centers_[km.labels_], axis=1)
df["km_flag"] = df["km_dist"] >= df["km_dist"].quantile(0.90)

# Isolation Forest, contamination 10%
iso = IsolationForest(n_estimators=300, contamination=0.10, random_state=0).fit(Xs)
df["iso_flag"] = iso.predict(Xs) == -1
df["iso_score"] = -iso.score_samples(Xs)  # higher = more unusual

# Flagged by both, top 15 by combined rank
both = df[df.km_flag & df.iso_flag]
combined = both["km_dist"].rank() + both["iso_score"].rank()
both = both.loc[combined.sort_values(ascending=False).index].head(15)

print("Vendors per cluster:", df["cluster"].value_counts().sort_index().to_dict())
print(f"Flagged by k-means: {df.km_flag.sum()}, by Isolation Forest: {df.iso_flag.sum()}")
print("\nTop vendors flagged by both. Unusual does not mean fraudulent.")
print(both[features + ["cluster"]].round(2).to_string())

only_iso = df[df.iso_flag & ~df.km_flag]
print("\nFlagged by Isolation Forest only. Check these too: similar odd vendors can form their own cluster.")
print(only_iso[features + ["cluster"]].round(2).to_string())
