def caculate_change(paid,price):
    change = paid-price 
    return change 

snack_price=25
print("Only accepted coins are 1,5,10,25 /n")

total_insterted=0
coins_inserted=0

while True:
    coin=int(input("insert a coin(1,5,10,25;)"))
    if coin!= 1 and coin!= 5 and coin!=10 and coin!=25:
        print("invaild coin,try again! /n")
        continue 

    total_insterted+= coin
    coins_inserted+=1
    print(f"coins interted{coin}.total so far{total_insterted}")
    if total_insterted>=snack_price:
        print("enough money inserted /n")
        break
change_due=caculate_change(total_insterted,snack_price)

print("Dispensing your snack....")

if change_due==0:
    pass
else:
    print(f"your change is:{change_due}")



        


  
    