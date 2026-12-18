# Module 05 Lab
# Lucas Morschel

# Self-Assessment

# 1. With an order total of $350, Python checks the $500 discount first,
#but $350 does not qualify. Then it checks the $200 level, which does qualify.
#so the order gets a 10% discount. After the discount, the total is $315.

# 2. Using "and" checks both conditions together, so both have to be true
#for the code to run. With two separate if statements, Python checks each
#condition on its own, so they could run separately and give a different result.

# 3. I see tiered logic with credit card rewards, where different spending
#amounts can give different rewards or benefits. Learning Python helped me
#understand how these systems can use conditions to decide which level applies.


# --- Exercise 1 ---

total = float(input("Enter cart total: $"))

if total >= 500:
    discount = 0.15
elif total >= 200:
    discount = 0.10
elif total >= 100:
    discount = 0.05
else:
    discount = 0

final = total * (1 - discount)

print(f"Discount: {discount*100:.0f}%")
print(f"Final price: ${final:.2f}")

# --- Exercise 2 ---

if final > 1000:
    status = "manager_approval_required"
else:
    status = "auto_approved"

print(f"Status: {status}")

# --- Exercise 3 ---

region = input("Enter region: ")

if region == "South" and total >= 100:
    discount = discount + 0.02
    print("Region bonus applied: additional 2% off")

final = total * (1 - discount)

print(f"Final discount: {discount*100:.0f}%")
print(f"Final price: ${final:.2f}")

# --- Exercise 4 ---

customer_type = input("Enter customer type: ")

extra_discount = 0

if region == "South" and total > 100 and customer_type == "wholesale":
    extra_discount = 0.03

print(f"Extra discount: {extra_discount*100:.0f}%")
# The flat version is easier to read and test because all the conditions
# are together in one line instead of using multiple nested if statements.

# --- Exercise 5 ---

amount = float(input("Enter transaction amount: $"))

if amount >= 10000:
    print("LARGE — REVIEW REQUIRED")
elif amount >= 1:
    print("NORMAL")
else:
    print("SUSPICIOUS")

# --- Exercise 6 ---

yearly_spending = 2500
orders = 8
has_outstanding_balance = False

vip_upgrade = (yearly_spending > 2000 or orders > 10) and not has_outstanding_balance

print(f"VIP upgrade: {vip_upgrade}")

