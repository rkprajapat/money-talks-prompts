# Money Talks: prompts

The prompts from the book *Money Talks: Detecting Fraud, Corruption and Procurement Risk with Data Analytics and AI*, ready to copy into an AI assistant. There are 30, grouped by chapter.

## How to use them

1. Start with [Generate the dataset](prompts/chapter-1.md). It asks for a script that builds the GlobalCorp practice dataset, which the labs in Chapters 2 to 9 use.
2. Open a chapter file, copy a prompt and paste it into your AI assistant.
3. Some prompts expect you to paste a document or table, or to continue from the prompt before them in the same conversation.

Use fictional data only. Do not paste real vendor, employee or bank data into a tool your company has not approved. Answers vary between assistants and between runs, so check any code, query or figure before you rely on it.

## Prompts

| Chapter | Prompt | Purpose |
|---|---|---|
| 1 | [Generate the dataset](prompts/chapter-1.md) | Build the synthetic GlobalCorp practice dataset with an answer key |
| 1 | [Explain the process to a new colleague](prompts/chapter-1.md) | P2P steps, schemes and controls |
| 1 | [Stress-test your understanding](prompts/chapter-1.md) | Quiz on rules, models, generative AI and agents |
| 1 | [Find the gap between your two teams](prompts/chapter-1.md) | What compliance and data teams each know, and a joint question |
| 2 | [Map controls to steps](prompts/chapter-2.md) | Risks and detective controls per P2P step |
| 2 | [Find the data](prompts/chapter-2.md) | Data fields and systems needed per risk |
| 2 | [Write a scheme as a story, then as a test](prompts/chapter-2.md) | A kickback scheme and three data tests for it |
| 3 | [Write a duplicate-payment check](prompts/chapter-3.md) | Pandas code for near-duplicate invoices |
| 3 | [Clean vendor names](prompts/chapter-3.md) | Group name variants and list checks before merging |
| 3 | [Write a data-quality check](prompts/chapter-3.md) | Five SQL checks for a vendor master |
| 4 | [Run a method on a sample](prompts/chapter-4.md) | K-means plus Isolation Forest on vendor features |
| 4 | [Explain the result](prompts/chapter-4.md) | Plain-language reasons for flagged vendors |
| 4 | [Which method fits](prompts/chapter-4.md) | Compare Isolation Forest, LOF and an autoencoder |
| 5 | [Choose a threshold](prompts/chapter-5.md) | Precision and recall trade-off for review capacity |
| 5 | [Explain one alert](prompts/chapter-5.md) | Three-sentence explanation for a CFO |
| 5 | [Spot a leakage problem](prompts/chapter-5.md) | Which features leak the answer |
| 6 | [Compare an invoice with a contract](prompts/chapter-6.md) | Line-by-line consistency check with quotes |
| 6 | [Extract contract terms into fields](prompts/chapter-6.md) | JSON of price caps, retention and exclusions |
| 6 | [Write a text-to-SQL question set](prompts/chapter-6.md) | Ten questions and queries with assumptions |
| 6 | [Read an email for pressure tactics](prompts/chapter-6.md) | Urgency, secrecy and bypass signals |
| 7 | [Draft a case memo from pasted evidence](prompts/chapter-7.md) | Cited memo with a "not checked" list |
| 7 | [Test for prompt injection](prompts/chapter-7.md) | Check whether a tool resists hidden instructions |
| 7 | [Design an agent on paper](prompts/chapter-7.md) | Tools, limits and decision points |
| 7 | [Test an agent's memo](prompts/chapter-7.md) | Check each claim against the records |
| 8 | [First-pass privacy review](prompts/chapter-8.md) | Questions and a safer design for a matching test |
| 8 | [Check a prompt for leaks](prompts/chapter-8.md) | Find personal data that would be sent to a model |
| 8 | [Test a model for uneven treatment](prompts/chapter-8.md) | Flag rate per group and what to investigate |
| 9 | [Draft a monitoring plan](prompts/chapter-9.md) | Monthly checklist with metrics and owners |
| 9 | [Prepare for a skeptical sponsor](prompts/chapter-9.md) | Role-play a CFO's questions |
| 9 | [Write an outcome-code list](prompts/chapter-9.md) | Eight closing codes usable as labels |
