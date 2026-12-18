# ISM2411 Lab 05 — Conditional Pricing & Approvals

**Name:** Lucas Camargo Morschel  
[All labs](../../README.md#labs)

## How to Run

From this folder with Python 3 installed, run each command separately.

```bash
python3 discount.py
```

[discount.py](discount.py)

## Overview

I used `if`, `elif` and `else` to select one discount per order. Checking the highest threshold first means a $500 cart receives 15% even though it also meets the lower thresholds.

| Cart total | Base discount |
| --- | ---: |
| Below $100 | 0% |
| $100 to under $200 | 5% |
| $200 to under $500 | 10% |
| $500 or more | 15% |

## Follow a $350 order

Enter these values in order, matching capitalization. The last input is a separate transaction for review.

```text
350
South
wholesale
10000
```

1. The 10% base discount brings the order to **$315**. The program approves it automatically because that price is at or below $1,000.
2. The South region adds two percentage points. The combined 12% discount brings the price to **$308**.
3. The program displays an additional 3% wholesale discount separately. It leaves the displayed price at **$308**.
4. The separate $10,000 transaction triggers a review. The VIP example returns `True` because annual spending exceeds $2,000 and there is no outstanding balance.

## Why the order of the checks matters

A $1,200 South order shows the effect of checking approval early. The base discount brings it to $1,020, which triggers manager approval. The regional discount then lowers the price to $996, but the program keeps the earlier decision.

I also tested the exact $100 threshold. The regional bonus applies at $100, while the wholesale rule requires **more than** $100. Using `and` means every condition in that rule must be true.
