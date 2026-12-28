![Expense Tracker project banner](docs/project-banner.svg)

# 💰 Expense Tracker — Project 2

**DecodeLabs Python Programming | Industrial Training Kit | Batch 2026**

A command-line Expense Tracker built as part of the Python Developer track at DecodeLabs. This project focuses on **data accumulation and processing** — storing, updating, and calculating numerical data in real-time.

## Project screens

I entered $24.50, $8.75 and $12.00, then typed `quit`. The program counted three expenses and returned a total of $45.25.

**Summary**

[![The running total reaches $45.25 after three entries.](docs/screens/total.webp)](docs/screens/total.webp)

<details>
<summary>View the opening screen</summary>

**First entry**

[![The tracker asks for an amount or the word quit.](docs/screens/menu.webp)](docs/screens/menu.webp)

</details>

[Project page](https://muhammad-zaid-folio.workspace-620377.chatgpt.site/projects/expenses) · [More projects](https://muhammad-zaid-folio.workspace-620377.chatgpt.site/projects)

---

## 📌 Overview

Before building complex financial software, a developer must master how to process continuous numerical input reliably. This project simulates that: users enter expense amounts one at a time, and the program accumulates and validates them until a running total is produced.

## 🎯 Goal

Create a script where users enter expense amounts (e.g., `100`, `50`, `20`). The program adds them up and displays the **Total Spent**.

## 🛠️ Key Skills

- **Math operations & the Accumulator Pattern** (`total += new_expense`)
- **`while` loops** for continuous data entry
- **`try` / `except`** for defensive, type-safe input handling
- **Sentinel values** (`"quit"`) for graceful loop termination

## 💡 Why It Matters

The accumulator pattern (`State(new) = State(old) + Input`) is the heartbeat of every ledger, bank account, and analytics dashboard. This project teaches the "Input → Process → Output" (IPO) model that underlies all backend engineering.

---

## 🚀 Features

- ✅ Continuous expense entry until the user types `quit`
- ✅ Input validation — rejects non-numeric and negative values (`try`/`except ValueError`)
- ✅ Running total shown after each entry
- ✅ Final summary with total expenses logged and total amount spent

## 📂 Files

| File | Description |
| `expense_tracker_clean.py` | Same solution without comments |

## ▶️ How to Run

```bash
python expense_tracker_clean.py
```

## 📸 Example Session

```
=== EXPENSE TRACKER ===
Log your expenses one at a time. Type 'quit' when you're done.

Enter an expense amount (or type 'quit' to finish): 100
Added $100.00. Running total: $100.00

Enter an expense amount (or type 'quit' to finish): 50
Added $50.00. Running total: $150.00

Enter an expense amount (or type 'quit' to finish): 20
Added $20.00. Running total: $170.00

Enter an expense amount (or type 'quit' to finish): quit

=== SUMMARY ===
Total expenses logged: 3
FINAL TOTAL: $170.00
```

## 🧠 Concepts Demonstrated

- `total = 0.0` — initializing the accumulator **outside** the loop (state persists across iterations)
- `total += expense` — the core accumulator pattern
- `try: float(raw_value) except ValueError:` — the "Digital Poka-Yoke" (error-proofing) that stops garbage input from corrupting the total
- Sentinel value (`"quit"`) as a kill switch to `break` out of `while True:`

## 🔮 Possible Extensions

- Categorize expenses (food, transport, bills) and show a breakdown
- Save expense history to a CSV or JSON file
- Add a monthly budget limit with warnings when exceeded

---

*Part of the DecodeLabs Industrial Training Kit — Batch 2026*
🌎 [www.decodelabs.tech](https://www.decodelabs.tech) · ✉ decodelabs.tech@gmail.com


---
[More projects](https://github.com/muhammadzaid-ses) · [LinkedIn](https://www.linkedin.com/in/muhammad-zaid-8396353a8)
