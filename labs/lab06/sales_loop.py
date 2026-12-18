# Module 06 Lab
# Lucas Morschel

# Self-Assessment

# 1. The accumulator pattern is a way to keep track of values
# while going through a list. First, we set a starting value,
# then use a loop to go through the items, and update the value
# each time. This helps us calculate things like total sales.

# 2. The while loop needed more lines because I had to keep
# track of the index myself. I prefer the for loop because
# it is easier to write and understand, especially with lists.
# The while loop is better when we need a specific condition
# to decide when to stop.

# 3. In finance, I could use a loop to track a business's
# expenses throughout the month. The list would have all
# the expenses, and I would add them together as I go.
# At the end, I could print the total expenses to see
# how much the business spent that month.


# --- Exercise 1 ---

sales = [120, 80, 250, 175, 90, 410, 60, 215]

total = 0

for sale in sales:
    total += sale

print(f"Total: ${total}")

# --- Exercise 2 ---

total = 0
count = 0

for sale in sales:
    total += sale
    count += 1

average = total / count

print(f"Total: ${total}")
print(f"Count: {count}")
print(f"Average: ${average:.2f}")

# --- Exercise 3 ---

current_max = 0

for sale in sales:
    if sale > current_max:
        current_max = sale

print(f"Largest sale: ${current_max}")

# --- Exercise 4 ---

count_over_100 = 0
total_over_100 = 0

for sale in sales:
    if sale > 100:
        count_over_100 += 1
        total_over_100 += sale

print(f"Sales over $100: {count_over_100}")
print(f"Total of those sales: ${total_over_100}")

# --- Exercise 5 ---

for sale in sales:
    if sale <= 100:
        continue

    if sale > 400:
        print(f"Alert: outlier found — ${sale}. Stopping.")
        break

    print(f"${sale}")

# --- Exercise 6 ---

total = 0
i = 0

while i < len(sales):
    total += sales[i]
    i += 1

print(f"Total: ${total}")

# I would use a for loop in production because it is
# shorter, easier to read, and does not need an index.

# --- Exercise 7 ---

for sale in sales:
    if sale >= 200:
        discount = 10
    elif sale >= 100:
        discount = 5
    else:
        discount = 0

    discounted_price = sale * (1 - discount / 100)

    print(f"${sale} → {discount}% discount → ${discounted_price:.2f}")

