items = {}
while True:
    name = input("Enter item name (or 'done' to finish): ")
    if name.lower() == "done":
        break
    price = float(input(f"Enter price for {name}: "))
    quantity = int(input(f"Enter quantity for {name}: "))
    items[name] = price * quantity

subtotal = sum(items.values())
tax_rate = int(input("Enter tax rate (as %): "))
tax_amount = subtotal * (tax_rate / 100)
total = subtotal + tax_amount

print("\n---- BILL ----")
for item, amount in items.items():
    print(f"{item}: ${amount:.2f}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax_amount:.2f}")
print(f"Total: ${total:.2f}")
