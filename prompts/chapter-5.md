# Chapter 5: Supervised Machine Learning

## Prompt 1: Choose a threshold

Precision and recall trade-off for review capacity.

```text
My fraud model scores 10,000 invoices a week. Investigators can review 60 per week. In my test set, scores above 0.9 give 40 alerts with 50% precision; above 0.7 give 200 alerts with 18% precision. Explain the trade-off between precision and recall in plain language, then recommend a threshold approach and say what I should measure after launch.
```

## Prompt 2: Explain one alert

Three-sentence explanation for a CFO.

```text
Here are the top features for a flagged invoice: bank account changed 3 days before payment (+0.31), amount 4.2 times vendor average (+0.22), invoice number gap (+0.11). Write a three-sentence explanation for a non-technical CFO that says why it was flagged, what it does not prove, and what an investigator should check first.
```

## Prompt 3: Spot a leakage problem

Which features leak the answer.

```text
I trained a model with these features: invoice amount, vendor age, days to pay, case_closed_flag, investigator_notes_length. Which features could leak the answer, and why?
```
