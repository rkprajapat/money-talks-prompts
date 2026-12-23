# Chapter 4: Machine Learning for Risk Detection

## Prompt 1: Run a method on a sample

K-means plus Isolation Forest on vendor features.

```text
Here is a CSV of vendor features (invoices per month, average amount, days to pay, share of round-number invoices, share with a purchase order). Write Python to scale the features, run k-means with 5 clusters and Isolation Forest, and list the 15 vendors that both methods flag as unusual. Explain how to choose the number of clusters and how to read the output.
```

## Prompt 2: Explain the result

Plain-language reasons for flagged vendors.

```text
For each of these flagged vendors, compare its features with its cluster's average and write one sentence an investigator can use. Vendor V-1042: days to pay 6, cluster average 41; round-number share 0.9, cluster average 0.1.
```

## Prompt 3: Which method fits

Compare Isolation Forest, LOF and an autoencoder.

```text
I have 40 numeric features per invoice line, no labels, and I want to find unusual lines. Compare Isolation Forest, Local Outlier Factor and an autoencoder for this case in a table: how each works, when it struggles, how easy it is to explain.
```
