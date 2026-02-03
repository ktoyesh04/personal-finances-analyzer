# Personal Finances Analyzer

A privacy-first, text-based expense tracking system that converts unstructured personal expense notes into clean, structured monthly CSVs for analysis.

## Why this exists

- Capture expenses at the moment they happen
- Avoid reconstructing spending from bank statements
- Keep all data local and private
- Produce Excel-friendly outputs

This is not a payment app, budgeting app, or fintech clone.

---

## Input Format

Write natural expense lines in a `.txt` file:

```text
Milkman 200 cash
Swiggy 450
Electricity bill 980
SIP HDFC 5000
```

Rules:
- Amount is mandatory
- Order does not matter
- Date defaults to file month if missing
- Comments and empty lines are ignored

---

## Output Schema

Each expense becomes one CSV row:

- date
- description
- amount
- category
- subcategory
- payment_mode
- source_file

---

