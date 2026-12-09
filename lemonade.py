def greet_customer():
    print("welcome to the the lemonnade stand")
    print("fresh lemonade, just for you")

greet_customer()

price_per_cup =float(input("enter the price per cup in dollars."))
cups_sold =int(input("enter the amount of cups sold"))

def caculate_total(price,cup):
    total= price * cup
    return total
total=caculate_total(price_per_cup,cups_sold)
print("the total cost is " ,round(total,2))

