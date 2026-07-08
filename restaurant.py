menu = {
    "Pizza": 200,
    "Burger": 120,
    "Sandwich": 90,
    "Coffee": 60,
    "Juice": 80
}

print("=" * 40)
print("      WELCOME TO FOOD CORNER")
print("=" * 40)

print("\nMENU")
for item, price in menu.items():
    print(f"{item} - ₹{price}")

customer = input("\nEnter Customer Name: ")

cart = {}
total = 0

while True:

    item = input("\nEnter Item Name: ")

    if item in menu:

        quantity = int(input("Enter Quantity: "))

        cart[item] = quantity

        total += menu[item] * quantity

        print("Item Added Successfully!")

    else:
        print("Item Not Available!")

    choice = input("\nDo you want to order another item? (yes/no): ")

    if choice.lower() != "yes":
        break

gst = total * 0.05
discount = 0

if total >= 1000:
    discount = total * 0.10

grand_total = total + gst - discount

print("\n")
print("=" * 45)
print("            FOOD CORNER BILL")
print("=" * 45)

print("Customer Name :", customer)

print("\nOrdered Items")
print("-" * 45)

for item, qty in cart.items():
    price = menu[item]
    amount = price * qty
    print(f"{item:12} {qty:2} x ₹{price:<3} = ₹{amount}")

print("-" * 45)

print("Subtotal      : ₹", total)
print("GST (5%)      : ₹", round(gst,2))
print("Discount      : ₹", round(discount,2))
print("Grand Total   : ₹", round(grand_total,2))

print("=" * 45)
print("      THANK YOU! VISIT AGAIN")
print("=" * 45)