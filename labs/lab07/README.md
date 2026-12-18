# ISM2411 Lab 07 — Functions & Sales Debugging

**Name:** Lucas Camargo Morschel  
[All labs](../../README.md#labs)

## How to Run

From this folder with Python 3 installed, run each command separately.

```bash
python3 functions.py
python3 broken_sales.py
```

[functions.py](functions.py) · [broken_sales.py](broken_sales.py)

## Overview

I split checkout into three functions. `apply_discount` sets the price for each membership tier, `calculate_tax` computes the tax on that reduced price, and `final_price` combines the two. I used the same checkout function for four orders.

| Tier | Original price | Discount | After discount | Tax at 7% | Final price |
| --- | ---: | ---: | ---: | ---: | ---: |
| Gold | $200.00 | 15% | $170.00 | $11.90 | $181.90 |
| Silver | $150.00 | 10% | $135.00 | $9.45 | $144.45 |
| Bronze | $80.00 | 5% | $76.00 | $5.32 | $81.32 |
| None | $500.00 | 0% | $500.00 | $35.00 | $535.00 |

The order of operations matters. On the gold order, applying tax to the original $200 would charge $14 in tax. Applying it after the discount saves the customer $2.10 in tax alone.

## Debugging a sales report

My lab notes describe three fixes. I added a missing colon to a `for` loop, stopped a `while` loop before it reached an invalid index, and used `total += sale` to keep a running total. Replacing the total at each step would report only the last sale of $90. The corrected script reports **$715 across five sales**.

I also checked variable scope. The function `double_it()` doubles its local value of 999 and returns 1,998. Printing the global variable before and after the call shows 100 both times.
