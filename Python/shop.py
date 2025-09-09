print("=== Shopping Cart Calculator ===")

# Item prices
item1_price = float(input("Enter price of Item 1: $"))
item2_price = float(input("Enter price of Item 2: $"))
item3_price = float(input("Enter price of Item 3: $"))

# Calculate subtotal
subtotal = item1_price + item2_price + item3_price

# Tax calculation (8.5% tax rate)
tax_rate = 0.085
tax_amount = subtotal * tax_rate

# Calculate total
total = subtotal + tax_amount

print(f"\n--- Receipt ---")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax ({tax_rate*100}%): ${tax_amount:.2f}")
print(f"Total: ${total:.2f}")