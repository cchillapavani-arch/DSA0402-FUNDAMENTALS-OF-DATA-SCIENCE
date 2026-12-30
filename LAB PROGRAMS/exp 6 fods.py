# Item prices and quantities
prices = [100, 200, 150]
quantities = [2, 1, 3]

# Discount and tax rates
discount_rate = 10
tax_rate = 5

# Calculate subtotal
subtotal = 0

for i in range(len(prices)):
    subtotal += prices[i] * quantities[i]

# Calculate discount
discount = (subtotal * discount_rate) / 100

# Calculate price after discount
discounted_price = subtotal - discount

# Calculate tax
tax = (discounted_price * tax_rate) / 100

# Calculate final cost
total_cost = discounted_price + tax

# Display results
print("Subtotal:", subtotal)
print("Discount Amount:", discount)
print("Price After Discount:", discounted_price)
print("Tax Amount:", tax)
print("Total Cost:", total_cost)
