def total_calcu(bill_amount,bill_percentage):

    total=bill_amount*(1+0.01*bill_percentage)
    total=round(total,2)
    print(f"please pay:{total}")

total_calcu(150,20)
