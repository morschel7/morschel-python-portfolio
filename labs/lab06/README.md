# ISM2411 Lab 06 — Sales Analysis with Loops

**Name:** Lucas Camargo Morschel  
[All labs](../../README.md#labs)

## How to Run

From this folder with Python 3 installed, run each command separately.

```bash
python3 sales_loop.py
```

[sales_loop.py](sales_loop.py)

## Overview

Five of eight sales exceeded $100. Together they accounted for **$1,170 of $1,400 in sales (83.6%)**. I used loops to calculate the totals, flag unusually large transactions and apply a discount to each sale.

| Sales summary | Result |
| --- | ---: |
| Transactions | 8 |
| Average sale | $175.00 |
| Largest sale | $410.00 |
| Total before discounts | $1,400.00 |
| Total after discounts | $1,297.75 |

## How much did the discounts cost?

I added up the eight prices printed by Exercise 7. The discounts reduced revenue by **$102.25**. The three largest sales accounted for $87.50 of that reduction.

| Original sale | Discount | Transactions | Revenue before | Revenue after |
| --- | ---: | ---: | ---: | ---: |
| Under $100 | 0% | 3 | $230.00 | $230.00 |
| $100 to under $200 | 5% | 2 | $295.00 | $280.25 |
| $200 or more | 10% | 3 | $875.00 | $787.50 |

## Why the alert stops at $410

Exercise 5 uses `continue` to skip sales of $100 or less. It prints $120, $250 and $175 before the $410 sale triggers an alert. The `break` statement ends that loop, so it never reaches the $215 sale later in the list. The next two exercises start fresh and process all eight sales.
