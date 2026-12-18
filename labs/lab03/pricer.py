#Exercise 5 Observations
#type ("12") gave me <class 'str'> because the 12 is inside quotes.
#type (12) gave me <class 'int'> because the 12 is not inside quotes.
#type (12.0) gave me <class 'float'> because it has a decimal.
#type (True) gave me <class 'bool'> because it is a boolean value.
#
#I also noticed that "5" + "3" gave me "53", while 5 + 3 gave me 8.
#This happens because the first ones are strings, so Python puts
#them together instead of doing normal addition.

#Self-Assessment Questions
#
#1. When the price is not changed from a string to a float, Python
#gives a TyprError when I try to use it in the calulation.
#This is because input() treats what I type as text, even when I enter a number.
#
#2. Python gives "53" for "5" + "3" because both values are strings,
#so it connects them together. This helped me understand why I need
#to change input values to int or float before using them for math.
#
#3. I could use this in finance by making a simple program that stores
#things like prices, costs, or revenue. Then I could use calculations
#and f-strings to show the result in an organized way.


#Input product name
#Input Cost
#Input Price
#Input Quantity (how many customer will buy)
#print(type("something"))

#----
#Output

#Product Name
#Product Revenue (Cost * Quantity)
#Product Total Cost
#Margin


# Exercise 1

product = "Notebook"  #str
unit_price = 4.99 # float
quantity = 12 # int
in_stock = True # bool


print(type(product)) # <class 'str'>
print(type(unit_price)) # <class 'float'
print(type(quantity)) # <class 'int'>
print(type(in_stock)) # <class 'bool'>

#total = unit_price * quantity

#print(f"Total: ${total:.2f}")

#rint(f"Total: ${unit_price * quantity:.2f}")

# Exercise 2

print(f"{quantity} units of {product} at ${unit_price:.2f} each = ${unit_price * quantity:.2f}")

# Exercise 3

product = input("Product: ")
unit_price = float(input("Price: $"))
quantity = int(input("Quantity: "))

print(f"{quantity} units of {product} at ${unit_price:.2f} each = ${unit_price * quantity:.2f}")

# Exercise 4

unit_cost = 3.29

revenue = unit_price * quantity
margin = (unit_price - unit_cost) / unit_price

print(f"Product: {product}")
print(f"Price: ${unit_price:.2f}")
print(f"Qty: {quantity}")
print(f"Revenue: ${revenue:.2f}")
print(f"Margin: {margin:.1%}")
