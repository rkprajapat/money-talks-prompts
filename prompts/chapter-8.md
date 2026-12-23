# Chapter 8: Data Privacy, Security and Ethical AI

## Prompt 1: First-pass privacy review

Questions and a safer design for a matching test.

```text
I plan to compare employee bank accounts and addresses with the vendor master to detect conflicts of interest, in the EU. List the privacy questions I must answer first (lawful basis, necessity, data minimization, who sees what, retention), and propose a design that reduces exposure. State clearly that this is not legal advice and that my data protection officer must review it.
```

## Prompt 2: Check a prompt for leaks

Find personal data that would be sent to a model.

```text
Review this prompt and the sample data it will receive, and list any personal or confidential data that would be sent to the model and suggest how to remove or mask it. Prompt: "Summarize this email thread." Sample: "From: Anna Kowalski (a.kowalski@example.com), approver. Please change the bank account for Delta Ltd to IBAN XX00 1234 5678."
```

## Prompt 3: Test a model for uneven treatment

Flag rate per group and what to investigate.

```text
My model flagged 300 of 5,000 vendors. By country: Country A, 2,000 vendors, 80 flagged; Country B, 1,000 vendors, 120 flagged; Country C, 2,000 vendors, 100 flagged. Calculate the flag rate per country and say whether it needs investigation and what to look at.
```
