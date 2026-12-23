# Money Talks: Detecting Fraud, Corruption and Procurement Risk with Data Analytics and AI

By Roopak Prajapat

This is the companion repository for the book. Use it to try the book's examples yourself. It has 30 prompts, ready to copy into an AI assistant, the scripts behind the code examples, a practice dataset and sample documents.

| Folder | Contents |
|---|---|
| [prompts](prompts) | All 30 prompts, one file per chapter |
| [data](data) | The GlobalCorp practice dataset as CSV files, with a guide to the tables |
| [samples](samples) | Fictional contracts, invoices and records to paste into the prompts that need one |
| [scripts](scripts) | Python and SQL behind the book's code examples |
| [tests](tests) | Checks for the Chapter 6 contract query and the Chapter 7 agent |

## The book

*Money Talks* shows how to find fraud, corruption and costly errors in procure-to-pay, the process a company uses to buy and pay for things. It is for compliance, audit and risk professionals, the data and IT people who work with them, and procurement and finance leaders. You do not need to program to read it or to use the prompts.

| Chapter | Title | In this repository |
|---|---|---|
| 1 | Introduction | [Prompts](prompts/chapter-1.md), [dataset script](scripts/chapter-1), [practice data](data) |
| 2 | Understanding the Procure-to-Pay Process | [Prompts](prompts/chapter-2.md) |
| 3 | Data Analytics for Risk Detection | [Prompts](prompts/chapter-3.md), [scripts](scripts/chapter-3) |
| 4 | Machine Learning for Risk Detection | [Prompts](prompts/chapter-4.md), [script](scripts/chapter-4), [sample](samples/chapter-4) |
| 5 | Supervised Machine Learning | [Prompts](prompts/chapter-5.md) |
| 6 | Generative AI: Words and Numbers Together | [Prompts](prompts/chapter-6.md), [queries](scripts/chapter-6), [samples](samples/chapter-6) |
| 7 | Agentic AI: From Alerts to Investigations | [Prompts](prompts/chapter-7.md), [agent](scripts/chapter-7), [samples](samples/chapter-7) |
| 8 | Data Privacy, Security and Ethical AI | [Prompts](prompts/chapter-8.md) |
| 9 | Implementing Risk Detection in the Procure-to-Pay Process | [Prompts](prompts/chapter-9.md) |

## How to use the prompts

1. Start with [Generate the dataset](prompts/chapter-1.md). It asks for a script that builds the GlobalCorp practice dataset, which the labs in Chapters 2 to 9 use. To skip that step, use the ready-made files in [data](data).
2. Open a chapter file, copy a prompt and paste it into your AI assistant.
3. Some prompts expect you to paste a document or table ([samples](samples) has fictional ones), or to continue from the prompt before them in the same conversation.

Use fictional data only. Do not paste real vendor, employee or bank data into a tool your company has not approved. Answers vary between assistants and between runs, so check any code, query or figure before you rely on it.

## Scripts

**New to Python?** Follow [How to install Python and run the scripts](INSTALL-PYTHON.md), a step-by-step guide for Windows and Mac.

You need Python 3.9 or later. On Windows, type `python` where the commands below say `python3`. From the top folder of this repository:

```text
python3 -m pip install -r requirements.txt
python3 scripts/chapter-1/generate_dataset.py
```

The practice data is already in the `data` folder, so the second command is optional. It rebuilds the same files.

| Chapter | Script | What it does |
|---|---|---|
| 1 | [generate_dataset.py](scripts/chapter-1/generate_dataset.py) | Builds the GlobalCorp dataset (8 tables) and `answer_key.csv`, then checks them |
| 3 | [find_duplicate_invoices.py](scripts/chapter-3/find_duplicate_invoices.py) | Lists likely duplicate invoices |
| 3 | [vendor_quality_checks.sql](scripts/chapter-3/vendor_quality_checks.sql) | Five checks on the vendor master |
| 4 | [find_unusual_vendors.py](scripts/chapter-4/find_unusual_vendors.py) | Flags unusual vendors with k-means and Isolation Forest |
| 6 | [just_under_limit_sqlite.sql](scripts/chapter-6/just_under_limit_sqlite.sql) | Finds vendors with many invoices just under $10,000 ([PostgreSQL version](scripts/chapter-6/just_under_limit_postgresql.sql), as printed in the book) |
| 6 | [contract_breaches.sql](scripts/chapter-6/contract_breaches.sql) | Lists high-risk invoices that broke their contract terms, with the clause |
| 6 | [approved_own_vendor.sql](scripts/chapter-6/approved_own_vendor.sql) | Finds people who approved invoices from vendors they created |
| 7 | [bank_change_agent.py](scripts/chapter-7/bank_change_agent.py) | A small read-only agent that gathers evidence on a payment and drafts a case memo |

Run a `.sql` file on the practice data with SQLite, which comes with Python:

```text
python3 scripts/run_sql.py scripts/chapter-3/vendor_quality_checks.sql
```

An empty result can be correct: the practice data has no failures for the vendor checks and no one who approved their own vendor. Keep `answer_key.csv` closed until you have tried to find the problems yourself. It lists some cases by invoice and others by vendor.

### Run the bank-change agent

The agent in Chapter 7 looks into one payment made around the time of a vendor's bank change. Try it without an AI account first. This prints the instruction and the evidence, ready to paste into a chat assistant:

```text
python3 scripts/chapter-7/bank_change_agent.py P09224 --evidence
```

To let the agent choose its own steps, you need Python 3.10 or later and a Claude API key from https://platform.claude.com. Each run costs money.

1. Install the library: `python3 -m pip install anthropic`
2. Give the script your key. A key works like a password that is billed to you, so never write it in a file you share. Type the line for your computer, with your own key in place of `your-key`. It lasts until you close that window.
   - Mac (Terminal): `export ANTHROPIC_API_KEY="your-key"`
   - Windows (PowerShell): `$env:ANTHROPIC_API_KEY="your-key"`
3. In the same window, run the command above without `--evidence`.

The agent sends the records it looks up to the AI service, so use it only with the practice data. It can read the CSV files and nothing else, and it stops after 12 steps. It saves the instruction, every lookup, every reply status and the memo in a new `agent-log` file for each run. The memo is a draft for a person to check.

To test the scripts after changing them, run `python3 -m unittest discover tests`.

### Use the scripts on your own data

The scripts are written for the practice data. To adapt one, work on a copy of your data, inside your company's own systems and with permission to use it. Change the file and column names to match yours, and adjust the limits, such as the 30-day window for duplicates. Then run it on a period where you already know of some problems, and check that it finds them. A flag is a reason to look at a record. It does not prove fraud.

The book shows shortened code. These scripts contain the same code with the missing parts filled in. Your assistant's version will look different.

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

## Found a problem?

Open an issue in this repository and say which chapter and prompt or script it concerns.

## License

| What | License | In short |
|---|---|---|
| The `scripts` and `tests` folders and `requirements.txt` | [MIT](LICENSE) | Use, change and share the code, and keep the copyright notice |
| Everything else: prompts, data, samples and guides | [CC BY 4.0](LICENSE-CONTENT) | Use, change and share it, including commercially, if you give credit and say what you changed |

To give credit, write: "From the companion repository for *Money Talks: Detecting Fraud, Corruption and Procurement Risk with Data Analytics and AI* by Roopak Prajapat, https://github.com/rkprajapat/money-talks-prompts, CC BY 4.0."

These licenses cover this repository only. They do not cover the text or figures of the book.
