# Module 04 Lab
# Lucas Morschel

# Self-Assessment

# 1. If I used 10 instead of 0.10 for the discount, the code would still run,
# but the final numbers would be completely wrong. Python would treat 10 as 
#the actual discount value instead of 10%, so it would not give me an error
#even though my calculation is wrong.

# 2. Another example could be scheduling employees into groups. If 53 employees
#need to be split into groups of 8, // could tell me how many complete groups
#I can make, and % could tell me how many employees are left without a full group.

# 3. I still get a little confused with formatting numbers in f-strings,
#especially when I have to show money versus percentages. I think doing more
#exercises where I have to format the final output myself would help me get more comfortable with it.



# --- Exercise 1 ---

price = 50
quantity = 12

revenue = price * quantity

print(f"Revenue: ${revenue:,.2f}")

# --- Exercise 2 ---

cost = 32
price = 50

margin = (price - cost) / price

print(f"Margin: {margin:.1%}")

# --- Exercise 3 ---

price_a = 80
cost_a = 45

price_b = 60
cost_b = 40

margin_a = (price_a - cost_a) / price_a
margin_b = (price_b - cost_b) / price_b

product_a_wins = margin_a > margin_b

print(f"Product A margin: {margin_a:.1%}")
print(f"Product B margin: {margin_b:.1%}")
print(f"Product A wins: {product_a_wins}")  

# --- Exercise 4 ---

price = 120 
margin = 0.20

is_premium = price > 100 and margin > 0.30

print(f"Is premium = {is_premium}")

# --- Exercise 5 ---

# I predicted the outputs would be 3.4, 3, and 2.
print(17 / 5)
print( 17 // 5)
print( 17 % 5)
# 17 / 5 = 3.4. The / operator does regular division and is useful when a decimal result is needed.
# 17 // 5 = 3. The // operator gives the number of full groups and is useful for things like full boxes.
# 17 % 5 = 2. The % operator gives the remainder and is useful for finding how many items are left over.

# --- Exercise 6 ---

product = input("Product name: ")
price = float(input("Retail price: $"))
cost = float(input("Unit cost: $"))
quantity = int(input("Quantity sold: "))
discount = float(input("Discount percentage: %")) / 100

revenue = price * quantity
discounted_revenue = revenue * (1 - discount)
gross_margin = (price - cost) / price
net_profit = discounted_revenue - (cost * quantity)

print(f"Product: {product}")
print(f"Revenue: ${revenue:,.2f}")
print(f"Discounted Revenue: ${discounted_revenue:,.2f}")
print(f"Gross Margin: {gross_margin:.1%}")
print(f"Net Profit: ${net_profit:,.2f}")

# --- Exercise 7 ---

items_ordered = int(input("Number of items ordered: "))
items_per_box = 24

full_boxes = items_ordered // items_per_box
loose_items = items_ordered % items_per_box
exact_fit = loose_items == 0

print(f"Full boxes: {full_boxes}")
print(f"Loose items: {loose_items}")
print(f"Exact fit: {exact_fit}")



