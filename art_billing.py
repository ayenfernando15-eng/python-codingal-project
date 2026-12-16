def greet_customer():
    print("Welcome to the art supply store!")
    print("Quality art supplies, just for you.")

def calculate_total(price, quantity):
    total = price * quantity
    return total

greet_customer()

item_name = input("Enter the name of the art supply: ")
price_per_item = float(input(f"Enter the price per {item_name} in dollars: "))
quantity_sold = int(input(f"Enter the number of {item_name}s sold: "))

total = calculate_total(price_per_item, quantity_sold)
print(f"The total cost for {quantity_sold} {item_name}(s) is: ${total}")
