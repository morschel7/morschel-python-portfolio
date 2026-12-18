# ISM2411 Lab 03 — Pricing & Gross Margin

**Name:** Lucas Camargo Morschel  
[All labs](../../README.md#labs)

## How to Run

From this folder with Python 3 installed, run each command separately.

```bash
python3 pricer.py
```

[pricer.py](pricer.py)

## Overview

I built a Python calculator that takes a product name, selling price and quantity. It uses a fixed unit cost of $3.29. Selling 12 notebooks at $4.99 each generates **$59.88 in revenue** and a **34.1% gross margin**.

| Metric | Calculation | Result |
| --- | --- | ---: |
| Revenue | $4.99 × 12 | $59.88 |
| Gross profit per notebook | $4.99 − $3.29 | $1.70 |
| Gross margin | $1.70 ÷ $4.99 | 34.1% |

## Run the calculator

The script first prints the data types and a sample sale. At the prompts, enter `Notebook`, `4.99` and `12` on separate lines. Use a positive selling price because the margin calculation divides by it.



## Sample report

```text
Product: Notebook
Price: $4.99
Qty: 12
Revenue: $59.88
Margin: 34.1%
```

## Exercise 5 — What I learned

I checked the types of `"12"`, `12`, `12.0` and `True`. Python returned `str`, `int`, `float` and `bool`, respectively. That difference explains why `"5" + "3"` produces `"53"` while `5 + 3` gives `8`.

Since `input()` returns text, I converted the price to a float and the quantity to an integer. Without that conversion, subtracting a numeric cost from a text price raises a `TypeError`. I used f-strings to display dollar amounts to two decimal places and gross margin as a percentage.
