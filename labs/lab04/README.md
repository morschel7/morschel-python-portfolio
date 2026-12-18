# ISM2411 Lab 04 — Discounts & Order Packing

**Name:** Lucas Camargo Morschel  
[All labs](../../README.md#labs)

## How to Run

From this folder with Python 3 installed, run each command separately.

```bash
python3 calculator.py
```

[calculator.py](calculator.py)

## Overview

I used arithmetic and comparison operators to see how a discount changes the profit on a sale. I also used integer division and remainders to plan how to pack an order.

## What does a 10% discount cost?

For 12 notebooks priced at $50 each with a unit cost of $32, a 10% discount cuts revenue by $60. The cost of the notebooks stays at $384, so gross profit falls by the same $60.

| Metric | List price | With 10% off |
| --- | ---: | ---: |
| Revenue | $600.00 | $540.00 |
| Gross profit | $216.00 | $156.00 |
| Gross margin | 36.0% | 28.9% |

The script reports the list-price margin. I calculated the discounted margin separately by dividing $156 by $540. The script labels $156 as `Net Profit`, but it only subtracts the cost of goods. I use **gross profit** in the table because other expenses are outside this calculation.

## Reproduce the example

Enter each value on its own line. The final input is a separate packing exercise.

```text
Notebook
50
32
12
10
53
```

The discount prompt divides the input by 100, so I enter `10` for 10%. In the formula itself, the rate is `0.10`. The calculation requires a positive retail price.

For 53 items, `53 // 24` gives **2 full boxes** and `53 % 24` leaves **5 loose items**. With 48 items, the remainder is zero and the order fits exactly. I could use the same operators to split 53 employees into six groups of eight with five people left over.
