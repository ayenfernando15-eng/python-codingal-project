
print("=== Grocery Billing Queue ===")

low = 0
medium = 0
high = 0
customers = 0
sales = 0

billing = True

while billing:
    name = input("Enter customer name: ")
    items = int(input("How many items? "))

    if items <= 0:
        print("Invalid number!")
        continue

    total = 0
    i = 1

    while i <= items:
        item = input("Enter item name: ")
        price = int(input("Enter price: "))
        qty = int(input("Enter quantity: "))

        if price <= 0 or qty <= 0:
            print("Invalid input!")
            continue

        cost = price * qty
        total += cost

        print(f"{item}: ${cost}")

        if price < 50:
            low += 1
        elif price <= 100:
            medium += 1
        else:
            high += 1

        i += 1

    customers += 1
    sales += total

    print(f"Total bill: ${total}")

    answer = input("Next customer? yes/no: ")

    if answer != "yes":
        billing = False

print("\n=== BILLING REPORT ===")

i = 0
while i < 3:
    if i == 0:
        print(f"Low price items: {low}")
    elif i == 1:
        print(f"Medium price items: {medium}")
    else:
        print(f"High price items: {high}")

    i += 1

print(f"Customers served: {customers}")
print(f"Total sales: ${sales}")
